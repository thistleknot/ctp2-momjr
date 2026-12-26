"""Checkpointed multi-pass headless ctp2-log.exe simulation runner using isolated UIWALK_INSTALL_ROOT trees."""
import argparse
import json
import os
import shutil
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(r'H:\Program Files(x86)\Activision\Call To Power 2')
SIM_DIR = ROOT / 'Scenarios' / 'mom' / 'tools' / 'sim'
TREES_DIR = ROOT / '.tmp' / 'sim-trees'
RESULTS_DIR = SIM_DIR / 'results'
CIVS = ['life', 'nature', 'sorcery', 'death', 'chaos']
# Exact CTP2 AI slot assignment order for P2..P5 (skipping the human P1 civ)
AI_SLOT_ORDER = ['nature', 'sorcery', 'death', 'chaos', 'life']
SYNC_EXES = {'ctp2-log.exe', 'ctp2-dbg.exe', 'ctp2.exe'}


def _ensure_junction(link_path: Path, target_path: Path) -> None:
    if link_path.exists():
        return
    link_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ['cmd.exe', '/c', 'mklink', '/J', str(link_path), str(target_path)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )


def _needs_refresh(src: Path, dst: Path) -> bool:
    if not dst.exists():
        return True
    s_st = src.stat()
    d_st = dst.stat()
    return s_st.st_size != d_st.st_size or int(s_st.st_mtime) != int(d_st.st_mtime)


def prepare_tree(civ: str) -> Path:
    tree = TREES_DIR / civ
    ctp_dir = tree / 'ctp2_program' / 'ctp'
    logs_dir = ctp_dir / 'logs'
    ctp_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(exist_ok=True)
    (ctp_dir / 'save' / 'games').mkdir(parents=True, exist_ok=True)

    _ensure_junction(tree / 'Scenarios', ROOT / 'Scenarios')
    _ensure_junction(tree / 'ctp2_data', ROOT / 'ctp2_data')
    _ensure_junction(ctp_dir / 'dll', ROOT / 'ctp2_program' / 'ctp' / 'dll')

    for lf in logs_dir.glob('civ3log*.txt'):
        try:
            lf.unlink()
        except OSError:
            pass
    crash_file = logs_dir / 'crash.txt'
    if crash_file.exists():
        try:
            crash_file.unlink()
        except OSError:
            pass

    src_ctp = ROOT / 'ctp2_program' / 'ctp'
    for item in src_ctp.iterdir():
        if not item.is_file():
            continue
        if item.name.endswith('.pdb') or item.name.endswith('.map') or item.name.endswith('.bak'):
            continue
        if item.name.startswith('CTP_LEAKS') or item.name.startswith('runtime-backup'):
            continue
        dst = ctp_dir / item.name
        if item.name == 'userprofile.txt':
            shutil.copy2(item, dst)
        elif item.name in SYNC_EXES:
            if _needs_refresh(item, dst):
                if dst.exists():
                    try:
                        dst.unlink()
                    except OSError:
                        pass
                try:
                    os.link(item, dst)
                except OSError:
                    shutil.copy2(item, dst)
        elif not dst.exists():
            try:
                os.link(item, dst)
            except OSError:
                shutil.copy2(item, dst)
    return tree


def _stats(vals: list[float]) -> dict:
    if not vals:
        return {'mean': 0.0, 'min': 0, 'max': 0}
    return {
        'mean': round(statistics.mean(vals), 2),
        'min': min(vals),
        'max': max(vals),
    }


def aggregate_balance_summary(out_dir: Path, civs: list[str], use_run_ids: bool) -> dict:
    records = []
    if use_run_ids:
        for p in sorted(out_dir.glob('civ_*_r*.json')):
            records.append(json.loads(p.read_text(encoding='utf-8')))
    else:
        for civ in civs:
            p = out_dir / f'civ_{civ}.json'
            if p.exists():
                records.append(json.loads(p.read_text(encoding='utf-8')))

    total = len(records)
    passed = sum(1 for r in records if r.get('passed'))
    slic_errors = sum(int(r.get('slic_errors', 0)) for r in records)
    crashes = sum(1 for r in records if r.get('crashed'))
    p1_defeats = sum(1 for r in records if r.get('p1_defeated'))
    unexpected_asserts = sum(len(r.get('unexpected_asserts', [])) for r in records)
    plane_goods_ok = sum(1 for r in records if r.get('plane_goods_ok'))

    per_civ = {}
    for civ in civs:
        cr = [r for r in records if r.get('civ') == civ]
        if not cr:
            continue
        turns_list = [int(r.get('turns_advanced', 0)) for r in cr]
        emp_cities = {}
        for p_idx in ('1', '2', '3', '4', '5'):
            counts = [len(r.get('end_cities', {}).get(p_idx, [])) for r in cr]
            emp_cities[f'P{p_idx}'] = _stats(counts)

        pg_ratios = {}
        for res in ('mana', 'crystal', 'mithril', 'adamant'):
            p0s, p1s = [], []
            for r in cr:
                pg = r.get('plane_goods')
                if pg:
                    p0s.append(pg['p0'][res])
                    p1s.append(pg['p1'][res])
            if p0s:
                m0 = statistics.mean(p0s)
                m1 = statistics.mean(p1s)
                pg_ratios[res] = {
                    'p0_mean': round(m0, 2),
                    'p1_mean': round(m1, 2),
                    'ratio': round(m1 / m0, 2) if m0 > 0 else None,
                }

        per_civ[civ] = {
            'runs': len(cr),
            'passed': sum(1 for r in cr if r.get('passed')),
            'slic_errors': sum(int(r.get('slic_errors', 0)) for r in cr),
            'crashes': sum(1 for r in cr if r.get('crashed')),
            'unexpected_asserts': sum(len(r.get('unexpected_asserts', [])) for r in cr),
            'plane_goods_ok': sum(1 for r in cr if r.get('plane_goods_ok')),
            'turns': _stats(turns_list),
            'end_city_counts': emp_cities,
            'plane_goods': pg_ratios,
        }

    # Cross-run AI sphere balance (mapping slot P2..P5 to actual sphere, excluding idle P1 human slot)
    ai_sphere_balance = {}
    for sphere in CIVS:
        end_counts, peak_counts = [], []
        for r in records:
            rciv = r.get('civ')
            if rciv not in CIVS:
                continue
            ai_slots = [c for c in AI_SLOT_ORDER if c != rciv]
            if sphere in ai_slots:
                ps = str(ai_slots.index(sphere) + 2)
                end_counts.append(len(r.get('end_cities', {}).get(ps, [])))
                peak_counts.append(len(r.get('player_cities', {}).get(ps, [])))
        if end_counts:
            survived = sum(1 for c in end_counts if c > 0)
            ai_sphere_balance[sphere] = {
                'ai_games': len(end_counts),
                'survived': survived,
                'wiped': len(end_counts) - survived,
                'end_cities': _stats(end_counts),
                'peak_cities': _stats(peak_counts),
            }

    summary = {
        'overall': {
            'passed': passed,
            'total': total,
            'slic_errors': slic_errors,
            'crashes': crashes,
            'p1_defeated': p1_defeats,
            'unexpected_asserts': unexpected_asserts,
            'plane_goods_ok': plane_goods_ok,
        },
        'per_civ': per_civ,
        'ai_sphere_balance': ai_sphere_balance,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'balance_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')

    # Keep top-level results/civ_<civ>.json and results/summary.json synced to latest run per civ
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    top_summary_path = RESULTS_DIR / 'summary.json'
    top_summary = json.loads(top_summary_path.read_text(encoding='utf-8')) if top_summary_path.exists() else {}
    for civ in civs:
        cr = [r for r in records if r.get('civ') == civ]
        if not cr:
            continue
        latest = max(cr, key=lambda r: int(r.get('run_id') or 0))
        (RESULTS_DIR / f'civ_{civ}.json').write_text(json.dumps(latest, indent=2), encoding='utf-8')
        top_summary[f'civ_{civ}'] = latest
    top_summary_path.write_text(json.dumps(top_summary, indent=2), encoding='utf-8')

    print(
        f'=== BALANCE SUMMARY ({passed}/{total} pass | slic_err={slic_errors} | '
        f'crashes={crashes} | p1_def={p1_defeats} | unexp_asserts={unexpected_asserts} | plane_ok={plane_goods_ok}/{total}) ==='
    )
    for civ, info in per_civ.items():
        ec = ' '.join(f'{k}:{v["mean"]:.1f}({v["min"]}-{v["max"]})' for k, v in info['end_city_counts'].items())
        pg = ' '.join(
            f'{k}:{v["p0_mean"]:.1f}->{v["p1_mean"]:.1f}' for k, v in info['plane_goods'].items() if k != 'crystal'
        )
        print(
            f'  {civ:8s} pass={info["passed"]}/{info["runs"]} '
            f'turns={info["turns"]["mean"]:.0f}({info["turns"]["min"]}-{info["turns"]["max"]}) '
            f'cities=[{ec}] plane=[{pg}]'
        )
    if ai_sphere_balance:
        print('=== AI SPHERE BALANCE (excluding idle P1 human slot) ===')
        for sphere, b in ai_sphere_balance.items():
            ec = b['end_cities']
            pk = b['peak_cities']
            print(
                f'  {sphere:8s} games={b["ai_games"]} surv={b["survived"]}/{b["ai_games"]} wiped={b["wiped"]} '
                f'end={ec["mean"]:.2f}({ec["min"]}-{ec["max"]}) peak={pk["mean"]:.2f}({pk["min"]}-{pk["max"]})'
            )
    return summary


def _launch_task(run_id: int, civ: str, args: argparse.Namespace, out_dir: Path, use_run_ids: bool) -> dict:
    tree = prepare_tree(civ)
    env = os.environ.copy()
    env['UIWALK_INSTALL_ROOT'] = str(tree)
    env['UIWALK_EXE'] = 'ctp2-log.exe'
    env['UIWALK_ALLOW_SIZE_MISMATCH'] = '1'
    log_out = tree / (f'runner_r{run_id}.stdout.log' if use_run_ids else 'runner.stdout.log')
    f = open(log_out, 'w', encoding='utf-8')
    cmd = [
        sys.executable, str(SIM_DIR / 'run_sim.py'),
        '--civ', civ,
        '--turns', str(args.turns),
        '--max-wait', str(args.max_wait),
        '--out-dir', str(out_dir),
    ]
    if use_run_ids:
        cmd += ['--run-id', str(run_id)]
    p = subprocess.Popen(cmd, cwd=str(ROOT), env=env, stdout=f, stderr=subprocess.STDOUT)
    return {
        'run_id': run_id,
        'civ': civ,
        'proc': p,
        'log_file': f,
        'tree': tree,
        'started_at': time.monotonic(),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description='Checkpointed multi-pass MoM civ sim runner')
    ap.add_argument('--civs', nargs='+', default=CIVS, choices=CIVS)
    ap.add_argument('--turns', type=int, default=200)
    ap.add_argument('--max-wait', type=int, default=600)
    ap.add_argument('--runs', type=int, default=1)
    ap.add_argument('--concurrency', type=int, default=2)
    ap.add_argument('--stagger', type=float, default=20.0)
    ap.add_argument('--out-dir', type=str, default=None)
    ap.add_argument('--resume', action='store_true')
    ap.add_argument('--fail-fast', action='store_true')
    args = ap.parse_args()

    out_dir = Path(args.out_dir) if args.out_dir else (RESULTS_DIR / 'sweep_200t' if args.runs > 1 else RESULTS_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    use_run_ids = args.runs > 1 or bool(args.out_dir and 'sweep' in str(out_dir).lower()) or args.resume

    # Build full worklist pass-by-pass, skipping passing checkpoints when --resume is set
    all_tasks = []
    skipped = 0
    for run_id in range(1, args.runs + 1):
        for civ in args.civs:
            if use_run_ids:
                ckpt = out_dir / f'civ_{civ}_r{run_id}.json'
                if args.resume and ckpt.exists():
                    try:
                        data = json.loads(ckpt.read_text(encoding='utf-8'))
                        if data.get('passed') is True and (
                            int(data.get('turns_advanced', 0)) >= args.turns or bool(data.get('p1_defeated'))
                        ):
                            skipped += 1
                            continue
                    except Exception:
                        pass
            all_tasks.append((run_id, civ))

    print(
        f'Sweep plan: runs={args.runs} civs={args.civs} turns={args.turns} '
        f'concurrency={args.concurrency} stagger={args.stagger}s '
        f'pending={len(all_tasks)} skipped={skipped} out_dir={out_dir}',
        flush=True,
    )

    rc_all = 0
    t_sweep = time.time()
    max_workers = max(1, args.concurrency)
    queue: list[tuple[int, str]] = list(all_tasks)
    active: list[dict] = []
    last_launch_ts: float = 0.0
    run_elapsed_s: list[float] = []
    passes_aggregated: set[int] = set()
    fail_fast_triggered = False

    while queue or active:
        # Step A — Reap finished workers
        for item in list(active):
            rc = item['proc'].poll()
            if rc is None:
                continue
            item['log_file'].close()
            dt = time.monotonic() - item['started_at']
            run_elapsed_s.append(dt)
            run_id = item['run_id']
            civ = item['civ']
            tree = item['tree']
            ckpt = out_dir / (f'civ_{civ}_r{run_id}.json' if use_run_ids else f'civ_{civ}.json')
            ok = False
            if rc == 0 and ckpt.exists():
                try:
                    ok = bool(json.loads(ckpt.read_text(encoding='utf-8')).get('passed'))
                except Exception:
                    ok = False
            if not ok:
                rc_all = rc if rc != 0 else 1
            active.remove(item)

            mean_run = statistics.mean(run_elapsed_s)
            now = time.monotonic()
            rem_active = sum(max(0.0, mean_run - (now - a['started_at'])) for a in active)
            eta_s = (rem_active + len(queue) * mean_run) / max_workers
            print(
                f'Finished r{run_id} {civ} rc={rc} ok={ok} elapsed={dt:.1f}s | '
                f'active={len(active)} queued={len(queue)} (~{eta_s / 60.0:.1f} min ETA) '
                f'log={tree / "ctp2_program" / "ctp" / "logs" / "civ3log000.txt"}',
                flush=True,
            )

            if not ok and args.fail_fast and not fail_fast_triggered:
                fail_fast_triggered = True
                queue.clear()
                print(
                    f'FAIL_FAST triggered on r{run_id} {civ}; halted queue (draining {len(active)} active)',
                    flush=True,
                )

            if (
                not fail_fast_triggered
                and run_id not in passes_aggregated
                and not any(r == run_id for r, _ in queue)
                and not any(a['run_id'] == run_id for a in active)
            ):
                aggregate_balance_summary(out_dir, args.civs, use_run_ids)
                passes_aggregated.add(run_id)

        # Step B — Fill free slots (respecting per-civ tree mutex & stagger)
        while len(active) < max_workers and queue:
            if last_launch_ts > 0.0 and args.stagger > 0 and (time.monotonic() - last_launch_ts) < args.stagger:
                break
            busy_civs = {a['civ'] for a in active}
            qi = next((i for i, (_, c) in enumerate(queue) if c not in busy_civs), None)
            if qi is None:
                break
            run_id, civ = queue.pop(qi)
            item = _launch_task(run_id, civ, args, out_dir, use_run_ids)
            active.append(item)
            last_launch_ts = time.monotonic()
            print(
                f'Launched r{run_id} {civ} pid={item["proc"].pid} slots={len(active)}/{max_workers} tree={item["tree"]}',
                flush=True,
            )

        # Step C — Wait briefly before next poll
        if queue or active:
            time.sleep(0.5)

    if fail_fast_triggered or not passes_aggregated:
        aggregate_balance_summary(out_dir, args.civs, use_run_ids)

    print(f'Sweep finished rc={rc_all} elapsed={time.time() - t_sweep:.1f}s', flush=True)
    return rc_all


if __name__ == '__main__':
    raise SystemExit(main())

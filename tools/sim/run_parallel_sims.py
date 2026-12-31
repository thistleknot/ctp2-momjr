"""Checkpointed multi-pass headless ctp2-log.exe simulation runner using isolated UIWALK_INSTALL_ROOT trees.

Simulation statistics are derived from engine logs via run_sim.py: unit builds represent
queue attempts, magic events represent matching log lines (inconclusive on live casts),
and city-turn totals represent city-analysis observations. End-city counts use the final
six observed turn indices, peak-city counts represent distinct city-name tokens encountered,
and survived means at least one city-name token in the ending observation window. Treat
these metrics as comparative indicators rather than exact concurrent ownership, completed
production, spell-casting frequency, or human-player victory rates.
"""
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
FAIL_LOG_TAIL_BYTES = 200 * 1024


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


def _city_count(r: dict, count_key: str, list_key: str, p_str: str) -> int:
    counts = r.get(count_key)
    if isinstance(counts, dict) and p_str in counts and counts[p_str] is not None:
        return int(counts[p_str])
    return len(r.get(list_key, {}).get(p_str, []))


def _failure_reason(ckpt_data: dict | None, rc: int) -> str:
    if ckpt_data is None:
        return f'no_ckpt(rc={rc})'
    reasons = []
    if ckpt_data.get('crashed'):
        reasons.append('crashed')
    if ckpt_data.get('modal_error'):
        reasons.append('modal_error')
    if int(ckpt_data.get('slic_errors', 0) or 0) > 0:
        reasons.append('slic_err')
    if ckpt_data.get('unexpected_asserts'):
        reasons.append('unexp_assert')
    if ckpt_data.get('exited_early'):
        reasons.append('exited_early')
    if ckpt_data.get('stalled'):
        reasons.append('stalled')
    if ckpt_data.get('timed_out'):
        reasons.append('timed_out')
    if ckpt_data.get('p1_defeated'):
        reasons.append('p1_defeated')
    if ckpt_data.get('missing_players'):
        reasons.append(f'missing={ckpt_data["missing_players"]}')
    turns_adv = int(ckpt_data.get('turns_advanced', 0) or 0)
    target_t = int(ckpt_data.get('target_turns', 0) or 0)
    if target_t and turns_adv < target_t:
        reasons.append(f'turns={turns_adv}/{target_t}')
    if ckpt_data.get('visual_diff_px') == 0:
        reasons.append('diff_px=0')
    return ','.join(reasons) if reasons else f'failed(rc={rc})'


def _unique_fail_dir(out_dir: Path, tag: str) -> Path:
    base = out_dir / 'fail_logs'
    cand = base / tag
    attempt = 2
    while True:
        try:
            cand.mkdir(parents=True, exist_ok=False)
            return cand
        except FileExistsError:
            cand = base / f'{tag}_try{attempt}'
            attempt += 1


def _preserve_failure_logs(
    item: dict,
    ckpt_data: dict | None,
    out_dir: Path,
    tag: str,
    rc: int,
) -> Path:
    dest = _unique_fail_dir(out_dir, tag)
    tree: Path = item['tree']
    ctp_dir = tree / 'ctp2_program' / 'ctp'
    logs_dir = ctp_dir / 'logs'
    saved_files: list[str] = []
    copy_errors: list[str] = []

    civ3_source = None
    civ3_total = 0
    civ3_saved = 0
    civ3_logs = []
    try:
        civ3_logs = sorted(
            (p for p in logs_dir.glob('civ3log*.txt') if p.is_file()),
            key=lambda p: (p.stat().st_mtime, p.name),
        )
    except OSError as exc:
        copy_errors.append(f'list civ3log: {exc}')
    if civ3_logs:
        newest = civ3_logs[-1]
        civ3_source = str(newest)
        try:
            civ3_total = newest.stat().st_size
            with newest.open('rb') as fh:
                fh.seek(max(0, civ3_total - FAIL_LOG_TAIL_BYTES))
                tail = fh.read()
            (dest / newest.name).write_bytes(tail)
            civ3_saved = len(tail)
            saved_files.append(newest.name)
        except OSError as exc:
            copy_errors.append(f'civ3log {newest.name}: {exc}')

    for crash_src, dst_name in (
        (logs_dir / 'crash.txt', 'crash.txt'),
        (ctp_dir / 'crash.txt', 'crash_ctp.txt'),
    ):
        if crash_src.is_file():
            try:
                shutil.copy2(crash_src, dest / dst_name)
                saved_files.append(dst_name)
            except OSError as exc:
                copy_errors.append(f'{crash_src}: {exc}')

    snap_src: Path | None = None
    if ckpt_data and ckpt_data.get('snap_file'):
        snap_src = Path(ckpt_data['snap_file'])
    elif item.get('snap_path') is not None:
        snap_src = item['snap_path']
    if snap_src is not None and snap_src.is_file():
        try:
            shutil.copy2(snap_src, dest / snap_src.name)
            saved_files.append(snap_src.name)
        except OSError as exc:
            copy_errors.append(f'snap {snap_src}: {exc}')

    stdout_src: Path | None = item.get('log_path')
    if stdout_src is not None and stdout_src.is_file():
        try:
            shutil.copy2(stdout_src, dest / stdout_src.name)
            saved_files.append(stdout_src.name)
        except OSError as exc:
            copy_errors.append(f'stdout {stdout_src}: {exc}')

    meta = {
        'tag': tag,
        'civ': item['civ'],
        'run_id': item['run_id'],
        'rc': rc,
        'reason': _failure_reason(ckpt_data, rc),
        'stalled': bool((ckpt_data or {}).get('stalled')),
        'timed_out': bool((ckpt_data or {}).get('timed_out')),
        'exited_early': bool((ckpt_data or {}).get('exited_early')),
        'crashed': bool((ckpt_data or {}).get('crashed')),
        'p1_defeated': bool((ckpt_data or {}).get('p1_defeated')),
        'slic_errors': int((ckpt_data or {}).get('slic_errors', 0) or 0),
        'turns_advanced': int((ckpt_data or {}).get('turns_advanced', 0) or 0),
        'target_turns': int((ckpt_data or {}).get('target_turns', item['target_turns']) or 0),
        'civ3log_count': len(civ3_logs),
        'civ3log_source': civ3_source,
        'civ3log_total_bytes': civ3_total,
        'civ3log_saved_bytes': civ3_saved,
        'saved_files': saved_files,
        'copy_errors': copy_errors,
    }
    (dest / 'meta.json').write_text(json.dumps(meta, indent=2), encoding='utf-8')
    return dest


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
    stalled = sum(1 for r in records if r.get('stalled'))
    timed_out = sum(1 for r in records if r.get('timed_out'))
    exited_early = sum(1 for r in records if r.get('exited_early'))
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
            counts = [_city_count(r, 'end_city_counts', 'end_cities', p_idx) for r in cr]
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
            'stalled': sum(1 for r in cr if r.get('stalled')),
            'timed_out': sum(1 for r in cr if r.get('timed_out')),
            'exited_early': sum(1 for r in cr if r.get('exited_early')),
            'unexpected_asserts': sum(len(r.get('unexpected_asserts', [])) for r in cr),
            'plane_goods_ok': sum(1 for r in cr if r.get('plane_goods_ok')),
            'turns': _stats(turns_list),
            'end_city_counts': emp_cities,
            'plane_goods': pg_ratios,
        }

    # Cross-run AI sphere balance (mapping slot P2..P5 to actual sphere, excluding idle P1 human slot)
    checkpoints = (100, 200, 400, 800)
    ai_sphere_balance = {}
    for sphere in CIVS:
        end_counts, peak_counts = [], []
        cp_counts = {cp: [] for cp in checkpoints}
        for r in records:
            rciv = r.get('civ')
            if rciv not in CIVS:
                continue
            ai_slots = [c for c in AI_SLOT_ORDER if c != rciv]
            if sphere in ai_slots:
                ps = str(ai_slots.index(sphere) + 2)
                end_counts.append(_city_count(r, 'end_city_counts', 'end_cities', ps))
                peak_counts.append(_city_count(r, 'peak_city_counts', 'player_cities', ps))
                snaps = r.get('city_snapshots', {})
                for cp in checkpoints:
                    cp_key = str(cp)
                    if cp_key in snaps:
                        cp_counts[cp].append(int(snaps[cp_key].get(ps, 0)))
        if end_counts:
            survived = sum(1 for c in end_counts if c > 0)
            entry = {
                'ai_games': len(end_counts),
                'survived': survived,
                'wiped': len(end_counts) - survived,
                'end_cities': _stats(end_counts),
                'peak_cities': _stats(peak_counts),
            }
            for cp in checkpoints:
                if cp_counts[cp]:
                    entry[f't{cp}_cities'] = _stats(cp_counts[cp])
            ai_sphere_balance[sphere] = entry

    summary = {
        'overall': {
            'passed': passed,
            'total': total,
            'slic_errors': slic_errors,
            'crashes': crashes,
            'stalled': stalled,
            'timed_out': timed_out,
            'exited_early': exited_early,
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
        latest = max(cr, key=lambda r: (int(r.get('target_turns') or 0), int(r.get('run_id') or 0)))
        (RESULTS_DIR / f'civ_{civ}.json').write_text(json.dumps(latest, indent=2), encoding='utf-8')
        top_summary[f'civ_{civ}'] = latest
    top_summary_path.write_text(json.dumps(top_summary, indent=2), encoding='utf-8')

    print(
        f'=== BALANCE SUMMARY ({passed}/{total} pass | slic_err={slic_errors} | '
        f'crashes={crashes} | timed_out={timed_out} | stalled={stalled} | early_exit={exited_early} | '
        f'p1_def={p1_defeats} | unexp_asserts={unexpected_asserts} | plane_ok={plane_goods_ok}/{total}) ==='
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
            extra = ''
            for cp in checkpoints:
                ck = f't{cp}_cities'
                if ck in b:
                    st = b[ck]
                    extra += f' t{cp}={st["mean"]:.2f}({st["min"]}-{st["max"]})'
            print(
                f'  {sphere:8s} games={b["ai_games"]} surv={b["survived"]}/{b["ai_games"]} wiped={b["wiped"]} '
                f'end={ec["mean"]:.2f}({ec["min"]}-{ec["max"]}) peak={pk["mean"]:.2f}({pk["min"]}-{pk["max"]}){extra}'
            )
    return summary


def _launch_task(
    run_id: int,
    civ: str,
    target_turns: int,
    args: argparse.Namespace,
    out_dir: Path,
    use_run_ids: bool,
    multi_task: bool,
) -> dict:
    tree = prepare_tree(civ)
    env = os.environ.copy()
    env['UIWALK_INSTALL_ROOT'] = str(tree)
    env['UIWALK_EXE'] = args.exe
    env['UIWALK_ALLOW_SIZE_MISMATCH'] = '1'
    if args.headless:
        env['MOM_HEADLESS'] = '1'
    log_out = tree / (f'runner_r{run_id}.stdout.log' if use_run_ids else 'runner.stdout.log')
    f = open(log_out, 'w', encoding='utf-8')
    cmd = [
        sys.executable, '-u', str(SIM_DIR / 'run_sim.py'),
        '--civ', civ,
        '--turns', str(target_turns),
        '--max-wait', str(args.max_wait if args.max_wait > 0 else max(1800, target_turns * 12)),
        '--out-dir', str(out_dir),
        '--exe', args.exe,
        '--p1-backend', args.p1_backend,
        '--snap-interval', str(args.snap_interval),
    ]
    if args.headless:
        cmd += ['--headless']
    if args.ai_p1:
        cmd += ['--ai-p1']
    if args.snap_file:
        sp = Path(args.snap_file)
        if multi_task:
            suffix_tag = f'{civ}_r{run_id}' if use_run_ids else civ
            sp = sp.with_name(f'{sp.stem}_{suffix_tag}{sp.suffix}')
        cmd += ['--snap-file', str(sp)]
        snap_path = sp
    else:
        label = f'civ_{civ}_r{run_id}' if use_run_ids else f'civ_{civ}'
        snap_path = ROOT / '.tmp' / f'sim_{label}_snap.jsonl'
    if args.jev_weights:
        cmd += ['--jev-weights', args.jev_weights]
    if use_run_ids:
        cmd += ['--run-id', str(run_id)]
    p = subprocess.Popen(cmd, cwd=str(ROOT), env=env, stdout=f, stderr=subprocess.STDOUT)
    return {
        'run_id': run_id,
        'civ': civ,
        'target_turns': target_turns,
        'proc': p,
        'log_file': f,
        'log_path': log_out,
        'snap_path': snap_path,
        'tree': tree,
        'started_at': time.monotonic(),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description='Checkpointed multi-pass MoM civ sim runner')
    ap.add_argument('--civs', nargs='+', default=CIVS, choices=CIVS)
    ap.add_argument('--turns', type=int, default=200)
    ap.add_argument('--turn-schedule', nargs='+', type=int, default=None, help='Per-pass turn targets (e.g. 200 200 100); overrides --runs and --turns')
    ap.add_argument('--max-wait', type=int, default=0,
                    help='Per-run wall-clock cap in seconds (0 = auto: max(1800, turns * 12))')
    ap.add_argument('--runs', type=int, default=1)
    ap.add_argument('--concurrency', type=int, default=2)
    ap.add_argument('--stagger', type=float, default=20.0)
    ap.add_argument('--retries', type=int, default=2, help='Auto-requeue transient startup failures before counting as failed')
    ap.add_argument('--out-dir', type=str, default=None)
    ap.add_argument('--exe', type=str, default='ctp2-log.exe',
                    help='Executable name under ctp2_program/ctp (default: ctp2-log.exe)')
    ap.add_argument('--headless', action='store_true',
                    help='Forward --headless (MOM_HEADLESS=1) to run_sim.py')
    ap.add_argument('--ai-p1', action='store_true',
                    help='Forward --ai-p1 (/attach 1 robot AI for P1) to run_sim.py')
    ap.add_argument('--p1-backend', choices=('idle', 'jev', 'sensenova'), default='idle',
                    help='Forward --p1-backend to run_sim.py')
    ap.add_argument('--snap-file', type=str, default='',
                    help='Forward --snap-file to run_sim.py (suffixed per civ/run for multi-task sweeps)')
    ap.add_argument('--jev-weights', type=str, default='',
                    help='Forward --jev-weights to run_sim.py')
    ap.add_argument('--snap-interval', type=int, default=1,
                    help='Forward --snap-interval (turns) to run_sim.py')
    ap.add_argument('--resume', action='store_true')
    ap.add_argument('--fail-fast', action='store_true')
    args = ap.parse_args()
    if args.snap_interval < 1:
        ap.error('--snap-interval must be >= 1')

    turn_schedule = list(args.turn_schedule) if args.turn_schedule else [args.turns] * args.runs
    num_runs = len(turn_schedule)
    run_turns = {idx + 1: t for idx, t in enumerate(turn_schedule)}

    out_dir = Path(args.out_dir) if args.out_dir else (RESULTS_DIR / 'sweep_200t' if num_runs > 1 else RESULTS_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    use_run_ids = num_runs > 1 or bool(args.out_dir and 'sweep' in str(out_dir).lower()) or args.resume

    # Build full worklist pass-by-pass, skipping passing checkpoints when --resume is set
    all_tasks = []
    skipped = 0
    for run_id in range(1, num_runs + 1):
        target_t = run_turns[run_id]
        for civ in args.civs:
            if use_run_ids:
                ckpt = out_dir / f'civ_{civ}_r{run_id}.json'
                if args.resume and ckpt.exists():
                    try:
                        data = json.loads(ckpt.read_text(encoding='utf-8'))
                        if data.get('passed') is True and (
                            int(data.get('turns_advanced', 0)) >= target_t or bool(data.get('p1_defeated'))
                        ):
                            skipped += 1
                            continue
                    except Exception:
                        pass
            all_tasks.append((run_id, civ))

    print(
        f'Sweep plan: runs={num_runs} civs={args.civs} schedule={turn_schedule} '
        f'concurrency={args.concurrency} stagger={args.stagger}s retries={args.retries} '
        f'pending={len(all_tasks)} skipped={skipped} out_dir={out_dir}',
        flush=True,
    )

    rc_all = 0
    t_sweep = time.time()
    max_workers = max(1, args.concurrency)
    queue: list[tuple[int, str]] = list(all_tasks)
    multi_task = len(all_tasks) > 1
    active: list[dict] = []
    attempts: dict[tuple[int, str], int] = {}
    last_launch_ts: float = 0.0
    sec_per_turn_s: list[float] = []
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
            run_id = item['run_id']
            civ = item['civ']
            target_t = item['target_turns']
            tree = item['tree']
            ckpt = out_dir / (f'civ_{civ}_r{run_id}.json' if use_run_ids else f'civ_{civ}.json')
            ok = False
            ckpt_data = None
            if ckpt.exists():
                try:
                    ckpt_data = json.loads(ckpt.read_text(encoding='utf-8'))
                    if rc == 0:
                        ok = bool(ckpt_data.get('passed'))
                except Exception:
                    ckpt_data = None
            active.remove(item)

            turns_adv = int((ckpt_data or {}).get('turns_advanced', 0) or 0)
            completed_run = bool(
                ckpt_data
                and not ckpt_data.get('crashed')
                and not ckpt_data.get('stalled')
                and not ckpt_data.get('timed_out')
                and not ckpt_data.get('exited_early')
                and turns_adv > 0
                and (ok or turns_adv >= target_t or (bool(ckpt_data.get('p1_defeated')) and turns_adv >= min(10, target_t)))
            )
            if completed_run:
                sec_per_turn_s.append(dt / max(1, turns_adv))
            reason = ''
            fail_dir: Path | None = None
            if not ok:
                reason = _failure_reason(ckpt_data, rc)
                fail_tag = f'{civ}_r{run_id}' if use_run_ids else civ
                fail_dir = _preserve_failure_logs(item, ckpt_data, out_dir, fail_tag, rc)
                is_transient = (
                    ckpt_data is None
                    or (
                        not ckpt_data.get('crashed')
                        and not ckpt_data.get('non_retryable')
                        and not ckpt_data.get('modal_error')
                        and int(ckpt_data.get('slic_errors', 0)) == 0
                        and not ckpt_data.get('unexpected_asserts')
                        and (
                            int(ckpt_data.get('turns_advanced', 0)) < 10
                            or ckpt_data.get('missing_players') == [1]
                        )
                    )
                )
                key = (run_id, civ)
                used = attempts.get(key, 0)
                if is_transient and used < max(0, args.retries) and not fail_fast_triggered:
                    attempts[key] = used + 1
                    queue.append(key)
                    print(
                        f'Retrying transient startup failure r{run_id} {civ} ({target_t}t) '
                        f'(attempt {attempts[key]}/{args.retries}, rc={rc}, elapsed={dt:.1f}s, reason={reason}) | '
                        f'active={len(active)} queued={len(queue)} fail_log={fail_dir}',
                        flush=True,
                    )
                    continue
                rc_all = rc if rc != 0 else 1

            mean_spt = statistics.mean(sec_per_turn_s) if sec_per_turn_s else (dt / max(1, target_t))
            now = time.monotonic()
            rem_active = sum(max(0.0, a['target_turns'] * mean_spt - (now - a['started_at'])) for a in active)
            rem_queued = sum(run_turns[r] * mean_spt for r, _ in queue)
            eta_s = (rem_active + rem_queued) / max_workers
            fail_suffix = f' reason={reason} fail_log={fail_dir}' if not ok else ''
            print(
                f'Finished r{run_id} {civ} ({target_t}t) rc={rc} ok={ok} elapsed={dt:.1f}s | '
                f'active={len(active)} queued={len(queue)} (~{eta_s / 60.0:.1f} min ETA) '
                f'log={tree / "ctp2_program" / "ctp" / "logs" / "civ3log000.txt"}{fail_suffix}',
                flush=True,
            )

            is_critical_defect = bool(
                ckpt_data
                and (
                    ckpt_data.get('crashed')
                    or ckpt_data.get('non_retryable')
                    or bool(ckpt_data.get('modal_error'))
                    or int(ckpt_data.get('slic_errors', 0)) > 0
                    or bool(ckpt_data.get('unexpected_asserts'))
                )
            )
            if not ok and is_critical_defect and args.fail_fast and not fail_fast_triggered:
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
            target_t = run_turns[run_id]
            item = _launch_task(run_id, civ, target_t, args, out_dir, use_run_ids, multi_task)
            active.append(item)
            last_launch_ts = time.monotonic()
            print(
                f'Launched r{run_id} {civ} ({target_t}t) pid={item["proc"].pid} slots={len(active)}/{max_workers} tree={item["tree"]}',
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

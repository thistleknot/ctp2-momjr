"""Parallel 5-civ headless ctp2-log.exe simulation runner using isolated UIWALK_INSTALL_ROOT trees."""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(r'H:\Program Files(x86)\Activision\Call To Power 2')
SIM_DIR = ROOT / 'Scenarios' / 'mom' / 'tools' / 'sim'
TREES_DIR = ROOT / '.tmp' / 'sim-trees'
RESULTS_DIR = SIM_DIR / 'results'
CIVS = ['life', 'nature', 'sorcery', 'death', 'chaos']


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


def prepare_tree(civ: str) -> Path:
    tree = TREES_DIR / civ
    ctp_dir = tree / 'ctp2_program' / 'ctp'
    ctp_dir.mkdir(parents=True, exist_ok=True)
    (ctp_dir / 'logs').mkdir(exist_ok=True)
    (ctp_dir / 'save' / 'games').mkdir(parents=True, exist_ok=True)

    _ensure_junction(tree / 'Scenarios', ROOT / 'Scenarios')
    _ensure_junction(tree / 'ctp2_data', ROOT / 'ctp2_data')
    _ensure_junction(ctp_dir / 'dll', ROOT / 'ctp2_program' / 'ctp' / 'dll')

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
        elif not dst.exists():
            try:
                os.link(item, dst)
            except OSError:
                shutil.copy2(item, dst)
    return tree


def main() -> int:
    ap = argparse.ArgumentParser(description='Run MoM civ sims in parallel with separate logs')
    ap.add_argument('--civs', nargs='+', default=CIVS, choices=CIVS)
    ap.add_argument('--turns', type=int, default=200)
    ap.add_argument('--max-wait', type=int, default=540)
    args = ap.parse_args()

    procs = {}
    t0 = time.time()
    for civ in args.civs:
        tree = prepare_tree(civ)
        env = os.environ.copy()
        env['UIWALK_INSTALL_ROOT'] = str(tree)
        env['UIWALK_EXE'] = 'ctp2-log.exe'
        env['UIWALK_ALLOW_SIZE_MISMATCH'] = '1'
        log_out = tree / 'runner.stdout.log'
        f = open(log_out, 'w', encoding='utf-8')
        p = subprocess.Popen(
            [sys.executable, str(SIM_DIR / 'run_sim.py'), '--civ', civ, '--turns', str(args.turns), '--max-wait', str(args.max_wait)],
            cwd=str(ROOT),
            env=env,
            stdout=f,
            stderr=subprocess.STDOUT,
        )
        procs[civ] = (p, f, tree)
        print(f'Launched {civ} pid={p.pid} tree={tree}')
        time.sleep(2.0)  # stagger menu startup slightly

    rc_all = 0
    for civ, (p, f, tree) in procs.items():
        rc = p.wait()
        f.close()
        if rc != 0:
            rc_all = rc
        print(f'Finished {civ} rc={rc} elapsed={time.time() - t0:.1f}s log={tree / "ctp2_program" / "ctp" / "logs" / "civ3log000.txt"}')

    # Merge per-civ JSONs cleanly into summary.json
    summary_path = RESULTS_DIR / 'summary.json'
    summary = json.loads(summary_path.read_text(encoding='utf-8')) if summary_path.exists() else {}
    for civ in args.civs:
        cj = RESULTS_DIR / f'civ_{civ}.json'
        if cj.exists():
            summary[f'civ_{civ}'] = json.loads(cj.read_text(encoding='utf-8'))
    summary_path.write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(f'Merged summary.json ({len(args.civs)} civs) in {time.time() - t0:.1f}s')
    return rc_all


if __name__ == '__main__':
    raise SystemExit(main())

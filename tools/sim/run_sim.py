import argparse
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(r'H:\Program Files(x86)\Activision\Call To Power 2')
INSTALL_ROOT = Path(os.environ.get('UIWALK_INSTALL_ROOT') or ROOT)
UIWALK_DIR = ROOT / 'Scenarios' / 'mom' / 'tools' / 'uiwalk'
sys.path.insert(0, str(UIWALK_DIR))
import uiwalk  # noqa: E402

LOG_DIR = INSTALL_ROOT / 'ctp2_program' / 'ctp' / 'logs'
LOG_FILE = LOG_DIR / 'civ3log000.txt'
STALE_S = 90


def _log_files():
    return sorted(LOG_DIR.glob('civ3log*.txt'))


def _total_log_size() -> int:
    return sum(p.stat().st_size for p in _log_files() if p.exists())


def _read_all_logs() -> str:
    return ''.join(p.read_text(encoding='latin-1', errors='replace') for p in _log_files() if p.exists())

CIV_INDEX = {
    'life': 1,
    'nature': 2,
    'sorcery': 3,
    'death': 4,
    'chaos': 5,
}
USERPROFILE_PATH = INSTALL_ROOT / 'ctp2_program' / 'ctp' / 'userprofile.txt'


def _patch_userprofile(civ_idx: int | None) -> str | None:
    """Back up userprofile.txt and apply deterministic 6-player sim settings."""
    if not USERPROFILE_PATH.exists():
        return None
    orig = USERPROFILE_PATH.read_text(encoding='latin-1', errors='replace')
    updates = {
        'NumPlayers': '6',
        'Difficulty': '2',
        'DebugSlicEvents': 'Yes',
    }
    if civ_idx is not None:
        updates['CivIndex'] = str(civ_idx)
    lines = []
    seen = set()
    for ln in orig.splitlines():
        key = ln.split('=', 1)[0].strip() if '=' in ln else None
        if key in updates:
            lines.append(f'{key}={updates[key]}')
            seen.add(key)
        else:
            lines.append(ln)
    for key, val in updates.items():
        if key not in seen:
            lines.append(f'{key}={val}')
    USERPROFILE_PATH.write_text('\r\n'.join(lines) + '\r\n', encoding='latin-1')
    return orig


def send_chat(inp, cmd: str, wait_s: float = 0.6, open_chat: bool = False):
    if open_chat:
        inp.hotkey(['apostrophe'])
        time.sleep(0.5)
    inp.type_text(cmd)
    time.sleep(0.3)
    inp.hotkey(['enter'])
    time.sleep(wait_s)


def start_new_game_for_civ(game: uiwalk.Game, inp: uiwalk.PostInput, civ: str) -> None:
    """Navigate Main Menu -> MoM Scenario -> Tribe Select -> Start -> Turn 1 + settle."""
    steps = [
        {'do': 'wait', 'ms': 5000},
        {'do': 'key', 'keys': 'esc'},
        {'do': 'wait', 'ms': 800},
        {'do': 'key', 'keys': 'esc'},
        {'do': 'wait_stable', 'ms': 15000},
        {'do': 'press', 'path': 'InitPlayWindow.NewGameButton'},
        {'do': 'wait_stable', 'ms': 10000},
        {'do': 'press', 'path': 'SPNewGameWindow.ScenarioButton'},
        {'do': 'wait_stable', 'ms': 10000},
        {'do': 'select', 'path': 'ScenarioWindow.AvailableListBox', 'pack': 'mom'},
        {'do': 'wait', 'ms': 800},
        {'do': 'press', 'path': 'ScenarioWindow.LoadButton'},
        {'do': 'wait_stable', 'ms': 10000},
        {'do': 'select', 'path': 'ScenarioWindow.AvailableListBox', 'index': 0},
        {'do': 'wait', 'ms': 800},
        {'do': 'press', 'path': 'ScenarioWindow.LoadButton'},
        {'do': 'wait_stable', 'ms': 15000},
        {'do': 'press', 'path': 'SPNewGameWindow.StartButton'},
        {'do': 'wait', 'ms': 12000},
        {'do': 'wait_stable', 'ms': 45000},
        # Found starting city & queue initial unit so Turn 1 has no blocking empty-queue prompt
        {'do': 'key', 'keys': 'b'},
        {'do': 'wait_stable', 'ms': 8000},
        {'do': 'select', 'path': 'BuildEditorWindow.ItemsBox.UnitsList', 'index': 0},
        {'do': 'press', 'path': 'BuildEditorWindow.ItemsBox.AddButton'},
        {'do': 'wait', 'ms': 400},
        {'do': 'press', 'path': 'BuildEditorWindow.NormalModeButtons.CloseButton'},
        {'do': 'wait', 'ms': 1000},
        {'do': 'key', 'keys': 'o'},
        {'do': 'wait', 'ms': 300},
        {'do': 'key', 'keys': 'space'},
        {'do': 'wait', 'ms': 500},
    ]
    run_dir = UIWALK_DIR / 'runs' / f'sim_{civ}_{time.strftime("%Y%m%d-%H%M%S")}'
    run_dir.mkdir(parents=True, exist_ok=True)
    uiwalk.run_steps(game, inp, steps, run_dir, None, False)


def parse_args():
    ap = argparse.ArgumentParser(description='Headless ctp2-log.exe simulation runner')
    ap.add_argument('save_name', nargs='?', default='QUICKSAVE-Freya')
    ap.add_argument('rnd_count', nargs='?', type=int, default=60)
    ap.add_argument('max_wait_s', nargs='?', type=int, default=180)
    ap.add_argument('--civ', choices=list(CIV_INDEX.keys()), default=None,
                    help='Start a fresh MoM game as this sphere civ instead of loading a save')
    ap.add_argument('--turns', type=int, default=None, help='Override rnd_count')
    ap.add_argument('--max-wait', type=int, default=None, help='Override max_wait_s')
    args = ap.parse_args()
    rnd_count = args.turns if args.turns is not None else args.rnd_count
    max_wait_s = args.max_wait if args.max_wait is not None else args.max_wait_s
    return args.save_name, rnd_count, max_wait_s, args.civ


def main():
    save_name, rnd_count, max_wait_s, civ = parse_args()
    label = f'civ_{civ}' if civ else save_name

    os.environ.setdefault('UIWALK_EXE', 'ctp2-log.exe')
    os.environ['UIWALK_ALLOW_SIZE_MISMATCH'] = '1'
    uiwalk.NO_HOOK = True
    for lf in _log_files():
        try:
            lf.unlink()
        except OSError:
            pass

    stalled = False
    exited_early = False
    orig_profile = _patch_userprofile(CIV_INDEX[civ] if civ else None)
    game = uiwalk.Game()
    try:
        game.launch(None if civ else save_name, [])
        inp = uiwalk.PostInput(game)
        if civ:
            start_new_game_for_civ(game, inp, civ)
        else:
            time.sleep(8.0)

        if not civ:
            send_chat(inp, '/reloadslic', 2.5, open_chat=True)
            inp.hotkey(['enter'])  # close chatbox before UI smoke test
            time.sleep(0.5)

        # Capture Turn 1 baseline before advancing turns for visual pixel-diff check
        start_arr = game.screenshot()
        start_png = ROOT / '.tmp' / f'sim_{label}_start.png'
        if start_arr is not None:
            from PIL import Image
            Image.fromarray(start_arr).save(start_png)
            print(f'CAPTURED_START {start_png}')

        time.sleep(4.0)
        hwnd = game.get_hwnd()
        modal_sweep = (
            'press:SciAdvanceScreen.Background.BackButton',
            'press:SciAdvanceScreen.Background.CancelButton',
            'press:BattleViewWindow.ExitButton',
            'press:ModalWindow.ModalResponseButton',
            'press:DipWizard.ViewButtons.RejectButton',
            'press:BuildEditorWindow.NormalModeButtons.CloseButton',
        )
        start = time.time()
        last_turn_time = start
        last_size = _total_log_size()
        turns_seen = 0
        sweep_idx = 0
        while time.time() - start < max_wait_s:
            if game.proc.poll() is not None:
                print(f'EXIT_EARLY rc={game.proc.returncode}')
                exited_early = True
                break
            if time.time() - last_turn_time > 3.0:
                uiwalk.inject_trigger(hwnd, modal_sweep[sweep_idx % len(modal_sweep)])
                sweep_idx += 1
                time.sleep(0.08)
            if time.time() - last_turn_time > 8.0:
                inp.hotkey(['enter'])
            uiwalk.inject_trigger(hwnd, 'press:ControlPanelWindow.ControlPanel.TurnButton')
            time.sleep(0.8)
            cur_size = _total_log_size()
            if cur_size != last_size:
                last_size = cur_size
                txt_now = _read_all_logs()
                new_turns = max(0, txt_now.count('Player[1]::BeginTurn: running') - 1)
                if new_turns > turns_seen:
                    turns_seen = new_turns
                    last_turn_time = time.time()
                if turns_seen >= rnd_count:
                    print(f'TARGET_TURNS_REACHED {turns_seen}/{rnd_count} in {time.time()-start:.1f}s')
                    break
            if time.time() - last_turn_time > STALE_S:
                print(f'TURN_STALL_STOP after {time.time()-start:.1f}s (size={last_size}, turns={turns_seen})')
                stalled = True
                break
        out_arr = game.screenshot()
        if out_arr is not None and start_arr is not None and (out_arr == start_arr).all():
            uiwalk.inject_trigger(hwnd, 'press:ControlPanelWindow.ControlPanel.TurnButton')
            time.sleep(0.5)
            out_arr = game.screenshot()
        if out_arr is not None:
            from PIL import Image
            out_png = ROOT / '.tmp' / f'sim_{label}_end.png'
            Image.fromarray(out_arr).save(out_png)
            print(f'CAPTURED {out_png}')
    finally:
        if game.proc and game.proc.poll() is None:
            game.proc.terminate()
        if orig_profile is not None:
            USERPROFILE_PATH.write_text(orig_profile, encoding='latin-1')

    if not _log_files():
        print('NO_LOG_FILE')
        return 1

    text = _read_all_logs()
    asserts = Counter()
    slic_errs = []
    player_cities = defaultdict(set)
    player_city_turns = Counter()
    cur_turn = 0
    end_turn_cities = defaultdict(set)
    turn_events = 0
    for line in text.splitlines():
        if 'Player[1]::BeginTurn: running' in line:
            cur_turn += 1
        if 'Assert' in line or 'ASSERT' in line:
            m = re.search(r'([A-Za-z0-9_.]+\.cpp[@:]\s*\d+.*)', line)
            asserts[m.group(1)[:120] if m else line.strip()[:120]] += 1
        if any(k in line.lower() for k in ['slic error', 'not found in string', 'syntax error', 'different types', 'not a member']):
            slic_errs.append(line.strip())
        m = re.search(r'MapAnalysis::BeginTurn: player (\d+) city ([^\s]+)', line)
        if m:
            p = int(m.group(1))
            cname = m.group(2)
            player_cities[p].add(cname)
            player_city_turns[p] += 1
            if cur_turn >= max(1, rnd_count - 5):
                end_turn_cities[p].add(cname)
            turn_events += 1

    turns_advanced = max(0, text.count('Player[1]::BeginTurn: running') - 1)
    magic_events = sum(1 for ln in text.splitlines() if any(k in ln for k in ('MomMsgSpellbook', 'MomSpellCast', 'MomMagic', 'MomAbyss')))
    print(f'LOG_BYTES={len(text)} TURNS_ADVANCED={turns_advanced} BEGIN_TURN_CITY_LINES={turn_events} MAGIC_SLIC_EVENTS={magic_events}')
    print(f'SLIC_ERRORS={len(slic_errs)}')
    for e in slic_errs[:10]:
        print('  SLIC:', e)
    print(f'ASSERTS_DISTINCT={len(asserts)} TOTAL={sum(asserts.values())}')
    for a, cnt in asserts.most_common(10):
        print(f'  [{cnt}x] {a}')
    print('PLAYER_CITIES_OBSERVED:')
    for p in sorted(player_cities):
        print(f'  Player {p}: {len(player_cities[p])} cities -> {sorted(player_cities[p])}')

    diff_px = -1
    if start_png.exists() and (ROOT / '.tmp' / f'sim_{label}_end.png').exists():
        import numpy as np
        from PIL import Image
        a = np.asarray(Image.open(start_png).convert('RGB'))
        b = np.asarray(Image.open(ROOT / '.tmp' / f'sim_{label}_end.png').convert('RGB'))
        if a.shape == b.shape:
            diff_px = int(np.count_nonzero(np.any(a != b, axis=2)))
    print(f'VISUAL_DIFF_PX={diff_px}')

    missing_players = [p for p in range(1, 6) if not player_cities[p]] if civ else []
    passed = not (slic_errs or stalled or exited_early or turns_advanced < rnd_count or diff_px == 0 or missing_players)
    results_dir = ROOT / 'Scenarios' / 'mom' / 'tools' / 'sim' / 'results'
    results_dir.mkdir(parents=True, exist_ok=True)
    record = {
        'label': label,
        'civ': civ or save_name,
        'turns_advanced': turns_advanced,
        'target_turns': rnd_count,
        'log_bytes': len(text),
        'begin_turn_city_lines': turn_events,
        'magic_slic_events': magic_events,
        'slic_errors': len(slic_errs),
        'asserts_distinct': len(asserts),
        'asserts_total': sum(asserts.values()),
        'asserts_top': asserts.most_common(10),
        'visual_diff_px': diff_px,
        'stalled': stalled,
        'exited_early': exited_early,
        'player_cities': {str(p): sorted(player_cities[p]) for p in sorted(player_cities)},
        'player_city_turns': {str(p): player_city_turns[p] for p in sorted(player_city_turns)},
        'end_cities': {str(p): sorted(end_turn_cities[p]) for p in sorted(end_turn_cities)},
        'passed': passed,
    }
    (results_dir / f'{label}.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    summary_path = results_dir / 'summary.json'
    summary = json.loads(summary_path.read_text(encoding='utf-8')) if summary_path.exists() else {}
    summary[label] = record
    summary_path.write_text(json.dumps(summary, indent=2), encoding='utf-8')

    if not passed:
        print(f'SIM_FAIL slic={len(slic_errs)} asserts={len(asserts)} stalled={stalled} exited_early={exited_early} turns={turns_advanced}/{rnd_count} diff_px={diff_px}')
        return 1
    print(f'SIM_PASS civ={label} turns={turns_advanced}/{rnd_count}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

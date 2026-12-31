"""Headless ctp2-log.exe simulation runner and engine-log parser.

Metric definitions (comparative log indicators, not exact engine state):
- unit_builds: logged unit queue attempts (emitted before InsertTail).
- magic_slic_events: log lines matching MomMsgSpellbook/MomSpellCast/MomMagic/MomAbyss
  (does not distinguish initialization messages from executed spells).
- player_city_turns: matching MapAnalysis::BeginTurn city-analysis observations.
- end_cities: union of city-name tokens observed across the final six logged turn indices.
- player_cities (peak): distinct city-name tokens encountered throughout the run
  (whitespace-delimited first token; not guaranteed simultaneous ownership).
- city_snapshots: latest observation within three turns preceding or including each checkpoint.
- p1_defeated: city-capture or death notification marker detected.
"""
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
SIM_DIR = Path(__file__).resolve().parent
UIWALK_DIR = ROOT / 'Scenarios' / 'mom' / 'tools' / 'uiwalk'
for _p in (str(SIM_DIR), str(UIWALK_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import human_driver  # noqa: E402
import sensenova_ctp2_bridge  # noqa: E402
import uiwalk  # noqa: E402

LOG_DIR = INSTALL_ROOT / 'ctp2_program' / 'ctp' / 'logs'
LOG_FILE = LOG_DIR / 'civ3log000.txt'
SNAP_CHECKPOINTS = (25, 50, 75, 80, 100, 150, 200, 400, 800)
MIN_STALL_S = 180.0
_DEFEAT_GLYPH_ROWS = (
    '########.....#########.##########.#########.......##.....###########',
    '..##....##.....#.....#...##.........#.....#.......##.....#...##....#',
    '..##.....##....#.....#...##........##.....#......#.#.........##....#',
    '..##......#....#...#.....##...#....##...#..........##........##.....',
    '..##......##...#...#.....##..##....##...#.......#..##........##.....',
    '..##......#....##.##.....##..##....###.##.......#...#........##.....',
    '..##......#....#...#.....##...#....##...#......##..###.......##.....',
    '..##......#....#.........##........##..........#....##.......##.....',
    '..##.....##....#.........##........##......#..#......#.......##.....',
    '..##....##.....#.........##........##.....##..#......##......##.....',
    '.###.###.....#########.#####......#########.###.....####....#####...',
)
_DEFEAT_GLYPH_ROWS_TALL = (
    '.#######.....##########.#########.#########........#.....###########',
    '..###...##.....##....##...#.....#...##....#.......##.....##...#....#',
    '...#.....##....##.....#...#.....#...##............###....#....#....#',
    '...#......#....##...#.....#...#.....##.............##.........#.....',
    '...#......##...##...#.....#...#.....##...#.........##.........#.....',
    '...#......##...######.....#####.....######......#...#.........#.....',
    '...#......##...##...#.....#...#.....##...#..........##........#.....',
    '...#......##...##...#.....#...#.....##.........#######........#.....',
    '...#......#....##.........#.........##...............#........#.....',
    '...#.....##....##.........#.........##.....#..#......##.......#.....',
    '...##...##.....##.....#..##.........##....##..#......###.....##.....',
    '.######......#########..#####.....#########..###....#####...#####...',
)
_DEFEAT_GLYPH_TEMPLATES = (_DEFEAT_GLYPH_ROWS, _DEFEAT_GLYPH_ROWS_TALL)


def _log_files():
    return sorted(LOG_DIR.glob('civ3log*.txt'))


def _total_log_size() -> int:
    return sum(p.stat().st_size for p in _log_files() if p.exists())


class _LogTailScanner:
    """Incrementally scan rotated civ3log*.txt files without re-reading the full log."""

    def __init__(self) -> None:
        self.offsets: dict[Path, int] = {}
        self.remainders: dict[Path, str] = {}
        self.begin_turn_count: int = 0
        self.p1_defeated: bool = False

    def poll(self) -> tuple[int, bool]:
        for lf in _log_files():
            if not lf.exists():
                continue
            off = self.offsets.get(lf, 0)
            try:
                size = lf.stat().st_size
                if size <= off:
                    continue
                with lf.open('rb') as fh:
                    fh.seek(off)
                    chunk = fh.read()
                    new_off = fh.tell()
            except OSError:
                continue
            if not chunk:
                continue
            self.offsets[lf] = new_off
            text = self.remainders.get(lf, '') + chunk.decode('latin-1', errors='replace')
            lines = text.splitlines(keepends=True)
            tail = ''
            if lines and not lines[-1].endswith(('\n', '\r')):
                tail = lines.pop()
            self.remainders[lf] = tail
            for line in lines:
                if 'Player[1]::BeginTurn: running' in line:
                    self.begin_turn_count += 1
                if P1_DEFEAT_RE.search(line):
                    self.p1_defeated = True
        return max(0, self.begin_turn_count - 1), self.p1_defeated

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
        'EndTurnWithEmptyBuildQueues': 'Yes',
        'AutoOpenCityWindow': 'No',
        'ShowZoomedCombat': 'No',
        'ZoomedCombatAlways': 'No',
        'EnemyMoves': 'No',
        'AutoCenter': 'No',
        'AutoSave': 'No',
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


def send_chat(
    inp,
    cmd: str,
    wait_s: float = 0.6,
    open_chat: bool = False,
    *,
    open_wait_s: float = 0.5,
    char_delay_s: float = 0.0,
    submit_wait_s: float = 0.3,
    attempts: int = 1,
):
    """Open (optional), type, and submit a chat command with configurable pacing."""
    total_attempts = max(1, attempts)
    for attempt in range(total_attempts):
        if open_chat:
            inp.hotkey(['apostrophe'])
            time.sleep(open_wait_s)
        if char_delay_s > 0:
            for ch in cmd:
                inp.type_text(ch)
                time.sleep(char_delay_s)
        else:
            inp.type_text(cmd)
        time.sleep(submit_wait_s)
        inp.hotkey(['enter'])
        time.sleep(wait_s)
        if attempt + 1 < total_attempts and open_chat:
            # ChatBox stays open after executing a command; empty enter closes it before retrying.
            inp.hotkey(['enter'])
            time.sleep(0.5)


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
        {'do': 'wait', 'ms': 15000},
        {'do': 'wait_stable', 'ms': 45000},
        # Found starting city & queue initial unit so Turn 1 has no blocking empty-queue prompt.
        # Second idempotent 'b' guards against heavy CPU load during 5-wide launches.
        {'do': 'key', 'keys': 'b'},
        {'do': 'wait', 'ms': 1500},
        {'do': 'key', 'keys': 'b'},
        {'do': 'wait_stable', 'ms': 6000},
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


KNOWN_DEFERRED_ASSERTS = (
    'HasFlankerUnitList',
    'HasCargoData',
    'cheapindex >= 0',
    'insert_ok',
    'DIP_WIZ_STAGE_VIEW_PROPOSAL',
    'MAX_ENTRY - 6',
    'nodes_opened < cutoff',
    'teleportTargetOccupiedByForeigner',
    'WorldDistance.cpp',
)
PLANE_GOODS_RE = re.compile(
    r'\[DualMaps\]\s*(?:PlaneGoods|Mirrored\s+Plane\s+0\s*->\s*Plane\s+\d+\s*\([^)]+\))\s+'
    r'p0\(mana=(\d+),crystal=(\d+),mithril=(\d+),adamant=(\d+)\)\s+'
    r'p1\(mana=(\d+),crystal=(\d+),mithril=(\d+),adamant=(\d+)\)'
)
P1_DEFEAT_RE = re.compile(
    r'MessageWindow created: owner=1 .*You have failed to heed the call to power\.',
    re.IGNORECASE,
)
# Player.cpp:7687 omits m_owner and prints m_all_units->Num=%d (no parens);
# count diagnostically only so AI eliminations never falsely trigger P1 defeat.
P1_DEAD_MARKER = 'Player::CheckPlayerDead : m_all_cities->Num()=0, m_all_units->Num=0'


def _max_turn_from_snap(snap_path: Path, *, require_p1: bool = False) -> int:
    """Return the largest turn integer near the tail of a MOM_SNAP JSONL file.

    When require_p1 is True, only turns with a complete JSON row for p == 1 count,
    preventing P1 controllers from acting on partial mid-turn flushes.
    """
    if not snap_path.exists():
        return 0
    try:
        with snap_path.open('rb') as fh:
            fh.seek(0, 2)
            size = fh.tell()
            start_off = max(0, size - 16384)
            fh.seek(start_off)
            tail = fh.read().decode('utf-8', errors='replace')
    except OSError:
        return 0
    if start_off > 0 and '\n' in tail:
        tail = tail.split('\n', 1)[1]
    best = 0
    for line in tail.splitlines():
        if require_p1:
            if not line.startswith('{'):
                continue
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            if not isinstance(obj, dict) or obj.get('p') != 1:
                continue
            raw_t = obj.get('t')
            if raw_t is None:
                continue
            try:
                t_val = int(raw_t)
            except (ValueError, TypeError):
                continue
            if t_val > best:
                best = t_val
        else:
            m = re.search(r'"t"\s*:\s*(\d+)', line)
            if m:
                t_val = int(m.group(1))
                if t_val > best:
                    best = t_val
    return best


def _p1_eliminated_from_snap(snap_path: Path | None) -> bool:
    """Return True when MOM_SNAP shows P1 lost all cities or vanished across >=2 turns."""
    if snap_path is None or not snap_path.exists():
        return False
    had_city = False
    last_p1_t: int | None = None
    players_by_turn: dict[int, set[int]] = defaultdict(set)
    try:
        lines = snap_path.read_text(encoding='utf-8', errors='replace').splitlines()
    except OSError:
        return False
    for ln in lines:
        if not ln.startswith('{'):
            continue
        try:
            obj = json.loads(ln)
        except ValueError:
            continue
        if not isinstance(obj, dict):
            continue
        raw_t = obj.get('t')
        raw_p = obj.get('p')
        if raw_t is None or raw_p is None:
            continue
        try:
            t = int(raw_t)
            p = int(raw_p)
        except (ValueError, TypeError):
            continue
        players_by_turn[t].add(p)
        if p != 1:
            continue
        if last_p1_t is None or t > last_p1_t:
            last_p1_t = t
        try:
            cities = int(obj.get('cities') or 0)
            units = int(obj.get('units') or 0)
        except (ValueError, TypeError):
            continue
        if cities > 0:
            had_city = True
        elif had_city and cities == 0:
            return True
        elif t >= 2 and cities == 0 and units == 0:
            return True
    if last_p1_t is None:
        return False
    absent_after = [t for t in sorted(players_by_turn) if t > last_p1_t and (players_by_turn[t] - {1})]
    return len(absent_after) >= 2


def _poll_snap_progress(snap_path: Path) -> tuple[int, int, bool]:
    """Return (any_player_turn, p1_complete_turn, p1_eliminated) from MOM_SNAP.

    Tracks overall game turn progress across all players so P1 disappearing without
    a cities=0 row cannot stall turn tracking, while keeping p1_complete_turn gated
    to complete p == 1 rows for P1 controllers.
    """
    p1_dead = _p1_eliminated_from_snap(snap_path)
    any_turn = _max_turn_from_snap(snap_path, require_p1=False)
    p1_turn = 0 if p1_dead else _max_turn_from_snap(snap_path, require_p1=True)
    return any_turn, p1_turn, p1_dead


def _resolve_p1_defeated(
    civ: str | None,
    *,
    live_p1_defeated: bool,
    saw_p1_defeat: bool,
    snap_p1_eliminated: bool,
) -> bool:
    """Preserve explicit live/log/snap P1 defeat signals instead of clobbering on 6-turn unions."""
    if live_p1_defeated:
        return True
    return bool(civ) and (snap_p1_eliminated or saw_p1_defeat)


def _summarize_snap_cities(
    snap_path: Path | None,
    checkpoints: tuple[int, ...] = SNAP_CHECKPOINTS,
) -> tuple[dict[str, int], dict[str, int], dict[str, dict[str, int]]]:
    """Summarize end, peak, and checkpoint city counts per player from MOM_SNAP JSONL."""
    if snap_path is None or not snap_path.exists():
        return {}, {}, {}
    by_turn: dict[int, dict[int, int]] = defaultdict(dict)
    try:
        for ln in snap_path.read_text(encoding='utf-8', errors='replace').splitlines():
            if not ln.startswith('{'):
                continue
            try:
                obj = json.loads(ln)
            except ValueError:
                continue
            if not isinstance(obj, dict):
                continue
            raw_t = obj.get('t')
            raw_p = obj.get('p')
            if raw_t is None or raw_p is None:
                continue
            try:
                t_val = int(raw_t)
                p_val = int(raw_p)
                c_val = int(obj.get('cities') or 0)
            except (ValueError, TypeError):
                continue
            if t_val >= 0 and p_val >= 0:
                by_turn[t_val][p_val] = c_val
    except OSError:
        return {}, {}, {}
    if not by_turn:
        return {}, {}, {}

    peak_by_player: dict[int, int] = {}
    end_by_player: dict[int, tuple[int, int]] = {}
    for t_val in sorted(by_turn):
        for p_val, c_val in by_turn[t_val].items():
            if p_val not in peak_by_player or c_val > peak_by_player[p_val]:
                peak_by_player[p_val] = c_val
            end_by_player[p_val] = (t_val, c_val)

    max_turn_observed = max(by_turn)
    end_city_counts = {
        str(p): (0 if end_by_player[p][0] < max_turn_observed else end_by_player[p][1])
        for p in sorted(end_by_player)
    }
    peak_city_counts = {str(p): peak_by_player[p] for p in sorted(peak_by_player)}
    city_snapshots: dict[str, dict[str, int]] = {}
    for cp in checkpoints:
        cand = [t for t in by_turn if cp - 3 <= t <= cp]
        if cand:
            snap_t = max(cand)
            city_snapshots[str(cp)] = {str(p): c for p, c in sorted(by_turn[snap_t].items())}
    return end_city_counts, peak_city_counts, city_snapshots


def _is_defeat_screen(frame, *, bgr: bool = False) -> bool:
    """Return True when a captured frame shows the VictoryWindow DEFEAT panel."""
    if frame is None or getattr(frame, 'ndim', 0) != 3 or frame.shape[2] < 3:
        return False
    import numpy as np

    rgb = frame[:, :, [2, 1, 0]] if bgr else frame[:, :, :3]
    h, w = rgb.shape[:2]
    if h < 380 or w < 560:
        return False

    y0 = max(0, h // 10)
    y1 = min(h, int(h * 0.60))
    band = rgb[y0:y1, :]
    bh, bw = band.shape[:2]
    lum = band.mean(axis=2)
    sat = band.max(axis=2).astype(np.int16) - band.min(axis=2).astype(np.int16)
    dark = lum < 130
    marble = (lum > 140) & (sat < 25)
    m_cs = np.zeros((bh + 1, bw + 1), dtype=np.int32)
    m_cs[1:, 1:] = marble.cumsum(axis=0).cumsum(axis=1)
    d_cs = np.zeros((bh + 1, bw + 1), dtype=np.int32)
    d_cs[1:, 1:] = dark.cumsum(axis=0).cumsum(axis=1)

    for rows in _DEFEAT_GLYPH_TEMPLATES:
        gh = len(rows)
        gw = len(rows[0])
        if bh < gh or bw < gw:
            continue
        glyph = np.array([[ch == '#' for ch in row] for row in rows], dtype=bool)
        g_sum = int(glyph.sum())
        win_m = (m_cs[gh:, gw:] - m_cs[:-gh, gw:] - m_cs[gh:, :-gw] + m_cs[:-gh, :-gw]) / float(gh * gw)
        win_d = d_cs[gh:, gw:] - d_cs[:-gh, gw:] - d_cs[gh:, :-gw] + d_cs[:-gh, :-gw]
        ys, xs = np.where((win_m >= 0.55) & (win_d >= g_sum * 0.5) & (win_d <= g_sum * 1.6))
        for ry, rx in zip(ys.tolist(), xs.tolist()):
            win = dark[ry:ry + gh, rx:rx + gw]
            inter = int(np.count_nonzero(win & glyph))
            if inter == 0:
                continue
            union = int(win_d[ry, rx]) + g_sum - inter
            if (inter / union) < 0.75:
                continue
            gcx = rx + gw // 2
            gcy = (y0 + ry) + gh // 2
            pbox = rgb[max(0, gcy + 70):min(h, gcy + 290), max(0, gcx - 180):min(w, gcx + 180)]
            if pbox.size == 0:
                continue
            r = pbox[:, :, 0].astype(np.int16)
            g = pbox[:, :, 1].astype(np.int16)
            b = pbox[:, :, 2].astype(np.int16)
            parch = float(np.mean((r > 180) & (g > 165) & (b > 135) & ((r - b) >= 15) & ((r - b) <= 65)))
            if parch >= 0.50:
                return True
    return False


def parse_args():
    ap = argparse.ArgumentParser(description='Headless ctp2-log.exe simulation runner')
    ap.add_argument('save_name', nargs='?', default='QUICKSAVE-Freya')
    ap.add_argument('rnd_count', nargs='?', type=int, default=60)
    ap.add_argument('max_wait_s', nargs='?', type=int, default=180)
    ap.add_argument('--civ', choices=list(CIV_INDEX.keys()), default=None,
                    help='Start a fresh MoM game as this sphere civ instead of loading a save')
    ap.add_argument('--turns', type=int, default=None, help='Override rnd_count')
    ap.add_argument('--max-wait', type=int, default=None, help='Override max_wait_s')
    ap.add_argument('--run-id', type=int, default=None, help='Sweep pass/run index (1-based)')
    ap.add_argument('--out-dir', type=str, default=None, help='Directory for JSON checkpoints')
    ap.add_argument('--exe', type=str, default='',
                    help='Executable name under ctp2_program/ctp (overrides UIWALK_EXE; default: ctp2-log.exe)')
    ap.add_argument('--headless', action='store_true',
                    help='Set MOM_HEADLESS=1 to skip tiledmap/background draw')
    ap.add_argument('--ai-p1', action='store_true',
                    help='Send /attach 1 after New Game start so P1 plays as a built-in AI (PLAYER_TYPE_ROBOT)')
    ap.add_argument('--p1-backend', choices=('idle', 'jev', 'sensenova'), default='idle',
                    help='Optional P1 human-slot controller backend (default: idle)')
    ap.add_argument('--snap-file', type=str, default='',
                    help='MOM_SNAP JSONL path (always enabled during simulation runs)')
    ap.add_argument('--snap-interval', type=int, default=1,
                    help='MOM_SNAP_INTERVAL in turns (default: 1)')
    ap.add_argument('--jev-weights', type=str, default='',
                    help='Optional JSON weights file for --p1-backend jev')
    ap.add_argument('--sensenova-mode', choices=('mock', 'worker'), default='mock',
                    help='SenseNova backend mode: offline mock or persistent --worker subprocess')
    ap.add_argument('--sensenova-bin', type=str, default='',
                    help='Path to patched sensenova-decision-infer executable (worker mode)')
    ap.add_argument('--sensenova-model', type=str, default='',
                    help='Path to SenseNova-Decision GGUF model (worker mode)')
    ap.add_argument('--sensenova-mmproj', type=str, default='',
                    help='Optional path to mmproj GGUF for split Q4 worker mode')
    ap.add_argument('--sensenova-max-ctx', type=int, default=4096,
                    help='SENSENOVA_DECISION_MAX_CTX cap for worker mode')
    ap.add_argument('--replay-snap', type=str, default='',
                    help='Replay P1 decisions offline over a MOM_SNAP JSONL file without launching ctp2-log.exe')
    args = ap.parse_args()
    if args.snap_interval < 1:
        ap.error('--snap-interval must be >= 1')
    args.rnd_count = args.turns if args.turns is not None else args.rnd_count
    args.max_wait_s = args.max_wait if args.max_wait is not None else args.max_wait_s
    return args


def _build_p1_driver(args, hwnd: int, inp):
    """Instantiate the selected P1 backend driver and optional closeable client."""
    if args.p1_backend == 'idle':
        return None, None
    if args.p1_backend == 'jev':
        driver = human_driver.HumanDriver(
            mode='jev',
            hwnd=hwnd,
            inp=inp,
            inject_fn=uiwalk.inject_trigger,
            weights_path=Path(args.jev_weights) if args.jev_weights else None,
        )
        return driver, None
    client = sensenova_ctp2_bridge.make_client(
        mode=args.sensenova_mode,
        binary=args.sensenova_bin,
        model=args.sensenova_model,
        mmproj=args.sensenova_mmproj,
        max_ctx=args.sensenova_max_ctx,
    )
    driver = human_driver.HumanDriver(
        mode='sensenova',
        hwnd=hwnd,
        inp=inp,
        inject_fn=uiwalk.inject_trigger,
        sensenova_client=client,
    )
    return driver, client


def _run_replay(args) -> int:
    """Exercise the P1 backend wiring offline against a recorded MOM_SNAP JSONL file."""
    snap_path = Path(args.replay_snap)
    if not snap_path.exists():
        raise FileNotFoundError(f'MOM_SNAP file not found: {snap_path}')
    turns = sorted({
        int(obj['t'])
        for ln in snap_path.read_text(encoding='utf-8', errors='replace').splitlines()
        if ln.startswith('{')
        for obj in (json.loads(ln),)
        if isinstance(obj, dict) and obj.get('p') == 1 and obj.get('t') is not None
    })
    if args.turns is not None:
        turns = [t for t in turns if t <= args.turns]
    if not turns:
        raise ValueError(f'No P1 turns found in {snap_path} (max_turn={args.turns})')
    driver, client = _build_p1_driver(args, hwnd=0, inp=None)
    try:
        for t in turns:
            act = driver.step(t, snap_path) if driver is not None else 'idle'
            print(f'REPLAY t={t} backend={args.p1_backend} act={act}')
        actions = driver.actions_taken if driver is not None else []
        print(f'REPLAY_PASS backend={args.p1_backend} turns={len(turns)} actions={len(actions)}')
    finally:
        if client is not None:
            client.close()
    return 0


def main():
    args = parse_args()
    if args.replay_snap:
        return _run_replay(args)
    save_name = args.save_name
    rnd_count = args.rnd_count
    max_wait_s = args.max_wait_s
    civ = args.civ
    run_id = args.run_id
    out_dir = args.out_dir
    if civ and run_id is not None:
        label = f'civ_{civ}_r{run_id}'
    elif civ:
        label = f'civ_{civ}'
    else:
        label = save_name

    if args.exe:
        os.environ['UIWALK_EXE'] = args.exe
    else:
        os.environ.setdefault('UIWALK_EXE', 'ctp2-log.exe')
    if args.headless:
        os.environ['MOM_HEADLESS'] = '1'
    os.environ['UIWALK_ALLOW_SIZE_MISMATCH'] = '1'
    uiwalk.NO_HOOK = True
    snap_path = Path(args.snap_file) if args.snap_file else (ROOT / '.tmp' / f'sim_{label}_snap.jsonl')
    snap_path.parent.mkdir(parents=True, exist_ok=True)
    if snap_path.exists():
        try:
            snap_path.unlink()
        except OSError:
            pass
    os.environ['MOM_SNAP_FILE'] = str(snap_path.resolve())
    os.environ['MOM_SNAP_INTERVAL'] = str(args.snap_interval)
    for lf in _log_files():
        try:
            lf.unlink()
        except OSError:
            pass
    crash_file = LOG_DIR / 'crash.txt'
    if crash_file.exists():
        try:
            crash_file.unlink()
        except OSError:
            pass

    stalled = False
    timed_out = False
    exited_early = False
    p1_defeated = False
    modal_error = None
    start_png = ROOT / '.tmp' / f'sim_{label}_start.png'
    driver = None
    sensenova_client = None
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
        elif args.ai_p1:
            send_chat(
                inp,
                '/attach 1',
                wait_s=2.0,
                open_chat=True,
                open_wait_s=0.8,
                char_delay_s=0.06,
                submit_wait_s=0.6,
                attempts=2,
            )
            inp.hotkey(['enter'])  # close chatbox so TurnButton & modals stay clean
            time.sleep(0.5)
            print('AI_P1_ATTACHED (/attach 1)')

        # Capture Turn 1 baseline before advancing turns for visual pixel-diff check
        start_arr = game.screenshot()
        if start_arr is not None:
            from PIL import Image
            Image.fromarray(start_arr[:, :, ::-1]).save(start_png)
            print(f'CAPTURED_START {start_png}')

        time.sleep(4.0)
        hwnd = game.get_hwnd()
        driver, sensenova_client = _build_p1_driver(args, hwnd, inp)
        modal_sweep = (
            'press:SciAdvanceScreen.Background.BackButton',
            'press:SciAdvanceScreen.Background.CancelButton',
            'press:BattleViewWindow.ExitButton',
            'press:ModalWindow.ModalResponseButton',
            'press:DipWizard.ViewButtons.RejectButton',
            'press:BuildEditorWindow.NormalModeButtons.CloseButton',
            'press:OptionsWindow.CloseButton',
            'response:Close',
            'response:X',
        )
        stall_limit = max(MIN_STALL_S, float(args.snap_interval) * 36.0)
        start = time.time()
        last_turn_time = start
        last_sweep_t = start
        last_enter_t = start
        last_defeat_check_t = start
        last_size = _total_log_size()
        last_snap_size = -1
        turns_seen = 0
        last_driver_turn = 0
        sweep_idx = 0
        tail_scanner = _LogTailScanner()
        while True:
            now = time.time()
            if game.proc.poll() is not None:
                print(f'EXIT_EARLY rc={game.proc.returncode}')
                exited_early = True
                break
            if now - start >= max_wait_s:
                print(
                    f'MAX_WAIT_STOP after {now-start:.1f}s '
                    f'(limit={max_wait_s}s, size={last_size}, turns={turns_seen}/{rnd_count})'
                )
                timed_out = True
                break
            if now - last_turn_time > 3.0 and now - last_sweep_t >= 1.0:
                uiwalk.inject_trigger(hwnd, modal_sweep[sweep_idx % len(modal_sweep)])
                sweep_idx += 1
                last_sweep_t = now
            if now - last_turn_time > 8.0 and now - last_enter_t >= 5.0:
                inp.hotkey(['enter'])
                last_enter_t = now
            if civ and now - last_turn_time > 30.0 and now - last_defeat_check_t >= 15.0:
                last_defeat_check_t = now
                if _is_defeat_screen(game.screenshot(), bgr=True):
                    p1_defeated = True
                    print(f'P1_DEFEATED_STOP (defeat-ui) at turn {turns_seen}/{rnd_count} in {now-start:.1f}s')
                    break
            uiwalk.inject_trigger(hwnd, 'press:ControlPanelWindow.ControlPanel.TurnButton')
            time.sleep(0.25 if args.headless else 0.40)
            cur_size = _total_log_size()
            if cur_size != last_size:
                last_size = cur_size
                new_turns, defeated_now = tail_scanner.poll()
                if new_turns > turns_seen:
                    turns_seen = new_turns
                    last_turn_time = time.time()
                    if driver is not None and turns_seen > last_driver_turn:
                        last_driver_turn = turns_seen
                        act = driver.step(turns_seen, snap_path)
                        print(f'  [p1] t={turns_seen} backend={args.p1_backend} act={act}')
                if civ and defeated_now:
                    p1_defeated = True
                    print(f'P1_DEFEATED_STOP at turn {turns_seen}/{rnd_count} in {time.time()-start:.1f}s')
                    break
                if turns_seen >= rnd_count:
                    print(f'TARGET_TURNS_REACHED {turns_seen}/{rnd_count} in {time.time()-start:.1f}s')
                    break
            if civ and snap_path.exists():
                try:
                    cur_snap_size = snap_path.stat().st_size
                except OSError:
                    cur_snap_size = last_snap_size
                if cur_snap_size != last_snap_size:
                    last_snap_size = cur_snap_size
                    snap_t, p1_snap_t, p1_dead = _poll_snap_progress(snap_path)
                    if snap_t > turns_seen:
                        turns_seen = snap_t
                        last_turn_time = time.time()
                    if driver is not None and not p1_dead and p1_snap_t > last_driver_turn:
                        last_driver_turn = p1_snap_t
                        act = driver.step(p1_snap_t, snap_path)
                        print(f'  [p1] t={p1_snap_t} backend={args.p1_backend} act={act}')
                    if p1_dead:
                        p1_defeated = True
                        print(f'P1_DEFEATED_STOP (snap) at turn {turns_seen}/{rnd_count} in {time.time()-start:.1f}s')
                        break
                    if turns_seen >= rnd_count:
                        print(f'TARGET_TURNS_REACHED (snap) {turns_seen}/{rnd_count} in {time.time()-start:.1f}s')
                        break
            if time.time() - last_turn_time > stall_limit:
                print(
                    f'TURN_STALL_STOP after {time.time()-start:.1f}s '
                    f'(limit={stall_limit:.0f}s, size={last_size}, turns={turns_seen})'
                )
                stalled = True
                break
        if game.proc is not None and game.proc.poll() is None:
            out_arr = game.screenshot()
            if out_arr is not None and start_arr is not None and out_arr.shape == start_arr.shape and (out_arr == start_arr).all():
                uiwalk.inject_trigger(hwnd, 'press:ControlPanelWindow.ControlPanel.TurnButton')
                time.sleep(0.5)
                out_arr = game.screenshot()
            if out_arr is not None:
                from PIL import Image
                out_png = ROOT / '.tmp' / f'sim_{label}_end.png'
                Image.fromarray(out_arr[:, :, ::-1]).save(out_png)
                print(f'CAPTURED {out_png}')
    except RuntimeError as exc:
        msg = str(exc)
        if any(k in msg for k in ('Slic Error', 'SLIC Error', 'GameObj.cpp Error', 'native modal dialog')):
            modal_error = msg
            print(f'MODAL_ERROR_STOP {msg}', flush=True)
        else:
            raise
    finally:
        if sensenova_client is not None:
            sensenova_client.close()
        if game.proc and game.proc.poll() is None:
            game.proc.terminate()
        if orig_profile is not None:
            USERPROFILE_PATH.write_text(orig_profile, encoding='latin-1')

    log_files = _log_files()
    if not log_files and not snap_path.exists() and not modal_error:
        print('NO_LOG_FILE')
        return 1

    asserts = Counter()
    slic_errs = []
    unit_builds = Counter()
    player_cities = defaultdict(set)
    player_city_turns = Counter()
    cities_by_turn = defaultdict(lambda: defaultdict(set))
    cur_turn = 0
    end_turn_cities = defaultdict(set)
    turn_events = 0
    log_bytes = 0
    begin_turn_total = 0
    magic_events = 0
    plane_goods = None
    saw_p1_defeat = False
    any_dead_markers = 0
    for lf in log_files:
        if not lf.exists():
            continue
        with lf.open('r', encoding='latin-1', errors='replace') as fh:
            for line in fh:
                log_bytes += len(line)
                if 'Player[1]::BeginTurn: running' in line:
                    cur_turn += 1
                    begin_turn_total += 1
                if 'Assert' in line or 'ASSERT' in line:
                    m = re.search(r'([A-Za-z0-9_.]+\.cpp[@:]\s*\d+.*)', line)
                    asserts[m.group(1)[:120] if m else line.strip()[:120]] += 1
                if any(k in line.lower() for k in ['slic error', 'not found in string', 'syntax error', 'different types', 'not a member']):
                    slic_errs.append(line.strip())
                if any(k in line for k in ('MomMsgSpellbook', 'MomSpellCast', 'MomMagic', 'MomAbyss')):
                    magic_events += 1
                if plane_goods is None:
                    pg_m = PLANE_GOODS_RE.search(line)
                    if pg_m:
                        vals = [int(v) for v in pg_m.groups()]
                        plane_goods = {
                            'p0': {'mana': vals[0], 'crystal': vals[1], 'mithril': vals[2], 'adamant': vals[3]},
                            'p1': {'mana': vals[4], 'crystal': vals[5], 'mithril': vals[6], 'adamant': vals[7]},
                        }
                if not saw_p1_defeat and P1_DEFEAT_RE.search(line):
                    saw_p1_defeat = True
                if P1_DEAD_MARKER in line:
                    any_dead_markers += 1
                um = re.search(r'is buildig a unit:\s*(.+)', line)
                if um:
                    unit_builds[um.group(1).strip()] += 1
                m = re.search(r'MapAnalysis::BeginTurn: player (\d+) city ([^\s]+)', line)
                if m:
                    p = int(m.group(1))
                    cname = m.group(2)
                    player_cities[p].add(cname)
                    player_city_turns[p] += 1
                    cities_by_turn[cur_turn][p].add(cname)
                    turn_events += 1

    city_snapshots = {}
    end_city_counts = {}
    peak_city_counts = {}
    if log_bytes == 0 and snap_path.exists():
        end_city_counts, peak_city_counts, city_snapshots = _summarize_snap_cities(snap_path)
    else:
        for cp in SNAP_CHECKPOINTS:
            cand = [t for t in cities_by_turn if cp - 3 <= t <= cp]
            if cand:
                snap_t = max(cand)
                city_snapshots[str(cp)] = {str(p): len(cset) for p, cset in sorted(cities_by_turn[snap_t].items())}

        if cities_by_turn:
            last_turn = max(cities_by_turn.keys())
            for t, pmap in cities_by_turn.items():
                if t >= max(1, last_turn - 5):
                    for p, cset in pmap.items():
                        end_turn_cities[p].update(cset)
        end_city_counts = {str(p): len(end_turn_cities[p]) for p in sorted(end_turn_cities)}
        peak_city_counts = {str(p): len(player_cities[p]) for p in sorted(player_cities)}

    p1_defeated = _resolve_p1_defeated(
        civ,
        live_p1_defeated=p1_defeated,
        saw_p1_defeat=saw_p1_defeat,
        snap_p1_eliminated=_p1_eliminated_from_snap(snap_path),
    )

    crashed = (LOG_DIR / 'crash.txt').exists()
    plane_goods_ok = (
        bool(plane_goods)
        and plane_goods['p1']['mana'] > plane_goods['p0']['mana']
        and plane_goods['p1']['mithril'] > plane_goods['p0']['mithril']
        and plane_goods['p1']['adamant'] > plane_goods['p0']['adamant']
    ) if civ else True

    unexpected_asserts = [
        [msg, cnt]
        for msg, cnt in asserts.most_common()
        if not any(pat in msg for pat in KNOWN_DEFERRED_ASSERTS)
    ]

    slic_error_count = max(len(slic_errs), 1) if modal_error else len(slic_errs)
    turns_advanced = max(max(0, begin_turn_total - 1), _max_turn_from_snap(snap_path))
    if log_bytes == 0 and snap_path.exists():
        plane_goods_ok = True  # Final-SDL emits no civ3log; PlaneGoods verified in Logging-SDL probe.
    print(f'LOG_BYTES={log_bytes} TURNS_ADVANCED={turns_advanced} BEGIN_TURN_CITY_LINES={turn_events} MAGIC_SLIC_EVENTS={magic_events}')
    print(f'CRASHED={crashed} SLIC_ERRORS={slic_error_count} PLANE_GOODS_OK={plane_goods_ok} DEAD_MARKERS={any_dead_markers}')
    if modal_error:
        print(f'  MODAL_ERROR: {modal_error}')
    if plane_goods:
        print(f'PLANE_GOODS={plane_goods}')
    for e in slic_errs[:10]:
        print('  SLIC:', e)
    print(f'ASSERTS_DISTINCT={len(asserts)} TOTAL={sum(asserts.values())} UNEXPECTED={len(unexpected_asserts)}')
    for a, cnt in asserts.most_common(10):
        print(f'  [{cnt}x] {a}')
    if unexpected_asserts:
        print('UNEXPECTED_ASSERTS:')
        for a, cnt in unexpected_asserts[:10]:
            print(f'  [{cnt}x] {a}')
    print('PLAYER_CITIES_OBSERVED:')
    if log_bytes == 0 and peak_city_counts:
        for p_str in sorted(peak_city_counts, key=int):
            print(f'  Player {p_str}: end={end_city_counts.get(p_str, 0)} peak={peak_city_counts[p_str]} cities (snap)')
    else:
        for p in sorted(player_cities):
            print(f'  Player {p}: {len(player_cities[p])} cities -> {sorted(player_cities[p])}')
    print('UNIT_BUILDS_TOP15:')
    for uname, cnt in unit_builds.most_common(15):
        print(f'  {uname}: {cnt}')

    diff_px = -1
    if start_png.exists() and (ROOT / '.tmp' / f'sim_{label}_end.png').exists():
        import numpy as np
        from PIL import Image
        a = np.asarray(Image.open(start_png).convert('RGB'))
        b = np.asarray(Image.open(ROOT / '.tmp' / f'sim_{label}_end.png').convert('RGB'))
        if a.shape == b.shape:
            diff_px = int(np.count_nonzero(np.any(a != b, axis=2)))
    print(f'VISUAL_DIFF_PX={diff_px}')

    if civ:
        if log_bytes == 0:
            missing_players = [p for p in range(1, 6) if peak_city_counts.get(str(p), 0) <= 0]
        else:
            missing_players = [p for p in range(1, 6) if not player_cities.get(p)]
    else:
        missing_players = []
    turns_ok = turns_advanced >= rnd_count
    passed = not (
        slic_errs
        or modal_error
        or crashed
        or stalled
        or timed_out
        or exited_early
        or p1_defeated
        or not turns_ok
        or diff_px == 0
        or missing_players
        or unexpected_asserts
        or (civ and not plane_goods_ok)
    )
    results_dir = Path(out_dir) if out_dir else (ROOT / 'Scenarios' / 'mom' / 'tools' / 'sim' / 'results')
    results_dir.mkdir(parents=True, exist_ok=True)
    record = {
        'label': label,
        'civ': civ or save_name,
        'run_id': run_id,
        'exe': os.environ['UIWALK_EXE'],
        'snap_file': str(snap_path),
        'turns_advanced': turns_advanced,
        'target_turns': rnd_count,
        'log_bytes': log_bytes,
        'begin_turn_city_lines': turn_events,
        'magic_slic_events': magic_events,
        'crashed': crashed,
        'p1_defeated': p1_defeated,
        'any_dead_markers': any_dead_markers,
        'slic_errors': slic_error_count,
        'plane_goods': plane_goods,
        'plane_goods_ok': plane_goods_ok,
        'asserts_distinct': len(asserts),
        'asserts_total': sum(asserts.values()),
        'asserts_top': asserts.most_common(10),
        'unexpected_asserts': unexpected_asserts,
        'missing_players': missing_players,
        'visual_diff_px': diff_px,
        'stalled': stalled,
        'timed_out': timed_out,
        'exited_early': exited_early,
        'player_cities': {str(p): sorted(player_cities[p]) for p in sorted(player_cities)},
        'player_city_turns': {str(p): player_city_turns[p] for p in sorted(player_city_turns)},
        'end_cities': {str(p): sorted(end_turn_cities[p]) for p in sorted(end_turn_cities)},
        'end_city_counts': end_city_counts,
        'peak_city_counts': peak_city_counts,
        'city_snapshots': city_snapshots,
        'unit_builds': unit_builds.most_common(30),
        'passed': passed,
    }
    if modal_error:
        record['ok'] = False
        record['modal_error'] = modal_error
        record['non_retryable'] = True
    if args.p1_backend != 'idle' and driver is not None:
        record['p1_backend'] = args.p1_backend
        record['p1_actions'] = driver.actions_taken
    (results_dir / f'{label}.json').write_text(json.dumps(record, indent=2), encoding='utf-8')
    if run_id is None:
        summary_path = results_dir / 'summary.json'
        summary = json.loads(summary_path.read_text(encoding='utf-8')) if summary_path.exists() else {}
        summary[label] = record
        summary_path.write_text(json.dumps(summary, indent=2), encoding='utf-8')

    if not passed:
        print(
            f'SIM_FAIL slic={slic_error_count} crashed={crashed} p1_def={p1_defeated} asserts={len(asserts)} '
            f'unexpected={len(unexpected_asserts)} plane_ok={plane_goods_ok} '
            f'stalled={stalled} timed_out={timed_out} exited_early={exited_early} turns={turns_advanced}/{rnd_count} '
            f'diff_px={diff_px} missing={missing_players}'
            + (' modal_error=True' if modal_error else '')
        )
        return 1
    print(f'SIM_PASS civ={label} turns={turns_advanced}/{rnd_count} p1_def={p1_defeated}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

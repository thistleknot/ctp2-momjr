import os
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(r'H:\Program Files(x86)\Activision\Call To Power 2')
UIWALK_DIR = ROOT / 'Scenarios' / 'mom' / 'tools' / 'uiwalk'
sys.path.insert(0, str(UIWALK_DIR))
import uiwalk  # noqa: E402

LOG_FILE = ROOT / 'ctp2_program' / 'ctp' / 'logs' / 'civ3log000.txt'
SAVE_NAME = sys.argv[1] if len(sys.argv) > 1 else 'QUICKSAVE-Freya'
RND_COUNT = int(sys.argv[2]) if len(sys.argv) > 2 else 60
MAX_WAIT_S = int(sys.argv[3]) if len(sys.argv) > 3 else 180
STALE_S = 35


def send_chat(inp, cmd: str, wait_s: float = 0.6, open_chat: bool = False):
    if open_chat:
        inp.hotkey(['apostrophe'])
        time.sleep(0.5)
    inp.type_text(cmd)
    time.sleep(0.3)
    inp.hotkey(['enter'])
    time.sleep(wait_s)


def main():
    os.environ['UIWALK_EXE'] = 'ctp2-log.exe'
    os.environ['UIWALK_ALLOW_SIZE_MISMATCH'] = '1'
    uiwalk.NO_HOOK = True
    if LOG_FILE.exists():
        try:
            LOG_FILE.unlink()
        except OSError:
            pass

    game = uiwalk.Game()
    try:
        game.launch(SAVE_NAME, [])
        inp = uiwalk.PostInput(game)
        time.sleep(8.0)

        send_chat(inp, '/reloadslic', 2.5, open_chat=True)
        inp.hotkey(['enter'])  # close chatbox before UI smoke test
        time.sleep(0.5)

        # Magic SLIC smoke check: open spellbook ('j'), capture, and dismiss
        inp.hotkey(['j'])
        time.sleep(1.5)
        magic_arr = game.screenshot()
        if magic_arr is not None:
            from PIL import Image
            magic_png = ROOT / '.tmp' / f'sim_{SAVE_NAME}_magic.png'
            Image.fromarray(magic_arr).save(magic_png)
            print(f'CAPTURED_MAGIC {magic_png}')
        inp.hotkey(['esc'])
        time.sleep(0.5)

        send_chat(inp, '/attach 1', 0.8, open_chat=True)
        if not os.environ.get('SIM_DEBUG_ALL'):
            send_chat(inp, '/debugplayer 0', 0.8)
        inp.hotkey(['enter'])  # close chatbox
        time.sleep(0.5)
        inp.click(1048, 1825)  # end initial turn

        start = time.time()
        last_mtime = LOG_FILE.stat().st_mtime if LOG_FILE.exists() else start
        last_size = LOG_FILE.stat().st_size if LOG_FILE.exists() else 0
        last_kick = time.time()
        turns_seen = 0
        while time.time() - start < MAX_WAIT_S:
            if game.proc.poll() is not None:
                print(f'EXIT_EARLY rc={game.proc.returncode}')
                break
            time.sleep(1.5)
            if LOG_FILE.exists():
                st = LOG_FILE.stat()
                if st.st_size != last_size:
                    last_size = st.st_size
                    last_mtime = time.time()
                    txt_now = LOG_FILE.read_text(encoding='latin-1', errors='replace')
                    turns_seen = txt_now.count('Player[1]::BeginTurn: running')
                    if turns_seen >= RND_COUNT:
                        print(f'TARGET_TURNS_REACHED {turns_seen}/{RND_COUNT} in {time.time()-start:.1f}s')
                        break
                else:
                    if time.time() - last_kick >= 2.0:
                        inp.click(1048, 1825)
                        inp.hotkey(['enter'])
                        last_kick = time.time()
                    if time.time() - last_mtime > STALE_S:
                        print(f'LOG_IDLE_STOP after {time.time()-start:.1f}s (size={last_size}, turns={turns_seen})')
                        break
        out_arr = game.screenshot()
        if out_arr is not None:
            from PIL import Image
            out_png = ROOT / '.tmp' / f'sim_{SAVE_NAME}_end.png'
            Image.fromarray(out_arr).save(out_png)
            print(f'CAPTURED {out_png}')
    finally:
        if game.proc and game.proc.poll() is None:
            game.proc.terminate()

    if not LOG_FILE.exists():
        print('NO_LOG_FILE')
        return 1

    text = LOG_FILE.read_text(encoding='latin-1', errors='replace')
    asserts = Counter()
    slic_errs = []
    player_cities = defaultdict(set)
    turn_events = 0
    for line in text.splitlines():
        if 'Assert' in line or 'ASSERT' in line:
            # Normalize line prefix
            m = re.search(r'([A-Za-z0-9_.]+\.cpp[@:]\s*\d+.*)', line)
            asserts[m.group(1)[:120] if m else line.strip()[:120]] += 1
        if any(k in line.lower() for k in ['slic error', 'not found in string', 'syntax error', 'different types', 'not a member']):
            slic_errs.append(line.strip())
        m = re.search(r'MapAnalysis::BeginTurn: player (\d+) city ([^\s]+)', line)
        if m:
            p = int(m.group(1))
            player_cities[p].add(m.group(2))
            turn_events += 1

    magic_events = sum(1 for ln in text.splitlines() if any(k in ln for k in ('MomMsgSpellbook', 'MomSpellCast', 'MomMagic', 'MomAbyss')))
    print(f'LOG_BYTES={len(text)} TURNS_ADVANCED={text.count("Player[1]::BeginTurn: running")} BEGIN_TURN_CITY_LINES={turn_events} MAGIC_SLIC_EVENTS={magic_events}')
    print(f'SLIC_ERRORS={len(slic_errs)}')
    for e in slic_errs[:10]:
        print('  SLIC:', e)
    print(f'ASSERTS_DISTINCT={len(asserts)} TOTAL={sum(asserts.values())}')
    for a, cnt in asserts.most_common(10):
        print(f'  [{cnt}x] {a}')
    print('PLAYER_CITIES_OBSERVED:')
    for p in sorted(player_cities):
        print(f'  Player {p}: {len(player_cities[p])} cities -> {sorted(player_cities[p])}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

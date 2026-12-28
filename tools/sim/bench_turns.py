"""Measure headless CTP2 turn throughput (turns/sec & KB/turn) to isolate bottlenecks.

Default run_sim.py sleeps 0.8s per TurnButton press (hard ceiling 1.25 t/s).
This standalone probe sweeps poll interval and DebugSlicEvents without touching
Scenarios/mom data files, restoring userprofile.txt on exit.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

ROOT = Path(r"H:\Program Files(x86)\Activision\Call To Power 2")
UIWALK_DIR = ROOT / "Scenarios" / "mom" / "tools" / "uiwalk"
sys.path.insert(0, str(UIWALK_DIR))
import uiwalk  # noqa: E402
import run_sim  # noqa: E402
import human_driver  # noqa: E402


def _patch_profile_bench(civ_idx: int, slic_events: bool) -> str | None:
    p = run_sim.USERPROFILE_PATH
    if not p.exists():
        return None
    orig = p.read_text(encoding="latin-1", errors="replace")
    updates = {
        "NumPlayers": "6",
        "Difficulty": "2",
        "CivIndex": str(civ_idx),
        "DebugSlicEvents": "Yes" if slic_events else "No",
        "AutoSave": "No",
        "WaterAnim": "No",
        "UnitAnim": "No",
        "GoodAnim": "No",
        "TradeAnim": "No",
        "LibraryAnim": "No",
        "EnemyMoves": "No",
        "AutoCenter": "No",
        "ShowZoomedCombat": "No",
        "ZoomedCombatAlways": "No",
        "AutoOpenCityWindow": "No",
        "EndTurnSound": "No",
        "EndTurnWithEmptyBuildQueues": "Yes",
        "UnitSpeed": "10",
        "BattleSpeed": "10",
        "MoveHoldTime": "0",
    }
    lines = []
    seen = set()
    for ln in orig.splitlines():
        key = ln.split("=", 1)[0].strip() if "=" in ln else None
        if key in updates:
            lines.append(f"{key}={updates[key]}")
            seen.add(key)
        else:
            lines.append(ln)
    for key, val in updates.items():
        if key not in seen:
            lines.append(f"{key}={val}")
    p.write_text("\r\n".join(lines) + "\r\n", encoding="latin-1")
    return orig


def main() -> int:
    ap = argparse.ArgumentParser(description="Benchmark headless CTP2 turns/sec")
    ap.add_argument("--civ", choices=list(run_sim.CIV_INDEX.keys()), default="life")
    ap.add_argument("--turns", type=int, default=40)
    ap.add_argument("--poll-sleep", type=float, default=0.05)
    ap.add_argument("--exe", type=str, default="ctp2-log.exe")
    ap.add_argument("--no-slic-events", action="store_true")
    ap.add_argument("--snap-file", type=str, default="", help="Enable MOM_SNAP JSONL emitter path")
    ap.add_argument("--snap-interval", type=int, default=25, help="MOM_SNAP_INTERVAL (turns)")
    ap.add_argument("--fast-ai-slice", action="store_true", help="Temporarily set Const.txt AI_MAX/TOTAL_TIME_SLICE to 50/500ms for stress tests")
    ap.add_argument("--headless", action="store_true", help="Set MOM_HEADLESS=1 to skip tiledmap/background draw")
    ap.add_argument("--driver", choices=["none", "heuristic", "jev"], default="heuristic", help="Drive human slot p1 via heuristic rules or JEV ranking")
    ap.add_argument("--jev-weights", type=str, default="", help="Optional JSON weights file for --driver jev")
    ap.add_argument("--advisor", choices=["none", "openrouter"], default="none", help="Optional rare junction advisor")
    ap.add_argument("--max-wait", type=int, default=180)
    args = ap.parse_args()

    os.environ["UIWALK_EXE"] = args.exe
    os.environ["UIWALK_ALLOW_SIZE_MISMATCH"] = "1"
    if args.headless:
        os.environ["MOM_HEADLESS"] = "1"
    snap_path = Path(args.snap_file) if args.snap_file else None
    if snap_path:
        if snap_path.exists():
            snap_path.unlink()
        os.environ["MOM_SNAP_FILE"] = str(snap_path.resolve())
        os.environ["MOM_SNAP_INTERVAL"] = str(args.snap_interval)
    uiwalk.NO_HOOK = True
    for lf in run_sim._log_files():
        try:
            lf.unlink()
        except OSError:
            pass

    orig = _patch_profile_bench(run_sim.CIV_INDEX[args.civ], not args.no_slic_events)
    const_path = ROOT / "Scenarios" / "mom" / "scen0000" / "default" / "gamedata" / "Const.txt"
    orig_const = None
    if args.fast_ai_slice and const_path.exists():
        import re
        orig_const = const_path.read_text(encoding="latin-1")
        patched = re.sub(r"(AI_MAX_TIME_SLICE\s+)\d+", r"\g<1>50", orig_const)
        patched = re.sub(r"(AI_TOTAL_TIME_SLICE\s+)\d+", r"\g<1>500", patched)
        const_path.write_text(patched, encoding="latin-1")
    game = uiwalk.Game()
    t0 = time.monotonic()
    turns_seen = 0
    try:
        game.launch(None, [])
        inp = uiwalk.PostInput(game)
        run_sim.start_new_game_for_civ(game, inp, args.civ)
        hwnd = game.get_hwnd()
        scanner = run_sim._LogTailScanner()
        t_turns = time.monotonic()
        last_turn_t = t_turns
        modal_sweep = (
            "press:SciAdvanceScreen.Background.BackButton",
            "press:SciAdvanceScreen.Background.CancelButton",
            "press:BattleViewWindow.ExitButton",
            "press:ModalWindow.ModalResponseButton",
            "press:DipWizard.ViewButtons.RejectButton",
            "press:BuildEditorWindow.NormalModeButtons.CloseButton",
        )
        sweep_idx = 0
        last_sweep_t = t_turns
        last_enter_t = t_turns
        human_defeated = False
        driver = human_driver.HumanDriver(
            mode=args.driver,
            hwnd=hwnd,
            inp=inp,
            inject_fn=uiwalk.inject_trigger,
            weights_path=Path(args.jev_weights) if args.jev_weights else None,
            advisor=args.advisor,
        )
        while time.monotonic() - t_turns < args.max_wait:
            now = time.monotonic()
            if game.proc.poll() is not None:
                print(f"EXIT_EARLY rc={game.proc.returncode}", flush=True)
                break
            # Rate-limit modal sweep (1 Hz) and enter (0.2 Hz): spamming at
            # 1/poll_sleep Hz floods the message queue during multi-turn snap gaps.
            if now - last_turn_t > 2.5 and now - last_sweep_t >= 1.0:
                uiwalk.inject_trigger(hwnd, modal_sweep[sweep_idx % len(modal_sweep)])
                sweep_idx += 1
                last_sweep_t = now
            if now - last_turn_t > 8.0 and now - last_enter_t >= 5.0:
                inp.hotkey(["enter"])
                last_enter_t = now
            uiwalk.inject_trigger(hwnd, "press:ControlPanelWindow.ControlPanel.TurnButton")
            time.sleep(args.poll_sleep)
            new_turns = turns_seen
            if snap_path and snap_path.exists():
                import json
                try:
                    for ln in snap_path.read_text(encoding="utf-8", errors="replace").splitlines():
                        if ln.startswith("{"):
                            obj = json.loads(ln)
                            t_val = int(obj.get("t", 0))
                            if obj.get("p") == 1:
                                if t_val > new_turns:
                                    new_turns = t_val
                                if t_val >= 2 and int(obj.get("cities", 1)) == 0:
                                    human_defeated = True
                except Exception:
                    pass
            else:
                new_turns, _ = scanner.poll()
            if new_turns > turns_seen:
                turns_seen = new_turns
                last_turn_t = time.monotonic()
                act = driver.step(turns_seen, snap_path)
                print(f"  [progress] t={turns_seen}/{args.turns} elapsed={last_turn_t - t_turns:.1f}s act={act}", flush=True)
            if human_defeated:
                print(f"HUMAN_DEFEATED at turn {turns_seen} (observer p1 lost last city -> Game Over)", flush=True)
                break
            if turns_seen >= args.turns:
                break
            stall_limit = max(300.0, args.snap_interval * 12.0)
            if time.monotonic() - last_turn_t > stall_limit:
                print(f"STALLED at turn {turns_seen}", flush=True)
                break
        elapsed = (last_turn_t if human_defeated else time.monotonic()) - t_turns
        total_bytes = run_sim._total_log_size()
        tps = turns_seen / max(0.001, elapsed)
        kb_pt = (total_bytes / 1024) / max(1, turns_seen)
        print(
            f"BENCH exe={args.exe} civ={args.civ} poll={args.poll_sleep}s "
            f"slic_events={not args.no_slic_events} turns={turns_seen}/{args.turns} "
            f"elapsed={elapsed:.2f}s rate={tps:.2f} t/s log={total_bytes/(1024*1024):.2f}MB "
            f"({kb_pt:.1f} KB/turn)"
        )
    finally:
        if game.proc and game.proc.poll() is None:
            game.proc.terminate()
        if orig is not None:
            run_sim.USERPROFILE_PATH.write_text(orig, encoding="latin-1")
        if orig_const is not None:
            const_path.write_text(orig_const, encoding="latin-1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

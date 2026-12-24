#!/usr/bin/env python3
"""Playwright-style deterministic UC-013 headless gameplay journey runner.

Drives:
  UC-A: Minimal New Game (Main Menu -> Scenario -> MoM -> Start -> Turn 1)
  UC-B: Found starting city ('b') + queue Peasants & Spearmen
  UC-C: Queue a building (BuildingsButton -> BuildingList[0] -> AddButton)
  UC-D: Advance turns via TurnButton (<3s/turn) + modal sweep, explore & found 2nd city,
        and assert non-zero pixel deltas between consecutive visual checkpoints.

Usage:
  python journey_runner.py [--turns 40] [--settle2-turn 16] [--turn-wait-ms 2000]
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import sys

import cv2
import numpy as np

UIWALK_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = UIWALK_DIR.parents[3]
LOG_PATH = REPO_ROOT / "ctp2_program" / "ctp" / "logs" / "civ3log000.txt"
RUNS_DIR = UIWALK_DIR / "runs"

MODAL_SWEEP = [
    {"do": "press", "path": "SciAdvanceScreen.Background.BackButton"},
    {"do": "press", "path": "BattleViewWindow.ExitButton"},
    {"do": "press", "path": "ModalWindow.ModalResponseButton"},
]

CIV_INDEX = {
    "chaos": 0,
    "death": 1,
    "life": 2,
    "nature": 3,
    "sorcery": 4,
}


def build_steps(turns: int, settle2_turn: int, turn_wait_ms: int, civ: str = "default") -> list[dict]:
    steps: list[dict] = [
        {"do": "wait", "ms": 6000},
        {"do": "key", "keys": "esc"},
        {"do": "wait", "ms": 1000},
        {"do": "key", "keys": "esc"},
        {"do": "wait_stable", "ms": 15000},
        {"do": "shot", "name": "ucA_01_main_menu"},
        {"do": "press", "path": "InitPlayWindow.NewGameButton"},
        {"do": "wait_stable", "ms": 10000},
        {"do": "press", "path": "SPNewGameWindow.ScenarioButton"},
        {"do": "wait_stable", "ms": 10000},
        {"do": "select", "path": "ScenarioWindow.AvailableListBox", "pack": "mom"},
        {"do": "wait", "ms": 1000},
        {"do": "press", "path": "ScenarioWindow.LoadButton"},
        {"do": "wait_stable", "ms": 10000},
        {"do": "select", "path": "ScenarioWindow.AvailableListBox", "index": 0},
        {"do": "wait", "ms": 1000},
        {"do": "press", "path": "ScenarioWindow.LoadButton"},
        {"do": "wait_stable", "ms": 15000},
    ]
    if civ != "default":
        steps.extend([
            {"do": "press", "path": "SPNewGameWindow.TribeButton"},
            {"do": "wait_stable", "ms": 5000},
            {"do": "select", "path": "SPNewGameTribeScreen.CivBox", "index": CIV_INDEX[civ]},
            {"do": "wait", "ms": 500},
            {"do": "key", "keys": "esc"},
            {"do": "wait_stable", "ms": 5000},
        ])
    steps.extend([
        {"do": "press", "path": "SPNewGameWindow.StartButton"},
        {"do": "wait", "ms": 15000},
        {"do": "wait_stable", "ms": 60000},
        {"do": "shot", "name": "ucA_02_turn1"},
        # UC-B: Found starting city & queue Spearmen (idx 0, garrison-first) + Peasants (idx 2)
        {"do": "key", "keys": "b"},
        {"do": "wait_stable", "ms": 10000},
        {"do": "select", "path": "BuildEditorWindow.ItemsBox.UnitsList", "index": 0},
        {"do": "press", "path": "BuildEditorWindow.ItemsBox.AddButton"},
        {"do": "wait", "ms": 400},
        {"do": "select", "path": "BuildEditorWindow.ItemsBox.UnitsList", "index": 2},
        {"do": "press", "path": "BuildEditorWindow.ItemsBox.AddButton"},
        {"do": "wait", "ms": 400},
        # UC-C: Switch to Buildings tab and queue BuildingList[0]
        {"do": "press", "path": "BuildEditorWindow.ItemsBox.BuildingsButton"},
        {"do": "wait", "ms": 500},
        {"do": "select", "path": "BuildEditorWindow.ItemsBox.BuildingList", "index": 0},
        {"do": "press", "path": "BuildEditorWindow.ItemsBox.AddButton"},
        {"do": "wait_stable", "ms": 3000},
        {"do": "shot", "name": "ucBC_03_city1_unit_building_queued"},
        {"do": "press", "path": "BuildEditorWindow.NormalModeButtons.CloseButton"},
        {"do": "wait_stable", "ms": 4000},
    ])

    checkpoints = {1, 5, 10, 20, 30, turns}
    for turn in range(1, turns + 1):
        if turn == 6:
            steps.extend([
                {"do": "key", "keys": "o"},
                {"do": "wait", "ms": 300},
                {"do": "key", "keys": "i"},
                {"do": "wait", "ms": 300},
            ])

        if turn == 15:
            steps.extend([
                {"do": "key", "keys": "j"},
                {"do": "wait", "ms": 800},
                {"do": "key", "keys": "2"},
                {"do": "wait", "ms": 800},
                {"do": "shot", "name": "ucD_magic"},
                {"do": "key", "keys": "2"},
                {"do": "wait", "ms": 500},
                {"do": "key", "keys": "esc"},
                {"do": "wait", "ms": 400},
                {"do": "key", "keys": "esc"},
                {"do": "wait", "ms": 400},
            ])

        if settle2_turn > 0 and turn in (8, 9, 10, 11):
            steps.extend([
                {"do": "key", "keys": "o"},
                {"do": "wait", "ms": 300},
                {"do": "key", "keys": "6"},
                {"do": "wait", "ms": 400},
            ])

        if settle2_turn > 0 and turn == settle2_turn:
            steps.extend([
                {"do": "key", "keys": "o"},
                {"do": "wait", "ms": 400},
                {"do": "key", "keys": "b"},
                {"do": "wait", "ms": 1500},
                {"do": "select", "path": "BuildEditorWindow.ItemsBox.UnitsList", "index": 0},
                {"do": "press", "path": "BuildEditorWindow.ItemsBox.AddButton"},
                {"do": "press", "path": "BuildEditorWindow.NormalModeButtons.CloseButton"},
                {"do": "wait", "ms": 1000},
                {"do": "shot", "name": f"ucD_settle2_t{turn}"},
            ])

        steps.append({"do": "press", "path": "ControlPanelWindow.ControlPanel.TurnButton"})
        steps.append({"do": "wait", "ms": turn_wait_ms})
        steps.extend(MODAL_SWEEP)
        if turn % 10 == 0:
            steps.append({"do": "press", "path": "DipWizard.ViewButtons.RejectButton"})
        if turn in checkpoints:
            steps.append({"do": "shot", "name": f"ucD_turn_{turn:02d}"})

    return steps


def verify_visual_diffs(run_dir: pathlib.Path) -> tuple[bool, list[dict]]:
    pngs = sorted(run_dir.glob("*.png"))
    diffs = []
    ok = True
    prev_img = None
    prev_name = None
    for p in pngs:
        img = cv2.imread(str(p))
        if img is None:
            ok = False
            diffs.append({"pair": f"{prev_name}->{p.name}", "changed_px": -1})
            continue
        if prev_img is not None:
            changed = int(np.count_nonzero(np.any(img != prev_img, axis=2)))
            diffs.append({"pair": f"{prev_name}->{p.name}", "changed_px": changed})
            if changed == 0:
                ok = False
        prev_img = img
        prev_name = p.name
    # Fail closed if the Turn-globe / top-right Gold+Prod HUD stayed frozen (both turn_01->last and turn_30->last)
    turn_shots = [p for p in pngs if "ucD_turn_" in p.name]
    if len(turn_shots) >= 2:
        t0 = cv2.imread(str(turn_shots[0]))
        tN = cv2.imread(str(turn_shots[-1]))
        if t0 is not None and tN is not None and t0.shape == tN.shape:
            h, w, _ = t0.shape
            hud_diff = int(np.count_nonzero(np.any(t0[:32, int(w * 0.65):] != tN[:32, int(w * 0.65):], axis=2)))
            diffs.append({"pair": f"HUD:{turn_shots[0].name}->{turn_shots[-1].name}", "changed_px": hud_diff})
            if hud_diff == 0:
                ok = False
        if len(turn_shots) >= 3:
            t_prev = cv2.imread(str(turn_shots[-2]))
            if t_prev is not None and tN is not None and t_prev.shape == tN.shape:
                h, w, _ = tN.shape
                late_hud = int(np.count_nonzero(np.any(t_prev[:32, int(w * 0.65):] != tN[:32, int(w * 0.65):], axis=2)))
                diffs.append({"pair": f"HUD:{turn_shots[-2].name}->{turn_shots[-1].name}", "changed_px": late_hud})
                if late_hud == 0:
                    ok = False
    return ok, diffs


def check_log() -> dict[str, int]:
    if not LOG_PATH.exists():
        return {"missing_log": 1}
    text = LOG_PATH.read_text(encoding="latin-1", errors="replace")
    return {
        "exceptions": text.count("Exception:"),
        "assertions": text.count("Assertion failed:"),
        "slic_errors": text.count("Slic Error"),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--turns", type=int, default=40)
    ap.add_argument("--settle2-turn", type=int, default=12)
    ap.add_argument("--turn-wait-ms", type=int, default=2000)
    ap.add_argument("--civ", choices=["default", *CIV_INDEX.keys()], default="default")
    ap.add_argument("--release", action="store_true", help="Run ctp2.exe instead of ctp2-dbg.exe")
    ap.add_argument("--source-root", default=r"H:\Games\civctp2-test-agg\ctp2_code\ctp")
    args = ap.parse_args()

    before_runs = set(RUNS_DIR.iterdir()) if RUNS_DIR.exists() else set()
    steps_path = UIWALK_DIR / "steps" / f"_tmp_uc013_{args.civ}.json"
    steps_path.write_text(
        json.dumps(build_steps(args.turns, args.settle2_turn, args.turn_wait_ms, args.civ), indent=2),
        encoding="utf-8",
    )

    env = os.environ.copy()
    env["UIWALK_LAUNCHER"] = "1"
    env["UIWALK_SOURCE_ROOT"] = args.source_root
    env["UIWALK_ALLOW_SIZE_MISMATCH"] = "1"

    cmd = [
        sys.executable,
        str(UIWALK_DIR / "uiwalk.py"),
        "--run",
        f"steps/{steps_path.name}",
        "--save",
        "none",
        "--marker",
        "none",
    ]
    if not args.release:
        cmd.append("--use-debug-exe")
    rc = subprocess.call(cmd, cwd=str(UIWALK_DIR), env=env)
    after_runs = set(RUNS_DIR.iterdir()) if RUNS_DIR.exists() else set()
    new_runs = sorted(after_runs - before_runs, key=lambda p: p.stat().st_mtime)
    run_dir = new_runs[-1] if new_runs else None

    diff_ok, diffs = verify_visual_diffs(run_dir) if run_dir else (False, [])
    counts = check_log()
    print(f"RUN_DIR={run_dir}")
    print(f"VISUAL_DIFF_OK={diff_ok} DIFFS={json.dumps(diffs)}")
    print(f"JOURNEY_EXIT={rc} LOG_COUNTS={counts}")
    log_ok = counts.get("missing_log", 0) == 0 and counts.get("slic_errors", 0) == 0 and counts.get("exceptions", 0) == 0
    passed = rc == 0 and diff_ok and log_ok

    results_dir = UIWALK_DIR / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "civ": args.civ,
        "turns": args.turns,
        "release": args.release,
        "run_dir": str(run_dir) if run_dir else None,
        "journey_exit": rc,
        "visual_diff_ok": diff_ok,
        "diffs": diffs,
        "log_counts": counts,
        "passed": passed,
    }
    (results_dir / f"journey_{args.civ}.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    summary_path = results_dir / "summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}
    summary[args.civ] = record
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    if not passed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

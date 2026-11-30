"""| Stage | Mechanism | Tag | Refs |
|---|---|---|---|
| PREPARE | Check isolated 800x600 profile and feature executable | [mandatory] | UIW-RUN-001 |
| RANDOMIZE | Sample two safe main-menu buttons and expand into real UIWalk actions | [mandatory] | UIW-RUN-002 |
| LAUNCH | Run the actual CTP2 debug executable once through UIWalk | [mandatory] | UIW-RUN-001..006 |
| ASSERT | Verify game log state transitions, order coordinates, screenshots, and cleanup | [mandatory] | UIW-RUN-002..006, AE-REQ-007 |

R1: When the test starts, the system shall verify the isolated profile is
windowed at 800x600.
R2: When the game launches, the system shall verify the feature binary path
and Auto-Explore marker.
R3: When the menu test runs, the system shall process two sampled button
callbacks.
R4: When a sampled button callback completes, the system shall capture its
resulting screen.
R5: When the MoM scene loads, the system shall record its scenario data path.
R6: When the starting Peasant settles, the system shall record city creation.
R7: When the player queues Spearmen, the system shall record the queued unit.
R8: When the MoM scenario initializes, the system shall create two starting
Peasants for the player.
R9: When keypad 6 is sent to the selected army, the system shall record an
ORDER_MOVE entry for that army.
R10: When i is sent to that army after it moves, the system shall record
ORDER_AUTO_EXPLORE for the same army at a different position.
R11: When the journey ends, the system shall close the game process.
R12: When the game process closes, the system shall restore the overlay and
preserve screenshots and logs.
R13: When Auto-Explore is active through two owner turns, the system shall
execute the same army order through both owner turns and advance its position
without a new player input.

CLOSED: Input-dispatch mocks do not satisfy this runtime test.
Preconditions: Windows, the installed isolated test root, Python UIWalk
dependencies, and a built feature executable are available.
Failure modes: missing runtime prerequisites, failed game transitions, absent
engine state evidence, stale screenshots, assertion dialogs, or leaked game
processes fail the test.
"""

from __future__ import annotations

import json
import os
import random
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
UIWALK_DIR = REPO_ROOT / "tools" / "uiwalk"
STEP_DIR = UIWALK_DIR / "steps"
TEMPLATE_PATH = STEP_DIR / "mom_gameplay_regression_800x600.json"
SOURCE_ROOT = Path(os.environ.get(
    "UIWALK_SOURCE_ROOT",
    r"H:\Games\civctp2-issue471\ctp2_code\ctp",
))
INSTALL_ROOT = Path(os.environ.get(
    "UIWALK_INSTALL_ROOT",
    r"H:\Program Files(x86)\Activision\Call To Power 2\.tmp\uiwalk-auto-explore-800x600",
))
MENU_BUTTONS = (
    "InitPlayWindow.OptionsButton",
    "InitPlayWindow.LoadGameButton",
    "InitPlayWindow.NewGameButton",
)
RANDOM_SEED = 471
RUN_TIMEOUT_SECONDS = 900


def expand_menu_sample(steps: list[dict]) -> tuple[list[dict], list[str]]:
    """Replace the menu-sample marker with two real CTP2 button actions.

    Preconditions: the steps contain one sample marker with count two.
    Called by: ``UIWalkGameplayTests.test_ordered_gameplay_journey``.
    Depends on: UIWalk's actual ``press`` and ``key`` step handling.
    Failure modes: missing or duplicate marker, unsupported menu action.

    Args:
        steps: Ordered UIWalk JSON steps.

    Returns:
        tuple[list[dict], list[str]]: Expanded steps and sampled LDL paths.
    """
    markers = [i for i, step in enumerate(steps)
               if step.get("test") == "sample_two_main_menu_buttons"]
    if len(markers) != 1 or steps[markers[0]].get("count") != 2:
        raise AssertionError("journey must contain exactly one two-button sample marker")

    selected = random.Random(RANDOM_SEED).sample(MENU_BUTTONS, 2)
    expanded = []
    for step in steps:
        if step.get("test") != "sample_two_main_menu_buttons":
            expanded.append(step)
            continue
        for index, path in enumerate(selected, start=1):
            name = path.rsplit(".", 1)[1]
            expanded.extend([
                {"do": "press", "path": path},
                {"do": "wait_stable", "ms": 5000},
                {"do": "shot", "name": f"02_menu_button_{index}_{name}"},
                {"do": "key", "keys": "esc"},
                {"do": "wait_stable", "ms": 3000},
            ])
    return expanded, selected


def game_process_ids() -> list[str]:
    """Return PIDs of live CTP2 processes for ownership-safe cleanup checks.

    Preconditions: Windows PowerShell and CIM process enumeration are available.
    Called by: the gameplay test before and after the UIWalk subprocess.
    Depends on: ``Get-CimInstance Win32_Process``.
    Failure modes: process enumeration errors fail the test.

    Returns:
        list[str]: Process IDs for CTP2 executables.
    """
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command",
         "Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^ctp2' } | "
         "ForEach-Object { $_.ProcessId }"],
        check=True, capture_output=True, text=True, timeout=15,
    )
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def newest_engine_log() -> Path:
    """Resolve the newest isolated-install engine log.

    Preconditions: the UIWalk game has launched and created its logs directory.
    Called by: the gameplay test's state assertions.
    Depends on: CTP2 rotating civ3log text output.
    Failure modes: missing logs directory or no log files raises AssertionError.

    Returns:
        Path: Most recently modified civ3log file.
    """
    logs = INSTALL_ROOT / "ctp2_program" / "ctp" / "logs"
    candidates = list(logs.glob("civ3log*.txt"))
    if not candidates:
        raise AssertionError(f"no engine logs found under {logs}")
    return max(candidates, key=lambda path: path.stat().st_mtime)


class UIWalkGameplayTests(unittest.TestCase):
    """Exercise the ordered MoM journey in the actual CTP2 process."""

    def test_ordered_gameplay_journey(self):
        """Assert real menu, MoM, city queue, movement, and two-turn Auto-Explore.

        Preconditions: the source executable contains ORDER_AUTO_EXPLORE and
        the isolated game profile is 800x600 windowed.
        Called by: ``python -m unittest discover -s tools/uiwalk/tests``.
        Depends on: UIWalk, the compiled feature executable, and engine logs.
        Failure modes: any missing observable game transition fails this test.

        Returns:
            None.
        """
        self.assertTrue((SOURCE_ROOT / "ctp2-dbg.exe").is_file(),
                        f"feature debug executable missing: {SOURCE_ROOT}")
        profile = (INSTALL_ROOT / "ctp2_program" / "ctp" / "userprofile.txt")
        self.assertTrue(profile.is_file(), f"isolated profile missing: {profile}")
        profile_text = profile.read_text(encoding="utf-8", errors="replace")
        for setting in ("ScreenResWidth=800", "ScreenResHeight=600", "WindowedMode=Yes"):
            self.assertIn(setting, profile_text, f"isolated profile lacks {setting}")
        self.assertFalse(game_process_ids(), "close the existing CTP2 process before the test")

        steps = json.loads(TEMPLATE_PATH.read_text(encoding="utf-8"))
        steps, selected_buttons = expand_menu_sample(steps)
        plan_path = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", suffix=".json",
                prefix="_tmp_live_gameplay_", dir=STEP_DIR, delete=False,
            ) as plan:
                json.dump(steps, plan, indent=2)
                plan_path = Path(plan.name)

            env = os.environ.copy()
            env.update({
                "UIWALK_INSTALL_ROOT": str(INSTALL_ROOT),
                "UIWALK_SOURCE_ROOT": str(SOURCE_ROOT),
                "UIWALK_LAUNCHER": "1",
            })
            command = [
                sys.executable, "-u", str(UIWALK_DIR / "uiwalk.py"),
                "--run", str(plan_path), "--save", "none",
                "--marker", "ORDER_AUTO_EXPLORE", "--use-debug-exe",
            ]
            run = subprocess.run(
                command, cwd=UIWALK_DIR, env=env, capture_output=True,
                text=True, timeout=RUN_TIMEOUT_SECONDS,
            )
        finally:
            if plan_path is not None:
                plan_path.unlink(missing_ok=True)

        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-3000:])
        launcher_log = (UIWALK_DIR / "runs" / "engine_stdout.log").read_text(
            encoding="utf-8", errors="replace")
        self.assertIn("Launch mode : debug-preferred", launcher_log)
        self.assertIn(f"Executable : {INSTALL_ROOT / 'ctp2_program' / 'ctp' / 'ctp2-dbg.exe'}",
                      launcher_log)
        self.assertIn(f"Source exe  : {SOURCE_ROOT / 'ctp2-dbg.exe'}", launcher_log)
        self.assertIn("Overlay mode: restored original installed runtime files", launcher_log)
        self.assertIn("windowed 800x600", run.stdout)

        log = newest_engine_log().read_text(encoding="utf-8", errors="replace")
        for path in selected_buttons:
            self.assertIn(f"SLIC: control {path} used", log)
        self.assertIn(r"scenarios\mom\scen0000\default\gamedata\civilisation.txt".lower(),
                      log.lower())
        self.assertIn("Executing order ORDER_SETTLE", log)
        self.assertIn("is buildig a unit: Spearmen", log)
        starting_peasants = re.findall(
            r"Creating unit: id: 0x[0-9a-f]+, type: 81, owner: 1", log, re.IGNORECASE)
        self.assertGreaterEqual(len(starting_peasants), 2,
                                "MoM did not create two player Peasants for the move step")

        movement_orders = list(re.finditer(
            r"Army (0x[0-9a-f]+) Executing order ORDER_MOVE_TO @ \((\d+),(\d+)\)", log,
            re.IGNORECASE,
        ))
        explore_orders = list(re.finditer(
            r"Army (0x[0-9a-f]+) Executing order ORDER_AUTO_EXPLORE @ \((\d+),(\d+)\)", log,
            re.IGNORECASE,
        ))
        moved_armies = {
            move.group(1).lower()
            for move in movement_orders
            if any(
                explore.group(1).lower() == move.group(1).lower()
                and (explore.group(2), explore.group(3)) != (move.group(2), move.group(3))
                and explore.start() > move.start()
                for explore in explore_orders
            )
        }
        self.assertTrue(moved_armies, "no same-army move-to-Auto-Explore position change in engine log")

        turn_explores = re.findall(
            r"Army (0x[0-9a-f]+) Executing order ORDER_AUTO_EXPLORE @ "
            r"\((\d+),(\d+)\), turn=(\d+)", log, re.IGNORECASE,
        )
        resumed_army = next((army for army in {row[0].lower() for row in turn_explores}
                             if len({row[3] for row in turn_explores
                                     if row[0].lower() == army}) >= 3
                             and len({(row[1], row[2]) for row in turn_explores
                                      if row[0].lower() == army}) >= 3), None)
        self.assertIsNotNone(
            resumed_army,
            "Auto-Explore did not execute for the same army at a new position "
            "across two owner turns",
        )

        artifact_line = next((line for line in run.stdout.splitlines()
                              if "artifacts in " in line), None)
        self.assertIsNotNone(artifact_line, "UIWalk did not report its screenshot directory")
        run_dir = Path(artifact_line.split("artifacts in ", 1)[1].strip())
        for index, path in enumerate(selected_buttons, start=1):
            suffix = f"menu_button_{index}_{path.rsplit('.', 1)[1]}.png"
            images = list(run_dir.glob(f"*{suffix}"))
            self.assertTrue(
                len(images) == 1 and images[0].stat().st_size > 1000,
                f"sampled menu-button screen missing or ambiguous: {suffix}",
            )
        for suffix in (
            "01_main_menu.png", "03_mom_first_turn.png", "04_city_founded.png",
            "05_unit_added_to_queue.png", "06_remaining_peasant_after_settle.png",
            "07_unit_selected_before_move.png", "08_unit_after_move.png",
            "09_auto_explore_issued.png",
            "10_auto_explore_after_owner_turn_1.png",
            "11_auto_explore_after_owner_turn_2.png",
        ):
            images = list(run_dir.glob(f"*{suffix}"))
            self.assertTrue(
                len(images) == 1 and images[0].stat().st_size > 1000,
                f"runtime screenshot missing or ambiguous: {suffix}",
            )

        self.assertFalse(game_process_ids(), "UIWalk left a CTP2 process running")


if __name__ == "__main__":
    unittest.main()

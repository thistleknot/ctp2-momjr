"""| Stage | Mechanism | Tag | Refs |
|---|---|---|---|
| PREFLIGHT | Check the isolated candidate binary and 800x600 profile | [mandatory] | SLIC-UI-001 |
| DRIVE | Run MoM UIWalk against the real CTP2 window using mouse and keyboard | [mandatory] | SLIC-UI-001..004 |
| ASSERT | Compare click/key destination captures and confirm cleanup | [mandatory] | SLIC-UI-002..004 |

R1: When the test starts, the system shall require an isolated windowed 800x600 profile and the candidate debug executable.
R2: When the Life spell list is open, clicking response 3 shall display the Guardian Spirit detail page.
R3: When the same list is reopened, pressing 3 shall display a detail page visually equivalent to the click destination.
R4: When the detail page is open, pressing 0 shall return to the spellbook hub.
R5: When the detail page is open, pressing 1 shall invoke the separate spell confirmation action and dismiss the detail page.
R6: When the run ends, the real CTP2 process shall be closed and the binary overlay restored.

CLOSED: Mocked dispatch and direct `message:` injection do not prove runtime UI behavior.
Preconditions: Windows, UIWalk dependencies, the candidate `ctp2-dbg.exe`, and the isolated 800x600 installation are available.
Failure modes: wrong executable, wrong client size, absent screens, click/key destination mismatch, launcher failure, or leaked process.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

import cv2
import numpy as np
from tools.uiwalk.tests.test_uiwalk_gameplay import game_process_ids


REPO_ROOT = Path(__file__).resolve().parents[3]
UIWALK_DIR = REPO_ROOT / "tools" / "uiwalk"
STEP_FILE = UIWALK_DIR / "steps" / "slic_numeric_spell_flow_800x600.json"
SOURCE_ROOT = Path(os.environ.get(
    "UIWALK_SOURCE_ROOT",
    r"H:\Program Files(x86)\Activision\Call To Power 2\ctp2_program\ctp",
))
INSTALL_ROOT = Path(os.environ.get(
    "UIWALK_INSTALL_ROOT",
    r"H:\Program Files(x86)\Activision\Call To Power 2\.tmp\uiwalk-auto-explore-800x600",
))
RUN_TIMEOUT_SECONDS = 900
DETAIL_CLICK = "05_guardian_detail_from_click.png"
DETAIL_KEY = "07_guardian_detail_from_key.png"
HUB_INITIAL = "03_spellbook_hub_j.png"
HUB_CANCEL = "06_spell_cancel_destination.png"
DETAIL_CONFIRM = "08_spell_confirmed.png"


def artifact_directory(output: str) -> Path:
    """Resolve the evidence folder reported by a completed UIWalk run.

    Preconditions: UIWalk printed its artifact directory.
    Called by: the live SLIC navigation test after the game exits.
    Depends on: UIWalk's stable ``artifacts in`` console receipt.
    Failure modes: a missing or malformed receipt raises AssertionError.

    Args:
        output: Captured UIWalk stdout.

    Returns:
        Path: The run directory containing screenshots and report.json.
    """
    matches = re.findall(r"artifacts in (.+)", output)
    if len(matches) != 1:
        raise AssertionError("UIWalk did not report exactly one artifact directory")
    directory = Path(matches[0].strip())
    if not directory.is_dir():
        raise AssertionError(f"UIWalk artifact directory does not exist: {directory}")
    return directory


def screenshot(run_dir: Path, suffix: str) -> np.ndarray:
    """Load one captured frame and require the agreed 800x600 client size.

    Preconditions: UIWalk wrote exactly one PNG ending in the requested suffix.
    Called by: response-transition image assertions below.
    Depends on: OpenCV PNG decoding and real-window screenshots.
    Failure modes: absent, undecodable, or wrong-size frames fail the test.

    Args:
        run_dir: Directory containing the UIWalk run artifacts.
        suffix: Stable step name at the end of UIWalk's numbered filename.

    Returns:
        np.ndarray: BGR screenshot pixels.
    """
    matches = list(run_dir.glob(f"*_{suffix}"))
    if len(matches) != 1:
        raise AssertionError(f"expected one screenshot ending in {suffix}; found {len(matches)}")
    frame = cv2.imread(str(matches[0]), cv2.IMREAD_COLOR)
    if frame is None:
        raise AssertionError(f"screenshot is unreadable: {matches[0]}")
    if frame.shape[:2] != (600, 800):
        raise AssertionError(f"expected 800x600 client capture, got {frame.shape[1]}x{frame.shape[0]}")
    return frame


def matching_ratio(left: np.ndarray, right: np.ndarray) -> float:
    """Measure exact-pixel agreement in the stable SLIC dialog area.

    Preconditions: captures have identical dimensions and come from one game run.
    Called by: click/key and hub/cancel assertions.
    Depends on: OpenCV absolute image difference.
    Failure modes: mismatched capture dimensions raise AssertionError.

    Args:
        left: First BGR frame.
        right: Second BGR frame.

    Returns:
        float: Fraction of identical pixels in the upper-right dialog region.
    """
    if left.shape != right.shape:
        raise AssertionError(f"capture shape mismatch: {left.shape} != {right.shape}")
    # At the required 800x600 client size, the SLIC box is anchored upper-right.
    # Compare only the dialog so city/map rendering cannot hide a response mismatch.
    lhs = left[80:270, 360:750]
    rhs = right[80:270, 360:750]
    pixel_equal = np.all(lhs == rhs, axis=2)
    return float(np.count_nonzero(pixel_equal)) / pixel_equal.size


class UIWalkSlicNavigationTests(unittest.TestCase):
    """Verify numbered SLIC responses through a live 800x600 CTP2 window.

    Preconditions: the candidate executable, isolated installation, and UIWalk are available.
    Called by: Python unittest discovery or direct module execution.
    Depends on: the real CTP2 window and captured SLIC dialog states.
    Failure modes: wrong resolution, absent transitions, mismatched responses, or leaked process.
    """

    def test_numeric_spell_selection_matches_click_navigation(self):
        """Compare real click and key response transitions on the spell detail flow.

        Preconditions: the candidate binary and isolated 800x600 installation exist.
        Called by: ``python -m unittest tools.uiwalk.tests.test_uiwalk_slic_navigation``.
        Depends on: UIWalk's real CTP2 launcher, screenshot capture, and key/mouse posts.
        Failure modes: any required page transition, visual equivalence, or cleanup fails.

        Returns:
            None.
        """
        source_exe = SOURCE_ROOT / "ctp2-dbg.exe"
        self.assertTrue(source_exe.is_file(), f"candidate executable missing: {source_exe}")
        profile = INSTALL_ROOT / "ctp2_program" / "ctp" / "userprofile.txt"
        self.assertTrue(profile.is_file(), f"isolated profile missing: {profile}")
        profile_text = profile.read_text(encoding="utf-8", errors="replace")
        for setting in ("ScreenResWidth=800", "ScreenResHeight=600", "WindowedMode=Yes"):
            self.assertIn(setting, profile_text, f"isolated profile lacks {setting}")
        self.assertFalse(game_process_ids(), "close the existing CTP2 process before the test")

        env = os.environ.copy()
        env.update({
            "UIWALK_INSTALL_ROOT": str(INSTALL_ROOT),
            "UIWALK_SOURCE_ROOT": str(SOURCE_ROOT),
            "UIWALK_LAUNCHER": "1",
        })
        run = subprocess.run(
            [sys.executable, "-u", str(UIWALK_DIR / "uiwalk.py"),
             "--run", str(STEP_FILE), "--save", "none", "--marker", "none",
             "--use-debug-exe"],
            cwd=UIWALK_DIR, env=env, capture_output=True, text=True,
            timeout=RUN_TIMEOUT_SECONDS,
        )
        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-3000:])
        self.assertIn("windowed 800x600", run.stdout)
        launcher_log = (UIWALK_DIR / "runs" / "engine_stdout.log").read_text(
            encoding="utf-8", errors="replace")
        self.assertIn("Launch mode : debug-preferred", launcher_log)
        self.assertIn(f"Source exe  : {source_exe}", launcher_log)
        self.assertIn(f"Executable : {INSTALL_ROOT / 'ctp2_program' / 'ctp' / 'ctp2-dbg.exe'}",
                      launcher_log)
        self.assertIn("Overlay mode: restored original installed runtime files", launcher_log)

        run_dir = artifact_directory(run.stdout)
        hub = screenshot(run_dir, HUB_INITIAL)
        hub_after_cancel = screenshot(run_dir, HUB_CANCEL)
        click_detail = screenshot(run_dir, DETAIL_CLICK)
        key_detail = screenshot(run_dir, DETAIL_KEY)
        confirmed = screenshot(run_dir, DETAIL_CONFIRM)
        self.assertGreater(matching_ratio(hub, hub_after_cancel), 0.98,
                           "numeric 0 did not return to the original spellbook hub")
        self.assertGreater(matching_ratio(click_detail, key_detail), 0.98,
                           "numeric selection did not follow the clicked response to the same detail")
        self.assertLess(matching_ratio(key_detail, confirmed), 0.95,
                        "numeric 1 did not dismiss the separate detail/confirmation page")
        self.assertFalse(game_process_ids(), "UIWalk left a CTP2 process running")


if __name__ == "__main__":
    unittest.main()

"""Telos-guided Heuristic + JEV value-ranking driver for the human slot (p1) in headless sims.

Architecture ("whisper into Nicias's ear"):
- Layer 0 (Telos Tree, <1ms): Picks one macro end-state from MOM_SNAP state:
    HOLD_BORDER -> EXPLORE -> EXPAND -> MASS_ARMADA -> COMMIT_STRIKE / CONTAIN_ABYSS
- Layer 1 (Local JEV Ranker, <1ms): Ranks top-K executable UI actions under the active telos
    using tunable weights (offline-fitted on surrogate_sim.py / MOM_SNAP transitions).
- Layer 2 (Optional Rare Advisor): OpenRouter LLM hook invoked ONLY at strategic junctions
    (Age change, MomAbyssStage jump, or sharp threat ratio flip), never per turn.

Operates strictly through verified uiwalk LDL paths and hotkeys. Zero game-data or C++ edits.
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


@dataclass(frozen=True)
class Action:
    name: str
    score: float
    reason: str
    execute: Callable[[], bool | None]


DEFAULT_JEV_WEIGHTS = {
    "defend_gap": 12.0,
    "threat_ratio": 18.0,
    "expand_bonus": 9.0,
    "settler_queue_bonus": 10.0,
    "disperse_bonus": 22.0,
    "explore_bonus": 3.5,
    "rush_buy_bonus": 14.0,
    "mana_summon": 4.0,
    "magic_menu_bonus": 11.0,
    "end_turn_bias": 1.0,
}

# Canonical action preconditions shared with sensenova_ctp2_bridge.py.
MAX_EXPAND_CITIES = 6
DISPERSE_MAX_CITIES = 1
DISPERSE_UNITS_THRESHOLD = 8
RUSH_BUY_GOLD_THRESHOLD = 1000
MAGIC_MENU_MANA_THRESHOLD = 60
SUMMON_MANA_THRESHOLD = 105
AMBIGUOUS_MARGIN_THRESHOLD = 2.0

# Observed in Scenarios/mom/tools/uiwalk/steps/probe_move.json:
# BuildEditorWindow.ItemsBox.UnitsList orders Spearmen/Minotaur/Peasants as 0/1/2.
# EditQueue.cpp:234 restores "SortBuildUnits", so callers may override via constructor
# or MOM_SETTLER_UNIT_INDEX env var if sort order or unlocked units shift the row.
DEFAULT_SETTLER_UNIT_INDEX = 2

# Verified in ctp2_data/default/uidata/keymap.txt (lines 1-8):
# 1=SW, 2=S, 3=SE, 4=W, 6=E, 7=NW, 8=N, 9=NE.
MOVE_KEYS = ("6", "9", "3", "2", "1", "4", "7", "8")

# Repeat dampening cooldowns (turns) to avoid spamming one modal every turn.
ACTION_COOLDOWNS = {
    "queue_settler": 3,
    "rush_buy": 2,
    "cast_magic_menu": 2,
    "disperse_stack": 1,
}

# Verified LDL / MoM SLIC dialog button labels (mom_msg.slc:412-573, scen_str.txt + info_str.txt).
MAGIC_BTN_SPELLS = "Spells"
MAGIC_BTN_SUMMON = "Summon Creatures"
MAGIC_BTN_WORKINGS = "Divination / Arcane"
MAGIC_BTN_COMMON = "Common"
MAGIC_BTN_ONE = "1"
MAGIC_BTN_CONFIRM_SUMMON = "Summon"
MAGIC_BTN_CANCEL_SUMMON = "Cancel"
MAGIC_BTN_X = "X"
MAGIC_BTN_CLOSE = "Close"

TELOS_LIST = (
    "HOLD_BORDER",
    "EXPLORE",
    "EXPAND",
    "MASS_ARMADA",
    "COMMIT_STRIKE",
    "CONTAIN_ABYSS",
)


def legal_action_names(p1: dict) -> tuple[str, ...]:
    """Return the canonical tuple of legally executable P1 action names for state p1."""
    cities = _as_int(p1, "cities", 0)
    units = _as_int(p1, "units", 0)
    gold = _as_int(p1, "gold", 0)
    mana = _as_int(p1, "mana", 0)
    names: list[str] = []
    if cities >= 1:
        names.append("queue_defender")
        if units >= 2:
            names.append("queue_unit_alt")
        if cities < MAX_EXPAND_CITIES:
            names.append("queue_settler")
        if gold >= RUSH_BUY_GOLD_THRESHOLD:
            names.append("rush_buy")
    if units >= 1:
        names.append("settle_city")
        names.append("auto_explore")
        names.append("fortify_guard")
    if cities == DISPERSE_MAX_CITIES and units >= DISPERSE_UNITS_THRESHOLD:
        names.append("disperse_stack")
    if mana >= MAGIC_MENU_MANA_THRESHOLD:
        names.append("cast_magic_menu")
    names.append("end_turn")
    return tuple(names)


def load_jev_weights(path: Path | None) -> dict[str, float]:
    if path and path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                return dict(DEFAULT_JEV_WEIGHTS)
            out = dict(DEFAULT_JEV_WEIGHTS)
            for k in out:
                if k in data and data[k] is not None:
                    out[k] = float(data[k])
            return out
        except (OSError, ValueError, TypeError):
            pass
    return dict(DEFAULT_JEV_WEIGHTS)


def _as_int(d: dict, key: str, default: int = 0) -> int:
    val = d.get(key)
    if val is None:
        return default
    try:
        return int(val)
    except (ValueError, TypeError):
        return default


def read_latest_snap(snap_path: Path | None) -> tuple[dict, dict, int, int]:
    """Return (p1_state, p0_state, max_ai_cities, max_ai_units) from latest MOM_SNAP JSONL."""
    if not snap_path or not snap_path.exists():
        return {}, {}, 0, 0
    latest: dict[int, dict] = {}
    try:
        for ln in snap_path.read_text(encoding="utf-8", errors="replace").splitlines():
            if not ln.startswith("{"):
                continue
            obj = json.loads(ln)
            if not isinstance(obj, dict):
                continue
            p = _as_int(obj, "p", -1)
            if p >= 0:
                prev = latest.get(p)
                if prev is None or _as_int(obj, "t", 0) >= _as_int(prev, "t", 0):
                    latest[p] = obj
    except (OSError, ValueError, TypeError):
        return {}, {}, 0, 0
    p1 = latest.get(1, {})
    p0 = latest.get(0, {})
    max_ai_c = max((_as_int(v, "cities", 0) for k, v in latest.items() if k >= 2), default=0)
    max_ai_u = max((_as_int(v, "units", 0) for k, v in latest.items() if k >= 2), default=0)
    return p1, p0, max_ai_c, max_ai_u


def select_telos(p1: dict, p0: dict, max_ai_c: int, max_ai_u: int) -> str:
    """Nicias strategic end-state tree: never bleed piecemeal into a losing siege."""
    c = _as_int(p1, "cities", 1)
    u = _as_int(p1, "units", 2)
    p0_u = _as_int(p0, "units", 0)
    stage = _as_int(p1, "stage", 0)
    p0_threat_ratio = (p0_u / max(1, u)) if p0_u > 0 else 0.0
    ai_threat_ratio = (max_ai_u / max(1, u)) if max_ai_u > 0 else 0.0

    if u < max(4, c * 2) or p0_threat_ratio >= 1.5 or ai_threat_ratio >= 2.0:
        return "HOLD_BORDER"
    if stage >= 3 and u >= max(10, int(max_ai_u * 0.7)):
        return "CONTAIN_ABYSS"
    if c < max(3, min(6, max_ai_c)):
        return "EXPAND"
    if u < max(8, int(max_ai_u * 0.9)):
        return "MASS_ARMADA"
    if u >= max(12, int(max_ai_u * 1.1)):
        return "COMMIT_STRIKE"
    return "EXPLORE"


class HumanDriver:
    """Chooses top-ranked action for p1 each turn via Telos Tree + JEV or SenseNova."""

    def __init__(
        self,
        mode: str,
        hwnd: int,
        inp,
        inject_fn: Callable[[int, str], None],
        weights_path: Path | None = None,
        advisor: str = "none",
        top_k: int = 3,
        sensenova_client: Callable[[dict], dict] | None = None,
        settler_unit_index: int | None = None,
    ) -> None:
        self.mode = mode  # "none" | "heuristic" | "jev" | "sensenova"
        self.hwnd = hwnd
        self.inp = inp
        self.inject = inject_fn
        self.weights = load_jev_weights(weights_path)
        self.advisor = advisor  # "none" | "openrouter"
        self.top_k = max(1, top_k)
        self.sensenova_client = sensenova_client
        if settler_unit_index is None:
            env_idx = os.environ.get("MOM_SETTLER_UNIT_INDEX", "").strip()
            self.settler_unit_index = int(env_idx) if env_idx else DEFAULT_SETTLER_UNIT_INDEX
        else:
            self.settler_unit_index = int(settler_unit_index)
        if self.mode == "sensenova" and self.sensenova_client is None:
            raise ValueError("sensenova mode requires sensenova_client")
        self.last_acted_turn = -1
        self.last_junction_key = (0, 0)
        self.telos = "HOLD_BORDER"
        self.actions_taken: list[dict] = []
        self._move_cursor = 0
        self._last_action_turn: dict[str, int] = {}
        self.last_decision_meta: dict = {}

    def _next_move_key(self) -> str:
        key = MOVE_KEYS[self._move_cursor % len(MOVE_KEYS)]
        self._move_cursor += 1
        return key

    def _city_index_for_turn(self, turn: int, cities: int) -> int:
        if cities <= 1:
            return 0
        return max(0, turn) % cities

    def _queue_unit(self, list_index: int, cities: int = 1, city_index: int = 0) -> bool:
        """Dispatch the CityStatusWin -> BuildEditorWindow unit-queue sequence.

        Verified live via ctp2-log.exe (BldQue.cpp@579: "building 1,1"):
          ShortcutPad.NationalManagementButton -> open_CityStatus() -> CityStatusWin
          select:CityStatusWin.TabGroup.Tab1.TabPanel.ResourceList,<city_idx> -> enables BuildQueueButton
          CityStatusWin.BuildQueueButton -> BuildEditorWindow
          BuildEditorWindow.ItemsBox.UnitsButton -> Units tab
          select:BuildEditorWindow.ItemsBox.UnitsList,<idx> -> enables AddButton
          BuildEditorWindow.ItemsBox.AddButton -> EditQueue::Add(false)
          BuildEditorWindow.NormalModeButtons.CloseButton -> EditQueue::Hide()
          CityStatusWin.CloseButton -> NationalManagementDialog::Hide()

        Note: CityManagementButton opens CityWindow, not CityStatusWin, and
        NationalManagementDialog::UpdateMainButtons disables BuildQueueButton
        until a row is selected. inject_fn is fire-and-forget PostMessage; true
        queue mutation is confirmed from civ3log000.txt (BldQue.cpp@579).
        """
        if not self.hwnd or self.inject is None or list_index < 0 or cities < 1:
            return False
        c_idx = max(0, min(city_index, cities - 1))
        # Allow CityStatusWin and its tab listboxes to finish becoming visible before
        # selecting ResourceList,<c_idx> (0.15s raced NationalManagementDialog::GetSelectedCity).
        seq = (
            ("press:ControlPanelWindow.ControlPanel.ShortcutPad.NationalManagementButton", 0.60),
            (f"select:CityStatusWin.TabGroup.Tab1.TabPanel.ResourceList,{c_idx}", 0.30),
            ("press:CityStatusWin.BuildQueueButton", 0.30),
            ("press:BuildEditorWindow.ItemsBox.UnitsButton", 0.20),
            (f"select:BuildEditorWindow.ItemsBox.UnitsList,{list_index}", 0.20),
            ("press:BuildEditorWindow.ItemsBox.AddButton", 0.20),
            ("press:BuildEditorWindow.NormalModeButtons.CloseButton", 0.15),
            ("press:CityStatusWin.CloseButton", 0.15),
        )
        for cmd, delay in seq:
            self.inject(self.hwnd, cmd)
            time.sleep(delay)
        return True

    def _queue_settler(self, cities: int = 1, city_index: int = 0) -> bool:
        """Queue a settler/Peasants unit when 1 <= cities < MAX_EXPAND_CITIES."""
        if cities < 1 or cities >= MAX_EXPAND_CITIES:
            return False
        return self._queue_unit(self.settler_unit_index, cities, city_index)

    def _rush_buy(self, cities: int = 1, city_index: int = 0) -> bool:
        """Rush-buy the front build-queue item via verified BuildEditorWindow LDL paths.

        Verified in citystatus.ldl:175,209, editqueue.ldl:174,218,309,611, and
        EditQueue.cpp:312,1129-1154,2626-2657: RushBuyButton calls AddBuyFront()
        directly with no modal confirmation and is disabled when unaffordable,
        empty, already bought, or building capitalization/infrastructure.
        Alternative path: CityStatusWin.TabGroup.Tab2.TabPanel.RushBuyButton.
        """
        if not self.hwnd or self.inject is None or cities < 1:
            return False
        c_idx = max(0, min(city_index, cities - 1))
        seq = (
            ("press:ControlPanelWindow.ControlPanel.ShortcutPad.NationalManagementButton", 0.60),
            (f"select:CityStatusWin.TabGroup.Tab1.TabPanel.ResourceList,{c_idx}", 0.30),
            ("press:CityStatusWin.BuildQueueButton", 0.30),
            ("select:BuildEditorWindow.QueueGroup.QueueList,0", 0.20),
            ("press:BuildEditorWindow.RushBuyButton", 0.20),
            ("press:BuildEditorWindow.NormalModeButtons.CloseButton", 0.15),
            ("press:CityStatusWin.CloseButton", 0.15),
        )
        for cmd, delay in seq:
            self.inject(self.hwnd, cmd)
            time.sleep(delay)
        return True

    def _auto_explore(self, units: int = 1) -> bool:
        """Cycle to next unit ('n') when stacked and trigger AUTO_EXPLORE ('i')."""
        if self.inp is None or units < 1:
            return False
        if units > 1:
            self.inp.hotkey(["n"])
            time.sleep(0.06)
        self.inp.hotkey(["i"])
        time.sleep(0.06)
        return True

    def _disperse_stack(self, units: int = 8, cities: int = 1, p0_u: int = 0) -> bool:
        """Move/explore surplus units off a crowded tile, keeping a 4-unit capital garrison."""
        if self.inp is None or units < 1:
            return False
        if cities == 1:
            if p0_u > 0 or units <= 4:
                return False
            steps = min(2, units - 4)
        else:
            steps = min(4, units)
        for idx in range(steps):
            self.inp.hotkey(["n"])
            time.sleep(0.05)
            if idx % 2 == 0:
                self.inp.hotkey([self._next_move_key()])
            else:
                self.inp.hotkey(["i"])
            time.sleep(0.06)
        return True

    def _cast_magic_menu(self, mana: int = 0, cities: int = 1, units: int = 0) -> bool:
        """Open MagicMenu ('j'), cast a safe Common working or Summon, and close cleanly.

        Verified via keypress.cpp:443-455, mom_msg.slc:412-573, messagemodal.cpp:78,
        aui_sdl.cpp:58-70, scen_str.txt:188,191,264,756-757,911,914-917, and
        mom_spellbook_{life,nature,sorcery,death,chaos}.slc.
        Uses response:<label> so calls are pure no-ops when g_modalMessage is absent
        (e.g., locked spellbook or insufficient mana) rather than firing map hotkeys.
        """
        if self.inp is None or not self.hwnd or self.inject is None or mana < MAGIC_MENU_MANA_THRESHOLD:
            return False
        self.inp.hotkey(["j"])
        time.sleep(0.35)
        if mana >= SUMMON_MANA_THRESHOLD and cities >= 1 and units < DISPERSE_UNITS_THRESHOLD:
            seq = (
                (f"response:{MAGIC_BTN_SPELLS}", 0.25),
                (f"response:{MAGIC_BTN_SUMMON}", 0.25),
                (f"response:{MAGIC_BTN_ONE}", 0.25),
                (f"response:{MAGIC_BTN_CONFIRM_SUMMON}", 0.20),
            )
        else:
            seq = (
                (f"response:{MAGIC_BTN_SPELLS}", 0.25),
                (f"response:{MAGIC_BTN_WORKINGS}", 0.25),
                (f"response:{MAGIC_BTN_COMMON}", 0.25),
                (f"response:{MAGIC_BTN_ONE}", 0.25),
                (f"response:{MAGIC_BTN_ONE}", 0.20),
            )
        for cmd, delay in seq:
            self.inject(self.hwnd, cmd)
            time.sleep(delay)
        for close_label in (MAGIC_BTN_X, MAGIC_BTN_CANCEL_SUMMON, MAGIC_BTN_CLOSE):
            self.inject(self.hwnd, f"response:{close_label}")
            time.sleep(0.08)
        # No trailing 'esc': opens OptionsWindow when MagicMenu is already closed.
        return True

    def _fortify_and_guard(self) -> bool:
        if self.inp is None:
            return False
        self.inp.hotkey(["f"])
        time.sleep(0.04)
        return True

    def _settle_city(self, units: int = 1, cities: int = 1) -> bool:
        """Attempt to found a city; when cities >= 1, cycle/step off crowded stacks first."""
        if self.inp is None or units < 1:
            return False
        if cities >= 1:
            self.inp.hotkey(["n"])
            time.sleep(0.05)
            self.inp.hotkey([self._next_move_key()])
            time.sleep(0.06)
        self.inp.hotkey(["b"])
        time.sleep(0.12)
        if self.hwnd and self.inject is not None:
            # Founding a city opens BuildEditorWindow (probe_move.json); close if shown.
            self.inject(self.hwnd, "press:BuildEditorWindow.NormalModeButtons.CloseButton")
            time.sleep(0.08)
        return True

    def _action_executors(
        self,
        cities: int,
        units: int = 1,
        mana: int = 0,
        city_index: int = 0,
        p0_u: int = 0,
    ) -> dict[str, Callable[[], bool | None]]:
        return {
            "queue_defender": lambda: self._queue_unit(0, cities, city_index),
            "queue_unit_alt": lambda: self._queue_unit(1, cities, city_index),
            "queue_settler": lambda: self._queue_settler(cities, city_index),
            "settle_city": lambda: self._settle_city(units, cities),
            "auto_explore": lambda: self._auto_explore(units),
            "disperse_stack": lambda: self._disperse_stack(units, cities, p0_u),
            "rush_buy": lambda: self._rush_buy(cities, city_index),
            "cast_magic_menu": lambda: self._cast_magic_menu(mana, cities, units),
            "fortify_guard": self._fortify_and_guard,
            "end_turn": lambda: None,
        }

    def _maybe_consult_advisor(self, turn: int, p1: dict, p0: dict) -> None:
        if self.advisor != "openrouter":
            return
        api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        if not api_key:
            return
        jkey = (int(p1.get("age", 1)), int(p1.get("stage", 0)))
        if jkey == self.last_junction_key or turn < 10:
            return
        self.last_junction_key = jkey
        prompt = (
            f"Strategic junction T{turn}: age={jkey[0]} stage={jkey[1]} "
            f"p1_cities={p1.get('cities')} p1_units={p1.get('units')} "
            f"p0_units={p0.get('units')} gold={p1.get('gold')} mana={p1.get('mana')}. "
            f"Reply ONLY JSON: {{\"telos\": one of {list(TELOS_LIST)}, "
            f"\"defend_gap\": float, \"expand_bonus\": float, \"mana_summon\": float}}"
        )
        try:
            body = json.dumps({
                "model": os.environ.get("OPENROUTER_MODEL", "google/gemini-2.5-flash"),
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 120,
            }).encode()
            req = urllib.request.Request(
                "https://openrouter.ai/api/v1/chat/completions",
                data=body,
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                method="POST",
            )
            resp = json.loads(urllib.request.urlopen(req, timeout=8).read())
            txt = resp["choices"][0]["message"]["content"].strip()
            s, e = txt.find("{"), txt.rfind("}")
            if s >= 0 and e > s:
                upd = json.loads(txt[s : e + 1])
                if upd.get("telos") in TELOS_LIST:
                    self.telos = upd["telos"]
                for k in ("defend_gap", "expand_bonus", "mana_summon"):
                    if k in upd:
                        self.weights[k] = float(upd[k])
        except Exception:
            pass

    def _cooldown_scale(self, action_name: str, turn: int) -> float:
        cd = ACTION_COOLDOWNS.get(action_name, 0)
        if cd <= 0:
            return 1.0
        last_t = self._last_action_turn.get(action_name)
        if last_t is not None and (turn - last_t) < cd:
            return 0.35
        return 1.0

    def _rank_actions(
        self,
        turn: int,
        p1: dict,
        p0: dict,
        max_ai_c: int,
        max_ai_u: int,
    ) -> tuple[list[Action], dict]:
        w = self.weights
        self.telos = select_telos(p1, p0, max_ai_c, max_ai_u)
        self._maybe_consult_advisor(turn, p1, p0)

        c = _as_int(p1, "cities", 1)
        u = _as_int(p1, "units", 2)
        p0_u = _as_int(p0, "units", 0)
        mana = _as_int(p1, "mana", 0)
        mana_max = max(1, _as_int(p1, "mana_max", 200))
        gold = _as_int(p1, "gold", 0)

        safe_units = max(4, c * 2)
        defend_gap = max(0, safe_units - u)
        threat_ratio = (p0_u / max(1, u)) if p0_u > 0 else 0.0
        target_cities = max(3, min(MAX_EXPAND_CITIES, max_ai_c))
        expand_gap = max(0, target_cities - c)
        mana_ratio = min(1.0, mana / mana_max)
        city_idx = self._city_index_for_turn(turn, c)

        def_score = w["defend_gap"] * defend_gap
        if threat_ratio >= 1.5:
            def_score += w["threat_ratio"] * min(3.0, threat_ratio)
        if self.telos in ("HOLD_BORDER", "MASS_ARMADA", "CONTAIN_ABYSS") and turn % 5 == 0:
            def_score = max(def_score, 8.0)

        settler_score = 0.0
        if 1 <= c < MAX_EXPAND_CITIES:
            if expand_gap > 0:
                settler_score = w["settler_queue_bonus"] * (1.0 + 0.30 * expand_gap)
            else:
                settler_score = w["settler_queue_bonus"] * 0.50
            if self.telos == "HOLD_BORDER":
                settler_score *= 0.50

        settle_score = 0.0
        if c == 0 and u >= 1:
            settle_score = 35.0
        elif expand_gap > 0 and self.telos == "EXPAND":
            settle_score = w["expand_bonus"] * (1.0 + 0.25 * expand_gap)
        elif gold >= 500 and c < 3 and u >= 4:
            settle_score = w["expand_bonus"]

        explore_score = w["explore_bonus"] if c >= 1 else 0.5
        if self.telos == "EXPLORE":
            explore_score += 2.5

        disperse_score = 0.0
        if c == DISPERSE_MAX_CITIES and u >= DISPERSE_UNITS_THRESHOLD and not (c == 1 and p0_u > 0):
            disperse_score = w["disperse_bonus"] + 3.0 * (u - (DISPERSE_UNITS_THRESHOLD - 1))

        rush_buy_score = 0.0
        if c >= 1 and gold >= RUSH_BUY_GOLD_THRESHOLD:
            rush_buy_score = w["rush_buy_bonus"] + min(20.0, (gold - RUSH_BUY_GOLD_THRESHOLD) / 250.0)

        magic_score = 0.0
        if mana >= MAGIC_MENU_MANA_THRESHOLD:
            magic_score = w["magic_menu_bonus"] + w["mana_summon"] * mana_ratio

        fortify_score = 4.0 if (self.telos == "HOLD_BORDER" and turn % 4 == 0) else 0.5

        scores_and_reasons = {
            "queue_defender": (def_score, f"{self.telos} u={u}/{safe_units} p0_u={p0_u}"),
            "queue_unit_alt": (def_score * 0.85, f"{self.telos} diversify"),
            "queue_settler": (
                settler_score * self._cooldown_scale("queue_settler", turn),
                f"{self.telos} c={c}/{target_cities} idx={self.settler_unit_index}",
            ),
            "settle_city": (settle_score, f"{self.telos} c={c}/{target_cities}"),
            "auto_explore": (explore_score, f"{self.telos} scout u={u}"),
            "disperse_stack": (
                disperse_score * self._cooldown_scale("disperse_stack", turn),
                f"{self.telos} stack={u}/12 c={c}",
            ),
            "rush_buy": (
                rush_buy_score * self._cooldown_scale("rush_buy", turn),
                f"{self.telos} gold={gold}",
            ),
            "cast_magic_menu": (
                magic_score * self._cooldown_scale("cast_magic_menu", turn),
                f"{self.telos} mana={mana}/{mana_max}",
            ),
            "fortify_guard": (fortify_score, f"{self.telos} ratio={threat_ratio:.1f}"),
            "end_turn": (w["end_turn_bias"], f"{self.telos} throughput"),
        }
        executors = self._action_executors(c, u, mana, city_idx, p0_u)
        legal_names = legal_action_names(p1 if p1 else {"cities": c, "units": u, "gold": gold, "mana": mana})
        actions = [
            Action(name, scores_and_reasons[name][0], scores_and_reasons[name][1], executors[name])
            for name in legal_names
        ]
        actions.sort(key=lambda a: a.score, reverse=True)
        margin = (actions[0].score - actions[1].score) if len(actions) >= 2 else float("inf")
        ambiguous = margin < AMBIGUOUS_MARGIN_THRESHOLD
        meta = {
            "score_margin": None if margin == float("inf") else round(margin, 2),
            "ambiguous": ambiguous,
            "escalate_recommended": ambiguous,
        }
        return actions[: self.top_k], meta

    def _build_action_space(self, turn: int, p1: dict, p0: dict, max_ai_c: int, max_ai_u: int) -> list[Action]:
        actions, meta = self._rank_actions(turn, p1, p0, max_ai_c, max_ai_u)
        self.last_decision_meta = meta
        return actions

    def _step_sensenova(self, turn: int, snap_path: Path | None) -> str:
        import sensenova_ctp2_bridge

        if snap_path is None or not snap_path.exists():
            return "no_snap"
        try:
            bundle = sensenova_ctp2_bridge.load_snap_bundle(snap_path, target_turn=turn)
        except ValueError:
            return "no_snap"
        assert self.sensenova_client is not None
        decision = self.sensenova_client(bundle)
        p1 = bundle["p1"]
        p0_u = _as_int(bundle.get("p0", {}), "units", 0)
        legal = sensenova_ctp2_bridge.legal_actions_for_p1(p1)
        chosen_name = decision["action"]
        if chosen_name not in legal:
            raise ValueError(f"SenseNova returned illegal action {chosen_name!r} for p1={p1!r}")
        self.telos = decision["telos"]
        cities = _as_int(p1, "cities", 0)
        units = _as_int(p1, "units", 0)
        mana = _as_int(p1, "mana", 0)
        executors = self._action_executors(cities, units, mana, self._city_index_for_turn(turn, cities), p0_u)
        dispatched = True
        if chosen_name != "end_turn":
            res = executors[chosen_name]()
            if res is False:
                dispatched = False
        if dispatched:
            self._last_action_turn[chosen_name] = turn
        self.actions_taken.append({
            "t": turn,
            "mode": self.mode,
            "telos": self.telos,
            "telos_conf": round(float(decision["telos_conf"]), 4),
            "chosen": chosen_name,
            "dispatched": dispatched,
            "score": round(float(decision["action_conf"]), 4),
            "expand_urgent_p": round(float(decision["expand_urgent_p"]), 4),
            "survival_risk": round(float(decision["survival_risk"]), 4),
            "input_tokens": int(decision["input_tokens"]),
            "reason": f"{self.telos} max_ai_u={bundle['derived']['max_ai_units']}",
        })
        if not dispatched:
            return f"noop:{self.telos}:{chosen_name}({decision['action_conf']:.2f})"
        return f"{self.telos}:{chosen_name}({decision['action_conf']:.2f})"

    def step(self, turn: int, snap_path: Path | None) -> str:
        """Evaluate top-K actions once per observed turn and execute the winner."""
        if self.mode == "none" or turn <= self.last_acted_turn:
            return "skip"
        if self.mode == "sensenova":
            res = self._step_sensenova(turn, snap_path)
            if res != "no_snap":
                self.last_acted_turn = turn
            return res
        p1, p0, max_ai_c, max_ai_u = read_latest_snap(snap_path)
        if snap_path is not None and not p1:
            return "no_snap"
        self.last_acted_turn = turn
        top, meta = self._rank_actions(turn, p1, p0, max_ai_c, max_ai_u)
        self.last_decision_meta = meta
        chosen = top[0]
        dispatched = True
        if chosen.name != "end_turn":
            try:
                res = chosen.execute()
                if res is False:
                    dispatched = False
            except Exception as exc:
                return f"err:{chosen.name}:{exc}"
        if dispatched:
            self._last_action_turn[chosen.name] = turn
        self.actions_taken.append({
            "t": turn,
            "mode": self.mode,
            "telos": self.telos,
            "chosen": chosen.name,
            "dispatched": dispatched,
            "score": round(chosen.score, 2),
            "score_margin": meta["score_margin"],
            "ambiguous": meta["ambiguous"],
            "escalate_recommended": meta["escalate_recommended"],
            "reason": chosen.reason,
            "top_k": [(a.name, round(a.score, 2)) for a in top],
        })
        if not dispatched:
            return f"noop:{chosen.name}"
        return f"{self.telos}:{chosen.name}({chosen.score:.1f})"

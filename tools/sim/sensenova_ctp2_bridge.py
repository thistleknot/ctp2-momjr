"""Offline/worker bridge: CTP2 MOM_SNAP JSONL -> SenseNova-Decision Structured JSON.

Validates the exact wire format accepted by `sensenova-decision-infer` (--worker JSONL
or stdin) and `serve_sensenova_decision.py`, without modifying any game files, launching
ctp2.exe, or downloading model weights.

Contracts:
- Require: Real MOM_SNAP JSONL rows with integer `p` and `t` fields.
- Guarantee: Output payload conforms to SenseNova-Decision Structured JSON v1:
    model == "SenseNova-Decision", state (object), questions (nonempty object) with
    `choice` (1..255 options), `noul`, and `score` (1..10 ordered levels).
- Maintain: Action menu only exposes legally executable actions for the current P1 state
    (e.g., unit queueing is excluded when cities < 1).
- Assert: Malformed payloads, worker errors, or illegal responses raise immediately
    (no silent fallback).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

MODEL_NAME = "SenseNova-Decision"
TELOS_CRITERIA: dict[str, str] = {
    "HOLD_BORDER": "Defend existing cities and avoid losses while outnumbered or under immediate threat",
    "EXPLORE": "Scout territory, uncover goods/sites, and locate safe expansion or neutral targets",
    "EXPAND": "Found or capture additional cities to close the empire-size gap with AI rivals",
    "MASS_ARMADA": "Build military mass and diversify unit types before major offensive action",
    "COMMIT_STRIKE": "Concentrate superior forces for a decisive attack against rival empires",
    "CONTAIN_ABYSS": "Prioritize Abyss stage containment, seal/warden pressure, and high-tier defense",
}

LEGAL_ACTION_DESCRIPTIONS: dict[str, str] = {
    "queue_defender": "Queue default primary unit (UnitsList index 0) in CityStatusWin BuildEditorWindow",
    "queue_unit_alt": "Queue secondary unit (UnitsList index 1) to diversify army composition",
    "queue_settler": "Queue settler/Peasants unit in BuildEditorWindow (when 1 <= cities < 6)",
    "settle_city": "Cycle/step off crowded tile ('n', direction digit) and attempt to found a city ('b')",
    "auto_explore": "Select next unit ('n') and enable AUTO_EXPLORE ('i') to scout and disperse",
    "disperse_stack": "Cycle up to 4 units ('n') with directional moves / AUTO_EXPLORE ('i') when cities == 1 and units >= 8",
    "rush_buy": "Open BuildEditorWindow from CityStatusWin, select QueueList,0, and press RushBuyButton (gold >= 1000)",
    "cast_magic_menu": "Open MagicMenu ('j'), cast a safe Common working or Summon when mana >= 60, and close cleanly",
    "fortify_guard": "Fortify the currently selected unit for border defense using hotkey 'f'",
    "end_turn": "Advance immediately to the next turn without issuing a UI command",
}

MAX_EXPAND_CITIES = 6
DISPERSE_MAX_CITIES = 1
DISPERSE_UNITS_THRESHOLD = 8
RUSH_BUY_GOLD_THRESHOLD = 1000
MAGIC_MENU_MANA_THRESHOLD = 60

DISALLOWED_NATIVE_KEYS = frozenset({"images", "image", "videos", "audio", "files"})


def _as_int(row: dict[str, Any], key: str, default: int = 0) -> int:
    val = row.get(key)
    if val is None:
        return default
    return int(val)


def load_snap_bundle(snap_path: Path, target_turn: int | None = None) -> dict[str, Any]:
    """Load the latest (or turn-capped) per-player snapshot bundle from MOM_SNAP JSONL."""
    if not snap_path.exists():
        raise FileNotFoundError(f"MOM_SNAP file not found: {snap_path}")
    latest: dict[int, dict[str, Any]] = {}
    for ln in snap_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not ln.startswith("{"):
            continue
        obj = json.loads(ln)
        if not isinstance(obj, dict):
            continue
        p = _as_int(obj, "p", -1)
        t = _as_int(obj, "t", -1)
        if p < 0 or t < 0:
            continue
        if target_turn is not None and t > target_turn:
            continue
        prev = latest.get(p)
        if prev is None or t >= _as_int(prev, "t", -1):
            latest[p] = obj
    if 1 not in latest:
        raise ValueError(f"No P1 snapshot found in {snap_path} (target_turn={target_turn})")

    p1 = latest[1]
    p0 = latest.get(0, {})
    ai_players = {k: v for k, v in sorted(latest.items()) if k >= 2}
    max_ai_c = max((_as_int(v, "cities", 0) for v in ai_players.values()), default=0)
    max_ai_u = max((_as_int(v, "units", 0) for v in ai_players.values()), default=0)
    p1_u = _as_int(p1, "units", 0)
    p0_u = _as_int(p0, "units", 0)
    mana_max = _as_int(p1, "mana_max", 0)
    p1_t = _as_int(p1, "t", 0)
    turn_skew = max((abs(_as_int(v, "t", p1_t) - p1_t) for v in latest.values()), default=0)
    return {
        "turn": p1_t,
        "p1": p1,
        "p0": p0,
        "ai": ai_players,
        "derived": {
            "max_ai_cities": max_ai_c,
            "max_ai_units": max_ai_u,
            "p0_to_p1_unit_ratio": round(p0_u / max(1, p1_u), 2) if p0_u > 0 else 0.0,
            "p1_to_max_ai_unit_ratio": round(p1_u / max(1, max_ai_u), 2) if max_ai_u > 0 else 1.0,
            "city_deficit_vs_max_ai": max(0, max_ai_c - _as_int(p1, "cities", 0)),
            "mana_fill_ratio": round(_as_int(p1, "mana", 0) / mana_max, 2) if mana_max > 0 else 0.0,
            "turn_skew": turn_skew,
        },
    }


def legal_actions_for_p1(p1: dict[str, Any]) -> dict[str, str]:
    """Filter human_driver's executable UI actions to those legal for P1's current state."""
    cities = _as_int(p1, "cities", 0)
    units = _as_int(p1, "units", 0)
    gold = _as_int(p1, "gold", 0)
    mana = _as_int(p1, "mana", 0)
    out: dict[str, str] = {}
    if cities >= 1:
        out["queue_defender"] = LEGAL_ACTION_DESCRIPTIONS["queue_defender"]
        if units >= 2:
            out["queue_unit_alt"] = LEGAL_ACTION_DESCRIPTIONS["queue_unit_alt"]
        if cities < MAX_EXPAND_CITIES:
            out["queue_settler"] = LEGAL_ACTION_DESCRIPTIONS["queue_settler"]
        if gold >= RUSH_BUY_GOLD_THRESHOLD:
            out["rush_buy"] = LEGAL_ACTION_DESCRIPTIONS["rush_buy"]
    if units >= 1:
        out["settle_city"] = LEGAL_ACTION_DESCRIPTIONS["settle_city"]
        out["auto_explore"] = LEGAL_ACTION_DESCRIPTIONS["auto_explore"]
        out["fortify_guard"] = LEGAL_ACTION_DESCRIPTIONS["fortify_guard"]
    if cities == DISPERSE_MAX_CITIES and units >= DISPERSE_UNITS_THRESHOLD:
        out["disperse_stack"] = LEGAL_ACTION_DESCRIPTIONS["disperse_stack"]
    if mana >= MAGIC_MENU_MANA_THRESHOLD:
        out["cast_magic_menu"] = LEGAL_ACTION_DESCRIPTIONS["cast_magic_menu"]
    out["end_turn"] = LEGAL_ACTION_DESCRIPTIONS["end_turn"]
    return out


def build_sensenova_request(bundle: dict[str, Any]) -> dict[str, Any]:
    """Convert a MOM_SNAP bundle into a SenseNova-Decision Structured JSON request."""
    p1 = bundle["p1"]
    p0 = bundle["p0"]
    ai_summary = {
        f"p{k}": {
            "cities": _as_int(v, "cities", 0),
            "units": _as_int(v, "units", 0),
            "hp_cur": _as_int(v, "hp_cur", 0),
            "hp_max": _as_int(v, "hp_max", 0),
            "pop": _as_int(v, "pop", 0),
            "advances": _as_int(v, "advances", 0),
            "forts": _as_int(v, "forts", 0),
            "wonders": _as_int(v, "wonders", 0),
        }
        for k, v in bundle["ai"].items()
    }
    state = {
        "game": "CTP2 Masters of Magic headless balance simulation (P1 human slot)",
        "turn": bundle["turn"],
        "p1": {
            "age": _as_int(p1, "age", 1),
            "gov": _as_int(p1, "gov", 1),
            "gold": _as_int(p1, "gold", 0),
            "gold_in": _as_int(p1, "gold_in", 0),
            "cities": _as_int(p1, "cities", 0),
            "gained": _as_int(p1, "gained", 0),
            "lost": _as_int(p1, "lost", 0),
            "pop": _as_int(p1, "pop", 0),
            "forts": _as_int(p1, "forts", 0),
            "blight_cities": _as_int(p1, "blight_cities", 0),
            "units": _as_int(p1, "units", 0),
            "hp_cur": _as_int(p1, "hp_cur", 0),
            "hp_max": _as_int(p1, "hp_max", 0),
            "advances": _as_int(p1, "advances", 0),
            "wonders": _as_int(p1, "wonders", 0),
            "mana": _as_int(p1, "mana", 0),
            "mana_max": _as_int(p1, "mana_max", 0),
            "rings_forged": _as_int(p1, "rings_forged", 0),
            "rings_held": _as_int(p1, "rings_held", 0),
            "goods_mask": _as_int(p1, "goods_mask", 0),
            "sacrifices": _as_int(p1, "sacrifices", 0),
            "mist_broken": _as_int(p1, "mist_broken", 0),
            "omen": _as_int(p1, "omen", 0),
            "abyss_stage": _as_int(p1, "stage", 0),
            "wardens_dead": _as_int(p1, "wardens_dead", 0),
            "sealed": _as_int(p1, "sealed", 0),
            "won": _as_int(p1, "won", 0),
            "mist_site": _as_int(p1, "mist_site", 0),
            "unit_types": p1.get("unit_types", {}),
        },
        "barbarians_p0": {
            "cities": _as_int(p0, "cities", 0),
            "units": _as_int(p0, "units", 0),
            "hp_cur": _as_int(p0, "hp_cur", 0),
            "hp_max": _as_int(p0, "hp_max", 0),
        },
        "ai_empires": ai_summary,
        "ratios": bundle["derived"],
    }
    action_criteria = legal_actions_for_p1(p1)
    return {
        "model": MODEL_NAME,
        "state": state,
        "questions": {
            "telos": {
                "type": "choice",
                "instructions": (
                    "Select the single macro strategic objective for P1 this turn to avoid defeat "
                    "against both barbarians (p0) and AI empires (p2..p5)."
                ),
                "criteria": dict(TELOS_CRITERIA),
            },
            "action": {
                "type": "choice",
                "instructions": {
                    "task": "Select the single best executable UI action available to P1 this turn.",
                    "constraint": "Choose only from the provided criteria keys.",
                },
                "criteria": action_criteria,
            },
            "expand_urgent": {
                "type": "noul",
                "instructions": "Is P1 critically behind on city count and in urgent need of expansion?",
                "criteria": {
                    "true": "P1 has far fewer cities than AI rivals and cannot survive long-term at its current city count.",
                    "false": "P1 city count is competitive or immediate military survival overrides expansion.",
                },
            },
            "survival_risk": {
                "type": "score",
                "instructions": "Rate P1's near-term elimination risk given city and army ratios.",
                "criteria": [
                    "Safe: competitive cities and army strength",
                    "Guarded: slight deficit in cities or units",
                    "Threatened: severe city or army deficit vs rivals",
                    "Critical: zero cities or overwhelmingly outnumbered",
                ],
            },
        },
    }


def validate_structured_request(req: dict[str, Any]) -> None:
    """Validate payload against OpenSenseNova/SenseNova-Decision docs/en/requests.md limits."""
    if not isinstance(req, dict):
        raise ValueError("request must be a dict")
    if req.get("model", MODEL_NAME) != MODEL_NAME:
        raise ValueError(f"model must be {MODEL_NAME!r}")
    bad_keys = req.keys() & DISALLOWED_NATIVE_KEYS
    if bad_keys:
        raise ValueError(f"native media keys disallowed in structured request: {sorted(bad_keys)}")
    if not isinstance(req.get("state"), (str, dict, list)):
        raise ValueError("state must be str, dict, or list")
    qs = req.get("questions")
    if not isinstance(qs, dict) or not qs:
        raise ValueError("questions must be a nonempty dict")
    for qid, q in qs.items():
        if not isinstance(qid, str) or not qid or not isinstance(q, dict):
            raise ValueError(f"invalid question entry: {qid!r}")
        qtype = q.get("type")
        if qtype not in ("choice", "score", "noul"):
            raise ValueError(f"unsupported text question type for {qid!r}: {qtype!r}")
        if not isinstance(q.get("instructions"), (str, dict, list)):
            raise ValueError(f"invalid instructions for {qid!r}")
        crit = q.get("criteria")
        if qtype == "choice":
            if not isinstance(crit, dict) or not (1 <= len(crit) <= 255):
                raise ValueError(f"choice {qid!r} criteria must have 1..255 options")
            for k, v in crit.items():
                if not isinstance(k, str) or not k or (v is not None and not isinstance(v, (str, dict, list))):
                    raise ValueError(f"invalid choice option {k!r} in {qid!r}")
        elif qtype == "score":
            if not isinstance(crit, list) or not (1 <= len(crit) <= 10):
                raise ValueError(f"score {qid!r} criteria must have 1..10 ordered levels")
        elif qtype == "noul" and crit is not None:
            if not isinstance(crit, dict) or not set(crit).issubset({"true", "false"}):
                raise ValueError(f"noul {qid!r} criteria keys must be subset of {{'true','false'}}")
    # Ensure single-line JSONL compatibility with --worker
    wire = json.dumps(req, separators=(",", ":"))
    if "\n" in wire or "\r" in wire:
        raise ValueError("serialized worker line contains newline")


def parse_decision_response(resp: dict[str, Any], req: dict[str, Any]) -> dict[str, Any]:
    """Validate and extract typed decisions from a SenseNova-Decision raw response."""
    if resp.get("model") != MODEL_NAME:
        raise ValueError(f"unexpected model in response: {resp.get('model')!r}")
    answers = resp.get("answers")
    if not isinstance(answers, dict):
        raise ValueError("response missing answers dict")
    usage = resp.get("usage")
    if not isinstance(usage, dict) or usage.get("output_tokens") != 0:
        raise ValueError(f"expected direct-head usage with output_tokens=0, got {usage!r}")

    telos_ans = answers["telos"]
    action_ans = answers["action"]
    valid_telos = set(req["questions"]["telos"]["criteria"])
    valid_actions = set(req["questions"]["action"]["criteria"])
    if telos_ans["choice"] not in valid_telos:
        raise ValueError(f"illegal telos returned: {telos_ans['choice']!r}")
    if action_ans["choice"] not in valid_actions:
        raise ValueError(f"illegal action returned: {action_ans['choice']!r}")
    noul_p = float(answers["expand_urgent"]["noul"])
    if not (0.0 <= noul_p <= 1.0) or math.isnan(noul_p):
        raise ValueError(f"invalid noul probability: {noul_p!r}")
    score_val = float(answers["survival_risk"]["score"])
    max_level = len(req["questions"]["survival_risk"]["criteria"]) - 1
    if not (0.0 <= score_val <= max_level) or math.isnan(score_val):
        raise ValueError(f"invalid score value: {score_val!r}")
    return {
        "telos": telos_ans["choice"],
        "telos_conf": float(telos_ans["confidence"]),
        "action": action_ans["choice"],
        "action_conf": float(action_ans["confidence"]),
        "expand_urgent_p": noul_p,
        "survival_risk": score_val,
        "input_tokens": int(usage["input_tokens"]),
    }


def _mock_raw_response(req: dict[str, Any]) -> dict[str, Any]:
    """Deterministic schema-exact mock of `sensenova-decision-infer` raw-profile output."""
    telos_keys = list(req["questions"]["telos"]["criteria"])
    action_keys = list(req["questions"]["action"]["criteria"])
    n_t, n_a = len(telos_keys), len(action_keys)
    pick_t = "HOLD_BORDER" if req["state"]["p1"]["cities"] == 0 else "EXPAND"
    pick_a = "settle_city" if (req["state"]["p1"]["cities"] == 0 and "settle_city" in action_keys) else action_keys[0]
    p_t = {k: (0.70 if k == pick_t else round(0.30 / max(1, n_t - 1), 6)) for k in telos_keys}
    p_a = {k: (0.65 if k == pick_a else round(0.35 / max(1, n_a - 1), 6)) for k in action_keys}
    conf_t = (0.70 - 1.0 / n_t) / (1.0 - 1.0 / n_t) if n_t > 1 else 1.0
    conf_a = (0.65 - 1.0 / n_a) / (1.0 - 1.0 / n_a) if n_a > 1 else 1.0
    est_tokens = len(json.dumps(req, separators=(",", ":"))) // 4
    score_crit = req["questions"]["survival_risk"]["criteria"]
    score_probs = {"0": 0.02, "1": 0.08, "2": 0.30, "3": 0.60}
    exp_score = sum(int(k) * v for k, v in score_probs.items())
    return {
        "model": MODEL_NAME,
        "answers": {
            "telos": {"choice": pick_t, "probabilities": p_t, "confidence": round(conf_t, 6)},
            "action": {"choice": pick_a, "probabilities": p_a, "confidence": round(conf_a, 6)},
            "expand_urgent": {"noul": 0.94},
            "survival_risk": {
                "score": round(exp_score, 6),
                "confidence": 0.48,
                "legend": {str(i): c for i, c in enumerate(score_crit)},
                "probabilities": score_probs,
            },
        },
        "usage": {"input_tokens": est_tokens * len(req["questions"]), "output_tokens": 0},
    }


class MockSenseNovaClient:
    """Offline schema-validated SenseNova-Decision client (zero GPU / zero subprocess)."""

    def __call__(self, bundle: dict[str, Any]) -> dict[str, Any]:
        req = build_sensenova_request(bundle)
        validate_structured_request(req)
        return parse_decision_response(_mock_raw_response(req), req)

    def close(self) -> None:
        return None


class WorkerSenseNovaClient:
    """Persistent JSONL `--worker` client for patched `sensenova-decision-infer`.

    Supports both single-file (`MODEL.gguf --worker`) and split Q4
    (`MODEL.gguf MMPROJ.gguf --worker` after the patch in SENSENOVA_SETUP.md).
    """

    def __init__(
        self,
        binary: Path,
        model: Path,
        mmproj: Path | None = None,
        max_ctx: int = 4096,
    ) -> None:
        if max_ctx <= 0:
            raise ValueError(f"max_ctx must be positive, got {max_ctx}")
        self.binary = Path(binary)
        self.model = Path(model)
        self.mmproj = Path(mmproj) if mmproj else None
        self.max_ctx = max_ctx
        self.process: subprocess.Popen[str] | None = None

    def build_argv(self) -> list[str]:
        if self.mmproj is not None:
            return [str(self.binary), str(self.model), str(self.mmproj), "--worker"]
        return [str(self.binary), str(self.model), "--worker"]

    def start(self) -> None:
        if self.process is not None:
            return
        env = os.environ.copy()
        env["SENSENOVA_DECISION_MAX_CTX"] = str(self.max_ctx)
        proc = subprocess.Popen(
            self.build_argv(),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            encoding="utf-8",
            env=env,
        )
        ready_line = proc.stdout.readline() if proc.stdout else ""
        if not ready_line:
            proc.terminate()
            proc.wait(timeout=10)
            raise RuntimeError("SenseNova worker exited before ready handshake")
        ready = json.loads(ready_line)
        if ready != {"ready": True}:
            proc.terminate()
            proc.wait(timeout=10)
            raise RuntimeError(f"Unexpected SenseNova worker handshake: {ready!r}")
        self.process = proc

    def __call__(self, bundle: dict[str, Any]) -> dict[str, Any]:
        req = build_sensenova_request(bundle)
        validate_structured_request(req)
        self.start()
        assert self.process is not None and self.process.stdin is not None and self.process.stdout is not None
        self.process.stdin.write(json.dumps(req, separators=(",", ":")) + "\n")
        self.process.stdin.flush()
        raw_line = self.process.stdout.readline()
        if not raw_line:
            raise RuntimeError("SenseNova worker returned EOF")
        resp = json.loads(raw_line)
        if resp.get("error") or int(resp.get("status", 200)) >= 400:
            raise RuntimeError(f"SenseNova worker error: {resp!r}")
        return parse_decision_response(resp, req)

    def close(self) -> None:
        proc = self.process
        self.process = None
        if proc is None:
            return
        for stream in (proc.stdin, proc.stdout):
            if stream is not None:
                try:
                    stream.close()
                except OSError:
                    pass
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=5)


def make_client(
    mode: str,
    binary: str = "",
    model: str = "",
    mmproj: str = "",
    max_ctx: int = 4096,
) -> MockSenseNovaClient | WorkerSenseNovaClient:
    """Create a SenseNova decision client; fails fast on invalid or incomplete worker config."""
    if mode == "mock":
        return MockSenseNovaClient()
    if mode == "worker":
        if not binary or not model:
            raise ValueError("--sensenova-mode worker requires both --sensenova-bin and --sensenova-model")
        return WorkerSenseNovaClient(
            binary=Path(binary),
            model=Path(model),
            mmproj=Path(mmproj) if mmproj else None,
            max_ctx=max_ctx,
        )
    raise ValueError(f"unsupported sensenova mode: {mode!r}")


def run_self_test(repo_root: Path, sensenova_repo: Path | None) -> int:
    # Optional cross-check against SenseNova-Decision's own structured.py validator
    sn_is_structured = None
    if sensenova_repo and (sensenova_repo / "sensenova_decision" / "structured.py").exists():
        sys.path.insert(0, str(sensenova_repo))
        from sensenova_decision.structured import is_structured as sn_is_structured  # type: ignore

    # Also compare against incumbent human_driver.select_telos
    sim_dir = Path(__file__).resolve().parent
    if str(sim_dir) not in sys.path:
        sys.path.insert(0, str(sim_dir))
    import human_driver  # type: ignore

    cases = [
        ("v842_life_T200", repo_root / ".tmp" / "mom_snap_400t_v842_life.jsonl", 200),
        ("jev_telos_T40", repo_root / ".tmp" / "verify_jev_telos_120t.jsonl", 40),
        ("jev_telos_T0_0city", repo_root / ".tmp" / "verify_jev_telos_120t.jsonl", 0),
    ]
    for label, path, turn in cases:
        bundle = load_snap_bundle(path, target_turn=turn)
        req = build_sensenova_request(bundle)
        validate_structured_request(req)
        if sn_is_structured is not None:
            assert sn_is_structured(req), f"SenseNova is_structured rejected {label}"
        wire = json.dumps(req, separators=(",", ":"))
        est_q_tokens = len(wire) // 4
        # Legality gate assertion synced with human_driver.legal_action_names
        actions = list(req["questions"]["action"]["criteria"].keys())
        hd_actions = list(human_driver.legal_action_names(bundle["p1"]))
        assert actions == hd_actions, f"Action-space drift: bridge={actions} vs human_driver={hd_actions}"
        if bundle["p1"]["cities"] == 0:
            assert not ({"queue_defender", "queue_unit_alt", "queue_settler", "rush_buy", "disperse_stack"} & set(actions)), (
                f"Illegal city action exposed at 0 cities: {actions}"
            )
        else:
            assert "queue_defender" in actions
        # Mock worker round-trip + negative control (illegal action rejected)
        mock_resp = _mock_raw_response(req)
        parsed = parse_decision_response(mock_resp, req)
        bad_resp = json.loads(json.dumps(mock_resp))
        bad_resp["answers"]["action"]["choice"] = "cast_armageddon_illegal"
        try:
            parse_decision_response(bad_resp, req)
            raise AssertionError("negative control failed: illegal action was accepted")
        except ValueError:
            pass
        # Incumbent comparison
        inc_telos = human_driver.select_telos(
            bundle["p1"],
            bundle["p0"],
            bundle["derived"]["max_ai_cities"],
            bundle["derived"]["max_ai_units"],
        )
        print(
            f"PASS {label}: t={bundle['turn']} p1_c={bundle['p1']['cities']} p1_u={bundle['p1']['units']} "
            f"max_ai_u={bundle['derived']['max_ai_units']} actions={actions} "
            f"wire_bytes={len(wire)} est_tok/q={est_q_tokens} "
            f"incumbent_telos={inc_telos} mock_parsed={parsed['telos']}/{parsed['action']}"
        )
    print(f"ALL_OK cases={len(cases)} cross_checked_sensenova_structured={sn_is_structured is not None}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="MOM_SNAP -> SenseNova-Decision Structured JSON bridge")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--snap", type=Path, default=None)
    ap.add_argument("--turn", type=int, default=None)
    ap.add_argument("--repo-root", type=Path, default=Path(r"H:\Program Files(x86)\Activision\Call To Power 2"))
    ap.add_argument("--sensenova-repo", type=Path, default=None)
    args = ap.parse_args()
    if args.self_test:
        return run_self_test(args.repo_root, args.sensenova_repo)
    if not args.snap:
        ap.error("--snap is required unless --self-test is set")
    bundle = load_snap_bundle(args.snap, target_turn=args.turn)
    req = build_sensenova_request(bundle)
    validate_structured_request(req)
    print(json.dumps(req, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

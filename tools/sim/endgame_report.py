"""Endgame milestone & throughput scorecard for Scenarios/mom simulations.

Reads either a sweep directory of civ_*.json files or raw civ3log*.txt files
and shifts evaluation from T200 city-count parity toward real endgame checks:
- Highest Age reached across living players
- Abyss stage, Portal sealed, Victory reached
- Wardens defeated, Rings forged, Mist & Blight presence
- Dark Queen / Barbarian (P0) pressure
- Survival rate of all 5 spheres and throughput (turns/sec, MB/turn)
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

MS_RE = re.compile(r"Slic_PrintText:\s*(ID_MOM_MS_[A-Z0-9_]+|ID_MOM_MSG_ABYSS_[A-Z0-9_]+)")
TURN_RE = re.compile(r"Player\[1\]::BeginTurn: running")


def scan_log(log_path: Path) -> dict:
    """Extract endgame milestone markers and turn/size throughput from one log."""
    milestones: Counter[str] = Counter()
    milestone_turns: dict[str, int] = {}
    turns = 0
    size_bytes = 0
    with log_path.open("r", encoding="latin-1", errors="replace") as fh:
        for line in fh:
            size_bytes += len(line)
            if TURN_RE.search(line):
                turns += 1
            m = MS_RE.search(line)
            if m:
                key = m.group(1)
                milestones[key] += 1
                milestone_turns.setdefault(key, max(0, turns - 1))

    max_age = max(
        (int(k.rsplit("_", 1)[1]) for k in milestones if k.startswith("ID_MOM_MS_AGE_")),
        default=0,
    )
    max_stage = max(
        (int(k.rsplit("_", 1)[1]) for k in milestones if k.startswith("ID_MOM_MS_STAGE_")),
        default=0,
    )
    wardens_dead = max(
        (int(k.rsplit("_", 1)[1]) for k in milestones if k.startswith("ID_MOM_MS_WARDEN_")),
        default=0,
    )
    rings_forged = max(
        (int(k.rsplit("_", 1)[1]) for k in milestones if k.startswith("ID_MOM_MS_RING_")),
        default=0,
    )
    t_count = max(0, turns - 1)
    return {
        "log": str(log_path),
        "turns": t_count,
        "mb": round(size_bytes / (1024 * 1024), 2),
        "kb_per_turn": round((size_bytes / 1024) / max(1, t_count), 1),
        "max_age": max_age,
        "max_stage": max_stage,
        "wardens_dead": wardens_dead,
        "rings_forged": rings_forged,
        "sealed": "ID_MOM_MS_SEALED" in milestones,
        "won": "ID_MOM_MS_WON" in milestones,
        "mist_seen": "ID_MOM_MS_MIST_SEEN" in milestones,
        "blight_cities_seen": "ID_MOM_MS_BLIGHT_CITY" in milestones,
        "night_falls": milestones["ID_MOM_MSG_ABYSS_NIGHT_FALLS"],
        "milestone_turns": milestone_turns,
    }


def summarize_sweep_dir(sweep_dir: Path) -> None:
    files = sorted(sweep_dir.glob("civ_*.json"))
    if not files:
        print(f"No civ_*.json files found in {sweep_dir}")
        return
    p0_counts = []
    surv = Counter()
    total = Counter()
    mb_per_run = []
    turns_per_run = []
    milestones_seen = Counter()
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        pc = d.get("player_cities", {})
        p0_counts.append(len(pc.get("0", [])))
        mb_per_run.append(d.get("log_bytes", 0) / (1024 * 1024))
        turns_per_run.append(d.get("turns_advanced", 0))
        for p in ("2", "3", "4", "5"):
            total[p] += 1
            if pc.get(p):
                surv[p] += 1
        ms = d.get("endgame_milestones")
        if ms:
            for k, v in ms.items():
                if v:
                    milestones_seen[k] += 1

    avg_turns = sum(turns_per_run) / max(1, len(turns_per_run))
    avg_mb = sum(mb_per_run) / max(1, len(mb_per_run))
    kb_pt = (avg_mb * 1024) / max(1, avg_turns)
    print(f"=== ENDGAME SCORECARD: {sweep_dir.name} ({len(files)} runs) ===")
    print(f"Avg turns: {avg_turns:.1f} | Avg log: {avg_mb:.1f} MB ({kb_pt:.1f} KB/turn)")
    print(f"P0 (Dark Queen / Barbarian) cities: min={min(p0_counts)} avg={sum(p0_counts)/len(p0_counts):.2f} max={max(p0_counts)}")
    print("AI slot survival: " + " ".join(f"P{p}:{surv[p]}/{total[p]}" for p in ("2", "3", "4", "5")))
    if milestones_seen:
        print("Endgame milestones seen across runs:", dict(milestones_seen))
    else:
        print("Endgame milestones: none recorded (wire mom_telemetry.slc to populate ID_MOM_MS_*)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Scenarios/mom endgame milestone scorecard")
    ap.add_argument("target", type=Path, help="Sweep results directory or civ3log000.txt file")
    args = ap.parse_args()
    if args.target.is_dir():
        summarize_sweep_dir(args.target)
    elif args.target.is_file():
        print(json.dumps(scan_log(args.target), indent=2))
    else:
        print(f"Not found: {args.target}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

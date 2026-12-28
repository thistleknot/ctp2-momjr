"""Compact LLM-readable summary table for Path B MOM_SNAP JSONL files."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

SPHERE = {0: "barb/dq", 1: "p1", 2: "p2", 3: "p3", 4: "p4", 5: "p5", 6: "p6", 7: "p7"}


def _popcount(x: int) -> int:
    return bin(int(x)).count("1")


def _fmt_race_mix(val: object) -> str:
    if not val:
        return "-"
    if isinstance(val, dict):
        parts = [f"{k}:{v}" for k, v in sorted(val.items()) if v]
        return ",".join(parts) if parts else "-"
    if isinstance(val, str):
        return val.strip() or "-"
    return str(val)


def main() -> int:
    ap = argparse.ArgumentParser(description="Summarize MOM_SNAP JSONL snapshots")
    ap.add_argument("snap_file", type=Path, help="Path to mom_snap.jsonl")
    ap.add_argument("--player", type=int, default=None, help="Filter to one player index")
    ap.add_argument("--limit", type=int, default=80, help="Max rows to print")
    args = ap.parse_args()

    if not args.snap_file.exists():
        print(f"Not found: {args.snap_file}")
        return 1

    rows = []
    by_p = defaultdict(list)
    seeds = set()
    race_mix_rows = 0
    for ln in args.snap_file.read_text(encoding="utf-8", errors="replace").splitlines():
        if not ln.startswith("{"):
            continue
        r = json.loads(ln)
        if args.player is not None and r.get("p") != args.player:
            continue
        rows.append(r)
        by_p[r.get("p")].append(r)
        if "master_seed" in r and r["master_seed"] is not None:
            seeds.add(str(r["master_seed"]))
        if _fmt_race_mix(r.get("race_mix")) != "-":
            race_mix_rows += 1

    seed_hdr = ",".join(sorted(seeds)) if seeds else "-"
    print(
        f"rows={len(rows)} players={sorted(by_p.keys())} "
        f"master_seed={seed_hdr} race_mix_rows={race_mix_rows}/{len(rows)} "
        f"file={args.snap_file}"
    )
    print(
        "  t   p     role age gov   gold cit    +/-  pop frt blg unt  "
        "hp_cur/hp_max adv wnd  mana rng gds sac stg wrd mst     seed race_mix"
    )
    for r in rows[: args.limit]:
        p = int(r.get("p", -1))
        role = SPHERE.get(p, f"p{p}")
        hp = f"{r.get('hp_cur', 0)}/{r.get('hp_max', 0)}"
        gl = f"+{r.get('gained', 0)}/-{r.get('lost', 0)}"
        rng = f"{r.get('rings_held', 0)}/{r.get('rings_forged', 0)}"
        raw_seed = r.get("master_seed")
        seed_str = "-" if raw_seed is None else str(raw_seed)
        race_str = _fmt_race_mix(r.get("race_mix"))
        print(
            f"{r.get('t',0):3d} {p:3d} {role:>8} {r.get('age',0):3d} {r.get('gov',0):3d} "
            f"{r.get('gold',0):6d} {r.get('cities',0):3d} {gl:>6} {r.get('pop',0):4d} "
            f"{r.get('forts',0):3d} {r.get('blight_cities',0):3d} {r.get('units',0):3d} "
            f"{hp:>14} {r.get('advances',0):3d} {r.get('wonders',0):3d} {r.get('mana',0):5d} "
            f"{rng:>3} {_popcount(r.get('goods_mask',0)):3d} {r.get('sacrifices',0):3d} "
            f"{r.get('stage',0):3d} {r.get('wardens_dead',0):3d} {r.get('mist_site',0):3d} "
            f"{seed_str:>8} {race_str}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Fast macro surrogate simulator fitted from real MOM_SNAP 25-turn JSONL transitions.

Runs thousands of lightweight evolutionary/bandit rollouts in seconds to screen
candidate balance directions (age pacing, p0 threat, sphere HP parity) before
verifying winners in real ctp2.exe Final-SDL.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

STATE_KEYS = ("age", "cities", "pop", "units", "hp_cur", "advances", "wonders", "mana")


def load_transitions(paths: list[Path]) -> list[tuple[int, dict, dict]]:
    """Extract (player, s_t, s_t+25) transition pairs across MOM_SNAP JSONL files."""
    import glob as _glob
    expanded: list[Path] = []
    for p in paths:
        s = str(p)
        if any(ch in s for ch in "*?"):
            expanded.extend(Path(m) for m in sorted(_glob.glob(s)))
        else:
            expanded.append(p)
    pairs: list[tuple[int, dict, dict]] = []
    for path in expanded:
        by_p: dict[int, list[dict]] = {}
        for ln in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if not ln.startswith("{"):
                continue
            r = json.loads(ln)
            p = int(r.get("p", -1))
            if p >= 0:
                by_p.setdefault(p, []).append(r)
        for p, rows in by_p.items():
            rows.sort(key=lambda x: int(x.get("t", 0)))
            for a, b in zip(rows, rows[1:]):
                if int(b.get("t", 0)) - int(a.get("t", 0)) == 25:
                    pairs.append((p, a, b))
    return pairs


def fit_deltas(pairs: list[tuple[int, dict, dict]]) -> dict[int, dict[str, tuple[float, float]]]:
    """Fit empirical (mean, std) 25-turn delta per player role across STATE_KEYS."""
    buckets: dict[int, dict[str, list[float]]] = {}
    for p, a, b in pairs:
        bp = buckets.setdefault(p, {k: [] for k in STATE_KEYS})
        for k in STATE_KEYS:
            bp[k].append(float(b.get(k, 0)) - float(a.get(k, 0)))

    stats: dict[int, dict[str, tuple[float, float]]] = {}
    for p, kmap in buckets.items():
        stats[p] = {}
        for k, vals in kmap.items():
            n = max(1, len(vals))
            mu = sum(vals) / n
            var = sum((v - mu) ** 2 for v in vals) / n
            stats[p][k] = (mu, math.sqrt(var))
    return stats


def rollout(
    stats: dict[int, dict[str, tuple[float, float]]],
    rng: random.Random,
    steps: int = 16,
    p0_hp_scale: float = 1.0,
    death_hp_scale: float = 1.0,
    adv_scale: float = 1.0,
) -> tuple[float, dict[int, dict[str, float]]]:
    """Simulate one game (steps * 25 turns) and return (score, final_states)."""
    st: dict[int, dict[str, float]] = {
        p: {k: (1.0 if k == "age" else 4.0 if k == "advances" else 0.0) for k in STATE_KEYS}
        for p in (0, 2, 3, 4, 5)
        if p in stats
    }
    for _ in range(steps):
        for p, s in st.items():
            for k in STATE_KEYS:
                mu, sd = stats[p][k]
                if k == "advances":
                    mu *= adv_scale
                elif k == "hp_cur" and p == 0:
                    mu *= p0_hp_scale
                elif k == "hp_cur" and p == 4:
                    mu *= death_hp_scale
                s[k] = max(0.0, s[k] + rng.gauss(mu, sd * 0.5))
            s["age"] = max(1.0, min(10.0, s["age"]))
            if s["cities"] <= 0 and p != 0:
                s["hp_cur"] = 0.0

    # Reward: Age 7 reached, p0 sustained threat, AI HP parity, Death survival
    ai_hps = [st[p]["hp_cur"] for p in (2, 3, 4, 5) if p in st]
    max_age = max((st[p]["age"] for p in (2, 3, 4, 5) if p in st), default=1.0)
    p0_hp = st.get(0, {}).get("hp_cur", 0.0)
    spread = (max(ai_hps) - min(ai_hps)) / max(1.0, sum(ai_hps) / max(1, len(ai_hps)))
    age_score = 1.0 - abs(max_age - 7.0) / 7.0
    p0_score = min(1.0, p0_hp / 3000.0)
    parity_score = max(0.0, 1.0 - spread * 0.5)
    score = 0.40 * age_score + 0.35 * p0_score + 0.25 * parity_score
    return score, st


def main() -> int:
    ap = argparse.ArgumentParser(description="MOM_SNAP macro surrogate simulator")
    ap.add_argument("snap_files", nargs="+", type=Path, help="MOM_SNAP JSONL files")
    ap.add_argument("--rollouts", type=int, default=10000)
    ap.add_argument("--steps", type=int, default=16, help="25t steps (16=400t, 32=800t)")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    pairs = load_transitions(args.snap_files)
    if not pairs:
        print("No 25-turn transitions found.")
        return 1
    stats = fit_deltas(pairs)
    print(f"Fitted {len(pairs)} transitions from {len(args.snap_files)} file(s) across players={sorted(stats.keys())}")

    rng = random.Random(args.seed)
    best: list[tuple[float, float, float, float]] = []
    for _ in range(args.rollouts):
        p0_s = rng.uniform(0.7, 2.2)
        d_s = rng.uniform(0.8, 1.8)
        a_s = rng.uniform(0.7, 1.4)
        sc, _ = rollout(stats, rng, steps=args.steps, p0_hp_scale=p0_s, death_hp_scale=d_s, adv_scale=a_s)
        best.append((sc, p0_s, d_s, a_s))

    best.sort(key=lambda x: x[0], reverse=True)
    top = best[:10]
    print(f"\nCompleted {args.rollouts} rollouts ({args.steps * 25}t horizon). Top 5 knob candidates:")
    for rank, (sc, p0_s, d_s, a_s) in enumerate(top[:5], 1):
        print(f"  #{rank} score={sc:.3f}  p0_hp_scale={p0_s:.2f}  death_hp_scale={d_s:.2f}  adv_scale={a_s:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

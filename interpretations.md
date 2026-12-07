# Current interpretations

- **2026-12-07 — Phase 4 changes no economy dial; it adds a combined-demand gate.** Basis: reference mid-game tribe (4 cities, pop 6, 2 nodes, rung 3, one rung-3 summon; assumed, not measured in game) nets about 100 mana/turn in Life (lowest school) against a median spell cost of 30 and a pool of 200, so the one-cast-per-3-5-turns floor is met without retuning. Dials stay until a playtest shows otherwise; `gate_mana_upkeep.py` assertion 16 now fails if a dial change breaks that floor.
- **2026-12-07 — Phase 3 research pacing is left NOT TESTED.** Basis: no in-game science-per-turn measurement exists; editing `advance_cost_bands.csv` would be a guess. Policy `research_pacing._status` records this.
- **2026-12-07 — `moo_qa_pipeline._run_baseline_comparison` accepts a staged tree whose failures are a subset of the live baseline.** Basis: its docstring says "reject new failures"; strict equality blocked a build that fixed one baseline failure (CONCEPT_STARVATION).

- **2026-11-15 — Dual Maps means the two source-defined MoM planes, Arcanus and Myrror; it does not add a third Abyss plane.** Basis: extracted ReMoM requirements F07-F10, UC-002/UC-003, the world entity model, and source loops over `NUM_PLANES`; no Abyss term was found in the extracted source search. An Abyss name/theme remains open for a later explicit requirement.

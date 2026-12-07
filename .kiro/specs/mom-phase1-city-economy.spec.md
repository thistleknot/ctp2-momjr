---
description: 'Phase 1: terrain-gated buildings, mana constants to policy, food/growth rebalance'
import:
  - mom-feature-roadmap
---

***definitions***

- :Terrain-Gating: is the mechanic where a building requires specific terrain types in the city radius.
- :Terrain-Prereq: is a new column in `improvements.csv` specifying required terrain.
- :Mana-Economy-Block: is a `mod_policy.json` section holding all mana constants (replacing scattered literals).
- :Build-Chain: is a sequence where each building unlocks the next (Sawmill → Foresters' Guild).

***implementation reqs***

- Add `terrain_prereq` to `improvements.csv` (values: `TERRAIN_FOREST`, `TERRAIN_HILL|TERRAIN_MOUNTAIN`, etc.).
- Generator emits gating into `mod_CanCityBuildBuilding` (existing SLIC hook).
- Promote all mana constants from `mom_magic.slc` literals into `mod_policy.json`:
  `MAGIC_BASE_PER_TURN` (10), `MAGIC_POP_COEF` (2), `MANA_NODE_BONUS` (5),
  `MomMagicMax` (200), `MomUpkeepRate` (2), `MomMagicSchoolPct[]`, `MomSummonCivPct[]`.
- Rebalance food/growth chain (Granary, Farmer's Market, Sawmill, Foresters' Guild).
- Extend `gate_mana_upkeep.py` to assert policy-sourced dials preserve ANCHOR-200.

***test reqs***

- City with no forest → Sawmill unbuildable.
- City with forest → Sawmill available.
- Mana policy produces identical gameplay to current literals (regression).
- `gate_mana_upkeep.py` passes with policy values.

***functional specs***

- A building with :Terrain-Prereq: MUST be unbuildable when terrain is absent.
- :Build-Chain:s MUST propagate: blocked prereq → all downstream blocked.
- :Mana-Economy-Block: MUST be the single source of truth for all mana constants.
- Food/growth rebalance MUST make city specialization measurably pay.

## Source

- `C:\Users\user\Documents\wiki\games\ctp2\mom min maxing.txt`
- MoM wiki buildings pages (~35 articles)

## Status (2026-12-07)

- **SHIPPED (`mana_economy`):** Single source for pool (200), upkeep, base/pop/node generation, school and summon percentages, building bonuses, and summon price curve (`summon_price_base` + `summon_price_rung_step` * rung). `gate_mana_upkeep.py` assertion 15 enforces policy/SLIC parity and the 200-pool anchor.
- **SHIPPED (Terrain-Gating & Build-Chains):** Imported Phase 2 `buildings_wiki.csv` (`d213b09`); wired `Sawmill`, `Foresters' Guild`, `Miners' Guild`, `Shipwrights' Guild`, and `Farmers' Market` into `improvements.csv` (`cell_index < 40`), `building_uniticon.csv`, `gl_descriptions.csv`; added `PrerequisiteBuilding` (`IMPROVE_SAWMILL` -> `Foresters' Guild`, `IMPROVE_GRANARY` -> `Farmers' Market`) to `tools/ctp2_generator.py`; regenerated `scen0000/default/gamedata/mom_gating.slc`, `buildings.txt`, and `mom.zip` (685 files).
- **SHIPPED (Food/Growth Rebalance):** `Granary` (`FoodPercent 0.1; StarvationProtection 2; RaiseOvercrowdingLevel 2; RaiseMaxPopulation 2`), `Farmers' Market` (`FoodPercent 0.2; FoodVat 2; RaiseOvercrowdingLevel 3; RaiseMaxPopulation 3; PrerequisiteBuilding IMPROVE_GRANARY`), `Foresters' Guild` (`FoodPercent 0.15; ProductionPercent 0.25; PrerequisiteBuilding IMPROVE_SAWMILL`). Live in-game playtest remains open.

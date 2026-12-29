# Playbook — Holistic 4-Tier Power-Tier Gating (`v9.3.0`)

**Status:** Approved architecture (Oracle `7995d5b0`, 2026-12-29). Supersedes ad-hoc per-unit checks after `v9.2.0` ships.

## 1. Unified 4-Tier Matrix

Every element obeys **`tier_ok = (Lore >= req) AND ((Building >= req) OR (Age >= age_override))`**, except where a **Hard Age Ceiling** overrides rushing. Sphere-neutral buildings only (Death/Chaos cannot build `PRIMAL_SOURCE`/`BEACON_OF_WISDOM`).

| Tier | Advance / Lore (`Advance.txt`) | City Building (`buildings.txt`) | Age Floor (`age.txt`) | Planning vs. Time Rule |
|---|---|---|---|---|
| **T1 Common** | `POTTERY` / `WARRIOR_CODE` / `*_MAGIC` (Rung 1, Age 1–2) | None (or `IMPROVE_LIBRARY` for scrolls) | Age 1 | Pure planning; no Age lock. |
| **T2 Trained** | `ALCHEMY` / `*_LORE` (Rung 1–2, Age 2–3) | `IMPROVE_LIBRARY` (350) | Age 3 | Early rush with Library; otherwise wait for Age 3. |
| **T3 Adept** | `*_ADEPT` / `*_MAGE` (Rung 2–3, Age 4–5) | `IMPROVE_UNIVERSITY` (400) | Age 5 | Rushable via University; `UNIT_FLOATING_ISLAND` keeps hard Age >= 3. |
| **T4 Mythic** | `*_WIZARD` / `*_MASTER` (Rung 4–5, Age 6–7) | `IMPROVE_UNIVERSITY` + `IMPROVE_WIZARDS_FORTRESS` (330) | **Hard Age >= 5** | **Time ceiling:** even rushing science cannot unlock T4 before Age 5. |

## 2. Mapping Across All 7 Dimensions

- **Summons & Mythic Units:**
  - **T1:** `SPRITES`, `SKELETONS`, `ZOMBIES`, `WARBEARS`, `GUARDIAN_SPIRIT`, `CRUSADER`, `GOBLIN`, `ORC`, `PHANTOM_WARRIORS` (Rung 1).
  - **T2:** `UNICORN`, `TEMPLAR`, `COCKATRICE`, `AIR_ELEMENTAL`, `CRYSTAL_GOLEM`, `WRAITH`, `VAMPIRE`, `GARGOYLE`, `OGRE`, `WEREWOLF` (Rung 2).
  - **T3:** `PEGASUS`, `BEHEMOTH`, `STORM_GIANT`, `BONE_GOLEM`, `DEMON`, `EFREET`, `TROLL`, **`UNIT_FLOATING_ISLAND`** (reclassified from Rung 1 to T3, hard Age >= 3).
  - **T4:** `DRACOLICH`, `DJINN`, `DROW`, `ARCHANGEL`, `GREAT_WYRM`, `STORM_DRAKE`, `UNDEAD_DRAGON`, `HYDRA` (Rung 4–5, hard Age >= 5).
- **Scrolls (25, 1-shot, cap 5, 25 mana):** **T1** `*_MAGIC` (85, Library) → **T2** `*_LORE` (95–105, University) → **T3** `*_ADEPT` (115, University + Age >= 4 or `WIZARDS_FORTRESS`).
- **Wands (15, 3-charge, cap 2, 35 mana/charge, live caster required):** **T1** `*_MAGIC` (Library) → **T2** `*_LORE` (University) → **T3** `*_ADEPT` (University + `WIZARDS_FORTRESS`).
- **Potions & Expedition Items (cap 5, 10 mana):** **T1** `POTION_HEALING`, `POTION_TORCH` → **T2** `STRENGTH`/`SPEED`/`IRON_SKIN`/`POISON`/`MANA_SURGE` (`ALCHEMY` + Library) → **T3** `POTION_GREEK_FIRE` (if activated).
- **Direct Spells (`'j'` menu):** `MomSpellHandRarity` 0→T1, 1→T2, 2→T3, 3→T4 (hard Age >= 5).
- **Highlander Rings & Wonders:** 5 Ring Wonders stay at `AGE_THREE` techs (`2400–2800`) with Box-Cox Age Curves; `ENTROPY_ENGINE` / `LEAGUE_OF_WIZARDS` (`7900`) are **T4**.
- **Tarot Fate Cards (`MomTarotOrder[78]`):** Already time-gated (`5→3→2→1→1→1→1`, 7 Abyss Decrees, Final Minor at Age 7). No building gate.

## 3. AI Parity & Minimal SLIC Blueprint

- Emit two **depth-1 sibling helpers** via `tools/ctp2_generator.py` (never nest — avoids CTP2 SLIC 2-level call-depth `0xC0000005` AV):
  - `int_f MomUnitPowerTier(int_t uType)` — pure `UnitDB()` lookup returning `1..4`.
  - `int_f MomCheckTierGate(city_t c, int_t p, int_t tier)` — builtins only (`GetPlayerAge`, `CityHasBuilding`).
- Upgrade `mom_ai_magic.slc` from `city 0` to an **all-cities scan** and pick the highest eligible **T1/T2/T3** item.
- Gate `UNIT_FLOATING_ISLAND` and T4 inline inside `MomSummonRoll` (already depth 1 from `BeginTurn`).
- Verify with `ctpedit.py sync-check` + `3×800×5` sandwich playtest (confirming 0 AVs, no T4 summon/Very Rare before Age 5, AI builds T2/T3 by Age 4+, 0 stranded civs).

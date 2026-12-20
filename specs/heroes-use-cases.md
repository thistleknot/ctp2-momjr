# Heroes Use Cases (`SUC-HERO-01..04`)

Status: IMPLEMENTING (D20–D22, 2026-12-19)
Supersedes: `specs/hero-scarcity.md`

## Requirements
- **HR-REQ-01:** Keep all 9 shipped heroes (`UNIT_ARIEL`, `UNIT_SERENA`, `UNIT_FREYA`, `UNIT_ALORRA`, `UNIT_JAFAR`, `UNIT_RJAK`, `UNIT_MALLEUS`, `UNIT_TAURON`, `UNIT_WARRAX`) and append the 35 MoM heroes from `momjr_csv/heroes.csv` (44 total `CantBuild` heroes, including the 5 school champions in `MomSummonSchoolHero`; excluding the 12 D21 non-hero rows).
- **HR-REQ-02:** Every hero is `CantBuild` (never city-buildable, excluded from AI city build lists).
- **HR-REQ-03:** Heroes are summoned via magic/spellbook mechanics (`SUC-HERO-01`) and never granted as dungeon/hut payouts (`BR-ABY-07`).
- **HR-REQ-04:** Heroes may carry magic items (`SUC-ABY-10`, `BR-ABY-05`); Ring/item stat bonuses are tracked in SLIC globals and re-applied on `BeginTurn` after save/reload.

## System Use Cases

### `SUC-HERO-01` — Summon Hero (School Champions & Roster)
- **Actor:** Wizard player (or AI magic system)
- **Main Flow:**
  1. Player invokes a hero summon (`MomSummonSchoolHero` / `MomSummonHeroUnit` in `mom_abyss_heroes.slc` for Life `Roland the Paladin`, Nature `Marcus the Ranger`, Sorcery `Zaldron the Sage`, Death `Ravashack the Necromancer`, Chaos `Bahgtru the Orc Warrior`, or the spellbook hero summon).
  2. System checks mana cost and player bounds (`1..7`), summons the hero unit at the player's capital or target tile via `CreateUnitFull`, and increments `MomHeroSummonCount[p]`.
- **Postcondition:** Hero unit is created for the player; `CantBuild` prevents city-queue construction.

### `SUC-HERO-02` — Hero Scarcity (`CantBuild` & Gating)
- **Main Flow:**
  1. Generator sets `CantBuild` on every unit in `unit_roles.heroes` (`tools/ctp2_generator.py`).
  2. `mom_gating.slc` rejects city production of hero units.
- **Postcondition:** `validate_scenario.py` and `mom_audit.py` confirm no hero is city-buildable.

### `SUC-HERO-03` — Hero Carried Items (`SUC-ABY-10`)
- **Main Flow:**
  1. Player activates a carried item (`mom_items.slc`, `MomRingMightStacks`) on a stack containing a hero.
  2. `BeginTurn` (`MomItemChargeClamp` / `MomHeroItemTick`) re-applies tracked bonuses after save/reload.

### `SUC-HERO-04` — Hero Exclusion from Dungeon Payouts
- **Main Flow:**
  1. `mom_abyss_dungeons.slc` draws only gold and abyssal monster encounters; no hero unit is ever in the dungeon reward table.

## Open Questions
| ID | Question | Status |
|---|---|---|
| OQ-HERO-01 | Do dedicated hero portraits/sprites get generated in a later art round? | OPEN (D22: reuse existing unit sprites for now) |
| OQ-HERO-02 | Does `MomHeroSummon` spawn at the capital in live gameplay? | NOT TESTED (no-headless order) |

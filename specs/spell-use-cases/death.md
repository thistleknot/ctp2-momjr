<!-- Spec: specs/spell-system-use-cases.md Layer 2 (SP-L2-death). Task: SP-L2-death. Basis: operator instruction 2026-12-10. -->
# Death sphere — spell system use cases

Scope: the 40 death rows of `momjr_csv/spells.csv`, in file order. Source branches: `SCEN0000/default/gamedata/mom_spellbook_cast.slc` (`MomCastSpell`). Unit movement: `SCEN0000/default/gamedata/Units.txt`. Builtins: `ctp2_program/ctp/ctp2.exe` (`grep -a -c`, presence of the name string only).

Verdict counts: 40 records; Matches 0, Gap 40, Open 0.

Cross-cutting facts, each tested against the branch source:
- Every death branch that charges mana does so before its effect. Twenty-three branches exist; all twenty-three charge first (for example `mom_spellbook_cast.slc:878`, `:907`, `:971`, `:1200`). BR-SP-01 fails across the sphere.
- The charged mana differs from the csv `overland_cost` in all 23 branches (for example Ghouls charges 10 at `:890`, csv says 80).
- No death summon is ledgered. `mom_spellbook_cast.slc` has no `MomCastSummonType`, `MomSummonRung` or `MomSpawnSphereUnit` reference (grep count 0). The eight death summons call `CreateUnit` directly, so they never register upkeep (spec `:27`-`:29`, BR-SP-07).
- No city check. Twelve summon or city branches read `GetCityByIndex(p, 0, tmpCity)` and use the city with no `CityIsValid` test (for example `:883`, `:891`, `:1115`).
- The target is the nearest rival city within mage range (`:63`-`:87`), not a chosen tile or unit. The unit-target spells (Black Channels, Cloak of Fear, Wraith Form) never select a unit.
- Seventeen death spells have no branch. The chain ends at `:1806` with no `else`, so these spells return with no message and no mana change. Spec `:31` requires an unavailable report.
- Two branches create a Guardian Spirit as their effect (Drain Power `:908`, Warp Node `:1124`). Spec `:30` forbids a Guardian Spirit fall-through.
- The branch never tests mana. The page file `mom_spellbook_death.slc` calls `MomNotEnoughMana` at lines 354-658; whether those calls gate the cast was not read for this sphere.

---

### SPELL_ANIMATE_DEAD — Animate Dead
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 50)
- Target and precondition: Dead unit (`--` in csv overland target; combat target). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. `MomCastSpell` returns with no message and no mana change (`mom_spellbook_cast.slc:1806-1807`); spec `:31` requires an unavailable report.
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Animate Dead" returns no branch

### SPELL_BERSERK — Berserk
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 30)
- Target and precondition: Friendly unit (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Berserk" returns no branch

### SPELL_BLACK_CHANNELS — Black Channels
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"; none found for the effect itself (`:206` names "Black Channels flag 5" only as a separate flag in the Cloak of Fear text)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 100 mana, 1 per turn (spells.csv)
- Target and precondition: Friendly normal unit (csv). The branch selects no unit.
- Effect created or changed: none. Branch charges 10 mana (`mom_spellbook_cast.slc:902`), then shows `MomSpellCast` (`:903`). No flag is set.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. No target check. Mana is charged and the success message shows whether or not a unit exists.
- SLIC branch: mom_spellbook_cast.slc:901-903 (spellId 93)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:902`) before any effect, sets no unit flag, and has no target check; csv cost 100.
- Evidence: mom_spellbook_cast.slc:901-903

### SPELL_BLACK_PRAYER — Black Prayer
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 35)
- Target and precondition: none (`--`). No branch checks anything.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Black Prayer" returns no branch

### SPELL_BLACK_SLEEP — Black Sleep
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 15)
- Target and precondition: Enemy unit (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Black Sleep" returns no branch

### SPELL_BLACK_WIND — Black Wind
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT, MESSAGE
- Cost / upkeep: 200 mana, 0 per turn (spells.csv)
- Target and precondition: Map square (csv). The branch uses the nearest rival city within mage range (`:63`-`:87`) as target, and requires a friendly Wraith within distance 1 of it (`:959`-`:969`).
- Effect created or changed: one rival unit on the target tile is killed by `KillUnit(bestKill)` (`:1100`) if the resistance roll (`:1094`-`:1098`) does not resist. Mana charged 30 (`:971`) before the kill. Units are the last non-owner unit found (`:974`-`:979`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no rival city in range shows `MomNoTargetInRange` with no charge (`:1110`). A rival city in range without a Wraith in range charges 30 mana (`:1107`) and shows `MomNoRequiredUnit` (`:1108`), with no unit affected.
- SLIC branch: mom_spellbook_cast.slc:957-1111 (spellId 100)
- Builtins used: GetUnitByIndex, Distance, GetUnitsAtLocation, GetUnitFromCell, KillUnit, Random, UnitDB, Message — in installed exe? yes (2, 6, 2, 2, 5, 8, 1, 21)
- Status: Gap: charges 30 mana (`:971`) before the kill, charges 30 again on the required-unit failure (`:1107`), and the target is a city, not the map square; csv cost 200.
- Evidence: mom_spellbook_cast.slc:957-1111; spell-effects-implementation.md:19-20

### SPELL_CLOAK_OF_FEAR — Cloak of Fear
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :72 "When an enemy melee attack resolves against a unit with Cloak of Fear"; :194 "Completed bounded implementation: Cloak of Fear (R129)" (names runtime flag 6); :34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 60 mana overland, 1 per turn (spells.csv; combat cost 12)
- Target and precondition: Friendly unit (csv). The branch selects no unit.
- Effect created or changed: none. The branch charges 10 mana (`mom_spellbook_cast.slc:878`) and shows `MomSpellCast` (`:879`). It sets no runtime flag; `:196` says the cast sets flag 6 and this branch does not.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. No unit target exists, so no failure is reachable; mana is charged on every cast.
- SLIC branch: mom_spellbook_cast.slc:877-879 (spellId 89)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:878`) and sets no unit flag, so the cast has no melee-suppression effect; csv cost 60.
- Evidence: mom_spellbook_cast.slc:877-879; spell-effects-implementation.md:72, :194-196

### SPELL_CLOUD_OF_SHADOW — Cloud of Shadow
- Shared use case: SUC-SP-05
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, BUILDING (not in model)
- Cost / upkeep: 150 mana, 3 per turn (spells.csv)
- Target and precondition: Friendly city (csv). The branch uses city index 0 (the capital) with no `CityIsValid` test (`:1115`).
- Effect created or changed: `IMPROVE_CITY_WALLS` built on city 0 if the city lacks it (`:1116`-`:1117`). Same building as Wall of Darkness (`:952`-`:953`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Mana is charged (`:1114`) before the city check and building check; if walls already exist, mana is spent and nothing changes.
- SLIC branch: mom_spellbook_cast.slc:1113-1119 (spellId 101)
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes (2, 2, 4, 1, 21)
- Status: Gap: charges 22 mana (`:1114`) before the building, no city validity check (`:1115`), and the effect is city walls, not the csv city enchantment; csv cost 150.
- Evidence: mom_spellbook_cast.slc:1113-1119

### SPELL_CRUEL_UNMINDING — Cruel Unminding
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 250 mana, 0 per turn (spells.csv)
- Target and precondition: Enemy wizard (csv). The branch uses the nearest rival city within mage range (`:63`-`:87`) and requires a friendly Lich within distance 1 of it (`:1153`-`:1163`).
- Effect created or changed: mana charged 50 (`:1165`); the target owner's MANA_POOL drops by 30, clamped at 0 (`:1166`-`:1171`). No unit is affected.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no rival city in range shows `MomNoTargetInRange` with no charge (`:1177`). A rival city in range without a Lich charges 50 mana (`:1174`) and shows `MomNoRequiredUnit` (`:1175`).
- SLIC branch: mom_spellbook_cast.slc:1151-1178 (spellId 106)
- Builtins used: GetUnitByIndex, Distance, UnitDB, Message — in installed exe? yes (2, 6, 1, 21)
- Status: Gap: charges 50 mana (`:1165`) before the drain, charges 50 again on the required-unit failure (`:1174`), and the drain is 30 mana where csv says 250; no unit effect exists.
- Evidence: mom_spellbook_cast.slc:1151-1178

### SPELL_CURSED_LANDS — Cursed Lands
- Shared use case: SUC-SP-07
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 150 mana, 2 per turn (spells.csv)
- Target and precondition: Enemy city (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; a flavour spell should still be castable and say so (SUC-SP-07), and this one is neither.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Cursed Lands" returns no branch

### SPELL_DARK_RITUALS — Dark Rituals
- Shared use case: SUC-SP-05
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, BUILDING (not in model), MESSAGE
- Cost / upkeep: 30 mana, 0 per turn (spells.csv)
- Target and precondition: Friendly city (csv). The branch uses city index 0 with no `CityIsValid` test (`:883`).
- Effect created or changed: `IMPROVE_BARRACKS` built on city 0 if absent (`:884`-`:885`). Mana charged 10 (`:882`) before the build.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Mana is charged even when barracks already exist; no message other than success.
- SLIC branch: mom_spellbook_cast.slc:881-887 (spellId 90)
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes (2, 2, 4, 1, 21)
- Status: Gap: charges 10 mana (`:882`) before the building, no city validity check (`:883`); csv cost 30.
- Evidence: mom_spellbook_cast.slc:881-887

### SPELL_DARKNESS — Darkness
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 25)
- Target and precondition: none (`--`)
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Darkness" returns only "Wall of Darkness"

### SPELL_DEATH_KNIGHTS — Death Knights
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Death Knights)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 600 mana, 8 per turn (spells.csv)
- Target and precondition: no target (`--`). Caster city 0 used with no `CityIsValid` test (`:1182`).
- Effect created or changed: UNIT_DEATH_KNIGHT created on city 0 (`mom_spellbook_cast.slc:1183`). Mana charged 120 (`:1181`) before the create. No ledger slot written.
- Placement or domain check (summons): UNIT_DEATH_KNIGHT, MovementType Land, Mountain (`Units.txt:2735`-`:2736`); city tile allowed? yes [inferred: city tiles are land; the city tile terrain was not read]
- Failure case: none. The create result is not checked, and mana is spent first. A failed create still costs 120 mana.
- SLIC branch: mom_spellbook_cast.slc:1180-1184 (spellId 107)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 120 mana (`:1181`) before the unit exists, bypasses the staged and ledgered spawn path (spec `:27`-`:29`), so upkeep 8 is never registered (BR-SP-07); csv cost 600.
- Evidence: mom_spellbook_cast.slc:1180-1184; Units.txt:2735-2736

### SPELL_DEATH_SPELL — Death Spell
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 50)
- Target and precondition: none (`--`)
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Death Spell" returns no branch

### SPELL_DEATH_WISH — Death Wish
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT, MESSAGE
- Cost / upkeep: 500 mana, 0 per turn (spells.csv)
- Target and precondition: nearest rival city within mage range (`:63`-`:87`); a friendly Death Knight within distance 1 of it (`:1188`-`:1198`).
- Effect created or changed: mana charged 100 (`:1200`) before the kill loop. The loop tests the first opposing unit on the target tile only: `ki = cellCount` (`:1326`) ends the loop after one pass. That unit is killed (`:1322`) unless the resistance roll (`:1317`-`:1319`) resists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: rival city in range without a Death Knight charges 100 mana (`:1331`) and shows `MomNoRequiredUnit` (`:1332`). Resisted kill shows `MomSpellResisted` (`:1324`) after the charge. No rival city in range shows `MomNoTargetInRange` (`:1334`) with no charge.
- SLIC branch: mom_spellbook_cast.slc:1186-1335 (spellId 108)
- Builtins used: GetUnitByIndex, Distance, GetUnitsAtLocation, GetUnitFromCell, KillUnit, Random, UnitDB, Message — in installed exe? yes (2, 6, 2, 2, 5, 8, 1, 21)
- Status: Gap: charges 100 mana (`:1200`) before the kill roll, charges 100 again on the required-unit failure (`:1331`); csv cost 500.
- Evidence: mom_spellbook_cast.slc:1186-1335

### SPELL_DEMON_LORD — Demon Lord
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Demon Lord)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 1000 mana, 15 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:1339`).
- Effect created or changed: UNIT_DEMON created on city 0 (`mom_spellbook_cast.slc:1340`). Mana charged 180 (`:1338`) before the create. No ledger slot written. The branch creates an Air demon, which the csv summon does not name.
- Placement or domain check (summons): UNIT_DEMON, MovementType Air (`Units.txt:2019`); city tile allowed? yes [inferred: Air movement is not water-restricted; the Air terrain set was not read]
- Failure case: none. The create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:1337-1341 (spellId 109)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 180 mana (`:1338`) before the unit exists, bypasses the ledgered spawn path (`:27`-`:29`), so upkeep 15 is never registered; csv cost 1000.
- Evidence: mom_spellbook_cast.slc:1337-1341; Units.txt:2019

### SPELL_DRAIN_POWER — Drain Power
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :30 "A fall-through branch must"; :147 "When Drain Power has a rival sphere city in the existing mage range" (specifies a mana drain of 50-150, no unit created)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, MESSAGE
- Cost / upkeep: 50 mana, 0 per turn (spells.csv)
- Target and precondition: nearest rival city within mage range (`:905`-`:906`, `:63`-`:87`). Without one, shows `MomNoTargetInRange` (`:911`).
- Effect created or changed: mana charged 10 (`:907`) before the effect. UNIT_GUARDIAN_SPIRIT created on the target tile (`:908`). The spec describes a mana drain, and this branch does not drain mana.
- Placement or domain check (summons): UNIT_GUARDIAN_SPIRIT, MovementType Land, Mountain (`Units.txt:1783`-`:1784`); target tile allowed? yes [inferred: a rival city tile is land; the city tile terrain was not read]
- Failure case: no target shows `MomNoTargetInRange` (`:911`) with no charge. A target that exists always creates the unit and shows success; the create result is not checked.
- SLIC branch: mom_spellbook_cast.slc:905-912 (spellId 94)
- Builtins used: CreateUnit, UnitDB, Message — in installed exe? yes (5, 1, 21)
- Status: Gap: creates a Guardian Spirit where spec `:147` requires a mana drain (and `:30` forbids a Guardian Spirit fall-through); charges 10 mana (`:907`) before the create; csv cost 50.
- Evidence: mom_spellbook_cast.slc:905-912; spell-effects-implementation.md:30, :145-147

### SPELL_ETERNAL_NIGHT — Eternal Night
- Shared use case: SUC-SP-04
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target" (global enchantments must persist only for the documented lifetime); none found by name (`:262` names only Time Stop among the global enchantments)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1000 mana, 15 per turn (spells.csv)
- Target and precondition: none (`--`). No precondition checked.
- Effect created or changed: mana charged 180 (`:1344`). `MomEnchantStack[110]` incremented up to 3 (`:1345`-`:1347`). Each rival player's MANA_POOL drops by 20 times the stack, clamped at 0 (`:1348`-`:1353`). This is a one-time drain at cast; no persistent enchantment state is set and no upkeep is charged.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. The charge and drain happen on every cast; no check exists to refuse.
- SLIC branch: mom_spellbook_cast.slc:1343-1354 (spellId 110)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 180 mana (`:1344`) before the rival drain, sets no lasting state, and charges no upkeep (BR-SP-07; csv upkeep 15); csv cost 1000.
- Evidence: mom_spellbook_cast.slc:1343-1354

### SPELL_EVIL_OMENS — Evil Omens
- Shared use case: SUC-SP-04
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target" (global enchantments must persist only for the documented lifetime); none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1100 mana, 10 per turn (spells.csv)
- Target and precondition: none (`--`). No precondition checked.
- Effect created or changed: mana charged 180 (`:1357`). `MomEnchantStack[111]` incremented up to 3 (`:1358`-`:1360`). Each rival player's MANA_POOL drops by 15 times the stack, clamped at 0 (`:1361`-`:1366`). One-time drain at cast; no lasting state, no upkeep.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. The charge and drain happen on every cast; no check exists to refuse.
- SLIC branch: mom_spellbook_cast.slc:1356-1367 (spellId 111)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 180 mana (`:1357`) before the rival drain, sets no lasting state, and charges no upkeep (BR-SP-07; csv upkeep 10); csv cost 1100.
- Evidence: mom_spellbook_cast.slc:1356-1367

### SPELL_EVIL_PRESENCE — Evil Presence
- Shared use case: SUC-SP-07
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 100 mana, 4 per turn (spells.csv)
- Target and precondition: Enemy city (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell is not castable and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Evil Presence" returns no branch

### SPELL_FAMINE — Famine
- Shared use case: SUC-SP-07
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 200 mana, 5 per turn (spells.csv)
- Target and precondition: Enemy city (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell is not castable and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Famine" returns no branch

### SPELL_GHOULS — Ghouls
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Ghouls)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 80 mana, 1 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:891`).
- Effect created or changed: UNIT_ZOMBIES created on city 0 (`mom_spellbook_cast.slc:892`). Mana charged 10 (`:890`) before the create. No ledger slot written.
- Placement or domain check (summons): UNIT_ZOMBIES, MovementType Land, Mountain (`Units.txt:45`-`:46`); city tile allowed? yes [inferred: city tiles are land; the city tile terrain was not read]
- Failure case: none. The create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:889-893 (spellId 91)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 10 mana (`:890`) before the unit exists, bypasses the ledgered spawn path (`:27`-`:29`), so upkeep 1 is never registered; csv cost 80.
- Evidence: mom_spellbook_cast.slc:889-893; Units.txt:45-46

### SPELL_LIFE_DRAIN — Life Drain
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 10)
- Target and precondition: Enemy unit (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Life Drain" returns no branch

### SPELL_LYCANTHROPY — Lycanthropy
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Lycanthropy)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 180 mana, 5 per turn (spells.csv)
- Target and precondition: csv target is Friendly normal unit; the branch checks no unit and uses city 0 with no `CityIsValid` test (`:916`).
- Effect created or changed: UNIT_MINION created on city 0 (`mom_spellbook_cast.slc:917`). The branch does not transform a friendly unit. Mana charged 18 (`:915`) before the create.
- Placement or domain check (summons): UNIT_MINION, MovementType Land, Mountain (`Units.txt:1971`-`:1972`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No target check, the create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:914-918 (spellId 95)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 18 mana (`:915`) before the unit exists, creates a Minion instead of transforming a unit, bypasses the ledgered spawn path (`:27`-`:29`), and never registers upkeep 5; csv cost 180.
- Evidence: mom_spellbook_cast.slc:914-918; Units.txt:1971-1972

### SPELL_MANA_LEAK — Mana Leak
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 20)
- Target and precondition: none (`--`)
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Mana Leak" returns no branch

### SPELL_NIGHT_STALKER — Night Stalker
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Night Stalker)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 250 mana, 5 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:922`).
- Effect created or changed: UNIT_WRAITH created on city 0 (`mom_spellbook_cast.slc:923`). Mana charged 25 (`:921`) before the create. No ledger slot written.
- Placement or domain check (summons): UNIT_WRAITH, MovementType Land, Mountain (`Units.txt:1319`-`:1320`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. The create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:920-924 (spellId 96)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 25 mana (`:921`) before the unit exists, bypasses the ledgered spawn path (`:27`-`:29`), so upkeep 5 is never registered; csv cost 250.
- Evidence: mom_spellbook_cast.slc:920-924; Units.txt:1319-1320

### SPELL_PESTILENCE — Pestilence
- Shared use case: SUC-SP-07
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 350 mana, 5 per turn (spells.csv)
- Target and precondition: Enemy city (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell is not castable and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Pestilence" returns no branch

### SPELL_POSSESSION — Possession
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 30)
- Target and precondition: Enemy unit (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Possession" returns no branch

### SPELL_SHADOW_DEMONS — Shadow Demons
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Shadow Demons)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 325 mana, 7 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:928`).
- Effect created or changed: UNIT_DEMON created on city 0 (`mom_spellbook_cast.slc:929`). Mana charged 32 (`:927`) before the create. No ledger slot written.
- Placement or domain check (summons): UNIT_DEMON, MovementType Air (`Units.txt:2019`); city tile allowed? yes [inferred: Air movement is not water-restricted; the Air terrain set was not read]
- Failure case: none. The create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:926-930 (spellId 97)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 32 mana (`:927`) before the unit exists, bypasses the ledgered spawn path (`:27`-`:29`), so upkeep 7 is never registered; csv cost 325.
- Evidence: mom_spellbook_cast.slc:926-930; Units.txt:2019

### SPELL_SKELETONS — Skeletons
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :87 "The Skeletons spell article MUST disclose"; :88 "The Skeletons spell article MUST disclose"; :153 "Partial source implementation: Skeletons ranged-attack immunity"; :265 "28 remaining summon aliases" (lists Skeletons)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 25 mana, 1 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:897`).
- Effect created or changed: UNIT_SKELETONS created on city 0 (`mom_spellbook_cast.slc:898`). Mana charged 10 (`:896`) before the create. No ledger slot written. Ranged-attack immunity, if any, comes from the unit record (`:84`), not from this branch; not checked here.
- Placement or domain check (summons): UNIT_SKELETONS, MovementType Land, Mountain (`Units.txt:2641`-`:2642`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. The create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:895-899 (spellId 92)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 10 mana (`:896`) before the unit exists, bypasses the ledgered spawn path (`:27`-`:29`), so upkeep 1 is never registered; csv cost 25. The spec's disclosure requirements (`:87`-`:88`) are not checked by this branch.
- Evidence: mom_spellbook_cast.slc:895-899; Units.txt:2641-2642; spell-effects-implementation.md:84, :87-88, :153

### SPELL_SUBVERSION — Subversion
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, MESSAGE
- Cost / upkeep: 100 mana, 0 per turn (spells.csv)
- Target and precondition: nearest rival city within mage range (`:933`, `:63`-`:87`). Without one, shows `MomNoTargetInRange` (`:946`).
- Effect created or changed: mana charged 10 (`:934`) before the effect. The unit at index 0 on the target tile, if owned by a rival (`:937`-`:938`), is killed (`:940`) and a unit of the same type is created for the caster on the same tile (`:941`). Only index 0 is considered.
- Placement or domain check (summons): CreateUnit uses the type of a unit already standing on `tgtLoc`, so placement is allowed by construction: yes
- Failure case: no target shows `MomNoTargetInRange` (`:946`) with no charge. Target found but the tile empty or the index-0 unit already the caster's: mana is spent (`:934`), `MomSpellCast` shows (`:944`), and nothing changes.
- SLIC branch: mom_spellbook_cast.slc:932-947 (spellId 98)
- Builtins used: GetUnitsAtLocation, GetUnitFromCell, KillUnit, CreateUnit, Message — in installed exe? yes (2, 2, 5, 5, 21)
- Status: Gap: charges 10 mana (`:934`) before the kill and create, and charges on the empty-tile and own-unit no-op paths; csv cost 100.
- Evidence: mom_spellbook_cast.slc:932-947

### SPELL_TERROR — Terror
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 20)
- Target and precondition: none (`--`)
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Terror" returns no branch

### SPELL_WALL_OF_DARKNESS — Wall of Darkness
- Shared use case: SUC-SP-05
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; none found by name (`:98` names Wall of Darkness only as a True Sight limit)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, BUILDING (not in model), MESSAGE
- Cost / upkeep: 200 mana overland, 5 per turn (spells.csv; combat cost 40)
- Target and precondition: Friendly city (csv). The branch uses city index 0 with no `CityIsValid` test (`:951`).
- Effect created or changed: `IMPROVE_CITY_WALLS` built on city 0 if absent (`:952`-`:953`). Mana charged 20 (`:950`) before the build.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Mana is charged even when walls already exist.
- SLIC branch: mom_spellbook_cast.slc:949-955 (spellId 99)
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes (2, 2, 4, 1, 21)
- Status: Gap: charges 20 mana (`:950`) before the building, no city validity check (`:951`); the effect is city walls, not the csv city enchantment; csv cost 200.
- Evidence: mom_spellbook_cast.slc:949-955

### SPELL_WARP_NODE — Warp Node
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :30 "A fall-through branch must"; :31 "When an included spell has no"; :263 "2 instant spells: Spell Blast and Warp Node" (says Warp Node is unavailable until a node-output surface exists)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, MESSAGE
- Cost / upkeep: 75 mana, 0 per turn (spells.csv)
- Target and precondition: Enemy node (csv). The branch uses the nearest rival city within mage range (`:1122`, `:63`-`:87`). Without one, shows `MomNoTargetInRange` (`:1127`).
- Effect created or changed: mana charged 11 (`:1123`) before the effect. UNIT_GUARDIAN_SPIRIT created on the target tile (`:1124`). No node is changed.
- Placement or domain check (summons): UNIT_GUARDIAN_SPIRIT, MovementType Land, Mountain (`Units.txt:1783`-`:1784`); target tile allowed? yes [inferred: a rival city tile is land; the city tile terrain was not read]
- Failure case: no target shows `MomNoTargetInRange` (`:1127`) with no charge. A target always creates the unit and shows success; the create result is not checked.
- SLIC branch: mom_spellbook_cast.slc:1121-1128 (spellId 102)
- Builtins used: CreateUnit, UnitDB, Message — in installed exe? yes (5, 1, 21)
- Status: Gap: creates a Guardian Spirit (forbidden by spec `:30`) where spec `:263` says the spell must be unavailable; charges 11 mana (`:1123`) before the create; csv cost 75.
- Evidence: mom_spellbook_cast.slc:1121-1128; spell-effects-implementation.md:30, :263

### SPELL_WEAKNESS — Weakness
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 5)
- Target and precondition: Enemy unit (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Weakness" returns no branch

### SPELL_WORD_OF_DEATH — Word of Death
- Shared use case: SUC-SP-03
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 40)
- Target and precondition: Enemy unit (csv). No branch checks it.
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Word of Death" returns no branch

### SPELL_WRACK — Wrack
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :31 "When an included spell has no"
- Entities touched: SPELL, UNIT, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 40)
- Target and precondition: none (`--`)
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none shown. No message, no mana change (`mom_spellbook_cast.slc:1806-1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in `mom_spellbook_cast.slc`; the spell has no effect and reports nothing.
- Evidence: mom_spellbook_cast.slc:1806-1807; whole-file grep for "Wrack" returns no branch

### SPELL_WRAITH_FORM — Wraith Form
- Shared use case: SUC-SP-02
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :34 "Runtime-only unit flags must be identified"; :94 "When Wraith Form is cast on a selected friendly unit"; :166 "Completed bounded implementation: Wraith Form" (names runtime flag 3)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 150 mana overland, 3 per turn (spells.csv; combat cost 30)
- Target and precondition: Friendly unit (csv). The branch selects no unit.
- Effect created or changed: none. The branch charges 22 mana (`mom_spellbook_cast.slc:1131`) and shows `MomSpellCast` (`:1132`). It sets no runtime flag; spec `:94` requires flag 3 on the selected unit.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. No unit target exists, so no failure is reachable; mana is charged on every cast.
- SLIC branch: mom_spellbook_cast.slc:1130-1133 (spellId 103)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 22 mana (`:1131`) and sets no flag, so the cast has no movement or immunity effect; csv cost 150.
- Evidence: mom_spellbook_cast.slc:1130-1133; spell-effects-implementation.md:94, :166-168

### SPELL_WRAITHS — Wraiths
- Shared use case: SUC-SP-01
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :265 "28 remaining summon aliases" (lists Wraiths)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 500 mana, 5 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:1136`).
- Effect created or changed: UNIT_WRAITH created on city 0 (`mom_spellbook_cast.slc:1137`). Mana charged 75 (`:1135`) before the create. No ledger slot written.
- Placement or domain check (summons): UNIT_WRAITH, MovementType Land, Mountain (`Units.txt:1319`-`:1320`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. The create result is not checked, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:1134-1138 (spellId 104)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 75 mana (`:1135`) before the unit exists, bypasses the ledgered spawn path (`:27`-`:29`), so upkeep 5 is never registered; csv cost 500.
- Evidence: mom_spellbook_cast.slc:1134-1138; Units.txt:1319-1320

### SPELL_ZOMBIE_MASTERY — Zombie Mastery
- Shared use case: SUC-SP-04
- Linked requirements: spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target" (global enchantments must persist only for the documented lifetime); none found by name
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, ENCHANTMENT_STATE, UNIT_TYPE, UNIT, MESSAGE
- Cost / upkeep: 800 mana, 40 per turn (spells.csv)
- Target and precondition: no target (`--`). City 0 used with no `CityIsValid` test (`:1145`).
- Effect created or changed: mana charged 120 (`:1141`). `MomEnchantStack[105]` incremented up to 3 (`:1142`-`:1144`). On every cast, UNIT_ZOMBIES is created on city 0 once per stack level (`:1146`-`:1148`). No persistent global state is kept beyond the stack counter, and no upkeep is charged.
- Placement or domain check (summons): UNIT_ZOMBIES, MovementType Land, Mountain (`Units.txt:45`-`:46`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. Zombies are created without a result check, and mana is spent first.
- SLIC branch: mom_spellbook_cast.slc:1140-1149 (spellId 105)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes (2, 1, 5, 21)
- Status: Gap: charges 120 mana (`:1141`) before the units, creates units on every cast rather than a lasting global effect, and charges no upkeep 40 (BR-SP-07); csv cost 800.
- Evidence: mom_spellbook_cast.slc:1140-1149; Units.txt:45-46

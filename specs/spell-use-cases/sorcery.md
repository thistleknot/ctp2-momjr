<!-- Spec: specs/spell-system-use-cases.md, Layer 2 (SP-L2-sorcery). Basis: operator instruction 2026-12-10. Task: SP-L2-sorcery. -->
# Sorcery spells: system use case records

Sources per record: `momjr_csv/spells.csv` row (line in Evidence), `scen0000/default/gamedata/mom_spellbook_cast.slc` branch (comment line), `Units.txt` MovementType, `ctp2_program/ctp/ctp2.exe` builtin presence.

Shared to all branches: the targeting preamble (`mom_spellbook_cast.slc:44-89`) finds the caster's best mage (range 2 arch mage, range 1 war mage) and the nearest enemy city in that range (`tgtFound`, `tgtLoc`, `tgtOwner`). Preamble builtins `GetUnitByIndex`, `UnitDB`, `IsPlayerAlive`, `GetCityByIndex`, `CityIsValid`, `Distance` are all present in the installed exe.

Shared to all sorcery spells: the sorcery page (`mom_spellbook_sorcery.slc`) calls `MomCastSpell` only for spell IDs 63-88 (26 spells). Its mana pre-check is a hardcoded number, not the CSV cost (e.g. `>= 10` for ID 63 at line 389, CSV cost 50; `>= 40` for ID 68 at line 484, CSV cost 400).

Shared to all 26 branches: the cast branch subtracts mana from `MomMagicCur[p]` before any effect is confirmed, unless it is noted otherwise in that record. Success message is `MomSpellCast` (`mom_spellbook_cast.slc:1811`). `MomNoTargetInRange` is commented as "no mage close enough to an enemy city" (`mom_spellbook_cast.slc:1829`) and is reused by branches whose failure is not about an enemy city.

---

### SPELL_AIR_ELEMENTAL — Air Elemental
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Combat tile". No code checks a combat tile for this spell.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): no creation site in code. UNIT_AIR_ELEMENTAL MovementType Air (Units.txt:2215). Tile allowed? n/a (nothing created).
- Failure case: The sorcery page has no cast call or confirm arm for this spell (`mom_spellbook_sorcery.slc` covers IDs 63-88 only). It cannot be cast from that page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:96; mom_spellbook_cast.slc (no `// Air Elemental (` comment); mom_spellbook_sorcery.slc (MomCastSpell calls for IDs 63-88 only); Units.txt:2215

### SPELL_AURA_OF_MAJESTY — Aura of Majesty
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:48 (When Aura of Majesty is cast), specs/spell-effects-implementation.md:49 (On each active owner's turn, Aura of Majesty), specs/spell-effects-implementation.md:50 (Aura of Majesty's active owner state), specs/spell-effects-implementation.md:51 (Aura of Majesty text)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE, DIPLOMACY_REGARD (not in model)
- Cost / upkeep: 400 mana, 5 per turn (spells.csv)
- Target and precondition: CSV target "--" (global). The branch checks no precondition.
- Effect created or changed: increments `MomEnchantStack[68]` up to 3 (`mom_spellbook_cast.slc:565-567`). No reader of `MomEnchantStack[68]` exists in any `.slc` or `.txt` under Scenarios/mom outside the cast file. No diplomatic relation changes in the branch. Upkeep is not charged or tracked in the branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Mana is subtracted unconditionally (line 564) and `MomSpellCast` is shown (line 568).
- SLIC branch: mom_spellbook_cast.slc:563
- Builtins used: Message — in installed exe? yes
- Status: Gap: subtracts 40 mana (line 564) where CSV cost is 400, and the only effect is a counter that no code reads.
- Evidence: mom_spellbook_cast.slc:563-568; momjr_csv/spells.csv:97

### SPELL_BANISH — Banish
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 20)
- Target and precondition: CSV target "Enemy fant. unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:98; mom_spellbook_cast.slc (no `// Banish (` comment); mom_spellbook_sorcery.slc

### SPELL_BLUR — Blur
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 25)
- Target and precondition: CSV target "--". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:99; mom_spellbook_cast.slc (no `// Blur (` comment); mom_spellbook_sorcery.slc

### SPELL_CONFUSION — Confusion
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 15)
- Target and precondition: CSV target "Enemy unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:100; mom_spellbook_cast.slc (no `// Confusion (` comment); mom_spellbook_sorcery.slc

### SPELL_COUNTER_MAGIC — Counter Magic
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 10)
- Target and precondition: CSV target "--". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:101; mom_spellbook_cast.slc (no `// Counter Magic (` comment); mom_spellbook_sorcery.slc

### SPELL_CREATURE_BINDING — Creature Binding
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 70)
- Target and precondition: CSV target "Enemy fant. unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:102; mom_spellbook_cast.slc (no `// Creature Binding (` comment); mom_spellbook_sorcery.slc

### SPELL_DISENCHANT_TRUE — Disenchant True
- Shared use case: SUC-SP-03 (CSV effect_kind is instant_damage; the description is a dispel)
- Linked requirements: specs/spell-effects-implementation.md:67 (When Disenchant True is cast), specs/spell-effects-implementation.md:68 (The Disenchant True confirmation and Great Library text), specs/spell-effects-implementation.md:79 (When Spell Lock is active on a rival unit)
- Entities touched: SPELL, TILE, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 50 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Map square". The branch reads no target and checks no enchantment.
- Effect created or changed: none. Lines 571-572 subtract mana and show `MomSpellCast`.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Mana is charged and success is shown whether or not anything was removed.
- SLIC branch: mom_spellbook_cast.slc:570
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 10 mana (line 571) where CSV cost is 50, and claims success while removing nothing.
- Evidence: mom_spellbook_cast.slc:570-572; momjr_csv/spells.csv:103 (description column empty)

### SPELL_DISJUNCTION_TRUE — Disjunction True
- Shared use case: SUC-SP-06
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 200 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Enemy global". Branch requires an enemy city in mage range (`tgtFound`, preamble). Otherwise shows `MomNoTargetInRange` (line 613).
- Effect created or changed: subtracts 50 mana from the target's owner, clamped at 0 (lines 607-609). No enchantment is removed; the branch has no enchantment list to act on.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no enemy city in range shows `MomNoTargetInRange` (line 613). Mana is not charged on that path.
- SLIC branch: mom_spellbook_cast.slc:604
- Builtins used: Message — in installed exe? yes
- Status: Gap: removes no enchantment; it drains 50 mana from the enemy owner instead, and charges 30 mana (line 606) before that effect where CSV cost is 200.
- Evidence: mom_spellbook_cast.slc:604-614; momjr_csv/spells.csv:104 (description column empty)

### SPELL_DISPEL_MAGIC_TRUE — Dispel Magic True
- Shared use case: SUC-SP-06
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 10)
- Target and precondition: CSV target "Enemy unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:105; mom_spellbook_cast.slc (no `// Dispel Magic (` comment); mom_spellbook_sorcery.slc

### SPELL_DJINN — Djinn
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:22 (When a summon branch creates a differently named unit record), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit), specs/spell-effects-implementation.md:28 (When the shared spawn helper cannot create and ledger), specs/spell-effects-implementation.md:30 (A fall-through branch must never create)
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, SUMMON_LEDGER_SLOT, MANA_POOL, PLAYER, MESSAGE
- Cost / upkeep: 650 mana, 17 per turn (spells.csv)
- Target and precondition: CSV target "--". Branch needs a caster city at index 0 (line 660). It checks no city validity.
- Effect created or changed: charges 130 mana (line 659), then `CreateUnit(p, UnitDB(UNIT_AIR_ELEMENTAL), city 0 location)` (line 661). The unit created is UNIT_AIR_ELEMENTAL, not UNIT_DJINN (Units.txt:3451 exists and is unused by the branch).
- Placement or domain check (summons): UNIT_AIR_ELEMENTAL, MovementType Air (Units.txt:2215). Tile allowed? yes: the unit is Air-only, not Sea or ShallowWater, so the city tile is not excluded by its movement type. The terrain rule for Air was not read.
- Failure case: no city at index 0 is not handled. The mana is charged before `CreateUnit` (line 659 before 661) and the success message is shown (line 662).
- SLIC branch: mom_spellbook_cast.slc:658
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes (all four)
- Status: Gap: creates an Air Elemental instead of a Djinn, and charges 130 mana (line 659, CSV cost 650) before `CreateUnit` with no city validity check.
- Evidence: mom_spellbook_cast.slc:658-662; Units.txt:2177, 2215, 3451, 3489; momjr_csv/spells.csv:106

### SPELL_ENCHANT_ROAD — Enchant Road
- Shared use case: SUC-SP-03 (CSV effect_kind is instant_damage; the description is a road effect)
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge)
- Entities touched: SPELL, TILE, PLAYER, MANA_POOL, MESSAGE, ROAD (not in model), GOLD (not in model)
- Cost / upkeep: 100 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Map square" (5x5 area). The branch reads no area and changes no road.
- Effect created or changed: charges 10 mana (line 575), gets city 0 (line 576; result unused), then `AddGold(p, 100)` (line 577). Grants 100 gold. No road is changed.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Success is shown (line 578) whether or not any road changed.
- SLIC branch: mom_spellbook_cast.slc:574
- Builtins used: GetCityByIndex, AddGold, Message — in installed exe? yes (all three)
- Status: Gap: the effect is 100 gold, not enchanted roads; charges 10 mana (line 575) where CSV cost is 100.
- Evidence: mom_spellbook_cast.slc:574-578; momjr_csv/spells.csv:107

### SPELL_FLIGHT — Flight
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:81 (When Flight is active on a friendly land-domain unit)
- Entities touched: SPELL, UNIT, MOVEMENT_TYPE, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 125 mana, 3 per turn (spells.csv; combat cost 25)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 12 mana (line 581) and shows success (line 582). No MovementType is changed.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Success is shown with no unit changed. Upkeep of 3 per turn is not charged or tracked in the branch.
- SLIC branch: mom_spellbook_cast.slc:580
- Builtins used: Message — in installed exe? yes
- Status: Gap: no unit is changed to flying; charges 12 mana (line 581) where CSV cost is 125.
- Evidence: mom_spellbook_cast.slc:580-582; momjr_csv/spells.csv:108

### SPELL_FLOATING_ISLAND — Floating Island
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:85 (When the Floating Island spell is cast), specs/spell-effects-implementation.md:86 (The Floating Island Great Library and confirmation text)
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, SUMMON_LEDGER_SLOT, MANA_POOL, PLAYER, MESSAGE
- Cost / upkeep: 50 mana, 5 per turn (spells.csv)
- Target and precondition: CSV target "Map square". The branch creates the unit on caster city 0's tile, not on the target square, and checks no city validity.
- Effect created or changed: charges 10 mana (line 513), gets city 0 (line 514), then `CreateUnit(p, UnitDB(UNIT_AIRSHIP), city 0 location)` (line 515). The CSV row names no unit ident; the unit created is UNIT_AIRSHIP.
- Placement or domain check (summons): UNIT_AIRSHIP, MovementType Air (Units.txt:1592). Tile allowed? yes: the unit is Air-only and not water-restricted. The terrain rule for Air was not read.
- Failure case: no city at index 0 is not handled. Mana is charged before `CreateUnit` (line 513 before 515). Success is shown (line 516).
- SLIC branch: mom_spellbook_cast.slc:512
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes (all four)
- Status: Gap: charges 10 mana (line 513, CSV cost 50) before `CreateUnit` with no city validity check, and creates an Airship on the city tile rather than a floating island on the target square.
- Evidence: mom_spellbook_cast.slc:512-516; Units.txt:1554, 1592; momjr_csv/spells.csv:109

### SPELL_FLYING_FORTRESS — Flying Fortress
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:21 (When a proxy differs from the source spell)
- Entities touched: SPELL, CITY, PLAYER, MANA_POOL, MESSAGE, BUILDING (not in model)
- Cost / upkeep: 500 mana, 25 per turn (spells.csv)
- Target and precondition: CSV target "Friendly city". The branch uses caster city 0 and checks no city validity.
- Effect created or changed: charges 100 mana (line 665), then if the city lacks `IMPROVE_COASTAL_FORTRESS` creates that building (lines 667-668). Flying Fortress's stated rule (units without Flying may not enter the city in combat) is not in the branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city at index 0 is not handled. Mana is charged before the building is created (line 665 before 668). Success is shown (line 670).
- SLIC branch: mom_spellbook_cast.slc:664
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes (all five)
- Status: Gap: the effect is a coastal fortress building, not the stated combat rule; charges 100 mana (line 665, CSV cost 500) before the building is created, with no city validity check.
- Evidence: mom_spellbook_cast.slc:664-670; momjr_csv/spells.csv:110

### SPELL_GREAT_UNSUMMONING — Great Unsummoning
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge)
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 1000 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "--" and effect "each Fantastic Unit in the world". The branch needs an enemy city in mage range (`tgtFound`), and a caster UNIT_AIR_ELEMENTAL within distance 2 of that city tile (lines 674-684).
- Effect created or changed: with the bound unit present, charges 180 mana (line 686), then runs over the units on the target tile. The loop ends after the first opposing unit on that tile (line 803 sets the loop counter to its end). Each opposing unit is killed only if its resistance roll fails (lines 794-799). It does not reach every Fantastic Unit in the world.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: target present but no bound Air Elemental: charges 180 mana (line 808) and shows `MomNoRequiredUnit` (line 809). Mana is spent on failure. No target: `MomNoTargetInRange` (line 811), no charge.
- SLIC branch: mom_spellbook_cast.slc:672
- Builtins used: GetUnitByIndex, UnitDB, Distance, GetUnitsAtLocation, GetUnitFromCell, KillUnit, Random, Message — in installed exe? yes (all eight)
- Status: Gap: kills at most one enemy unit on one tile, not all Fantastic Units in the world; charges 180 mana (lines 686, 808) where CSV cost is 1000, and charges on the no-bound-unit failure (line 808).
- Evidence: mom_spellbook_cast.slc:672-812 (charge 686, loop exit 803, failure charge 808); momjr_csv/spells.csv:111

### SPELL_GUARDIAN_WIND — Guardian Wind
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 50 mana, 2 per turn (spells.csv; combat cost 10)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 10 mana (line 519), shows success (line 520).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Success is shown with no unit changed.
- SLIC branch: mom_spellbook_cast.slc:518
- Builtins used: Message — in installed exe? yes
- Status: Gap: no missile immunity is granted; charges 10 mana (line 519) where CSV cost is 50.
- Evidence: mom_spellbook_cast.slc:518-520; momjr_csv/spells.csv:112

### SPELL_HASTE — Haste
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 50)
- Target and precondition: CSV target "Friendly unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:113; mom_spellbook_cast.slc (no `// Haste (` comment); mom_spellbook_sorcery.slc

### SPELL_INVISIBILITY — Invisibility
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:102 (When Invisibility is cast on a valid selected friendly unit), specs/spell-effects-implementation.md:103 (When an attacker without the mod's True Sight flag attacks), specs/spell-effects-implementation.md:104 (The Invisibility spell and Great Library text), specs/spell-effects-implementation.md:105 (Given a positive attack value against an Invisibility-enchanted defender), specs/spell-effects-implementation.md:106 (Given a one-point attack value against an Invisibility-enchanted defender), specs/spell-effects-implementation.md:107 (Given an attacker with True Sight against an Invisibility-enchanted defender)
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 175 mana, 10 per turn (spells.csv; combat cost 35)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 26 mana (line 617), shows success (line 618).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch.
- SLIC branch: mom_spellbook_cast.slc:616
- Builtins used: Message — in installed exe? yes
- Status: Gap: no invisibility is granted; charges 26 mana (line 617) where CSV cost is 175.
- Evidence: mom_spellbook_cast.slc:616-618; momjr_csv/spells.csv:114

### SPELL_MAGIC_IMMUNITY — Magic Immunity
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:70 (When Magic Immunity is cast), specs/spell-effects-implementation.md:71 (When Magic Immunity is active)
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 250 mana, 5 per turn (spells.csv; combat cost 50)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 37 mana (line 621), shows success (line 622).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch.
- SLIC branch: mom_spellbook_cast.slc:620
- Builtins used: Message — in installed exe? yes
- Status: Gap: no magic immunity is granted; charges 37 mana (line 621) where CSV cost is 250.
- Evidence: mom_spellbook_cast.slc:620-622; momjr_csv/spells.csv:115

### SPELL_MASS_INVISIBILITY — Mass Invisibility
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 80)
- Target and precondition: CSV target "--". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:116; mom_spellbook_cast.slc (no `// Mass Invisibility (` comment); mom_spellbook_sorcery.slc

### SPELL_MIND_STORM — Mind Storm
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 35)
- Target and precondition: CSV target "Enemy unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:117; mom_spellbook_cast.slc (no `// Mind Storm (` comment); mom_spellbook_sorcery.slc

### SPELL_NAGAS — Nagas
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:22 (When a summon branch creates a differently named unit record), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit), specs/spell-effects-implementation.md:28 (When the shared spawn helper cannot create and ledger), specs/spell-effects-implementation.md:30 (A fall-through branch must never create)
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, SUMMON_LEDGER_SLOT, MANA_POOL, PLAYER, MESSAGE
- Cost / upkeep: 100 mana, 2 per turn (spells.csv)
- Target and precondition: a water tile (IsWater) next to one of the caster's cities that holds no units (lines 528-546). If none exists, the cast fails.
- Effect created or changed: charges 10 mana (line 548), then `CreateUnit(p, UnitDB(UNIT_MERFOLK), tgtLoc)` (line 549). The 2-per-turn upkeep is not charged or tracked in the branch.
- Placement or domain check (summons): UNIT_MERFOLK, MovementType Sea and ShallowWater (Units.txt:2550-2551). Tile allowed? yes: the tile is chosen by the `IsWater` gate (line 536) and has no units (line 537). The `IsWater` terrain set was not read.
- Failure case: no free water tile next to a city shows `MomNoTargetInRange` (line 552). That message is commented as "no mage close enough to an enemy city" (line 1829), so the player is told the wrong reason. No mana is charged on this path.
- SLIC branch: mom_spellbook_cast.slc:522
- Builtins used: GetCityByIndex, CityIsValid, GetNeighbor, IsWater, GetUnitsAtLocation, CreateUnit, UnitDB, Message — in installed exe? yes (all eight)
- Status: Gap: charges 10 mana (line 548) before `CreateUnit` (line 549), which returns no result the branch checks, and CSV cost is 100. Placement logic is sound.
- Evidence: mom_spellbook_cast.slc:522-553; Units.txt:2512, 2550-2551; momjr_csv/spells.csv:118

### SPELL_PHANTOM_BEAST — Phantom Beast
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 35)
- Target and precondition: CSV target "Combat tile". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (no creation site in code)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:119; mom_spellbook_cast.slc (no `// Phantom Beast (` comment); mom_spellbook_sorcery.slc

### SPELL_PHANTOM_WARRIORS — Phantom Warriors
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 10)
- Target and precondition: CSV target "Combat tile". No code path for this spell. (UNIT_PHANTOM_WARRIORS is created by Stasis, not by this spell.)
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (no creation site for this spell)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:120; mom_spellbook_cast.slc (no `// Phantom Warriors (` comment); mom_spellbook_sorcery.slc

### SPELL_PSIONIC_BLAST — Psionic Blast
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 10)
- Target and precondition: CSV target "Enemy unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:121; mom_spellbook_cast.slc (no `// Psionic Blast (` comment); mom_spellbook_sorcery.slc

### SPELL_RESIST_MAGIC — Resist Magic
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:69 (When Resist Magic is cast)
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 25 mana, 1 per turn (spells.csv; combat cost 5)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 10 mana (line 556), shows success (line 557).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch.
- SLIC branch: mom_spellbook_cast.slc:555
- Builtins used: Message — in installed exe? yes
- Status: Gap: no +5 bonus is granted to any unit; charges 10 mana (line 556) where CSV cost is 25.
- Evidence: mom_spellbook_cast.slc:555-557; momjr_csv/spells.csv:122

### SPELL_SKY_DRAKE — Sky Drake
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:22 (When a summon branch creates a differently named unit record), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit), specs/spell-effects-implementation.md:28 (When the shared spawn helper cannot create and ledger), specs/spell-effects-implementation.md:30 (A fall-through branch must never create)
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, SUMMON_LEDGER_SLOT, MANA_POOL, PLAYER, MESSAGE
- Cost / upkeep: 1000 mana, 25 per turn (spells.csv)
- Target and precondition: CSV target "--". Branch uses caster city 0 and checks no city validity.
- Effect created or changed: charges 180 mana (line 815), then `CreateUnit(p, UnitDB(UNIT_STORM_DRAKE), city 0 location)` (line 817). UNIT_SKY_DRAKE does not exist in Units.txt (no match); the branch creates UNIT_STORM_DRAKE (Units.txt:2220).
- Placement or domain check (summons): UNIT_STORM_DRAKE, MovementType Air (Units.txt:2258). Tile allowed? yes: Air-only, not water-restricted. The terrain rule for Air was not read.
- Failure case: no city at index 0 is not handled. Mana is charged before `CreateUnit` (line 815 before 817). Success is shown (line 818).
- SLIC branch: mom_spellbook_cast.slc:814
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes (all four)
- Status: Gap: charges 180 mana (line 815, CSV cost 1000) before `CreateUnit` with no city validity check.
- Evidence: mom_spellbook_cast.slc:814-818; Units.txt:2220, 2258 (no UNIT_SKY_DRAKE block); momjr_csv/spells.csv:123

### SPELL_SPELL_BINDING — Spell Binding
- Shared use case: SUC-SP-03 (CSV effect_kind is instant_damage; the description is a global-enchantment transfer)
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge)
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 1000 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Enemy global". The branch needs an enemy city in mage range (`tgtFound`) and a caster UNIT_WARLOCK within distance 2 of it (lines 822-832).
- Effect created or changed: with the bound unit present, charges 180 mana (line 834), then subtracts 50 mana from the target owner, clamped at 0 (lines 835-839). No global enchantment is transferred; the branch holds no enchantment to transfer.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: target present but no bound Warlock: charges 180 mana (line 843) and shows `MomNoRequiredUnit` (line 844). No target: `MomNoTargetInRange` (line 846), no charge.
- SLIC branch: mom_spellbook_cast.slc:820
- Builtins used: GetUnitByIndex, UnitDB, Distance, Message — in installed exe? yes (all four)
- Status: Gap: transfers no global enchantment; drains 50 mana from the enemy owner instead; charges 180 mana (lines 834, 843) where CSV cost is 1000, and charges on the no-bound-unit failure.
- Evidence: mom_spellbook_cast.slc:820-847; momjr_csv/spells.csv:124

### SPELL_SPELL_BLAST — Spell Blast
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:30 (A fall-through branch must never create)
- Entities touched: SPELL, UNIT_TYPE, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 50 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Enemy wizard". The branch needs an enemy city in mage range (`tgtFound`); the city tile is the target.
- Effect created or changed: with target present, charges 10 mana (line 586), then `CreateUnit(p, UnitDB(UNIT_GUARDIAN_SPIRIT), tgtLoc)` (line 587). The branch creates a Guardian Spirit on the enemy city tile. It does not counter a spell being cast.
- Placement or domain check (summons): UNIT_GUARDIAN_SPIRIT, MovementType Land and Mountain (Units.txt:1783-1784). Tile allowed? unknown: the enemy city tile's terrain was not read, and the branch does not check it.
- Failure case: no target in range shows `MomNoTargetInRange` (line 590) with no charge (the charge is inside the `tgtFound` branch only).
- SLIC branch: mom_spellbook_cast.slc:584
- Builtins used: CreateUnit, UnitDB, Message — in installed exe? yes (all three)
- Status: Gap: creates a unit instead of countering a spell; charges 10 mana (line 586, CSV cost 50) before `CreateUnit` (line 587).
- Evidence: mom_spellbook_cast.slc:584-591; Units.txt:1742, 1783-1784; momjr_csv/spells.csv:125

### SPELL_SPELL_LOCK — Spell Lock
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:79 (When Spell Lock is active on a rival unit)
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 100 mana, 1 per turn (spells.csv; combat cost 20)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 10 mana (line 594), shows success (line 595).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch.
- SLIC branch: mom_spellbook_cast.slc:593
- Builtins used: Message — in installed exe? yes
- Status: Gap: no enchantment is protected from dispel; charges 10 mana (line 594) where CSV cost is 100.
- Evidence: mom_spellbook_cast.slc:593-595; momjr_csv/spells.csv:126

### SPELL_SPELL_WARD — Spell Ward
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:21 (When a proxy differs from the source spell)
- Entities touched: SPELL, CITY, PLAYER, MANA_POOL, MESSAGE, BUILDING (not in model)
- Cost / upkeep: 350 mana, 5 per turn (spells.csv)
- Target and precondition: CSV target "Friendly city". The branch uses caster city 0 and checks no city validity.
- Effect created or changed: charges 70 mana (line 850), then builds `IMPROVE_CITY_WALLS` if absent (lines 852-853). City walls are not the stated protection from Fantastic Units and overland spells.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city at index 0 is not handled. Mana is charged before the building is created (line 850 before 853). Success is shown (line 855).
- SLIC branch: mom_spellbook_cast.slc:849
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes (all five)
- Status: Gap: the effect is city walls, not spell protection; charges 70 mana (line 850, CSV cost 350) before the building is created, with no city validity check.
- Evidence: mom_spellbook_cast.slc:849-855; momjr_csv/spells.csv:127

### SPELL_STASIS — Stasis
- Shared use case: SUC-SP-03 (CSV effect_kind is instant_damage; the description is a motionless-units effect)
- Linked requirements: specs/spell-effects-implementation.md:30 (A fall-through branch must never create), specs/spell-effects-implementation.md:77 (When Stasis has no implemented unit-turn suppression effect)
- Entities touched: SPELL, UNIT_TYPE, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 250 mana, 0 per turn (spells.csv)
- Target and precondition: CSV target "Map square". The branch needs an enemy city in mage range (`tgtFound`) and a caster UNIT_STORM_DRAKE within distance 2 of the target (lines 626-636). The target is then the enemy city tile.
- Effect created or changed: with the bound drake present, charges 37 mana (line 638), then `CreateUnit(p, UnitDB(UNIT_PHANTOM_WARRIORS), tgtLoc)` (line 639). No unit is made motionless.
- Placement or domain check (summons): UNIT_PHANTOM_WARRIORS, MovementType Land and Mountain (Units.txt:198-199). Tile allowed? unknown: the target tile's terrain is not read and the branch does not check it.
- Failure case: target present but no bound drake: charges 37 mana (line 642) and shows `MomNoRequiredUnit` (line 643). No target: `MomNoTargetInRange` (line 645), no charge.
- SLIC branch: mom_spellbook_cast.slc:624
- Builtins used: GetUnitByIndex, UnitDB, Distance, CreateUnit, Message — in installed exe? yes (all five)
- Status: Gap: creates Phantom Warriors instead of making units motionless; charges 37 mana (lines 638, 642) where CSV cost is 250, and charges on the no-bound-unit failure (line 642).
- Evidence: mom_spellbook_cast.slc:624-646; Units.txt:157, 198-199; momjr_csv/spells.csv:128

### SPELL_STORM_GIANT — Storm Giant
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:22 (When a summon branch creates a differently named unit record), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit), specs/spell-effects-implementation.md:28 (When the shared spawn helper cannot create and ledger), specs/spell-effects-implementation.md:30 (A fall-through branch must never create)
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, SUMMON_LEDGER_SLOT, MANA_POOL, PLAYER, MESSAGE
- Cost / upkeep: 500 mana, 10 per turn (spells.csv)
- Target and precondition: CSV target "--". Branch uses caster city 0 and checks no city validity.
- Effect created or changed: charges 75 mana (line 649), then `CreateUnit(p, UnitDB(UNIT_STORM_GIANT), city 0 location)` (line 651).
- Placement or domain check (summons): UNIT_STORM_GIANT, MovementType Land and Mountain (Units.txt:2167-2168). Tile allowed? unknown: city 0's tile terrain was not read. The unit cannot enter Sea or ShallowWater, so a water city tile would be a Gap.
- Failure case: no city at index 0 is not handled. Mana is charged before `CreateUnit` (line 649 before 651). Success is shown (line 652).
- SLIC branch: mom_spellbook_cast.slc:648
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes (all four)
- Status: Gap: charges 75 mana (line 649, CSV cost 500) before `CreateUnit` with no city validity check.
- Evidence: mom_spellbook_cast.slc:648-652; Units.txt:2126, 2167-2168; momjr_csv/spells.csv:129

### SPELL_SUPPRESS_MAGIC — Suppress Magic
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1250 mana, 50 per turn (spells.csv)
- Target and precondition: CSV target "--" (global). The branch checks no precondition.
- Effect created or changed: charges 180 mana (line 858). Increments `MomEnchantStack[87]` up to 3 (lines 859-861). Subtracts `25 * MomEnchantStack[87]` mana from each rival, clamped at 0 (lines 862-867). No overland spell is made to fizzle; the stack is read only by the mana subtraction at line 864.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Success is shown (line 868).
- SLIC branch: mom_spellbook_cast.slc:857
- Builtins used: Message — in installed exe? yes
- Status: Gap: the effect is a mana drain on rivals, not spell fizzling; charges 180 mana (line 858) where CSV cost is 1250.
- Evidence: mom_spellbook_cast.slc:857-868; momjr_csv/spells.csv:130

### SPELL_TIME_STOP — Time Stop
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge), specs/spell-effects-implementation.md:26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE, TURN (not in model)
- Cost / upkeep: 1500 mana, 200 per turn (spells.csv)
- Target and precondition: CSV target "--" (global). The branch checks no precondition.
- Effect created or changed: charges 180 mana (line 871). Increments `MomEnchantStack[88]` up to 3 (lines 872-874). No code reads `MomEnchantStack[88]` outside this branch, so rival turns are not skipped.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Success is shown (line 875).
- SLIC branch: mom_spellbook_cast.slc:870
- Builtins used: Message — in installed exe? yes
- Status: Gap: no rival turn is skipped; charges 180 mana (line 871) where CSV cost is 1500.
- Evidence: mom_spellbook_cast.slc:870-875; momjr_csv/spells.csv:131

### SPELL_VERTIGO — Vertigo
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 25)
- Target and precondition: CSV target "Enemy unit". No code path.
- Effect created or changed: none. No branch exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast call or confirm arm for this ID in the sorcery page. Nothing charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch
- Evidence: momjr_csv/spells.csv:132; mom_spellbook_cast.slc (no `// Vertigo (` comment); mom_spellbook_sorcery.slc

### SPELL_WIND_MASTERY — Wind Mastery
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:56 (When Wind Mastery is cast), specs/spell-effects-implementation.md:57 (On movement allowance calculation), specs/spell-effects-implementation.md:58 (Wind Mastery eligibility), specs/spell-effects-implementation.md:59 (Each active Wind Mastery owner), specs/spell-effects-implementation.md:60 (Wind Mastery confirmation and Great Library text)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, UNIT, CARGO_CAPACITY (not in model)
- Cost / upkeep: 400 mana, 5 per turn (spells.csv)
- Target and precondition: CSV target "--" (global). The branch checks no precondition.
- Effect created or changed: charges 40 mana (line 598). Increments `MomEnchantStack[74]` up to 3 (lines 599-601). No code reads `MomEnchantStack[74]` outside this branch. No ship's movement changes.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch. Success is shown (line 602).
- SLIC branch: mom_spellbook_cast.slc:597
- Builtins used: Message — in installed exe? yes
- Status: Gap: no ship movement is changed; charges 40 mana (line 598) where CSV cost is 400.
- Evidence: mom_spellbook_cast.slc:597-602; momjr_csv/spells.csv:133

### SPELL_WIND_WALKING — Wind Walking
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:82 (When Wind Walking is active on an eligible friendly unit)
- Entities touched: SPELL, UNIT, MOVEMENT_TYPE, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 250 mana, 10 per turn (spells.csv)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit.
- Effect created or changed: none. Charges 37 mana (line 655), shows success (line 656). No Air movement is granted.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch.
- SLIC branch: mom_spellbook_cast.slc:654
- Builtins used: Message — in installed exe? yes
- Status: Gap: no unit is given Air movement; charges 37 mana (line 655) where CSV cost is 250.
- Evidence: mom_spellbook_cast.slc:654-656; momjr_csv/spells.csv:134

### SPELL_WORD_OF_RECALL — Word of Recall
- Shared use case: SUC-SP-03 (CSV effect_kind is instant_damage; the description is a unit return to town)
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid), specs/spell-effects-implementation.md:20 (When a cast succeeds, it must charge)
- Entities touched: SPELL, UNIT, CITY, PLAYER, MANA_POOL, MESSAGE, TOWN (not in model)
- Cost / upkeep: 20 mana, 0 per turn (spells.csv; combat cost 20)
- Target and precondition: CSV target "Friendly unit". The branch selects no unit and no town.
- Effect created or changed: none. Charges 10 mana (line 560), shows success (line 561). No unit is returned.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none in branch.
- SLIC branch: mom_spellbook_cast.slc:559
- Builtins used: Message — in installed exe? yes
- Status: Gap: no unit is returned to a town; charges 10 mana (line 560) where CSV cost is 20.
- Evidence: mom_spellbook_cast.slc:559-561; momjr_csv/spells.csv:135

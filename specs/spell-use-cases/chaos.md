<!-- Spec: specs/spell-system-use-cases.md (SUC-SP-01..07, BR-SP-01..07, record format) · Task: SP-L2-chaos -->
# Chaos sphere — spell system use case records

Source rows: `momjr_csv/spells.csv` lines 136-175 (40 chaos rows, file order).
SLIC: `scen0000/default/gamedata/mom_spellbook_cast.slc`. Units: `scen0000/default/gamedata/Units.txt`.

Shared preamble for every branch (`mom_spellbook_cast.slc:41-82`): finds the caster's best mage (Arch Mage range 2, War Mage range 1), then sets `tgtFound`/`tgtLoc` to the nearest enemy city within that range. Every branch that names a "Map square" or "Combat tile" target therefore acts on an enemy city tile, not on the square the player chose. The preamble uses `GetUnitByIndex`, `UnitDB`, `IsPlayerAlive`, `CityIsValid`, `Distance` and `GetCityByIndex`; all six are present in `ctp2.exe`.

Page binding: `mom_spellbook_chaos.slc` calls `MomCastSpell` for IDs 112-134 only (`mom_spellbook_chaos.slc:352-770`). Its confirm buttons check mana against a page constant before the call (for example `mom_spellbook_chaos.slc:351`). Mana is then charged again inside the branch. The 17 chaos spells with no branch have no ID in that page file.

Exe check (`grep -a -c`): `Message` 21, `GetCityByIndex` 2, `CreateUnit` 5, `UnitDB` 1, `Terraform` 3, `GetUnitsAtLocation` 2, `GetUnitFromCell` 2, `KillUnit` 5, `GetUnitByIndex` 2, `Distance` 6, `Random` 8, `IsPlayerAlive` 2, `CityIsValid` 2. All present.

Summary: 40 records. Matches 0. Gap 40. Open 0.

---

### SPELL_ARMAGEDDON — Armageddon
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"
- Entities touched: SPELL, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 1250 mana, 40 per turn (spells.csv:136)
- Target and precondition: none (global enchantment)
- Effect created or changed: description says every turn random Volcanoes are created. Branch increments `MomEnchantStack[127]` (cap 3, line 1476-1478) and subtracts `30 * stack` mana from every rival (line 1481). No Volcano is created. `MomEnchantStack[127]` has no reader in `gamedata/*.slc`, so no per-turn effect exists.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Branch charges 180 unconditionally (line 1475). Nothing is left unchanged on any path.
- SLIC branch: mom_spellbook_cast.slc:1474
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 180 mana (spells.csv says 1250) before any effect, creates no Volcanoes, and no per-turn code reads its enchant stack.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1474-1485; momjr_csv/spells.csv:136

### SPELL_CALL_CHAOS — Call Chaos
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 75 combat, 0 per turn (spells.csv:137)
- Target and precondition: combat only; description says every enemy unit on the battlefield is struck
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path. The page file does not bind this ID, so casting does nothing and mana is not charged. Nothing is shown to the player.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Call Chaos (` comment); scen0000/default/gamedata/mom_spellbook_chaos.slc:352-770 (no call for this ID); momjr_csv/spells.csv:137

### SPELL_CALL_THE_VOID — Call the Void
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 500 mana, 0 per turn (spells.csv:138)
- Target and precondition: enemy city within mage range (preamble). Branch also requires a friendly Great Wyrm within 2 tiles of that city (`UNIT_GREAT_WYRM`, lines 1488-1499).
- Effect created or changed: kills enemy units on the target tile, applying a resistance table per unit (lines 1502-1739). The description says the Town suffers Town effects unless protected by Consecration or Chaos Channels; the branch applies no Town effect.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: target city exists but no Great Wyrm in range: branch charges 100 mana and shows `MomNoRequiredUnit` (lines 1740-1742). Mana is spent on a failed cast. No target in range: nothing is charged (line 1743-1744).
- SLIC branch: mom_spellbook_cast.slc:1487
- Builtins used: GetUnitByIndex, Distance, GetUnitsAtLocation, GetUnitFromCell, KillUnit, Random, UnitDB, Message — in installed exe? yes (all)
- Status: Gap: charges 100 mana (spells.csv says 500) before `KillUnit`, charges again on the no-Great-Wyrm failure (line 1741), and kills units on the tile where the description says it strikes the Town.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1487-1745; momjr_csv/spells.csv:138

### SPELL_CHAOS_CHANNELS — Chaos Channels
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 "When an included spell has no"; specs/spell-effects-implementation.md:32 "When a spell branch fails closed,"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 50 mana, 0 per turn (spells.csv:139)
- Target and precondition: friendly normal unit (spells.csv target column). Branch does not look at any unit.
- Effect created or changed: none. Branch charges mana and shows the success message (lines 1393-1395).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Charges 10 mana on every cast; no failure path exists.
- SLIC branch: mom_spellbook_cast.slc:1393
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 10 mana (spells.csv says 50) and applies no effect while showing the success message.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1393-1395; momjr_csv/spells.csv:139

### SPELL_CHAOS_RIFT — Chaos Rift
- Shared use case: SUC-SP-07
- Linked requirements: none found
- Entities touched: SPELL, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 300 mana, 10 per turn (spells.csv:140)
- Target and precondition: enemy city (spells.csv target column)
- Effect created or changed: none in code. The row says `effect_kind=flavour`, but its description states a per-turn Town effect ("Each turn, the targeted town suffers the following effects: Five separate Arm...").
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no branch. Mana not charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch, and the row is flavour while its description states a mechanical per-turn effect.
- Evidence: momjr_csv/spells.csv:140; scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Chaos Rift (` comment)

### SPELL_CHAOS_SPAWN — Chaos Spawn
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 500 mana, 12 per turn (spells.csv:141)
- Target and precondition: none (summon to caster's first city, `GetCityByIndex(p, 0, ...)`, line 1440). No check that the caster has a city.
- Effect created or changed: branch creates `UNIT_INFERNAL_DEVICE` at `tmpCity.location` (line 1441). `Units.txt` has no unit named Chaos Spawn.
- Placement or domain check (summons): UNIT_INFERNAL_DEVICE, MovementType Air (Units.txt); city tile allowed? yes (Air units occupy land tiles)
- Failure case: none. Mana is charged at line 1439 before `CreateUnit`. Upkeep is not referenced in the branch (BR-SP-07 unmet).
- SLIC branch: mom_spellbook_cast.slc:1438
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 75 mana (spells.csv says 500) before `CreateUnit`, does not check for a city, and creates Infernal Device, not Chaos Spawn.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1438-1442; scen0000/default/gamedata/Units.txt (UNIT_INFERNAL_DEVICE MovementType: Air); momjr_csv/spells.csv:141

### SPELL_CHAOS_SURGE — Chaos Surge
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"
- Entities touched: SPELL, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 1000 mana, 40 per turn (spells.csv:142)
- Target and precondition: none (global)
- Effect created or changed: increments `MomEnchantStack[129]` (cap 3, lines 1749-1751), then creates `UNIT_HELL_HOUNDS` once per stack at the first city (lines 1753-1755). No global enchantment is set; no per-turn reader of stack 129 exists.
- Placement or domain check (summons): n/a (not a summon; the Hell Hounds it creates are Land and Mountain per Units.txt, so a land city tile is allowed)
- Failure case: no city check (`GetCityByIndex`, line 1752). Mana is charged at line 1748 before the units are created.
- SLIC branch: mom_spellbook_cast.slc:1747
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 180 mana (spells.csv says 1000) before creating units, and creates Hell Hounds instead of a global enchantment.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1747-1756; scen0000/default/gamedata/Units.txt (UNIT_HELL_HOUNDS MovementType: Land, Mountain); momjr_csv/spells.csv:142

### SPELL_CHIMERAS — Chimeras
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 350 mana, 10 per turn (spells.csv:143)
- Target and precondition: none (summon to first city, line 1399). No city check.
- Effect created or changed: branch creates `UNIT_WYVERN` (line 1400). `Units.txt` has no unit named Chimera.
- Placement or domain check (summons): UNIT_WYVERN, MovementType Air (Units.txt); city tile allowed? yes
- Failure case: none. Mana charged at line 1398 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1397
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 35 mana (spells.csv says 350) before `CreateUnit`, no city check, and creates Wyvern, not Chimeras.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1397-1401; scen0000/default/gamedata/Units.txt (UNIT_WYVERN MovementType: Air); momjr_csv/spells.csv:143

### SPELL_CORRUPTION — Corruption
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 40 mana, 0 per turn (spells.csv:144)
- Target and precondition: map square (spells.csv target column). Branch uses the preamble's enemy city tile (`tgtLoc`), not the chosen square.
- Effect created or changed: `Terraform(tgtLoc, 17)` on the enemy city tile (line 1372). Terrain code 17 is not defined in the sources read; its meaning is Open.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no enemy city in range: no charge, `MomNoTargetInRange` (lines 1374-1375). Correct.
- SLIC branch: mom_spellbook_cast.slc:1369
- Builtins used: Terraform, Message — in installed exe? yes
- Status: Gap: charges 10 mana (spells.csv says 40) before `Terraform`, and corrupts the nearest enemy city tile instead of the map square the player chose.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1369-1376; momjr_csv/spells.csv:144

### SPELL_DISINTEGRATE — Disintegrate
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 50 combat, 0 per turn (spells.csv:145)
- Target and precondition: enemy unit (spells.csv target column)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Disintegrate (` comment); momjr_csv/spells.csv:145

### SPELL_DISRUPT — Disrupt
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 15 combat, 0 per turn (spells.csv:146)
- Target and precondition: combat tile (a Wall section)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Disrupt (` comment); momjr_csv/spells.csv:146

### SPELL_DOOM_BAT — Doom Bat
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 300 mana, 8 per turn (spells.csv:147)
- Target and precondition: none (summon to first city, line 1405). No city check.
- Effect created or changed: branch creates `UNIT_GARGOYLE` (line 1406). `Units.txt` has no unit named Doom Bat.
- Placement or domain check (summons): UNIT_GARGOYLE, MovementType Air (Units.txt); city tile allowed? yes
- Failure case: none. Mana charged at line 1404 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1403
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 30 mana (spells.csv says 300) before `CreateUnit`, no city check, and creates Gargoyle, not Doom Bat.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1403-1407; scen0000/default/gamedata/Units.txt (UNIT_GARGOYLE MovementType: Air); momjr_csv/spells.csv:147

### SPELL_DOOM_BOLT — Doom Bolt
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 40 combat, 0 per turn (spells.csv:148)
- Target and precondition: enemy unit; description says exactly 10 damage
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Doom Bolt (` comment); momjr_csv/spells.csv:148

### SPELL_DOOM_MASTERY — Doom Mastery
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"
- Entities touched: SPELL, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 1100 mana, 15 per turn (spells.csv:149)
- Target and precondition: none (global). Description begins "Every Normal Unit created in the caster's Towns immediately..." (text truncated in the row).
- Effect created or changed: increments `MomEnchantStack[130]` (cap 3, lines 1760-1762), then creates `UNIT_GARGOYLE` once per stack at the first city (lines 1764-1766). No creation hook for Normal Units exists; no per-turn reader of stack 130.
- Placement or domain check (summons): n/a (not a summon; the Gargoyles it creates are Air per Units.txt)
- Failure case: no city check (line 1763). Mana charged at line 1759 before creation.
- SLIC branch: mom_spellbook_cast.slc:1758
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 180 mana (spells.csv says 1100) before `CreateUnit`, and creates Gargoyles instead of applying the Normal-Unit creation effect.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1758-1767; momjr_csv/spells.csv:149

### SPELL_EFREET — Efreet
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 550 mana, 15 per turn (spells.csv:150)
- Target and precondition: none (summon to first city, line 1446). No city check.
- Effect created or changed: branch creates `UNIT_EFREET` (line 1447).
- Placement or domain check (summons): UNIT_EFREET, MovementType Land, Mountain (Units.txt); city tile allowed? yes for a land city tile. A city on water would be Gap; the city's terrain is not checked by the branch.
- Failure case: none. Mana charged at line 1445 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1444
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 82 mana (spells.csv says 550) before `CreateUnit`, and does not check for a city or a land tile.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1444-1448; scen0000/default/gamedata/Units.txt (UNIT_EFREET MovementType: Land, Mountain); momjr_csv/spells.csv:150

### SPELL_ELDRITCH_WEAPON — Eldritch Weapon
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 75 mana, 1 per turn (combat cost 15) (spells.csv:151)
- Target and precondition: friendly normal unit (spells.csv target column). Branch does not pick or check any unit.
- Effect created or changed: none. Branch charges mana and shows success (lines 1378-1380).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Charges 10 mana on every cast.
- SLIC branch: mom_spellbook_cast.slc:1378
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 10 mana (spells.csv says 75) and applies no enchantment while showing success.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1378-1380; momjr_csv/spells.csv:151

### SPELL_FIRE_BOLT — Fire Bolt
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 5 combat, 0 per turn (spells.csv:152)
- Target and precondition: enemy unit; description says a 5-25 Fire Damage attack
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Fire Bolt (` comment); momjr_csv/spells.csv:152

### SPELL_FIRE_ELEMENTAL — Fire Elemental
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 0 mana overland, 20 combat, 0 per turn (spells.csv:153)
- Target and precondition: combat tile (spells.csv target column)
- Effect created or changed: none. No branch. No `UNIT_FIRE_ELEMENTAL` block in Units.txt.
- Placement or domain check (summons): unit ident not bound (no branch); Units.txt has no Fire Elemental block; tile allowed? unknown
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch, and no unit block for Fire Elemental exists in Units.txt.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Fire Elemental (` comment); scen0000/default/gamedata/Units.txt (no FIRE_ELEMENTAL block); momjr_csv/spells.csv:153

### SPELL_FIRE_GIANT — Fire Giant
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 150 mana, 3 per turn (spells.csv:154)
- Target and precondition: none (summon to first city, line 1411). No city check.
- Effect created or changed: branch creates `UNIT_WAR_TROLL` (line 1412). `Units.txt` has no unit named Fire Giant.
- Placement or domain check (summons): UNIT_WAR_TROLL, MovementType Land, Mountain (Units.txt); city tile allowed? yes for a land city tile
- Failure case: none. Mana charged at line 1410 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1409
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 15 mana (spells.csv says 150) before `CreateUnit`, no city check, and creates War Troll, not Fire Giant.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1409-1413; scen0000/default/gamedata/Units.txt (UNIT_WAR_TROLL MovementType: Land, Mountain); momjr_csv/spells.csv:154

### SPELL_FIRE_STORM — Fire Storm
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 250 mana, 0 per turn (spells.csv:155)
- Target and precondition: map square (spells.csv target column). Branch uses the enemy city tile from the preamble. Also requires a friendly Efreet within 2 tiles of that tile (lines 1452-1461).
- Effect created or changed: when the Efreet is in range, charges 37 mana and creates `UNIT_HELL_HOUNDS` on the target tile (lines 1463-1466). The description says it strikes every enemy unit in the stack with an 8-strength attack; the branch does not strike any unit.
- Placement or domain check (summons): Hell Hounds are Land and Mountain (Units.txt). Target tile is the enemy city tile (preamble line 78); allowed? yes if that city is on land, unknown otherwise.
- Failure case: target exists but no Efreet in range: charges 37 mana and shows `MomNoRequiredUnit` (lines 1467-1469). Mana is spent on a failed cast. No target: nothing charged (line 1470-1471).
- SLIC branch: mom_spellbook_cast.slc:1450
- Builtins used: GetUnitByIndex, UnitDB, Distance, CreateUnit, Message — in installed exe? yes
- Status: Gap: charges 37 mana (spells.csv says 250) before `CreateUnit`, charges again on the no-Efreet failure (line 1468), and creates Hell Hounds instead of striking the stack.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1450-1472; momjr_csv/spells.csv:155

### SPELL_FIREBALL — Fireball
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 15 combat, 0 per turn (spells.csv:156)
- Target and precondition: enemy unit; description says an area damage attack of 5-25
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Fireball (` comment); momjr_csv/spells.csv:156

### SPELL_FLAME_BLADE — Flame Blade
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 125 mana, 2 per turn (combat cost 25) (spells.csv:157)
- Target and precondition: friendly unit (spells.csv target column). Branch does not pick or check any unit.
- Effect created or changed: none. Branch charges 12 mana and shows success (lines 1415-1417).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Charges on every cast.
- SLIC branch: mom_spellbook_cast.slc:1415
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 12 mana (spells.csv says 125) and applies no enchantment while showing success.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1415-1417; momjr_csv/spells.csv:157

### SPELL_FLAME_STRIKE — Flame Strike
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 60 combat, 0 per turn (spells.csv:158)
- Target and precondition: every enemy unit on the battlefield (combat)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Flame Strike (` comment); momjr_csv/spells.csv:158

### SPELL_GARGOYLES — Gargoyles
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 200 mana, 5 per turn (spells.csv:159)
- Target and precondition: none (summon to first city, line 1422). No city check.
- Effect created or changed: branch creates `UNIT_GARGOYLE` (line 1422).
- Placement or domain check (summons): UNIT_GARGOYLE, MovementType Air (Units.txt); city tile allowed? yes
- Failure case: none. Mana charged at line 1420 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1419
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 20 mana (spells.csv says 200) before `CreateUnit`, and does not check for a city.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1419-1423; scen0000/default/gamedata/Units.txt (UNIT_GARGOYLE MovementType: Air); momjr_csv/spells.csv:159

### SPELL_GREAT_DRAKE — Great Drake
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 900 mana, 30 per turn (spells.csv:160)
- Target and precondition: none (summon to first city, line 1771). No city check.
- Effect created or changed: branch creates `UNIT_GREAT_WYRM` (line 1772). `Units.txt` has no unit named Great Drake.
- Placement or domain check (summons): UNIT_GREAT_WYRM, MovementType Land, Mountain (Units.txt); city tile allowed? yes for a land city tile
- Failure case: none. Mana charged at line 1770 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1769
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 180 mana (spells.csv says 900) before `CreateUnit`, no city check, and creates Great Wyrm, not Great Drake.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1769-1773; scen0000/default/gamedata/Units.txt (UNIT_GREAT_WYRM MovementType: Land, Mountain); momjr_csv/spells.csv:160

### SPELL_GREAT_WASTING — Great Wasting
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"
- Entities touched: SPELL, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 1000 mana, 20 per turn (spells.csv:161)
- Target and precondition: none (global)
- Effect created or changed: increments `MomEnchantStack[132]` (cap 3, lines 1777-1779) and subtracts `30 * stack` mana from every rival (line 1782), clamped at 0. The description's per-turn land-tile effect has no code: `MomEnchantStack[132]` has no per-turn reader in `gamedata/*.slc`.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Mana charged at line 1776 before the rival drain.
- SLIC branch: mom_spellbook_cast.slc:1775
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 180 mana (spells.csv says 1000) before its effects, drains rivals once, and has no per-turn land-tile effect.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1775-1786; momjr_csv/spells.csv:161

### SPELL_HELL_HOUNDS — Hell Hounds
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"; specs/spell-effects-implementation.md:22 "When a summon branch creates a"; specs/spell-effects-implementation.md:24 "When a summon proxy is known"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 40 mana, 1 per turn (spells.csv:162)
- Target and precondition: none (summon to first city, line 1384). No city check.
- Effect created or changed: branch creates `UNIT_HELL_HOUNDS` (line 1385).
- Placement or domain check (summons): UNIT_HELL_HOUNDS, MovementType Land, Mountain (Units.txt); city tile allowed? yes for a land city tile
- Failure case: none. Mana charged at line 1383 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1382
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 10 mana (spells.csv says 40) before `CreateUnit`, and does not check for a city.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1382-1386; scen0000/default/gamedata/Units.txt (UNIT_HELL_HOUNDS MovementType: Land, Mountain); momjr_csv/spells.csv:162

### SPELL_HYDRA — Hydra
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:27 "When a spellbook summon is cast,"; specs/spell-effects-implementation.md:28 "When the shared spawn helper cannot"; specs/spell-effects-implementation.md:29 "When a summon is created and"; specs/spell-effects-implementation.md:30 "A fall-through branch must never create"
- Entities touched: SPELL, UNIT_TYPE, UNIT, MOVEMENT_TYPE, TILE, TERRAIN, PLAYER, MANA_POOL, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 650 mana, 14 per turn (spells.csv:163)
- Target and precondition: none (summon to first city, line 1790). No city check.
- Effect created or changed: branch creates `UNIT_HYDRA` (line 1791).
- Placement or domain check (summons): UNIT_HYDRA, MovementType Land, Mountain (Units.txt); city tile allowed? yes for a land city tile
- Failure case: none. Mana charged at line 1789 before `CreateUnit`.
- SLIC branch: mom_spellbook_cast.slc:1788
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — in installed exe? yes
- Status: Gap: charges 130 mana (spells.csv says 650) before `CreateUnit`, and does not check for a city.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1788-1792; scen0000/default/gamedata/Units.txt (UNIT_HYDRA MovementType: Land, Mountain); momjr_csv/spells.csv:163

### SPELL_IMMOLATION — Immolation
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:173 "## Active contract: Immolation"; specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 150 mana, 2 per turn (combat cost 30) (spells.csv:164)
- Target and precondition: friendly unit (spells.csv target column). Branch does not pick or check any unit.
- Effect created or changed: none. Branch charges 15 mana and shows success (lines 1425-1427).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Charges on every cast.
- SLIC branch: mom_spellbook_cast.slc:1425
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 15 mana (spells.csv says 150) and applies no enchantment while showing success.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1425-1427; momjr_csv/spells.csv:164

### SPELL_LIGHTNING_BOLT — Lightning Bolt
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 10 combat, 0 per turn (spells.csv:165)
- Target and precondition: enemy unit; description says a 5-45 Armor Piercing attack
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Lightning Bolt (` comment); momjr_csv/spells.csv:165

### SPELL_MAGIC_VORTEX — Magic Vortex
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 50 combat, 0 per turn (spells.csv:166)
- Target and precondition: combat tile
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Magic Vortex (` comment); momjr_csv/spells.csv:166

### SPELL_METAL_FIRES — Metal Fires
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 40 combat, 0 per turn (spells.csv:167)
- Target and precondition: all friendly Normal Units and Heroes (combat enchantment)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Metal Fires (` comment); momjr_csv/spells.csv:167

### SPELL_METEOR_STORM — Meteor Storm
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"
- Entities touched: SPELL, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 900 mana, 10 per turn (spells.csv:168)
- Target and precondition: none (global)
- Effect created or changed: increments `MomEnchantStack[134]` (cap 3, lines 1796-1798) and subtracts `20 * stack` mana from every rival (line 1801), clamped at 0. The per-turn effect in the description (units not ...) has no code: `MomEnchantStack[134]` has no per-turn reader in `gamedata/*.slc`.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Mana charged at line 1795 before the rival drain.
- SLIC branch: mom_spellbook_cast.slc:1794
- Builtins used: Message — in installed exe? yes
- Status: Gap: charges 180 mana (spells.csv says 900) before its effects, drains rivals once, and has no per-turn effect.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1794-1805; momjr_csv/spells.csv:168

### SPELL_RAISE_VOLCANO — Raise Volcano
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 200 mana, 0 per turn (spells.csv:169)
- Target and precondition: map square (spells.csv target column). Branch uses the enemy city tile from the preamble.
- Effect created or changed: `Terraform(tgtLoc, 5)` on the enemy city tile (line 1432). Terrain code 5 is not defined in the sources read; its meaning is Open.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no enemy city in range: no charge, `MomNoTargetInRange` (lines 1434-1435). Correct.
- SLIC branch: mom_spellbook_cast.slc:1429
- Builtins used: Terraform, Message — in installed exe? yes
- Status: Gap: charges 20 mana (spells.csv says 200) before `Terraform`, and targets the nearest enemy city tile instead of the chosen map square.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1429-1436; momjr_csv/spells.csv:169

### SPELL_SHATTER — Shatter
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 12 combat, 0 per turn (spells.csv:170). Row effect_kind is unit_enchant, though the type is Unit Curse.
- Target and precondition: enemy unit (spells.csv target column)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Shatter (` comment); momjr_csv/spells.csv:170

### SPELL_WALL_OF_FIRE — Wall of Fire
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:73 "When Wall of Fire is cast,"; specs/spell-effects-implementation.md:74 "The engine SLIC surface MUST provide"; specs/spell-effects-implementation.md:75 "When an enemy land unit makes"; specs/spell-effects-implementation.md:76 "Wall of Fire's confirmation and Great"; specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, CITY, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE, UNIT
- Cost / upkeep: 150 mana, 2 per turn (combat cost 30) (spells.csv:171)
- Target and precondition: friendly city (spells.csv target column). Branch calls `GetCityByIndex(p, 0, ...)` and never uses the result; no check that a city exists.
- Effect created or changed: none. Branch charges 10 mana and shows success (lines 1388-1391).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none. Charges on every cast.
- SLIC branch: mom_spellbook_cast.slc:1388
- Builtins used: GetCityByIndex, Message — in installed exe? yes
- Status: Gap: charges 10 mana (spells.csv says 150) and applies no town enchantment while showing success.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc:1388-1391; momjr_csv/spells.csv:171

### SPELL_WARP_CREATURE — Warp Creature
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 18 combat, 0 per turn (spells.csv:172)
- Target and precondition: enemy unit (spells.csv target column)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Warp Creature (` comment); momjr_csv/spells.csv:172

### SPELL_WARP_LIGHTNING — Warp Lightning
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 35 combat, 0 per turn (spells.csv:173)
- Target and precondition: enemy unit (spells.csv target column)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Warp Lightning (` comment); momjr_csv/spells.csv:173

### SPELL_WARP_REALITY — Warp Reality
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"; specs/spell-effects-implementation.md:26 "Unit enchantments must target the selected"; specs/spell-effects-implementation.md:34 "Runtime-only unit flags must be identified"
- Entities touched: SPELL, UNIT, ENCHANTMENT_STATE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 50 combat, 0 per turn (spells.csv:174)
- Target and precondition: combat enchantment (spells.csv target column: none)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Warp Reality (` comment); momjr_csv/spells.csv:174

### SPELL_WARP_WOOD — Warp Wood
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster, or"; specs/spell-effects-implementation.md:20 "When a cast succeeds, it must"
- Entities touched: SPELL, UNIT, TILE, PLAYER, MANA_POOL, MESSAGE
- Cost / upkeep: 0 mana overland, 10 combat, 0 per turn (spells.csv:175)
- Target and precondition: enemy normal unit (spells.csv target column)
- Effect created or changed: none. No branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no cast path; no mana charged.
- SLIC branch: none found
- Builtins used: none (no branch) — in installed exe? n/a
- Status: Gap: no cast branch.
- Evidence: scen0000/default/gamedata/mom_spellbook_cast.slc (no `// Warp Wood (` comment); momjr_csv/spells.csv:175

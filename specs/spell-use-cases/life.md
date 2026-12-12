# Life sphere — per-spell use case records

Source plan: specs/spell-system-use-cases.md (Layer 2, task SP-L2-life). Scope: the 40 rows of momjr_csv/spells.csv with sphere life, in file order.

Shared sources used by every record:
- Cast branches: scen0000/default/gamedata/mom_spellbook_cast.slc, found by the `// <Name> (<effect_kind>) - cost N` comment. Line numbers below are the comment line (C), the mana line (M), and the effect lines.
- Preamble (not spell-specific): mom_spellbook_cast.slc:47-87 runs GetUnitByIndex, IsPlayerAlive, CityIsValid, Distance before any branch. It takes no unit argument, so no branch checks the selected unit.
- Builtin test, grep -a -c against ctp2_program/ctp/ctp2.exe: Message 21, GetCityByIndex 2, CreateUnit 5, CreateBuilding 4, CityHasBuilding 2, AddGold 4, UnitDB 1, BuildingDB 1, GetUnitByIndex 2, IsPlayerAlive 2, CityIsValid 2, Distance 6. All are present (count above 0).
- Every branch with a cast effect deducts mana on its M line before any effect and before any city or unit lookup. No branch has a failure path. Under BR-SP-01 and BR-SP-02 every branch below is a Gap; none are Matches.
- Upkeep: mom_func.slc:311 states upkeep is charged on summoned creatures only. No per-spell upkeep code sits in these branches.
- Nine life spells have no cast branch: the name occurs in no .slc file under scen0000/default/gamedata.

## Records

### SPELL_ALTAR_OF_BATTLE — Altar of Battle
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE, BUILDING (not in model)
- Cost / upkeep: 300 mana, 5 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch reads city index 0 (line 166), not a selected city; no check that city 0 exists.
- Effect created or changed: Builds IMPROVE_COLOSSEUM in city 0 (lines 167-168). Description says normal units produced there start at Elite (120 XP). No such code in branch.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (45) is deducted at line 165 before the city lookup; no message other than success at line 170.
- SLIC branch: mom_spellbook_cast.slc:164 (C), 165 (M), 166-170
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — all in installed exe: yes
- Status: Gap: deducts 45 mana (line 165) against a 300 cost, builds a Colosseum (line 168) instead of granting Elite-rank units, and has no failure path.
- Evidence: mom_spellbook_cast.slc:164-170; momjr_csv/spells.csv:16

### SPELL_ANGEL — Angel
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :22 (When a summon branch creates a differently named unit); :27 (When a spellbook summon is cast); :28 (When the shared spawn helper cannot create); :29 (When a summon is created and its upkeep slot)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 550 mana, 15 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch uses city index 0 (line 174).
- Effect created or changed: CreateUnit(p, UnitDB(UNIT_ARCHANGEL), city 0 location) (line 175). UNIT_ANGEL does not exist in Units.txt (grep: no match), so the branch creates the Arch Angel unit type, the same unit as SPELL_ARCH_ANGEL (line 213).
- Placement or domain check (summons): UNIT_ARCHANGEL, MovementType Air (Units.txt:2594). Tile allowed: yes, an Air unit can stand on any tile, including city tiles. Branch does not check the city exists.
- Failure case: none in branch. Mana (82) is deducted at line 173 before GetCityByIndex (174) and CreateUnit (175). If city 0 is missing, behaviour is not shown in branch; mana is already gone.
- SLIC branch: mom_spellbook_cast.slc:172 (C), 173 (M), 174-176
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 82 mana (line 173) against a 550 cost before creating the unit, and creates UNIT_ARCHANGEL, which is also the Arch Angel unit (line 175 and line 213); UNIT_ANGEL is absent from Units.txt.
- Evidence: mom_spellbook_cast.slc:172-176; Units.txt:2556, 2594; momjr_csv/spells.csv:17

### SPELL_ARCH_ANGEL — Arch Angel
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :27 (When a spellbook summon is cast); :28 (When the shared spawn helper cannot create); :29 (When a summon is created and its upkeep slot)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 950 mana, 20 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch uses city index 0 (line 212).
- Effect created or changed: CreateUnit(p, UnitDB(UNIT_ARCHANGEL), city 0 location) (line 213). Same unit as Angel (line 175). Description's +2 combat aura and Life spell casting are not created here.
- Placement or domain check (summons): UNIT_ARCHANGEL, MovementType Air (Units.txt:2594). Tile allowed: yes, Air can stand on any tile.
- Failure case: none in branch. Mana (180) is deducted at line 211 before the city lookup (212) and CreateUnit (213).
- SLIC branch: mom_spellbook_cast.slc:210 (C), 211 (M), 212-214
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 180 mana (line 211) against a 950 cost before creating the unit, and creates the same UNIT_ARCHANGEL as Angel instead of a distinct Arch Angel.
- Evidence: mom_spellbook_cast.slc:210-214; Units.txt:2556, 2594; momjr_csv/spells.csv:18

### SPELL_ASTRAL_GATE — Astral Gate
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE, BUILDING (not in model)
- Cost / upkeep: 350 mana, 5 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch uses city index 0 (line 218).
- Effect created or changed: Builds IMPROVE_HARBOR in city 0 (lines 219-220). Description (units may move between Planes through the town) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (70) is deducted at line 217 before the city lookup.
- SLIC branch: mom_spellbook_cast.slc:216 (C), 217 (M), 218-222
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — all in installed exe: yes
- Status: Gap: deducts 70 mana (line 217) against a 350 cost and builds a Harbor (line 220) instead of enabling plane travel.
- Evidence: mom_spellbook_cast.slc:216-222; momjr_csv/spells.csv:19

### SPELL_BLESS — Bless
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 25 mana, 1 per turn (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch takes no unit argument and checks no unit.
- Effect created or changed: none. Branch only deducts mana (line 92) and calls Message (line 93). No stat, flag, or enchant is set.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 92 with no effect. The life spellbook confirm arm gates on MomMagicCur >= 10 (mom_spellbook_life.slc:450), which is also not the CSV cost of 25.
- SLIC branch: mom_spellbook_cast.slc:91 (C), 92 (M), 93
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 92) against a 25 cost and applies no +3/+3 bonus to the unit.
- Evidence: mom_spellbook_cast.slc:91-94; mom_spellbook_life.slc:450; momjr_csv/spells.csv:20

### SPELL_CHARM_OF_LIFE — Charm of Life
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:35 (When Charm of Life is cast); :36 (While Charm of Life is active); :37 (When a unit is created for an owner with active Charm of Life); :38 (Charm of Life confirmation and Great Library text); :39 (Charm of Life upkeep MUST charge); :40 (The Charm owner-active state and each unit's HP-max modifier); :41 (The MoM SLIC surface MUST expose the current HP-max modifier)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1250 mana, 10 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--").
- Effect created or changed: Increments MomEnchantStack[24] (lines 226-228). No code reads MomEnchantStack[24] anywhere under gamedata (declared only at mom_func.slc:438). No +25% Hit Points bonus is applied.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (180) is deducted at line 225 before the counter update.
- SLIC branch: mom_spellbook_cast.slc:224 (C), 225 (M), 226-229
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 180 mana (line 225) against a 1250 cost and increments a counter that nothing reads, so no unit gains Hit Points.
- Evidence: mom_spellbook_cast.slc:224-229; mom_func.slc:438; momjr_csv/spells.csv:21

### SPELL_CONSECRATION — Consecration
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE
- Cost / upkeep: 400 mana, 8 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch uses city index 0 (line 233).
- Effect created or changed: AddGold(p, 250) (line 234). Description (remove Town Curses, purify Corrupted tiles) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (80) is deducted at line 232 before the city lookup.
- SLIC branch: mom_spellbook_cast.slc:231 (C), 232 (M), 233-235
- Builtins used: GetCityByIndex, AddGold, Message — all in installed exe: yes
- Status: Gap: deducts 80 mana (line 232) against a 400 cost and pays 250 gold (line 234) instead of removing curses and purifying tiles.
- Evidence: mom_spellbook_cast.slc:231-235; momjr_csv/spells.csv:22

### SPELL_CRUSADE — Crusade
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :26 (Unit enchantments must target the selected friendly unit; global enchantments must persist); :29 (When a summon is created and its upkeep slot)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, TERRAIN, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 1100 mana, 10 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch uses city index 0 (line 242).
- Effect created or changed: Increments MomEnchantStack[26] (lines 239-241). Then creates UNIT_PALADINS once per stack level at city 0 (lines 243-245). Description (+1 Experience Level for all normal units and heroes) has no code here.
- Placement or domain check (summons): UNIT_PALADINS, MovementType Land and Mountain (Units.txt:1013-1014). Tile allowed: unknown. Branch creates the unit on city 0's tile without testing terrain; allowed only if that tile is Land or Mountain.
- Failure case: none in branch. Mana (180) is deducted at line 238 before the counter, city lookup (242), and unit creation (244).
- SLIC branch: mom_spellbook_cast.slc:237 (C), 238 (M), 239-246
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 180 mana (line 238) against a 1100 cost, creates Paladins on each cast instead of granting the experience bonus, and has no failure path.
- Evidence: mom_spellbook_cast.slc:237-246; Units.txt:972, 1013-1014; momjr_csv/spells.csv:23

### SPELL_DISPEL_EVIL — Dispel Evil
- Shared use case: SUC-SP-06
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 25 (spells.csv)
- Target and precondition: Enemy unit (spells.csv).
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; the spell has no SLIC code path, so the cast cannot run.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Dispel Evil": no match; momjr_csv/spells.csv:24

### SPELL_ENDURANCE — Endurance
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 30 mana, 1 per turn (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 96) and calls Message (line 97). Movement Allowance is not changed.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 96 with no effect.
- SLIC branch: mom_spellbook_cast.slc:95 (C), 96 (M), 97
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 96) against a 30 cost and applies no +1 Movement to the unit.
- Evidence: mom_spellbook_cast.slc:95-98; momjr_csv/spells.csv:25

### SPELL_GUARDIAN_SPIRIT — Guardian Spirit
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :28 (When the shared spawn helper cannot create); :29 (When a summon is created and its upkeep slot); :30 (A fall-through branch must never create Guardian Spirit)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, TERRAIN, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 80 mana, 1 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch uses city index 0 (line 101) and checks it is valid by no test.
- Effect created or changed: CreateUnit(p, UnitDB(UNIT_GUARDIAN_SPIRIT), city 0 location) (line 102).
- Placement or domain check (summons): UNIT_GUARDIAN_SPIRIT, MovementType Land and Mountain (Units.txt:1783-1784). Tile allowed: unknown. Branch places the unit on city 0's tile without a terrain test; allowed only if that tile is Land or Mountain.
- Failure case: none in branch. Mana (10) is deducted at line 100 before GetCityByIndex (101) and CreateUnit (102). If city 0 is missing, the unit location is not validated.
- SLIC branch: mom_spellbook_cast.slc:99 (C), 100 (M), 101-103
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 10 mana (line 100) against an 80 cost before the city lookup and unit creation, with no failure path.
- Evidence: mom_spellbook_cast.slc:99-103; Units.txt:1742, 1783-1784; momjr_csv/spells.csv:26

### SPELL_HEALING — Healing
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 15 (spells.csv)
- Target and precondition: Friendly unit (spells.csv).
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Healing": no match; momjr_csv/spells.csv:27

### SPELL_HEAVENLY_LIGHT — Heavenly Light
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE, BUILDING (not in model)
- Cost / upkeep: 150 mana, 2 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch uses city index 0 (line 127).
- Effect created or changed: Builds IMPROVE_TEMPLE in city 0 (lines 128-129). Description (every battle at the town is under a True Light effect) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (15) is deducted at line 126 before the city lookup.
- SLIC branch: mom_spellbook_cast.slc:125 (C), 126 (M), 127-131
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — all in installed exe: yes
- Status: Gap: deducts 15 mana (line 126) against a 150 cost and builds a Temple (line 129) instead of applying a battle effect.
- Evidence: mom_spellbook_cast.slc:125-131; momjr_csv/spells.csv:28

### SPELL_HEROISM — Heroism
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 100 mana, 2 per turn (spells.csv); combat cost 20 (spells.csv)
- Target and precondition: Friendly normal unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 106) and calls Message (line 107). Experience Level is not raised.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 106 with no effect.
- SLIC branch: mom_spellbook_cast.slc:105 (C), 106 (M), 107
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 106) against a 100 cost and raises no unit to Elite.
- Evidence: mom_spellbook_cast.slc:105-108; momjr_csv/spells.csv:29

### SPELL_HIGH_PRAYER — High Prayer
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 60 (spells.csv)
- Target and precondition: none in spells.csv (target "--"); battlefield effect.
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "High Prayer": no match; momjr_csv/spells.csv:30

### SPELL_HOLY_ARMOR — Holy Armor
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 90 mana, 2 per turn (spells.csv); combat cost 18 (spells.csv)
- Target and precondition: Friendly normal unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 110) and calls Message (line 111). Defense is not raised by +2.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 110 with no effect.
- SLIC branch: mom_spellbook_cast.slc:109 (C), 110 (M), 111
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 110) against a 90 cost and applies no +2 Defense.
- Evidence: mom_spellbook_cast.slc:109-112; momjr_csv/spells.csv:31

### SPELL_HOLY_ARMS — Holy Arms
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:237 (When a wizard lacks the currently scaled 180-mana cast cost); :238 (When that wizard already has Holy Arms active); :239 (After a valid cast, that owner's units must receive); :241 (At owner turn start, active Holy Arms must charge 10 mana); :242 (Generated cast confirmation and Great Library text must disclose)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 900 mana, 10 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--").
- Effect created or changed: Increments MomEnchantStack[27] (lines 250-252). No code reads MomEnchantStack[27] (declared only at mom_func.slc:438). No Holy Weapon effect is applied to friendly units.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (180) is deducted at line 249 before the counter update.
- SLIC branch: mom_spellbook_cast.slc:248 (C), 249 (M), 250-253
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 180 mana (line 249) against a 900 cost and increments a counter that nothing reads, so no unit receives Holy Weapon.
- Evidence: mom_spellbook_cast.slc:248-253; mom_func.slc:438; momjr_csv/spells.csv:32

### SPELL_HOLY_WEAPON — Holy Weapon
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 50 mana, 1 per turn (spells.csv); combat cost 10 (spells.csv)
- Target and precondition: Friendly normal unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 114) and calls Message (line 115). No +10% To Hit is applied.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 114 with no effect.
- SLIC branch: mom_spellbook_cast.slc:113 (C), 114 (M), 115
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 114) against a 50 cost and applies no To Hit bonus.
- Evidence: mom_spellbook_cast.slc:113-116; momjr_csv/spells.csv:33

### SPELL_HOLY_WORD — Holy Word
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 60 (spells.csv)
- Target and precondition: none in spells.csv (target "--"); combat, enemy Fantastic units.
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Holy Word": no match; momjr_csv/spells.csv:34

### SPELL_INCARNATION — Incarnation
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :22 (When a summon branch creates a differently named unit); :24 (When a summon proxy is known to lose a source role); :27 (When a spellbook summon is cast); :28 (When the shared spawn helper cannot create); :29 (When a summon is created and its upkeep slot)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 500 mana, 0 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch uses city index 0 (line 180), not the Summoning Circle.
- Effect created or changed: CreateUnit(p, UnitDB(UNIT_ARCHANGEL), city 0 location) (line 181). Description says Torin the Chosen; no Torin unit exists in Units.txt (grep: no match), and no revive path is present.
- Placement or domain check (summons): UNIT_ARCHANGEL, MovementType Air (Units.txt:2594). Tile allowed: yes, Air can stand on any tile.
- Failure case: none in branch. Mana (75) is deducted at line 179 before the city lookup (180) and unit creation (181).
- SLIC branch: mom_spellbook_cast.slc:178 (C), 179 (M), 180-182
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 75 mana (line 179) against a 500 cost before creating the unit, and creates an Archangel instead of Torin the Chosen; no revive behaviour.
- Evidence: mom_spellbook_cast.slc:178-182; Units.txt:2556, 2594; momjr_csv/spells.csv:35

### SPELL_INSPIRATIONS — Inspirations
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE
- Cost / upkeep: 350 mana, 2 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch uses city index 0 (line 257).
- Effect created or changed: AddGold(p, 150) (line 258). Description (citizens yield twice Production) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (70) is deducted at line 256 before the city lookup.
- SLIC branch: mom_spellbook_cast.slc:255 (C), 256 (M), 257-259
- Builtins used: GetCityByIndex, AddGold, Message — all in installed exe: yes
- Status: Gap: deducts 70 mana (line 256) against a 350 cost and pays 150 gold (line 258) instead of doubling Production.
- Evidence: mom_spellbook_cast.slc:255-259; momjr_csv/spells.csv:36

### SPELL_INVULNERABILITY — Invulnerability
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 200 mana, 5 per turn (spells.csv); combat cost 40 (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 185) and calls Message (line 186). No damage block or Weapon Immunity is set.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (30) is deducted at line 185 with no effect.
- SLIC branch: mom_spellbook_cast.slc:184 (C), 185 (M), 186
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 30 mana (line 185) against a 200 cost and applies no damage block or Weapon Immunity.
- Evidence: mom_spellbook_cast.slc:184-187; momjr_csv/spells.csv:37

### SPELL_JUST_CAUSE — Just Cause
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit; global enchantments must persist)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 150 mana, 3 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--").
- Effect created or changed: Increments MomEnchantStack[6] up to 3 (lines 119-121) and calls AddGold(p, 100 * stack) (line 122). Description (-1 Unrest in all cities and +10 Fame) has no code here. The stack counter is read only inside this branch (line 122). This branch has no expiry code.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 118 before the counter and gold grant.
- SLIC branch: mom_spellbook_cast.slc:117 (C), 118 (M), 119-123
- Builtins used: AddGold, Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 118) against a 150 cost, pays gold per cast (line 122) instead of applying -1 Unrest and +10 Fame, and has no upkeep end.
- Evidence: mom_spellbook_cast.slc:117-123; momjr_csv/spells.csv:38

### SPELL_LIFE_FORCE — Life Force
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit; global enchantments must persist)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1000 mana, 10 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch loops over players 1-5 with no IsPlayerAlive check in the loop (line 266-267).
- Effect created or changed: Increments MomEnchantStack[29] (lines 263-265). For each rival pi 1-5 other than the caster, subtracts 20 * stack from MomMagicCur[pi] (line 268), floored at 0 (line 269). Description (dispel 500-strength attempts on rival Death spells) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (180) is deducted at line 262 before the stack update and the rival drain.
- SLIC branch: mom_spellbook_cast.slc:261 (C), 262 (M), 263-272
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 180 mana (line 262) against a 1000 cost, drains rival mana (line 268) instead of dispelling rival Death spells, and has no failure path.
- Evidence: mom_spellbook_cast.slc:261-272; momjr_csv/spells.csv:39

### SPELL_LIONHEART — Lionheart
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 200 mana, 4 per turn (spells.csv); combat cost 40 (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 189) and calls Message (line 190). No Melee, Resistance, or Hits bonus is set.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (30) is deducted at line 189 with no effect.
- SLIC branch: mom_spellbook_cast.slc:188 (C), 189 (M), 190
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 30 mana (line 189) against a 200 cost and applies no +3 Melee, +3 Resistance, or +3 Hits.
- Evidence: mom_spellbook_cast.slc:188-191; momjr_csv/spells.csv:40

### SPELL_MASS_HEALING — Mass Healing
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 50 (spells.csv)
- Target and precondition: none in spells.csv (target "--"); combat, all friendly units.
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Mass Healing": no match; momjr_csv/spells.csv:41

### SPELL_PLANAR_SEAL — Planar Seal
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:52 (When Planar Seal is cast with sufficient mana); :53 (While any Planar Seal owner state is active); :54 (Each active Planar Seal owner MUST pay 5 mana); :55 (Planar Seal owner state MUST survive save/reload)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 500 mana, 5 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--").
- Effect created or changed: Increments MomEnchantStack[8] (lines 135-137). No code reads MomEnchantStack[8] (declared only at mom_func.slc:438). No plane-movement block is applied.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (50) is deducted at line 134 before the counter update.
- SLIC branch: mom_spellbook_cast.slc:133 (C), 134 (M), 135-138
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 50 mana (line 134) against a 500 cost and increments a counter that nothing reads, so no wizard is blocked from moving units between Planes.
- Evidence: mom_spellbook_cast.slc:133-138; mom_func.slc:438; momjr_csv/spells.csv:42

### SPELL_PLANAR_TRAVEL — Planar Travel
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:53 (While any Planar Seal owner state is active, every player's Planar Travel Step MUST be blocked); :19 (When a cast target, caster, or required unit is invalid); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 150 mana, 5 per turn (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 141) and calls Message (line 142). The unit gains no Plane-switch permission.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (15) is deducted at line 141 with no effect.
- SLIC branch: mom_spellbook_cast.slc:140 (C), 141 (M), 142
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 15 mana (line 141) against a 150 cost and grants no Plane-switch.
- Evidence: mom_spellbook_cast.slc:140-143; momjr_csv/spells.csv:43

### SPELL_PLANE_SHIFT — Plane Shift
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :31 (When an included spell has no implemented effect branch)
- Entities touched: SPELL, PLAYER, MANA_POOL, TILE, UNIT, MESSAGE
- Cost / upkeep: 125 mana, 0 per turn (spells.csv)
- Target and precondition: Map square (spells.csv). Branch reads no map square.
- Effect created or changed: none. Branch deducts mana (line 145) and calls Message (line 146). No unit is moved to the other Plane.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (12) is deducted at line 145 with no effect and no target check.
- SLIC branch: mom_spellbook_cast.slc:144 (C), 145 (M), 146
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 12 mana (line 145) against a 125 cost and moves no units between Planes.
- Evidence: mom_spellbook_cast.slc:144-147; momjr_csv/spells.csv:44

### SPELL_PRAYER — Prayer
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 30 (spells.csv)
- Target and precondition: none in spells.csv (target "--"); battlefield effect.
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Prayer": no match; momjr_csv/spells.csv:45

### SPELL_PROSPERITY — Prosperity
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE
- Cost / upkeep: 250 mana, 2 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch uses city index 0 (line 194).
- Effect created or changed: AddGold(p, 200) (line 195). Description (Gold output of the enchanted town +100%) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (37) is deducted at line 193 before the city lookup.
- SLIC branch: mom_spellbook_cast.slc:192 (C), 193 (M), 194-196
- Builtins used: GetCityByIndex, AddGold, Message — all in installed exe: yes
- Status: Gap: deducts 37 mana (line 193) against a 250 cost and pays 200 gold once (line 195) instead of raising the town's Gold output by 100%.
- Evidence: mom_spellbook_cast.slc:192-196; momjr_csv/spells.csv:46

### SPELL_RAISE_DEAD — Raise Dead
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 35 (spells.csv)
- Target and precondition: Dead normal unit (spells.csv).
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Raise Dead": no match; momjr_csv/spells.csv:47

### SPELL_RESURRECTION — Resurrection
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :22 (When a summon branch creates a differently named unit); :24 (When a summon proxy is known to lose a source role)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 250 mana, 0 per turn (spells.csv)
- Target and precondition: Dead hero (spells.csv). Branch checks no dead hero exists or is selected.
- Effect created or changed: CreateUnit(p, UnitDB(UNIT_ARCHANGEL), city 0 location) (line 151). No hero is returned to life. Description (one dead Hero returns with full health) has no code here.
- Placement or domain check (summons): UNIT_ARCHANGEL, MovementType Air (Units.txt:2594). Tile allowed: yes, Air can stand on any tile. The unit created is wrong for this spell.
- Failure case: none in branch. Mana (25) is deducted at line 149 before the city lookup (150) and unit creation (151).
- SLIC branch: mom_spellbook_cast.slc:148 (C), 149 (M), 150-152
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 25 mana (line 149) against a 250 cost, and creates an Archangel (line 151) instead of returning a dead Hero to life.
- Evidence: mom_spellbook_cast.slc:148-152; Units.txt:2556, 2594; momjr_csv/spells.csv:48

### SPELL_RIGHTEOUSNESS — Righteousness
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 200 mana, 2 per turn (spells.csv); combat cost 40 (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 199) and calls Message (line 200). No Chaos or Death spell immunity is set.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (30) is deducted at line 199 with no effect.
- SLIC branch: mom_spellbook_cast.slc:198 (C), 199 (M), 200
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 30 mana (line 199) against a 200 cost and applies no Chaos or Death immunity.
- Evidence: mom_spellbook_cast.slc:198-201; momjr_csv/spells.csv:49

### SPELL_STAR_FIRES — Star Fires
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 5 (spells.csv)
- Target and precondition: Enemy unit (spells.csv).
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "Star Fires": no match; momjr_csv/spells.csv:50

### SPELL_STREAM_OF_LIFE — Stream of Life
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE, BUILDING (not in model)
- Cost / upkeep: 300 mana, 8 per turn (spells.csv)
- Target and precondition: Friendly city (spells.csv). Branch uses city index 0 (line 204).
- Effect created or changed: Builds IMPROVE_AQUEDUCT in city 0 (lines 205-206). Description (Population Growth doubled, Unrest 0, units fully healed each turn) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (45) is deducted at line 203 before the city lookup.
- SLIC branch: mom_spellbook_cast.slc:202 (C), 203 (M), 204-208
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — all in installed exe: yes
- Status: Gap: deducts 45 mana (line 203) against a 300 cost and builds an Aqueduct (line 206) instead of the growth, unrest, and healing effects.
- Evidence: mom_spellbook_cast.slc:202-208; momjr_csv/spells.csv:51

### SPELL_TRANQUILITY — Tranquility
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :21 (When a proxy differs from the source spell); :26 (Unit enchantments must target the selected friendly unit; global enchantments must persist)
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1000 mana, 10 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch loops over players 1-5 with no IsPlayerAlive check in the loop (line 279-280).
- Effect created or changed: Increments MomEnchantStack[30] (lines 276-278). For each rival pi 1-5 other than the caster, subtracts 15 * stack from MomMagicCur[pi] (line 281), floored at 0 (line 282). Description (dispel 500-strength attempts on rival Chaos spells) has no code here.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (180) is deducted at line 275 before the stack update and the rival drain.
- SLIC branch: mom_spellbook_cast.slc:274 (C), 275 (M), 276-285
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 180 mana (line 275) against a 1000 cost, drains rival mana (line 281) instead of dispelling rival Chaos spells, and has no failure path.
- Evidence: mom_spellbook_cast.slc:274-285; momjr_csv/spells.csv:52

### SPELL_TRUE_LIGHT — True Light
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:31 (When an included spell has no implemented effect branch); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, UNIT
- Cost / upkeep: 0 mana, 0 per turn (spells.csv); combat cost 20 (spells.csv)
- Target and precondition: none in spells.csv (target "--"); battlefield effect.
- Effect created or changed: none. No cast branch exists.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: not applicable; no SLIC code path.
- SLIC branch: none found
- Builtins used: none (no branch). Name absent from all scen0000/default/gamedata/*.slc.
- Status: Gap: no cast branch. Spell has no effect code in SLIC.
- Evidence: grep of scen0000/default/gamedata/*.slc for "True Light": no match; momjr_csv/spells.csv:53

### SPELL_TRUE_SIGHT — True Sight
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:93 (When True Sight is cast on a valid selected friendly unit); :96 (When True Sight is removed or its upkeep cannot be paid); :97 (True Sight MUST cost the source's 100 overland mana); :98 (True Sight's confirmation and Great Library text MUST disclose); :19 (When a cast target, caster, or required unit is invalid)
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 100 mana, 2 per turn (spells.csv); combat cost 20 (spells.csv)
- Target and precondition: Friendly unit (spells.csv). Branch checks no unit.
- Effect created or changed: none. Branch deducts mana (line 155) and calls Message (line 156). No Illusions Immunity is set.
- Placement or domain check (summons): n/a, not a summon.
- Failure case: none in branch. Mana (10) is deducted at line 155 with no effect.
- SLIC branch: mom_spellbook_cast.slc:154 (C), 155 (M), 156
- Builtins used: Message — in installed exe: yes
- Status: Gap: deducts 10 mana (line 155) against a 100 cost and grants no Illusions Immunity.
- Evidence: mom_spellbook_cast.slc:154-157; momjr_csv/spells.csv:54

### SPELL_UNICORNS — Unicorns
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 (When a cast target, caster, or required unit is invalid); :20 (When a cast succeeds, it must charge); :27 (When a spellbook summon is cast); :28 (When the shared spawn helper cannot create); :29 (When a summon is created and its upkeep slot)
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, TERRAIN, UNIT_TYPE, MOVEMENT_TYPE, UNIT, SUMMON_LEDGER_SLOT, MESSAGE
- Cost / upkeep: 250 mana, 5 per turn (spells.csv)
- Target and precondition: none in spells.csv (target "--"). Branch uses city index 0 (line 160).
- Effect created or changed: CreateUnit(p, UnitDB(UNIT_UNICORN), city 0 location) (line 161).
- Placement or domain check (summons): UNIT_UNICORN, MovementType Land and Mountain (Units.txt:1064-1065). Tile allowed: unknown. Branch places the unit on city 0's tile without a terrain test; allowed only if that tile is Land or Mountain.
- Failure case: none in branch. Mana (25) is deducted at line 159 before GetCityByIndex (160) and CreateUnit (161).
- SLIC branch: mom_spellbook_cast.slc:158 (C), 159 (M), 160-162
- Builtins used: GetCityByIndex, CreateUnit, UnitDB, Message — all in installed exe: yes
- Status: Gap: deducts 25 mana (line 159) against a 250 cost before creating the unit, with no failure path.
- Evidence: mom_spellbook_cast.slc:158-162; Units.txt:1023, 1064-1065; momjr_csv/spells.csv:55

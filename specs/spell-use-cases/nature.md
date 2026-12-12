<!-- Spec: specs/spell-system-use-cases.md Layer 2 (SP-L2-nature). Task: SP-L2-nature. Basis: operator instruction 2026-12-10. -->
# Nature sphere — spell system use cases

Scope: the 40 nature rows of `momjr_csv/spells.csv`, in file order. Source branches: `SCEN0000/default/gamedata/mom_spellbook_cast.slc` (`MomCastSpell`). Unit movement: `SCEN0000/default/gamedata/Units.txt`. Builtins: `ctp2_program/ctp/ctp2.exe` (`grep -a -c`, presence of the name string only).

Verdict counts: 40 records; Matches 0, Gap 40, Open 0.

Cross-cutting facts, each tested against the branch source:
- Every branch that charges mana does so as the first effect line, before any creation or change (for example `mom_spellbook_cast.slc:329`). BR-SP-01 fails across the sphere.
- The branches charge a flat `10`-`180` mana from a hard-coded comment cost. The csv `overland_cost` is a different number in 40 of 40 rows, so the charged mana and the csv cost disagree everywhere a branch exists.
- No summon branch checks that the caster has a city. `GetCityByIndex(p, 0, tmpCity)` is called and its result used unchecked (for example `mom_spellbook_cast.slc:330`). BR-SP-05 fails for all 11 summon rows.
- Eight nature rows have no cast branch at all: Call Lightning, Cracks Call, Earth Elemental, Earth to Mud, Entangle, Ice Bolt, Petrify, Web. A grep of the whole file for each name returns only unrelated lines.
- Nine branches set a flag or build a placeholder and show `MomSpellCast` with no effect (BR-SP-03).

---

### SPELL_BASILISK — Basilisk
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 325 mana, 7 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_SALAMANDER created on city 0 (`mom_spellbook_cast.slc:331`). Name mismatch: the branch creates Salamander, the spell is Basilisk; identity Open (no source line links them). Branch charges 32 mana (`:329`), csv says 325.
- Placement or domain check (summons): UNIT_SALAMANDER, MovementType Land, Mountain (`Units.txt:1836`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:330`); mana is charged and `MomSpellCast` is shown whether or not a city exists.
- SLIC branch: mom_spellbook_cast.slc:328-332 (spellId 39)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes (`grep -a -c`: 2, 1, 5, 21)
- Status: Gap: charges 32 mana before creating the unit (`:329`), never checks for a city (`:330`), and the unit is Salamander, not a named Basilisk. Its 7 upkeep is never applied.
- Evidence: mom_spellbook_cast.slc:328-332; Units.txt:1836

### SPELL_BEHEMOTH — Behemoth
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 700 mana, 15 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_BEHEMOTH created on city 0 (`mom_spellbook_cast.slc:457`). Charges 140 mana (`:455`), csv says 700.
- Placement or domain check (summons): UNIT_BEHEMOTH, MovementType Land, Mountain (`Units.txt:2409`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:456`); mana is charged and `MomSpellCast` is shown regardless.
- SLIC branch: mom_spellbook_cast.slc:454-458 (spellId 55)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 140 mana before creating the unit (`:455`) against csv 700, and never checks for a city (`:456`). Upkeep of 15 is never applied.
- Evidence: mom_spellbook_cast.slc:454-458; Units.txt:2409

### SPELL_CALL_LIGHTNING — Call Lightning
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 60)
- Target and precondition: no target (`--`), combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Call Lightning" returns no branch)

### SPELL_CHANGE_TERRAIN — Change Terrain
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, TERRAIN
- Cost / upkeep: 50 mana, 0 per turn (spells.csv)
- Target and precondition: Map square; the branch uses no chosen tile, only city 0 (`:336`)
- Effect created or changed: `Terraform(tmpCity.location, 4)` on the capital's tile (`:337`). The csv says the target is a chosen overland tile, changed to a stated terrain; the branch does neither. Charges 10 mana (`:335`), csv says 50.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city check (`:336`); mana is charged before `Terraform` is called (`:335`), and `MomSpellCast` is shown.
- SLIC branch: mom_spellbook_cast.slc:334-338 (spellId 40)
- Builtins used: GetCityByIndex, Terraform, Message — in installed exe? yes, yes (3), yes
- Status: Gap: terraforms the capital's tile with type 4 instead of a chosen tile, charges 10 mana before the change (`:335`) against csv 50, and never checks for a city.
- Evidence: mom_spellbook_cast.slc:334-338

### SPELL_COCKATRICES — Cockatrices
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 275 mana, 8 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_COCKATRICE created on city 0 (`mom_spellbook_cast.slc:343`). Charges 27 mana (`:341`), csv says 275.
- Placement or domain check (summons): UNIT_COCKATRICE, MovementType Air (`Units.txt:1793`); city tile allowed? yes for Air [inferred: terrain.txt not checked]
- Failure case: none. No city check (`:342`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:340-344 (spellId 41)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 27 mana before creating the unit (`:341`) against csv 275, and never checks for a city (`:342`). Upkeep of 8 is never applied.
- Evidence: mom_spellbook_cast.slc:340-344; Units.txt:1793

### SPELL_COLOSSUS — Colossus
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 800 mana, 17 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_WAR_MAMMOTH created on city 0 (`mom_spellbook_cast.slc:463`). Charges 160 mana (`:461`), csv says 800. Identity of Mammoth as Colossus: Open (no source line links them).
- Placement or domain check (summons): UNIT_WAR_MAMMOTH, MovementType Land, Mountain (`Units.txt:2075`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:462`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:460-464 (spellId 56)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 160 mana before creating the unit (`:461`) against csv 800, and never checks for a city (`:462`). Upkeep of 17 is never applied.
- Evidence: mom_spellbook_cast.slc:460-464; Units.txt:2075

### SPELL_CRACKS_CALL — Cracks Call
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana, 0 per turn (spells.csv; combat cost 20)
- Target and precondition: Combat tile; combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Cracks" returns no branch)

### SPELL_EARTH_ELEMENTAL — Earth Elemental
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana (combat cost 60), 0 per turn (spells.csv)
- Target and precondition: Combat tile; combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): no unit identified (no branch); no UNIT_EARTH_ELEMENTAL block in `Units.txt`; tile allowed? unknown
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the summon creates nothing, and its unit has no block in Units.txt.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Earth Elemental" returns no branch); Units.txt (no UNIT_EARTH_ELEMENTAL block)

### SPELL_EARTH_GATE — Earth Gate
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, IMPROVE_HARBOR building (not in model)
- Cost / upkeep: 250 mana, 5 per turn (spells.csv)
- Target and precondition: Friendly city; the branch uses city 0 (`:468`), not a chosen city
- Effect created or changed: builds IMPROVE_HARBOR on city 0 if absent (`mom_spellbook_cast.slc:469-470`). The csv effect is instantaneous travel between Earth Gate towns; the branch has no travel effect. Charges 50 mana (`:467`), csv says 250.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city check (`:468`); mana charged before the build (`:467`); `MomSpellCast` shown whether or not the harbor was built.
- SLIC branch: mom_spellbook_cast.slc:466-472 (spellId 57)
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes, yes, yes, yes, yes
- Status: Gap: builds a Harbor on city 0 instead of enabling travel between towns, charges 50 mana (`:467`) against csv 250, and never checks for a city (`:468`).
- Evidence: mom_spellbook_cast.slc:466-472

### SPELL_EARTH_LORE — Earth Lore
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT
- Cost / upkeep: 30 mana, 0 per turn (spells.csv)
- Target and precondition: Map square (the branch uses city 0, `:289`)
- Effect created or changed: creates UNIT_AIR_ELEMENTAL on city 0 and immediately kills it (`mom_spellbook_cast.slc:290-291`). Nothing is revealed. Charges 10 mana (`:288`), csv says 30.
- Placement or domain check (summons): n/a (not a summon; the unit is created and killed in the same branch, which places an Air unit on the city tile, MovementType Air, `Units.txt:2177`)
- Failure case: no city check (`:289`); mana charged before the create (`:288`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:287-292 (spellId 31)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, KillUnit, Message — in installed exe? yes, yes, yes, yes, yes
- Status: Gap: creates and kills an Air Elemental and reveals no terrain (`:290-291`); charges 10 mana (`:288`) against csv 30; no city check (`:289`).
- Evidence: mom_spellbook_cast.slc:287-292; Units.txt:2177

### SPELL_EARTH_TO_MUD — Earth to Mud
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana (combat cost 15), 0 per turn (spells.csv)
- Target and precondition: Combat tile; combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Earth to Mud" returns no branch)

### SPELL_EARTHQUAKE — Earthquake
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, MESSAGE
- Cost / upkeep: 200 mana, 0 per turn (spells.csv)
- Target and precondition: Enemy city; needs a UNIT_BEHEMOTH within 1 tile of the target (`mom_spellbook_cast.slc:380-381`)
- Effect created or changed: on success creates UNIT_WAR_TROLL on the target tile (`:389`). No building is destroyed, which the csv effect requires. Charges 30 mana on success (`:388`), csv says 200.
- Placement or domain check (summons): n/a (not a summon; the War Troll is Land, `Units.txt:1648`, and the enemy city tile is land [inferred])
- Failure case: no Behemoth in range: charges 30 mana and shows `MomNoRequiredUnit` with no effect (`:392-393`). No enemy city in range: shows `MomNoTargetInRange` and charges nothing (`:395`). The no-Behemoth case spends mana for nothing (BR-SP-02 fails).
- SLIC branch: mom_spellbook_cast.slc:374-396 (spellId 47)
- Builtins used: GetUnitByIndex, UnitDB, Distance, CreateUnit, Message — in installed exe? yes, yes, yes, yes, yes
- Status: Gap: a missing Behemoth charges 30 mana for no effect (`:392-393`), and the success path creates a War Troll instead of destroying buildings (`:389`); charges 30 against csv 200.
- Evidence: mom_spellbook_cast.slc:374-396; Units.txt:1648

### SPELL_ELEMENTAL_ARMOR — Elemental Armor
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 175 mana, 5 per turn; combat cost 35 (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 26 mana (`mom_spellbook_cast.slc:399`) and shows `MomSpellCast` (`:400`). No stat or flag is set.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:398-400 (spellId 48)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 26 mana (`:399`) against csv 175 and grants no defence bonus, but reports success.
- Evidence: mom_spellbook_cast.slc:398-400

### SPELL_ENTANGLE — Entangle
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana (combat cost 50), 0 per turn (spells.csv)
- Target and precondition: no target (`--`), combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Entangle" returns no branch)

### SPELL_GAIA_S_BLESSING — Gaia's Blessing
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, IMPROVE_FANTASTIC_STABLE building (not in model)
- Cost / upkeep: 300 mana, 3 per turn (spells.csv)
- Target and precondition: Friendly city; the branch uses city 0 (`:404`)
- Effect created or changed: builds IMPROVE_FANTASTIC_STABLE on city 0 if absent (`mom_spellbook_cast.slc:405-406`). The csv effect is forest and town bonuses; the branch has none. Charges 45 mana (`:403`), csv says 300.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city check (`:404`); mana charged before the build (`:403`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:402-408 (spellId 49)
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes, yes, yes, yes, yes
- Status: Gap: builds a Fantastic Stable instead of the csv bonuses, charges 45 mana (`:403`) against csv 300, and never checks for a city (`:404`).
- Evidence: mom_spellbook_cast.slc:402-408

### SPELL_GIANT_SPIDERS — Giant Spiders
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 200 mana, 4 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_COCKATRICE created on city 0 (`mom_spellbook_cast.slc:349`), the same unit the Cockatrices branch creates (`:343`). No Giant Spider unit is created. Charges 20 mana (`:347`), csv says 200.
- Placement or domain check (summons): UNIT_COCKATRICE, MovementType Air (`Units.txt:1793`); city tile allowed? yes for Air [inferred: terrain.txt not checked]
- Failure case: none. No city check (`:348`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:346-350 (spellId 42)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: creates a Cockatrice, the wrong unit (copy of the Cockatrices branch, `:349` against `:343`); charges 20 mana (`:347`) against csv 200; never checks for a city (`:348`).
- Evidence: mom_spellbook_cast.slc:346-350, :343; Units.txt:1793

### SPELL_GIANT_STRENGTH — Giant Strength
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 40 mana, 1 per turn; combat cost 8 (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 10 mana (`mom_spellbook_cast.slc:295`) and shows `MomSpellCast` (`:296`). No +1 per figure is applied.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:294-296 (spellId 32)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:295`) against csv 40 and grants no attack bonus, but reports success.
- Evidence: mom_spellbook_cast.slc:294-296

### SPELL_GORGONS — Gorgons
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 600 mana, 15 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_HYDRA created on city 0 (`mom_spellbook_cast.slc:413`). Charges 90 mana (`:411`), csv says 600. Identity of Hydra as Gorgons: Open (no source line links them).
- Placement or domain check (summons): UNIT_HYDRA, MovementType Land, Mountain (`Units.txt:1503`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:412`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:410-414 (spellId 50)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 90 mana before creating the unit (`:411`) against csv 600, and never checks for a city (`:412`). Upkeep of 15 is never applied.
- Evidence: mom_spellbook_cast.slc:410-414; Units.txt:1503

### SPELL_GREAT_WYRM — Great Wyrm
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 1000 mana, 20 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_GREAT_WYRM created on city 0 (`mom_spellbook_cast.slc:477`). Charges 180 mana (`:475`), csv says 1000.
- Placement or domain check (summons): UNIT_GREAT_WYRM, MovementType Land, Mountain (`Units.txt:2358`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:476`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:474-478 (spellId 58)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 180 mana before creating the unit (`:475`) against csv 1000, and never checks for a city (`:476`). Upkeep of 20 is never applied.
- Evidence: mom_spellbook_cast.slc:474-478; Units.txt:2358

### SPELL_HERB_MASTERY — Herb Mastery
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, GOLD (not in model), MESSAGE
- Cost / upkeep: 1000 mana, 10 per turn (spells.csv)
- Target and precondition: none (global); no city needed
- Effect created or changed: increments the stack MomEnchantStack[59] to a maximum of 3 (`mom_spellbook_cast.slc:482-484`) and pays `100 * stack` gold once (`:485`). The csv effect is a full heal of the caster's units each turn; no healing appears in the branch. Charges 180 mana (`:481`), csv says 1000.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none needed for a global effect; mana charged before the stack change (`:481`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:480-486 (spellId 59)
- Builtins used: AddGold, Message — in installed exe? yes, yes
- Status: Gap: pays gold once instead of healing units each turn (`:485`); charges 180 mana (`:481`) against csv 1000. Upkeep of 10 is never applied.
- Evidence: mom_spellbook_cast.slc:480-486

### SPELL_ICE_BOLT — Ice Bolt
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana (combat cost 10), 0 per turn (spells.csv)
- Target and precondition: Enemy unit; combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Ice Bolt" returns no branch)

### SPELL_ICE_STORM — Ice Storm
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, TILE, UNIT_TYPE, UNIT, MESSAGE
- Cost / upkeep: 200 mana, 0 per turn (spells.csv)
- Target and precondition: Map square; the branch targets the nearest enemy city (`mom_spellbook_cast.slc:75-79`) and needs a UNIT_STORM_GIANT within 2 tiles of it (`:422-423`)
- Effect created or changed: on success creates UNIT_WARBEARS on the target (`:431`). No damage is dealt to the enemy stack. Charges 30 mana on success (`:430`), csv says 200.
- Placement or domain check (summons): n/a (not a summon; the War Bears are Land, `Units.txt:259`)
- Failure case: no Storm Giant in range: charges 30 mana and shows `MomNoRequiredUnit` with no effect (`:434-435`). No enemy city in range: shows `MomNoTargetInRange` and charges nothing (`:437`). The no-Storm-Giant case spends mana for nothing (BR-SP-02 fails).
- SLIC branch: mom_spellbook_cast.slc:416-438 (spellId 51)
- Builtins used: GetUnitByIndex, UnitDB, Distance, CreateUnit, Message — in installed exe? yes, yes, yes, yes, yes
- Status: Gap: deals no damage and creates a War Bear unit instead (`:431`); a missing Storm Giant charges 30 mana for no effect (`:434-435`); targets an enemy city instead of a map square.
- Evidence: mom_spellbook_cast.slc:416-438; Units.txt:259

### SPELL_IRON_SKIN — Iron Skin
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 200 mana, 5 per turn; combat cost 40 (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 30 mana (`mom_spellbook_cast.slc:441`) and shows `MomSpellCast` (`:442`). No +5 per figure is applied.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:440-442 (spellId 52)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 30 mana (`:441`) against csv 200 and grants no defence bonus, but reports success.
- Evidence: mom_spellbook_cast.slc:440-442

### SPELL_MOVE_FORTRESS — Move Fortress
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, MESSAGE
- Cost / upkeep: 200 mana, 0 per turn (spells.csv)
- Target and precondition: Friendly city (csv target); the csv effect_kind `instant_damage` does not fit a fortress move, so the shared use case is taken from the field as the rule requires, and that mismatch is Open.
- Effect created or changed: none; the branch only charges 30 mana (`mom_spellbook_cast.slc:445`) and shows `MomSpellCast` (`:446`). The Fortress is not moved.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target city check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:444-446 (spellId 53)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 30 mana (`:445`) against csv 200 and moves no Fortress, but reports success. Open: the csv effect_kind is `instant_damage`, which does not describe a fortress move.
- Evidence: mom_spellbook_cast.slc:444-446

### SPELL_NATURE_AWARENESS — Nature Awareness
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"; :42 "When Nature Awareness is cast"; :43 "While Nature Awareness is active, each"; :44 "Nature Awareness MUST permanently"; :45 "While Nature Awareness is active, enemy"; :46 "Nature Awareness's active owner state"; :47 "Nature Awareness confirmation and"; :61 "Given an active Nature Awareness owner and a standard-vision"; :62 "Given an active Nature Awareness owner and an army"; :63 "Given an active Nature Awareness owner whose upkeep"
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, TILE, MESSAGE
- Cost / upkeep: 800 mana, 7 per turn (spells.csv)
- Target and precondition: none (global)
- Effect created or changed: increments the stack MomEnchantStack[60] to a maximum of 3 (`mom_spellbook_cast.slc:490-492`). No tile is revealed. Charges 160 mana (`:489`), csv says 800.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none needed for a global effect; mana charged before the stack change (`:489`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:488-493 (spellId 60)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: increments a counter and reveals no unexplored tiles (csv effect); charges 160 mana (`:489`) against csv 800. Upkeep of 7 is never applied. Open: whether anything reads MomEnchantStack[60] is not checked.
- Evidence: mom_spellbook_cast.slc:488-493

### SPELL_NATURE_S_CURES — Nature's Cures
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :64 "When Nature's Cures is cast"; :65 "When Nature's Cures finds no"; :66 "When Nature's Cures source classification"
- Entities touched: SPELL, PLAYER, MANA_POOL, TILE, UNIT, MESSAGE
- Cost / upkeep: 75 mana, 0 per turn (spells.csv)
- Target and precondition: Map square (csv target); the branch takes no stack argument
- Effect created or changed: none; the branch only charges 10 mana (`mom_spellbook_cast.slc:353`) and shows `MomSpellCast` (`:354`). No unit is healed.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target stack check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:352-354 (spellId 43)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:353`) against csv 75 and heals nothing, but reports success.
- Evidence: mom_spellbook_cast.slc:352-354

### SPELL_NATURE_S_EYE — Nature's Eye
- Shared use case: SUC-SP-05
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, IMPROVE_GRANARY building (not in model)
- Cost / upkeep: 75 mana, 1 per turn (spells.csv)
- Target and precondition: Friendly city; the branch uses city 0 (`:358`)
- Effect created or changed: builds IMPROVE_GRANARY on city 0 if absent (`mom_spellbook_cast.slc:359-360`). The csv effect is reveal and detect; the branch has neither. Charges 10 mana (`:357`), csv says 75.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city check (`:358`); mana charged before the build (`:357`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:356-362 (spellId 44)
- Builtins used: GetCityByIndex, CityHasBuilding, CreateBuilding, BuildingDB, Message — in installed exe? yes, yes, yes, yes, yes
- Status: Gap: builds a Granary instead of the reveal and detection effect, charges 10 mana (`:357`) against csv 75, and never checks for a city (`:358`).
- Evidence: mom_spellbook_cast.slc:356-362

### SPELL_NATURE_S_WRATH — Nature's Wrath
- Shared use case: SUC-SP-04
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 1250 mana, 10 per turn (spells.csv)
- Target and precondition: none (global)
- Effect created or changed: increments stack MomEnchantStack[61] to a maximum of 3 (`mom_spellbook_cast.slc:497-499`) and drains `20 * stack` mana from each rival in players 1-5 once, at cast time (`:500-505`). The csv effect is a strike on each rival Death or Chaos cast; the branch has no trigger. Charges 180 mana (`:496`), csv says 1250.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: none needed for a global effect; mana charged before the stack change (`:496`); `MomSpellCast` shown. The rival loop covers players 1-5 only (`:500`), while other code in this file loops to 31 (`:68`).
- SLIC branch: mom_spellbook_cast.slc:495-506 (spellId 61)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: drains rival mana once at cast instead of striking on each rival Death or Chaos cast (`:500-505`); charges 180 mana (`:496`) against csv 1250; rival loop limited to players 1-5 (`:500`).
- Evidence: mom_spellbook_cast.slc:495-506

### SPELL_PATH_FINDING — Path Finding
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"; :78 "When Path Finding is active"; :83 "Path Finding is a runtime-only"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE, MESSAGE
- Cost / upkeep: 50 mana, 1 per turn (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 10 mana (`mom_spellbook_cast.slc:365`) and shows `MomSpellCast` (`:366`). No half-cost movement is granted.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:364-366 (spellId 45)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:365`) against csv 50 and grants no movement bonus, but reports success.
- Evidence: mom_spellbook_cast.slc:364-366

### SPELL_PETRIFY — Petrify
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana (combat cost 35), 0 per turn (spells.csv)
- Target and precondition: Enemy unit; combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Petrify" returns no branch)

### SPELL_REGENERATION — Regeneration
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 300 mana, 10 per turn; combat cost 60 (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none in this branch; it charges 60 mana (`mom_spellbook_cast.slc:509`) and shows `MomSpellCast` (`:510`). Open: the master plan records Regeneration emitting builtins the exe lacks; those calls are not in this branch.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:508-510 (spellId 62)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 60 mana (`:509`) against csv 300 and grants no regeneration, but reports success.
- Evidence: mom_spellbook_cast.slc:508-510

### SPELL_RESIST_ELEMENTS — Resist Elements
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 25 mana, 1 per turn; combat cost 5 (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 10 mana (`mom_spellbook_cast.slc:299`) and shows `MomSpellCast` (`:300`). No +3 resistance is applied.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:298-300 (spellId 33)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:299`) against csv 25 and grants no resistance, but reports success.
- Evidence: mom_spellbook_cast.slc:298-300

### SPELL_SPRITES — Sprites
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :25 "When the Sprites spell succeeds"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 100 mana, 3 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_GUARDIAN_SPIRIT created on city 0 (`mom_spellbook_cast.slc:305`), the same unit the Guardian Spirit branch creates (`:102`). No Sprites unit is created. Charges 10 mana (`:303`), csv says 100.
- Placement or domain check (summons): UNIT_GUARDIAN_SPIRIT, MovementType Land, Mountain (`Units.txt:1742`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:304`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:302-306 (spellId 34)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: creates a Guardian Spirit, the wrong unit (copy of the Guardian Spirit branch, `:305` against `:102`); charges 10 mana (`:303`) against csv 100; never checks for a city (`:304`).
- Evidence: mom_spellbook_cast.slc:302-306, :102; Units.txt:1742

### SPELL_STONE_GIANT — Stone Giant
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 450 mana, 9 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_STORM_GIANT created on city 0 (`mom_spellbook_cast.slc:451`). Charges 67 mana (`:449`), csv says 450. Identity of Storm Giant as Stone Giant: Open (no source line links them).
- Placement or domain check (summons): UNIT_STORM_GIANT, MovementType Land, Mountain (`Units.txt:2126`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:450`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:448-452 (spellId 54)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 67 mana before creating the unit (`:449`) against csv 450, and never checks for a city (`:450`). Upkeep of 9 is never applied.
- Evidence: mom_spellbook_cast.slc:448-452; Units.txt:2126

### SPELL_STONE_SKIN — Stone Skin
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MESSAGE
- Cost / upkeep: 50 mana, 1 per turn; combat cost 10 (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 10 mana (`mom_spellbook_cast.slc:309`) and shows `MomSpellCast` (`:310`). No +1 per figure is applied.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:308-310 (spellId 35)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:309`) against csv 50 and grants no armour bonus, but reports success.
- Evidence: mom_spellbook_cast.slc:308-310

### SPELL_TRANSMUTE — Transmute
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, TILE, TERRAIN, GOLD (not in model)
- Cost / upkeep: 60 mana, 0 per turn (spells.csv)
- Target and precondition: Map square (csv target); the branch uses city 0 (`:370`), not a chosen tile
- Effect created or changed: pays 150 gold to the caster (`mom_spellbook_cast.slc:371`). No terrain special is changed (csv: coal and gems swap). Charges 10 mana (`:369`), csv says 60.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no tile check; mana charged before the gold (`:369`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:368-372 (spellId 46)
- Builtins used: GetCityByIndex, AddGold, Message — in installed exe? yes, yes, yes
- Status: Gap: pays 150 gold instead of changing the target tile's resource (`:371`); charges 10 mana (`:369`) against csv 60.
- Evidence: mom_spellbook_cast.slc:368-372

### SPELL_WALL_OF_STONE — Wall of Stone
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, IMPROVE_CITY_WALLS building (not in model)
- Cost / upkeep: 50 mana, 0 per turn (spells.csv)
- Target and precondition: Friendly city (csv target); the branch uses city 0 (`:314`), not the targeted city. The csv effect_kind `instant_damage` does not fit a building build, so the shared use case is taken from the field and that mismatch is Open.
- Effect created or changed: builds IMPROVE_CITY_WALLS on city 0 (`mom_spellbook_cast.slc:315`), with no check for existing walls. Charges 10 mana (`:313`), csv says 50.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no city check (`:314`); mana charged before the build (`:313`); `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:312-316 (spellId 36)
- Builtins used: GetCityByIndex, CreateBuilding, BuildingDB, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: builds walls on the capital rather than the targeted town (`:314-315`); charges 10 mana (`:313`) against csv 50; never checks for a city (`:314`). Open: the csv effect_kind `instant_damage` does not describe a building build.
- Evidence: mom_spellbook_cast.slc:312-316

### SPELL_WAR_BEARS — War Bears
- Shared use case: SUC-SP-01
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :24 "When a summon proxy is known"; :26 "Unit enchantments must target"; :27 "When a spellbook summon is cast"; :28 "When the shared spawn helper"; :29 "When a summon is created"; :30 "A fall-through branch must"; :91 "The War Bears unit source row"; :92 "The War Bears spell confirmation"
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT
- Cost / upkeep: 70 mana, 2 per turn (spells.csv)
- Target and precondition: no target (`--`); caster needs a city (none checked)
- Effect created or changed: UNIT_WARBEARS created on city 0 (`mom_spellbook_cast.slc:321`). Charges 10 mana (`:319`), csv says 70.
- Placement or domain check (summons): UNIT_WARBEARS, MovementType Land, Mountain (`Units.txt:259`); city tile allowed? yes [inferred: city tiles are land]
- Failure case: none. No city check (`:320`); mana charged and `MomSpellCast` shown regardless.
- SLIC branch: mom_spellbook_cast.slc:318-322 (spellId 37)
- Builtins used: GetCityByIndex, UnitDB, CreateUnit, Message — in installed exe? yes, yes, yes, yes
- Status: Gap: charges 10 mana before creating the unit (`:319`) against csv 70, and never checks for a city (`:320`). Upkeep of 2 is never applied.
- Evidence: mom_spellbook_cast.slc:318-322; Units.txt:259

### SPELL_WATER_WALKING — Water Walking
- Shared use case: SUC-SP-02
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :26 "Unit enchantments must target"; :80 "When Water Walking is active"
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, MOVEMENT_TYPE, MESSAGE
- Cost / upkeep: 50 mana, 1 per turn (spells.csv)
- Target and precondition: Friendly unit; the branch takes no unit argument
- Effect created or changed: none; the branch only charges 10 mana (`mom_spellbook_cast.slc:325`) and shows `MomSpellCast` (`:326`). The swimming Movement Type is not granted.
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no target unit check; mana charged and `MomSpellCast` shown.
- SLIC branch: mom_spellbook_cast.slc:324-326 (spellId 38)
- Builtins used: Message — in installed exe? yes (21)
- Status: Gap: charges 10 mana (`:325`) against csv 50 and grants no water movement, but reports success.
- Evidence: mom_spellbook_cast.slc:324-326

### SPELL_WEB — Web
- Shared use case: SUC-SP-03
- Linked requirements: specs/spell-effects-implementation.md:19 "When a cast target, caster"; :20 "When a cast succeeds, it"; :31 "When an included spell has no"
- Entities touched: SPELL, MESSAGE
- Cost / upkeep: 0 mana (combat cost 10), 0 per turn (spells.csv)
- Target and precondition: Enemy unit; combat-only
- Effect created or changed: none; no branch
- Placement or domain check (summons): n/a (not a summon)
- Failure case: not implemented; no branch to show a failure
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect at all.
- Evidence: mom_spellbook_cast.slc (whole-file grep for "Web" returns no branch)

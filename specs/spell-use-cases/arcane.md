<!-- Spec: specs/spell-system-use-cases.md Layer 2 (SP-L2-arcane). Task: SP-L2-arcane. Basis: operator instruction 2026-12-10. -->
# Arcane sphere — spell system use cases

Scope: the 14 arcane rows of `momjr_csv/spells.csv` (lines 2-15), in file order. Source branches: `scen0000/default/gamedata/mom_spellbook_cast.slc` (`MomCastSpell`). Unit movement: not needed, no arcane branch names a unit. Builtins: none, no arcane branch calls one.

Verdict counts: 14 records; Matches 0, Gap 14, Open 0.

Cross-cutting facts, each tested against the branch source:
- No arcane spell has a cast branch under its own name. Each branch is titled `// <Name> (<effect_kind>) - cost N`. Grep for the 14 names returns no such comment. The only partial hits are the nearest-name branches listed next.
- Nearest-name branches are different spells, not the arcane rows. `// Disenchant True (instant_damage)` (`mom_spellbook_cast.slc:570`) and `// Disjunction True (dispel)` (`:604`) match csv text only in the "True redirects here" notes (`spells.csv:5-7`). Both are cited under their own records below.
- The dispatcher has no `else`. A spellId that no branch matches reaches `return 1;` (`mom_spellbook_cast.slc:1807`) with no mana charged, no message and no effect. Requirement `spell-effects-implementation.md:31` says such a spell must report unavailable. That is not implemented for any arcane row.
- The spellId-to-name link lives in the alertbox page files, which were not read for this record. The record uses the comment-name rule from the grounding list.
- The branch for Disjunction True contradicts its own spec entry. It charges 30 mana and drains 50 mana from the target owner (`mom_spellbook_cast.slc:604-610`). `spell-effects-implementation.md:266` and `:270` say Disjunction True is unavailable and spends nothing.
- The branch for Disenchant True charges 10 mana with no target and no flag check (`mom_spellbook_cast.slc:570-572`). `spell-effects-implementation.md:67` says it must clear flags and spend only when a flag is cleared.

---

### SPELL_AWARENESS — Awareness
- Shared use case: SUC-SP-04
- Linked requirements: `spell-effects-implementation.md:18` ("When a spell is not in the five-sphere spellbook"), `:19` ("When a cast target, caster, or required unit is invalid"), `:20` ("When a cast succeeds"), `:26` ("global enchantments must persist only for the documented lifetime"), `:31` ("When an included spell has no implemented effect branch"). None names Awareness.
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, TILE, map exploration state (not in model)
- Cost / upkeep: 500 mana, 3 per turn (spells.csv)
- Target and precondition: no target (`--`); global, no city needed
- Effect created or changed: none, no branch. Csv effect is reveal of all rival and neutral towns on both planes (`spells.csv:2`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. The cast does nothing visible: no mana charged, no message, no effect (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell has no effect and no unavailable message (`spell-effects-implementation.md:31`).
- Evidence: spells.csv:2; mom_spellbook_cast.slc (grep "Awareness" hits only `// Nature Awareness` at :488, a different spell); mom_spellbook_cast.slc:1807

### SPELL_CREATE_ARTIFACT — Create Artifact
- Shared use case: SUC-SP-03
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:31` (general rules, see SPELL_AWARENESS). None names Create Artifact.
- Entities touched: SPELL, PLAYER, MANA_POOL, ITEM (not in model)
- Cost / upkeep: 0 mana overland in csv (csv says "Casting Cost Varies"), 0 per turn (spells.csv:3)
- Target and precondition: no target (`--`); caster must hold a free item slot (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is creation of a magical item with chosen properties (`spells.csv:3`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no item (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell creates no item and reports nothing (`spell-effects-implementation.md:31`). Open: csv effect_kind `instant_damage` does not describe item creation; the use case is taken from the field as the rule requires.
- Evidence: spells.csv:3; mom_spellbook_cast.slc:1807

### SPELL_DETECT_MAGIC — Detect Magic
- Shared use case: SUC-SP-04
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:26` ("global enchantments must persist only for the documented lifetime"), `:31`. None names Detect Magic.
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE, rival spell-cast view (not in model)
- Cost / upkeep: 200 mana, 3 per turn (spells.csv:4)
- Target and precondition: no target (`--`); global, no city needed
- Effect created or changed: none, no branch. Csv effect is to show each rival's current cast above its portrait (`spells.csv:4`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no effect (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell shows nothing and charges nothing (`spell-effects-implementation.md:31`).
- Evidence: spells.csv:4; mom_spellbook_cast.slc:1807

### SPELL_DISENCHANT_AREA — Disenchant Area
- Shared use case: SUC-SP-03 (csv effect_kind). Dispel flow: SUC-SP-06.
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:23` ("When a source spell row's description redirects to another spell", the csv text says "Disenchant True redirects here", `spells.csv:5`), `:31`. Line `:67` names Disenchant True, not this spell.
- Entities touched: SPELL, PLAYER, MANA_POOL, TILE, ENCHANTMENT_STATE, UNIT
- Cost / upkeep: 50 mana overland, 0 per turn; combat cost 50 (spells.csv:5)
- Target and precondition: map square (`Map square`); caster needs a city (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is removal of rival spells on the target tile (`spells.csv:5`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no effect (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found under this name. Nearest name: `// Disenchant True (instant_damage) - cost 10` at `mom_spellbook_cast.slc:569-572`, which charges 10 mana and shows `MomSpellCast` with no effect.
- Builtins used: none (no branch for this spell)
- Status: Gap: no cast branch named Disenchant Area; the spell removes nothing and charges nothing. Open: csv effect_kind `instant_damage` does not describe a dispel; and the nearest Disenchant True branch charges mana with no effect, against `spell-effects-implementation.md:67`.
- Evidence: spells.csv:5; mom_spellbook_cast.slc:569-572; mom_spellbook_cast.slc:1807; spell-effects-implementation.md:67

### SPELL_DISPEL_MAGIC — Dispel Magic
- Shared use case: SUC-SP-06
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:23` ("When a source spell row's description redirects to another spell", csv text says "Dispel Magic True redirects here", `spells.csv:6`), `:31`. None names Dispel Magic.
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, ENCHANTMENT_STATE
- Cost / upkeep: 0 mana overland, 0 per turn; combat cost 10 (spells.csv:6)
- Target and precondition: a target unit (`Unit`); combat only per csv text. Target not checked (no branch).
- Effect created or changed: none, no branch. Csv effect is removal of rival enchantments from the target unit (`spells.csv:6`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no effect (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell removes no enchantment and charges nothing (`spell-effects-implementation.md:31`).
- Evidence: spells.csv:6; mom_spellbook_cast.slc:1807

### SPELL_DISJUNCTION — Disjunction
- Shared use case: SUC-SP-06
- Linked requirements: `spell-effects-implementation.md:23` (csv text says "Disjunction True redirects here", `spells.csv:7`); `:266` ("Disjunction True. It remains unavailable because draining mana is not equivalent to removing enchantments"); `:270` ("Fail-closed handling is now generated for ... Disjunction True"); `:18`, `:19`, `:20`, `:31`.
- Entities touched: SPELL, PLAYER, MANA_POOL, ENCHANTMENT_STATE (global, owner state)
- Cost / upkeep: 200 mana overland, 0 per turn (spells.csv:7). Csv casting cost 200, plus up to 800 extra.
- Target and precondition: enemy global enchantment held by a rival (`Enemy global`); no branch checks it.
- Effect created or changed: none under this name. Csv effect is one dispel attempt against a rival global enchantment (`spells.csv:7`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no effect (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found under this name. Nearest name: `// Disjunction True (dispel) - cost 30` at `mom_spellbook_cast.slc:603-614`. That branch charges 30 mana and drains 50 mana from the target owner (`:604-610`), which contradicts `spell-effects-implementation.md:266` and `:270` (unavailable, nothing spent).
- Builtins used: none (no branch for this spell)
- Status: Gap: no cast branch named Disjunction; the spell removes no global enchantment and charges nothing. The nearest Disjunction True branch drains mana, not enchantments, and contradicts its own spec entry.
- Evidence: spells.csv:7; mom_spellbook_cast.slc:603-614; mom_spellbook_cast.slc:1807; spell-effects-implementation.md:266, :270

### SPELL_ENCHANT_ITEM — Enchant Item
- Shared use case: SUC-SP-03
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:31` (general rules, see SPELL_AWARENESS). None names Enchant Item.
- Entities touched: SPELL, PLAYER, MANA_POOL, ITEM (not in model)
- Cost / upkeep: 0 mana overland in csv (csv says "Casting Cost Varies"), 0 per turn (spells.csv:8)
- Target and precondition: no target (`--`); caster must hold a free item slot (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is creation of one item with chosen bonuses, limited more tightly than Create Artifact (`spells.csv:8`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no item (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the spell creates no item and reports nothing (`spell-effects-implementation.md:31`). Open: csv effect_kind `instant_damage` does not describe item creation.
- Evidence: spells.csv:8; mom_spellbook_cast.slc:1807

### SPELL_MAGIC_SPIRIT — Magic Spirit
- Shared use case: SUC-SP-01
- Linked requirements: `spell-effects-implementation.md:26` ("summons must register their upkeep exactly once"), `:27` ("When a spellbook summon is cast, `MomCastSpell` must stage its unit and cost"), `:28` ("When the shared spawn helper cannot create and ledger a repeatable summon"), `:29` ("When a summon is created and its upkeep slot is recorded"), `:18`, `:19`, `:20`, `:31`. None names Magic Spirit.
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, CITY, TILE
- Cost / upkeep: 30 mana, 1 per turn (spells.csv:9)
- Target and precondition: no target (`--`); caster needs a city (not checked; no branch)
- Effect created or changed: none, no branch. No Magic Spirit unit is created; no branch names a unit.
- Placement or domain check (summons): unit not identified (no branch calls `UnitDB`); MovementType unknown; tile allowed? unknown
- Failure case: no branch. No mana charged, no message, no unit, no ledger slot (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the summon creates nothing and registers no upkeep (`spell-effects-implementation.md:31`).
- Evidence: spells.csv:9; mom_spellbook_cast.slc:1807

### SPELL_RECALL_HERO — Recall Hero
- Shared use case: SUC-SP-03
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:31` (general rules, see SPELL_AWARENESS). None names Recall Hero.
- Entities touched: SPELL, PLAYER, UNIT, CITY, MANA_POOL
- Cost / upkeep: 0 mana overland; combat cost 20; 0 per turn (spells.csv:10)
- Target and precondition: a friendly hero (`Friendly hero`); the hero's home is the city holding the Summoning Circle (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is to move a friendly hero to the Summoning Circle town (`spells.csv:10`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no hero moved (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; no hero is moved and nothing is reported (`spell-effects-implementation.md:31`). Open: csv effect_kind `instant_damage` does not describe a hero recall.
- Evidence: spells.csv:10; mom_spellbook_cast.slc:1807

### SPELL_SPELL_OF_MASTERY — Spell of Mastery
- Shared use case: SUC-SP-03
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:31` (general rules, see SPELL_AWARENESS). None names Spell of Mastery.
- Entities touched: SPELL, PLAYER, MANA_POOL
- Cost / upkeep: 5000 mana, 0 per turn (spells.csv:11)
- Target and precondition: no target (`--`); caster must hold 5000 mana (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is an immediate victory for the caster (`spells.csv:11`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no victory (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; no victory is granted and nothing is reported (`spell-effects-implementation.md:31`). Open: csv effect_kind `instant_damage` does not describe a victory.
- Evidence: spells.csv:11; mom_spellbook_cast.slc:1807

### SPELL_SPELL_OF_RETURN — Spell of Return
- Shared use case: SUC-SP-03
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:31` (general rules, see SPELL_AWARENESS). None names Spell of Return.
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY, UNIT
- Cost / upkeep: 1000 mana overland, 0 per turn (spells.csv:12)
- Target and precondition: a friendly city (`Friendly city`) for the new Fortress; csv says the spell works only after the caster was banished (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is return of a banished caster with a new Fortress and Summoning Circle (`spells.csv:12`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no caster returned (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; no caster is returned and nothing is reported (`spell-effects-implementation.md:31`). Open: csv effect_kind `instant_damage` does not describe a return from banishment.
- Evidence: spells.csv:12; mom_spellbook_cast.slc:1807

### SPELL_SUMMON_CHAMPION — Summon Champion
- Shared use case: SUC-SP-01
- Linked requirements: `spell-effects-implementation.md:26`, `:27`, `:28`, `:29` (summon general rules, see SPELL_MAGIC_SPIRIT), `:18`, `:19`, `:20`, `:31`. None names Summon Champion.
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT_TYPE, UNIT, SUMMON_LEDGER_SLOT, CITY, TILE, MESSAGE
- Cost / upkeep: 750 mana, 0 per turn (spells.csv:13)
- Target and precondition: no target (`--`); caster needs a city (not checked; no branch). Csv description and effects text are empty.
- Effect created or changed: none, no branch. No Champion hero or unit is created.
- Placement or domain check (summons): unit not identified (no branch calls `UnitDB`); MovementType unknown; tile allowed? unknown
- Failure case: no branch. No mana charged, no message, no unit, no ledger slot (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; the summon creates nothing and registers no upkeep (`spell-effects-implementation.md:31`).
- Evidence: spells.csv:13; mom_spellbook_cast.slc:1807

### SPELL_SUMMON_HERO — Summon Hero
- Shared use case: SUC-SP-01
- Linked requirements: `spell-effects-implementation.md:26`, `:27`, `:28`, `:29` (summon general rules, see SPELL_MAGIC_SPIRIT), `:18`, `:19`, `:20`, `:31`. None names Summon Hero.
- Entities touched: SPELL, PLAYER, MANA_POOL, UNIT, SUMMON_LEDGER_SLOT, CITY, TILE, MESSAGE
- Cost / upkeep: 300 mana, 0 per turn (spells.csv:14)
- Target and precondition: no target (`--`); caster needs a city (not checked; no branch)
- Effect created or changed: none, no branch. Csv effect is a random hero offered for hire (`spells.csv:14`). No hero is created.
- Placement or domain check (summons): unit not identified (no branch calls `UnitDB`); MovementType unknown; tile allowed? unknown
- Failure case: no branch. No mana charged, no message, no hero offered (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; no hero is offered and nothing is reported (`spell-effects-implementation.md:31`).
- Evidence: spells.csv:14; mom_spellbook_cast.slc:1807

### SPELL_SUMMONING_CIRCLE — Summoning Circle
- Shared use case: SUC-SP-03 (csv effect_kind). The csv effect is a placement, not damage.
- Linked requirements: `spell-effects-implementation.md:18`, `:19`, `:20`, `:31` (general rules, see SPELL_AWARENESS). None names Summoning Circle.
- Entities touched: SPELL, PLAYER, MANA_POOL, CITY
- Cost / upkeep: 50 mana overland, 0 per turn (spells.csv:15)
- Target and precondition: a friendly city (`Friendly city`); csv effect is to set the city as the wizard's summon start point (not checked; no branch)
- Effect created or changed: none, no branch. The csv effects text is a description of the Summoning Circle feature, not an effect line (`spells.csv:15`).
- Placement or domain check (summons): n/a (not a summon)
- Failure case: no branch. No mana charged, no message, no circle set (`mom_spellbook_cast.slc:1807`).
- SLIC branch: none found
- Builtins used: none (no branch)
- Status: Gap: no cast branch in mom_spellbook_cast.slc; no summon start point is set and nothing is reported (`spell-effects-implementation.md:31`). Open: csv effect_kind `instant_damage` does not describe a city feature.
- Evidence: spells.csv:15; mom_spellbook_cast.slc:1807

<!-- Spec: no governing REQ found. Basis: operator instruction 2026-12-10 ("our spells should have defined system use cases ... derive a master plan, then have haiku derive the individual ones"). Task: this session. -->
# Spell system use cases — master plan

**Objective (operator's words):** every spell has a defined system use case, so a cast either produces its stated effect or fails visibly and spends nothing.

**Why this exists.** Nagas did nothing because nothing said "the unit must be placeable where it is created". Merfolk move on `Sea`/`ShallowWater` only, and the cast created one on a land tile. A use case with a stated precondition and failure postcondition would have caught it.

Status of this document: **Draft**. Evidence for any later status goes in the record's `Evidence` line.

## Scope

- IN: the 214 spells in `momjr_csv/spells.csv` (life 40, nature 40, sorcery 40, chaos 40, death 40, arcane 14).
- IN: what the installed `ctp2.exe` can do today. A spell whose effect needs a builtin the exe lacks is recorded `Open`, never assumed.
- OUT: changing any SLIC, data or generator. This plan only records contracts. Gaps found become tasks.

## Traceability chain (operator rule, 2026-12-10)

A system use case ties back to a requirement, and the requirement ties back to the entity model.

```
SUC-SP-0N  ->  requirement bullet in specs/spell-effects-implementation.md  ->  entity in specs/spell-entity-model.md
```

- Entity model: `specs/spell-entity-model.md` (Draft).
- Requirements: the bullets of `specs/spell-effects-implementation.md`, cited as `file:line`. A spell with no governing bullet is recorded `none found`, which is a spec gap, not a pass.
- BR-SP-01..07 below are shared rules derived from those bullets; each must cite its source bullet in the roll-up.

## Layer 1 — seven shared use cases (one per `effect_kind`)

Spells of one `effect_kind` share a flow. Each shared use case holds the common steps, alternatives and rules. A spell record only states its differences.

| ID | effect_kind | spells | Goal |
|---|---|---|---|
| SUC-SP-01 | summon | 45 | A unit of the stated type exists, on a tile it can occupy, owned by the caster. |
| SUC-SP-02 | unit_enchant | 57 | The selected friendly unit carries the stated effect. |
| SUC-SP-03 | instant_damage | 62 | The stated target is affected once, immediately. |
| SUC-SP-04 | global_enchant | 24 | The stated world-wide effect holds for its stated lifetime. |
| SUC-SP-05 | city_enchant | 16 | The selected city carries the stated effect. |
| SUC-SP-06 | dispel | 5 | The stated enchantments are removed from the stated target. |
| SUC-SP-07 | flavour | 5 | The spell is castable and has no mechanical effect, and says so. |

Every shared use case states, in this order: primary actor (the human caster), preconditions, main flow, alternatives, success postcondition, failure postcondition, tagged business rules.

Rules that apply to all seven (`BR-SP-*`):

- **BR-SP-01** Mana is charged only after the effect is confirmed to have happened.
- **BR-SP-02** A cast that cannot take effect shows a message and leaves mana, units and map unchanged.
- **BR-SP-03** A spell never claims success for an effect it does not have. A placeholder shows "unavailable" and charges nothing.
- **BR-SP-04** Anything the cast creates must be placeable where it is created: the unit's `MovementType` must allow the tile's terrain.
- **BR-SP-05** A spell that needs a city, unit or tile target states what happens when none exists.
- **BR-SP-06** Every SLIC builtin the cast uses must exist in the installed `ctp2.exe`.
- **BR-SP-07** A spell with upkeep states who pays it and when it stops.

## Layer 2 — one record per spell (derived by Haiku)

Six agents, one per sphere. They write disjoint files, so they run in parallel (at most four at once; the remaining two follow).

| Task | Sphere | Spells | Output file |
|---|---|---|---|
| SP-L2-life | life | 40 | `specs/spell-use-cases/life.md` |
| SP-L2-nature | nature | 40 | `specs/spell-use-cases/nature.md` |
| SP-L2-sorcery | sorcery | 40 | `specs/spell-use-cases/sorcery.md` |
| SP-L2-chaos | chaos | 40 | `specs/spell-use-cases/chaos.md` |
| SP-L2-death | death | 40 | `specs/spell-use-cases/death.md` |
| SP-L2-arcane | arcane | 14 | `specs/spell-use-cases/arcane.md` |

### Record format (one block per spell, in `spells.csv` order)

```
### <ident> — <name>
- Shared use case: SUC-SP-0N
- Linked requirements: <spell-effects-implementation.md:<line> + first words of each bullet that governs this spell; or "none found">
- Entities touched: <names from spell-entity-model.md, e.g. SPELL, PLAYER, MANA_POOL, CITY, UNIT_TYPE>
- Cost / upkeep: <overland_cost> mana, <upkeep> per turn (spells.csv)
- Target and precondition: <what must exist before the cast>
- Effect created or changed: <unit ident / flag / stat / terrain, with its source line>
- Placement or domain check (summons): <unit ident>, MovementType <from Units.txt>, tile allowed? yes/no/unknown
- Failure case: <what the player sees and what stays unchanged>
- SLIC branch: mom_spellbook_cast.slc:<line> (or "none found")
- Builtins used: <names> — in installed exe? yes/no/unknown
- Status: Matches | Gap: <one line> | Open: <question>
- Evidence: <file:line the claims rest on>
```

### Grounding rules for the agents

- Read-only. They write only their one output file.
- Sources, in order: `momjr_csv/spells.csv` row, `scen0000/default/gamedata/mom_spellbook_cast.slc` branch (find by `// <name> (` comment), `scen0000/default/gamedata/Units.txt` for unit movement, the installed exe `ctp2_program/ctp/ctp2.exe` for builtins (`grep -a -c <name>`).
- Never invent a requirement, a unit or a line number. A claim without a source line is `Open`.
- `Status: Matches` only when the SLIC branch demonstrably does what the record says, including its failure case. A branch that charges mana before creating or changing anything is a `Gap`.
- State defects plainly. No softening clause after a `Gap`.

## Layer 3 — roll-up (me, after Layer 2)

- Count `Matches`, `Gap`, `Open` per sphere and per shared use case.
- Open a task per `Gap`, ordered by how many spells share the cause.
- Promote shared use cases from `Draft` to `Reviewed` only after the operator reads them.

## Acceptance

- 214 records exist, one per `spells.csv` row, no duplicates, none missing.
- Every record has all twelve fields; every `Matches` cites a line.
- A summons record names its unit's `MovementType`.
- The roll-up lists every `Gap` with its file and line.

## Known gaps already measured (not yet recorded per spell)

- Nagas (`SPELL_NAGAS`): unit `UNIT_MERFOLK` is sea-only; fixed by water-tile placement in commit `c0fabf0` (local, unpushed).
- Regeneration emits builtins the installed exe lacks: `GetUnitHPMaxMod`, `CityHasUserFlag`, `SetCityUserFlag`, `ClearCityUserFlag`, `SetGlobalRadar`; and the unit field `Forester`.

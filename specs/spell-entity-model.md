<!-- Spec: no governing REQ found for this file itself. Basis: operator instruction 2026-12-10 ("a system use case ties back to requirement ties back to entity model"). Task: this session. Sources: momjr_csv/spells.csv header, scen0000/default/gamedata/mom_spellbook_cast.slc, Units.txt, mom_func.slc. -->
# Spell system — entity model

Status: **Draft**. Every attribute below was read from a named source. Anything not yet read is marked `[unknown]`.

Chain this file anchors: **system use case (SUC) -> requirement (spell-effects-implementation.md bullet) -> entity (this file)**.

```mermaid
erDiagram
    SPHERE ||--o{ SPELL : "contains"
    SPELL }o--o| UNIT_TYPE : "summons (effect_kind=summon)"
    PLAYER ||--|| MANA_POOL : "owns"
    PLAYER ||--o{ CITY : "owns"
    PLAYER ||--o{ UNIT : "owns"
    UNIT_TYPE ||--o{ UNIT : "instance of"
    UNIT_TYPE ||--|{ MOVEMENT_TYPE : "may move on"
    CITY ||--|| TILE : "stands on"
    TILE }o--|| TERRAIN : "has"
    MOVEMENT_TYPE }o--o{ TERRAIN : "allowed on"
    PLAYER ||--o{ SUMMON_LEDGER_SLOT : "tracks (slots 1..5 x 32)"
    SUMMON_LEDGER_SLOT }o--o| UNIT : "records"
    SPELL ||--o{ ENCHANTMENT_STATE : "creates (enchant kinds)"
    ENCHANTMENT_STATE }o--o| UNIT : "flags"
    ENCHANTMENT_STATE }o--o| CITY : "flags"
    ENCHANTMENT_STATE }o--|| PLAYER : "owner state"
    SPELL ||--o{ MESSAGE : "reports through"
```

| Entity | Attributes (source) | Notes |
|---|---|---|
| SPELL | ident, name, sphere, rarity, type, target, overland_cost, combat_cost, upkeep, research_cost, effect_kind, description, keywords, effects_text (`momjr_csv/spells.csv` header) | 214 rows. `effect_kind` in {summon, unit_enchant, instant_damage, global_enchant, city_enchant, dispel, flavour}. |
| SPHERE | life, nature, sorcery, chaos, death, arcane | arcane has 14 spells, others 40. |
| PLAYER | index p, cities (count) (`mom_func.slc:366`) | `player[0]` is the handler's own player. `player[1]` is out of bounds (`mom_func.slc:361`). |
| MANA_POOL | `MomMagicCur[p]` (`mom_spellbook_cast.slc`) | Spent with `MomMagicCur[p] = MomMagicCur[p] - cost`. Upkeep paid at owner BeginTurn. |
| CITY | location, owner, index (`GetCityByIndex(p, i, city)`, `CityIsValid`) | City 0 is the capital. Runtime user flags exist only in newer engines `[unknown for installed exe]`. |
| TILE | location, units present (`GetUnitsAtLocation`), neighbour (`GetNeighbor(loc, d, out)`, d = 0..7) | `GetNeighbor` returns 0 at a map edge and leaves its out-arg unwritten (`mom_func.slc:379`). |
| TERRAIN | water or land (`IsWater(loc)`), type id (`TerrainType(loc)`) | `IsWater` and `TerrainType` exist in the installed exe. |
| UNIT_TYPE | ident `UNIT_*`, MovementType lines, HP, attack, defense (`scen0000/default/gamedata/Units.txt`) | `UNIT_MERFOLK` allows `Sea` and `ShallowWater` only (`Units.txt:2512`). |
| MOVEMENT_TYPE | Land, Mountain, Sea, ShallowWater, Air, ... (`Units.txt`) | Rule: a unit can be created only on a tile whose terrain its MovementType allows. |
| UNIT | type, owner, location, HP (`CreateUnit(p, UnitDB(UNIT_X), loc, flag[, out])`) | The 5-arg form returns the handle; it is the only way to tell a summon from a built unit (`mom_func.slc:396`). |
| SUMMON_LEDGER_SLOT | `MomSummonRung[(p-1)*32 + s]`, p in 1..5, s in 0..31 (`mom_func.slc:404`) | 0 = free. No free slot: unit is created, nothing ledgered. |
| ENCHANTMENT_STATE | owner-active flag, per-unit runtime flag, per-city flag, expiry rule | Runtime-only flags are lost on save/reload (requirement, spell-effects-implementation.md ~line 83). `[unknown]` which are persisted. |
| MESSAGE | `messagebox` ids such as `MomSpellCast`, `MomNotEnoughMana` (`mom_spellbook_cast.slc:1790`), `MomNoTargetInRange` (`:1803`), `MomSpellUnavailable` | `MomSpellUnavailable` is not defined in the restored scenario (0 matches). |

## Open questions

- OQ-1: Which runtime flags are persisted across save/reload? Source: `spell-effects-implementation.md` says some are lost; the full list is not extracted.
- OQ-2: Which SLIC builtins does the installed `ctp2.exe` lack for city flags and HP modifiers? Measured so far: `GetUnitHPMaxMod`, `CityHasUserFlag`, `SetCityUserFlag`, `ClearCityUserFlag`, `SetGlobalRadar` absent.
- OQ-3: `MomSpellUnavailable` is referenced by the generator's output but absent from the restored scenario. Which spells need it?

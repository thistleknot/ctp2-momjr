# Fae natural-land movement

Spec for: fae creatures move through traversable natural land at a fixed cost, with no road discount.
Source of truth for roster: `momjr_csv/units.csv`. Generated output: `scen0000/default/gamedata/Units.txt` (emitted from `move_bonus` by the generator, see the generator's R11/R12).

## Definitions

- **Fae:** a unit whose `unit_traits` or `description` marks it as pointed-eared, a child of the forest, or a forest creature, under the user rule: centaurs, elves, orcs, trolls, ogres, pointed-eared creatures, forest children, minotaurs.
- **Natural land:** any traversable land terrain, road or non-road.
- **Fixed cost:** a unit with `MoveBonus 100` pays 100 movement points to enter a land tile, regardless of terrain or road.

## Roster

Included (13): Alorra, Centaurs, Centaur Bowman, Elven Archers, Drow, Goblin, Orc, Ogre, Troll, War Troll, Minotaur Warrior, Minotaur Crossbow, Treant.

Excluded:
- Warbears: not fae under the user rule. Forester scout, not pointed-eared.
- War Mammoth: a siege unit from the Troll race, not fae.
- Guardian Spirit: a Life spirit, not fae. Keeps its existing `MoveBonus 100` as a deliberate buff. Ocean-shelf crossing like coracles is a separate, unbuilt feature.
- Sprites: Air-domain Forester.
- Dwarf Warrior, Dwarf Crossbow, Dwarf Runesmith: dwarves are explicitly excluded.
- All other units: not fae.

## Requirements

1. Each included unit MUST have `move_bonus=100` in `units.csv`, and the generator MUST emit `MoveBonus 100` in its `Units.txt` block.
2. Each excluded unit MUST NOT be granted fae movement by this spec. Units that already carry `MoveBonus 100` for other reasons are unchanged here.
3. A unit with `MoveBonus` MUST pay 100 movement points on a land tile, including roads. The engine checks the `MoveBonus` branch before road and terrain cost in `UnitData::IsMovePointsEnough`.
4. Ordinary human units MUST keep their existing terrain and road costs.
5. Water access MUST remain governed by each unit's movement type.

## Evidence (observed)

- `units.csv`: Ogre, Minotaur Warrior, Minotaur Crossbow had blank `move_bonus` before this change and now carry `100`.
- Generated `Units.txt`: `UNIT_OGRE`, `UNIT_MINOTAUR_WARRIOR`, `UNIT_MINOTAUR_CROSSBOW` each contain `MoveBonus 100`.
- Engine: `ctp2_code/gs/gameobj/UnitData.cpp`, `UnitData::IsMovePointsEnough`, `else if(rec->GetMoveBonus(fixMoveCosts))` precedes `g_theWorld->GetMoveCost(pos)`.

## Not yet verified

- Runtime movement in-game or headless. No engine build or game launch has been run for this spec.
- Engine base branch and upstream prerequisites.

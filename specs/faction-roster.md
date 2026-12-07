# Faction Roster Spec

Status: ACTIVE
Created: 2026-08-07
Disposition: Built and audited; in-game verification pending

## Summary

Each sphere gets a full roster of thematic units that define its faction identity.
The roster is tiered by advance prerequisite (early → mid → late game).
Neutral units serve as shared infrastructure available to any tribe.

## Current rule — natural-terrain movement and Sprite identity (2026-11-03)

The reviewed land roster is Alorra, Elven Archers, Drow, Goblin, Orc, Troll,
War Troll, War Mammoth, Centaurs, Centaur Bowman, Treant, and Warbears. This
covers the operator's elves, Goblins, Orcs, Trolls, centaurs, and forest
creatures; Drow follow the pointed-ear rule. War Mammoth follows its Troll
race, and Warbears/Treant have direct forest identity evidence. Pegasus already
uses Air movement. The earlier 12-land-unit roster is superseded for spell
identity by the separate Sprite disposition below: `spells.csv` explicitly
gives Sprites both Flying and Forester, so it needs a distinct summon record.
Do not extend the roster to other Nature/wild units without direct race or
habitat evidence.

Each roster unit uses `move_bonus=100`, giving it a fixed standard tile cost
on every traversable land tile, including roads; roads therefore provide no
movement reduction to these units. Other units retain terrain- and road-based
costs. This scalar also normalizes ordinary plains, city, and river costs for
the roster, as well as the requested forest, mountain, hill, swamp, and desert
costs. Water access remains governed by movement type, not `move_bonus`. Guardian Spirit is a separate incorporeal case: it keeps Land+Mountain movement, gets a fixed 100-point cost across traversable land, and receives no road discount. It does not receive Sea or ShallowWater movement; current movement masks cannot express continental-shelf-only access.

| Requirement | Contract |
|---|---|
| R1 | When a MoM unit row has `move_bonus=100`, the system shall emit `MoveBonus 100` in that unit's `Units.txt` block. |
| R2 | When a MoM unit row omits `move_bonus`, the system shall remove legacy `MoveBonus 100` from that unit's block. |
| R3 | When a reviewed natural-terrain unit or Guardian Spirit moves over any traversable land tile, the system shall charge 100 movement points regardless of terrain or road improvement. |
| R4 | When a non-roster human unit moves, the system shall retain terrain-dependent movement costs. |
| R5 | When a non-roster human unit moves over a road, the system shall apply the normal road movement reduction. |
| R6 | The 12 reviewed land units and Guardian Spirit shall each have `move_bonus=100` in `units.csv`; Pegasus and other non-roster units shall not gain it from these rules. |
| R7 | When an army mixes a reviewed unit with a non-roster unit, movement shall follow the engine's all-members eligibility rule; the fixed-cost bonus is not guaranteed for mixed armies. |
| R8 | Guardian Spirit shall retain Land+Mountain movement types and shall not gain Sea or ShallowWater movement from its incorporeal terrain-cost rule. |

The unit roster CSV is the source of truth; the generator owns the corresponding
field in `Units.txt`. The engine applies `MoveBonus` only when every army member
has a move bonus, so mixed armies retain ordinary tile costs and require an
in-game confirmation after the build.

## Current rule — Sprites (R132)

Sprites are a distinct Nature summon, not Guardian Spirits. The source spell
records four figures, Flying, Forester, and four ranged attacks; CTP2's single
unit record cannot preserve the source figure count or repeated ranged attacks.
The mod must preserve the high-impact identity and travel roles with a separate
Air-domain unit carrying Forester, and disclose the combat aggregation limits.
Air movement gives Sprites no road discount. Their Forester trait still guides
other current army members through Forest at 100 movement points per tile.
Use the existing Air Elemental icon and sprite only as a visible placeholder;
record that mismatch for Sweep F. The source's four figures and repeated
ranged attacks are not mechanically reproduced. Keep Sprites unavailable from
city production and AI build lists; the spell creates the unit and registers
its summon upkeep.

| Requirement | Contract |
|---|---|
| R9 | When the Sprites spell succeeds, it shall create `UNIT_SPRITES`, a distinct Nature Air unit with Forester, rather than `UNIT_GUARDIAN_SPIRIT`. |
| R10 | `UNIT_SPRITES` shall use two overland moves and retain the source Flying and Forester travel roles; it shall not receive a land `MoveBonus` or road discount. |
| R11 | The generated Great Library and cast message shall disclose that the four source figures and repeated ranged attacks are not mechanically reproduced, and that Air Elemental art is temporary proxy art. |
| R12 | `UNIT_SPRITES` shall be spell-only, enter the shared summon-upkeep ledger only after successful creation, and appear in neither city-build nor AI unit-build lists. |
| R13 | `UNIT_SPRITES` shall keep its own `ICON_UNIT_SPRITES` Great Library link while that icon record points to the existing Air Elemental icon image. |

## Current rule — source-backed Forester carriers (2026-12-07)

Alorra, Elven Archers, Warbears, and Sprites carry Forester. The offline MoM
Forester roster names Alorra, Longbowmen, War Bears, and Sprites. Elven Archers
represent the High Elf Longbowmen in this roster. Centaurs retain their separate
natural-terrain movement rule. Unicorns have tactical Teleporting in the source,
and Stag Beetle has no current unit record.

| Requirement | Contract |
|---|---|
| R14 | The generator shall emit `Forester` in Alorra's and Elven Archers' unit records. |
| R15 | When a current army contains a Forester, the system shall charge eligible members 100 movement points to enter forest. |
| R16 | When Path Finding applies, the system shall charge its 50-point forest entry cost. |
| R17 | When the Great Library describes Alorra or Elven Archers, it shall identify their forest guidance. |

R121 added `Floating Island` as an 83rd live unit record, preserving the Airship record. R132 adds Sprites as the 84th. Floating Island is a spell-only, noncombat Air transport with capacity for eight small/medium/large land units. It currently reuses Airship icon/sprite and fighter sound identifiers. Its icon/sprite mismatch remains open for dedicated art; audition the inherited sounds under Sweep F.

`unit_factions.csv` is a review catalog, not the runtime gate authority. Its live
unit rows mirror each `units.csv` sphere and current prerequisite exactly; keep
IDs unique and omit placeholders that are absent from the live unit roster.

## Current State (before this change)

- Life: 7 units (mostly summon-tier angels/guardians, lacks buildable infantry)
- Nature: 14 units (strong, well-rounded)
- Sorcery: 7 units (lacks early/mid options)
- Death: 11 units (strong undead roster)
- Chaos: 9 units (missing conventional infantry)
- Neutral: 26 units (7 are B# placeholders to remove)

## Target Roster

### Life — Holy Order (target: 11 units)
| Unit | Role | Stats (a/d/h/f) | Move | Prereq | NEW? |
|------|------|-----------------|------|--------|------|
| Guardian Spirit | Light tank | 1a/5d/3h/1f | 2 | Inv | existing |
| Paladins | Elite melee | 6a/2d/2h/1f | 2 | Ldr | existing |
| Unicorn | Fast cavalry | 3a/6d/2h/1f | 3 | Lab | existing |
| Pegasus | Flyer | 5a/2d/2h/2f | 5 | Las | existing |
| Archangel | Ultimate | 12a/12d/2h/2f | 4 | Mag | existing |
| Priest | Healer/support | 2a/3d/2h/1f | 1 | Gen | NEW |
| Crusader | Heavy infantry | 4a/4d/2h/1f | 1 | Inv | NEW |
| Templar | Elite infantry | 6a/5d/3h/1f | 1 | Lab | NEW |
| (Ariel) | Hero late | — | — | Too | existing CantBuild |
| (Serena) | Hero early | — | — | Inv | existing CantBuild |

### Nature — Fey Court (target: 15 units)
| Unit | Role | Stats | Move | Prereq | NEW? |
|------|------|-------|------|--------|------|
| Warbears | Early melee | 3a/3d/2h/1f | 1 | Plu | existing |
| Centaurs | Fast cavalry | 2a/1d/1h/1f | 2 | Env | existing |
| Elven Archers | Ranged | 3a/1d/1h/1f | 1 | Cor | existing |
| Cockatrice | Flying pest | 6a/1d/1h/3f | 2 | PT | existing |
| Griffin | Fast flyer | 4a/4d/2h/1f | 4 | X4 | existing |
| War Troll | Heavy | 7a/5d/3h/1f | 1 | Tac | existing |
| War Mammoth | Siege | 10a/5d/3h/1f | 2 | Exp | existing |
| Behemoth | Ultimate | 5a/4d/4h/1f | 1 | Rad | existing |
| Great Wyrm | Ultimate | 15a/9d/6h/2f | 2 | Ref | existing |
| Merfolk | Naval | 4a/3d/2h/1f | 4 | U3 | existing |
| Wyvern | Flyer | 8a/4d/2h/2f | 3 | Che | existing |
| Treant | Slow defender | 3a/8d/4h/1f | 1 | Plu | NEW |
| Druid | Caster/support | 3a/3d/2h/1f | 1 | PT | NEW |
| (Freya) | Hero early | — | — | Plu | existing CantBuild |
| (Alorra) | Hero late | — | — | Rec | existing CantBuild |

### Sorcery — Arcane Enclave (target: 11 units)
| Unit | Role | Stats | Move | Prereq | NEW? |
|------|------|-------|------|--------|------|
| Phantom Warriors | Illusion infantry | 3a/1d/1h/2f | 2 | The | existing |
| Mage | Caster | 3a/1d/1h/1f | 1 | X6 | existing |
| Warlock | Elite caster | 12a/2d/2h/2f | 2 | AFl | existing |
| Storm Giant | Heavy | 8a/4d/2h/1f | 2 | NP | existing |
| Air Elemental | Fast flyer | 6a/3d/1h/1f | 8 | X2 | existing |
| Storm Drake | Ultimate flyer | 12a/6d/3h/2f | 5 | Pla | existing |
| Apprentice | Early caster | 2a/1d/1h/1f | 1 | Hor | NEW |
| Crystal Golem | Tank | 4a/6d/3h/1f | 1 | X2 | NEW |
| Djinn | Elite summon | 8a/5d/2h/2f | 3 | Phy | NEW |
| (Jafar) | Hero | — | — | The | existing CantBuild |

### Death — Necropolis (target: 13 units)
| Unit | Role | Stats | Move | Prereq | NEW? |
|------|------|-------|------|--------|------|
| Skeletons | Cheap fodder | 1a/2d/1h/1f | 1 | Rfg | existing |
| Zombies | Slow tank | 2a/2d/2h/1f | 1 | Rfg | existing |
| Wraith | Fast assassin | 4a/3d/2h/1f | 2 | Rob | existing |
| Minion | Weak summon | 0a/0d/1h/1f | 2 | Wri | existing |
| Demon | Flyer | 4a/5d/2h/1f | 2 | SFl | existing |
| Undead Dragon | Air power | 12a/6d/4h/2f | 3 | Sth | existing |
| Dracolich | Elite flyer | 14a/7d/4h/2f | 3 | Sth | existing |
| Death Knight | Elite cavalry | 8a/6d/3h/1f | 2 | Mys | existing |
| Lich | Caster supreme | 6a/8d/3h/2f | 1 | SE | existing |
| Vampire | Life drain | 5a/4d/2h/2f | 2 | Rob | NEW |
| Bone Golem | Construct tank | 4a/7d/4h/1f | 1 | SFl | NEW |
| (Rjak) | Hero early | — | — | Rfg | existing CantBuild |
| (Malleus) | Hero late | — | — | SE | existing CantBuild |

### Chaos — Underworld Horde (target: 13 units)
| Unit | Role | Stats | Move | Prereq | NEW? |
|------|------|-------|------|--------|------|
| Hell Hounds | Fast early | 4a/2d/1h/1f | 1 | MP | existing |
| Minotaur | Melee | 1a/2d/2h/1f | 1 | War | existing |
| Gargoyle | Flyer | 2a/4d/2h/1f | 2 | Med | existing |
| Salamander | Fire melee | 10a/3d/2h/1f | 2 | X5 | existing |
| Efreet | Elite fire | 7a/3d/2h/2f | 1 | Met | existing |
| Hydra | Ultimate | 12a/3d/3h/2f | 1 | Mob | existing |
| Infernal Device | Siege | 99a/0d/1h/1f | 10 | NF | existing |
| Goblin | Cheap swarm | 1a/1d/1h/1f | 2 | MP | NEW |
| Orc | Solid infantry | 3a/2d/2h/1f | 1 | MP | NEW |
| Ogre | Heavy hitter | 6a/3d/3h/2f | 1 | Med | NEW |
| Troll | Regenerating | 5a/4d/3h/1f | 1 | Met | NEW |
| Drow | Fast elite | 4a/3d/2h/2f | 2 | Min | NEW |
| (Tauron) | Hero early | — | — | MP | existing CantBuild |
| (Warrax) | Hero late | — | — | Min | existing CantBuild |

### Neutral — Shared (cleanup B# placeholders)
Remove: B3, B4, B5, B6, B7, B8, B9 (7 placeholder units with no prereq and identical stats)
Keep: Peasants, Spearmen, Swordsmen, Knights, Iron Golem, Catapult, Steam Cannon,
      Galley, Warship, Airship, Caravan, Settler, Lamp, War Mage, Arch Mage,
      Dwarf Warrior, Dwarf Crossbow, Dwarf Runesmith

## New Units Summary (15 total)

| Sphere | Units to Add |
|--------|-------------|
| Life | Priest, Crusader, Templar |
| Nature | Treant, Druid |
| Sorcery | Apprentice, Crystal Golem, Djinn |
| Death | Vampire, Bone Golem |
| Chaos | Goblin, Orc, Ogre, Troll, Drow |

## Proxy Sprites

All new units use existing sprites until proper art is extracted from
H:\games\civ2\HoMM2Mod1.1\Units.gif or commissioned:

| New Unit | Proxy Sprite |
|----------|-------------|
| Priest | SPRITE_GUARDIAN_SPIRIT |
| Crusader | SPRITE_KNIGHTS |
| Templar | SPRITE_PALADINS |
| Treant | SPRITE_WAR_MAMMOTH |
| Druid | SPRITE_MAGE |
| Apprentice | SPRITE_PHANTOM_WARRIORS |
| Crystal Golem | SPRITE_IRON_GOLEM |
| Djinn | SPRITE_AIR_ELEMENTAL |
| Vampire | SPRITE_WRAITH |
| Bone Golem | SPRITE_IRON_GOLEM |
| Goblin | SPRITE_MINION |
| Orc | SPRITE_MINOTAUR |
| Ogre | SPRITE_WAR_TROLL |
| Troll | SPRITE_WAR_TROLL |
| Drow | SPRITE_DEMON |

## B# Placeholder Cleanup

The 7 B# units (B3, B4, B5, B6, B7, B8, B9) have prereq "no" which means they're
already hidden from the build queue (the generator masks "no" prereq units). They
will be removed from units.csv entirely to declutter.

## Acceptance Criteria

1. 15 new units in units.csv with correct sphere/prereq/stats
2. 7 B# placeholders removed
3. Generator produces clean Units.txt with all new units
4. Audit PASS (FAIL: 0)
5. All new sphere units appear in correct tribe's build list
6. Terrain gating still works for dwarves
7. Flight test clean (0 SLIC errors)

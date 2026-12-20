# Non-Civ Baddie Towers & Map Lairs

## Overview

Major threats without their own civilizations — such as **Death Knights** (`UNIT_DEATH_KNIGHT`), **Vampires** (`UNIT_VAMPIRE`), **Liches** (`UNIT_LICH`), and **Wraiths** (`UNIT_WRAITH`) — do not build cities or expand like empires. Instead, they anchor in **thematic overland towers and lairs** placed and managed by SLIC, using hijacked terrain/tile-improvement icons from Master of Magic.

## Terrain & Icon Mapping

### Overland Map Lairs (`MAPBACK.LBX`, `20×18` native)

| Asset | Visual | Thematic Role |
|---|---|---|
| `mapback_073_f00` | Round stone tower with circular parapet | **Death Knight / Vampire Tower** |
| `mapback_075_f00` | Fallen stone keep | **Dark Citadel / Undead Bastion** |
| `mapback_069_f00` | Grey arcane spire | **Unclaimed Wizard's Tower / Node** |
| `mapback_070_f00` | Glowing emerald arcane spire | **Claimed / Active Plane Tower** |
| `mapback_074_f00` | Crumbled stone ruins | **Ancient Ruins** |
| `mapback_072_f00` | Pillared shrine | **Ancient / Desecrated Temple** |
| `mapback_071_f00` | Earth mound | **Barrow / Monster Mound** |

### Tactical / Encounter Card Art (`CMBTCITY.LBX`, `35×66` native)

| Asset | Visual | CTP2 Picture TGA |
|---|---|---|
| `cmbtcity_020_f00` | Green overgrown round tower | `ICON_MOM_TOWER_0.tga` |
| `cmbtcity_021_f00` | Overgrown stone ruins | `ICON_MOM_TOWER_1.tga` |
| `cmbtcity_022_f00` | Square crenellated watchtower | `ICON_MOM_TOWER_2.tga` |
| `cmbtcity_023_f00` | Pillared marble temple | `ICON_MOM_TOWER_3.tga` |

## SLIC System Rules

1. **Non-Civ Ownership:** Baddie towers belong to the barbarian/neutral slot (`Player 0`) or are unowned map sites; they never count toward city caps.
2. **Placement:** Placed in wild/unclaimed tiles away from starting capitals (following the `mom_abyss_dungeons.slc` distance and unexplored-region rules).
3. **Garrison & Raid Waves:** Each active tower spawns an initial defender stack matching its theme (e.g., `UNIT_DEATH_KNIGHT` + `UNIT_SKELETONS` at `073_f00`, `UNIT_VAMPIRE` + `UNIT_WRAITH` at `075_f00`) and periodically emits local patrols in Age 2+.
4. **Clearing ("Rattle the Tower"):** Approaching or defeating the garrison resolves the encounter — awarding mana, gold, artifacts (`mom_artifacts.slc`), or spellbooks, and either neutralizing the tower or converting it into a claimed node.

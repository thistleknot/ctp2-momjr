# ctp2-momjr — Master of Magic Total Conversion for Call to Power 2

**v7.1.0** — A Call to Power 2 (Apolyton Edition) total conversion of the classic **Master of Magic** (`MoMJR`), featuring 5 arcane spheres, 135 spells, 44 heroes, Dual Maps (Arcanus & Myrror/Abyss), reactive combat items, strategic resource forging, and custom-generated fantasy art.

> **New Players:** Read the **[Quickstart & Player's Guide](QUICKSTART.md)** for installation (`mom.zip`), Apolyton Edition engine requirements, UI orientation (`j` Spellbook, `v` Dual Maps, City Build Queue, Great Library), and a full Age 1–5+ campaign walkthrough.

![Arcanus gameplay with terrain tiles, city sprites, strategic goods, and fantasy units](docs/img/arcanus_gameplay_wave2.jpg)

### UI & 200-Turn Gameplay Previews
| Magic Status & Spellbook (`j` key or radial Spellbook icon) | 200-Turn Death Campaign (`Duskwall`, Mana Crystal & World Omen) | 200-Turn Life Campaign (`Eudoria`, Rivers & Forests) |
|---|---|---|
| ![Magic Status Spellbook UI](docs/img/magic_status_spellbook.jpg) | ![200-Turn Death Campaign](docs/img/sim_death_200t.png) | ![200-Turn Life Campaign](docs/img/sim_life_200t.png) |

---

## Key Features

- **5 Arcane Spheres (`Life`, `Nature`, `Sorcery`, `Death`, `Chaos`):** Each sphere has its own research ladder, summonable creature roster, city blessings, and `135` spells castable from the in-game **`j`** Magic Menu (`MagicMenu`).
- **Mana Economy & Upkeep:** Fixed `200`-mana base pool (`250` with a discovered `Lamp`), mana income from cities and mana nodes, and per-turn summon upkeep with AI magic support (`MomAiMagicTick`).
- **Dual Maps & Abyss Campaign (`mom_abyss_*.slc`):** 5-stage Abyssal portal progression, 4 Abyss wardens (2 Lich + 2 Vampire), dungeon encounters, Dark Queen boss victory, and hero win progression.
- **Reactive Items & Vessels (`mom_items.slc`):** Potions & Scrolls auto-trigger in combat when stacked with an army (`Potion of Healing` only below 50% HP), Wands fire 3 charges across battles, and `Ring of Might` grants a persistent `+3/+3` aura while carried.
- **44 Heroes & 131 Shipped Units:** Summonable sphere/neutral heroes (`CantBuild`) and rank-cast unit stats (`MaxHP` `10`–`100`).

---

## Art & Spritesheets

Every icon and tileset shown to players is compiled from `Scenarios/mom/scen0000/` and audited by `python tools/dimension_sheets.py`:

| Part | Shown to players | Mod's own art | Stock game art | Missing | Hidden (not drawn) |
|---|---:|---:|---:|---:|---:|
| Units | 131 | 131 | 0 | 0 | 2 |
| Advances | 85 | 85 | 0 | 0 | 60 |
| Buildings | 21 | 21 | 0 | 0 | 0 |
| Wonders | 23 | 23 | 0 | 0 | 0 |
| Governments | 4 | 4 | 0 | 0 | 0 |
| Terrain | 23 | 0 | 23 | 0 | 3 |
| Tile improvements | 23 | 0 | 23 | 0 | 2 |
| Arcanus tileset | 25 | 13 | 12 | 0 | 0 |
| Abyss tileset | 26 | 26 | 0 | 0 | 0 |

### Units
![All 131 unit icons](docs/img/sheets/units.png)

### Advances
![All 85 advance icons](docs/img/sheets/advances.png)

### Buildings
![All 21 building icons](docs/img/sheets/buildings.png)

### Wonders
![All 23 wonder icons](docs/img/sheets/wonders.png)

### Governments
![All 4 government icons](docs/img/sheets/governments.png)

### Terrain & Tile Improvements
![All 23 terrain icons](docs/img/sheets/terrain.png)
![All 23 tile improvement icons](docs/img/sheets/tile_improvements.png)

### Arcanus & Abyss Tilesets
![Arcanus tileset](docs/img/sheets/arcanus_tileset.png)
![Abyss tileset](docs/img/sheets/abyss_tileset.png)

---

## Installation & How to Play

1. **Engine Binary:** Install the custom CTP2 Apolyton aggregate build (`ctp2.exe`, tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471)) into `ctp2_program/ctp/` for Dual Maps, the `j` Magic Menu, and Wave 9 SLIC builtins.
2. **Scenario Pack:** Unzip `mom.zip` into your CTP2 `Scenarios/` directory (so `Scenarios/mom/packlist.txt` and `Scenarios/mom/scen0000/` are in place).
3. **Launch:** Run `ctp2.exe` -> **New Game** -> **Scenario** -> **The Masters of Magic Mod**, pick your sphere tribe, and press **`j`** in-game for the Magic Menu.

---

## Control Plane & Build Commands

The scenario is data-driven from `Scenarios/mom/momjr_csv/` and `Scenarios/mom/mom_dimension_inventory.xlsx` via `tools/ctp2_generator.py`:

```powershell
# Rebuild scenario files from CSV/policy, validate all gates, and sync Excel
C:\Users\user\py310\Scripts\python.exe tools\ctpedit.py mom-build
C:\Users\user\py310\Scripts\python.exe tools\ctpedit.py sync-check
C:\Users\user\py310\Scripts\python.exe tools\ctpedit.py excel-sync

# Regenerate README spritesheets and package mom.zip
C:\Users\user\py310\Scripts\python.exe tools\dimension_sheets.py
C:\Users\user\py310\Scripts\python.exe tools\build_mod_zip.py --repo Scenarios\mom --out Scenarios\mom\mom.zip
```

See `CHANGELOG.md` for release history, `specs/` for system specifications, and `docs/` for the MkDocs player guide (`mkdocs serve` inside `Scenarios/mom`).

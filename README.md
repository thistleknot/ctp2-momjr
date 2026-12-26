# ctp2-momjr — Master of Magic Total Conversion for Call to Power 2

**v8.0.0** — A Call to Power 2 (Apolyton Edition) total conversion of the classic **Master of Magic** (`MoMJR`), featuring 5 arcane spheres, 135 spells, 44 heroes, Dual Maps (Arcanus & Myrror/Abyss), 15 Major Arcana Tarot cards, 3-choice Underdark Dungeons, universal Potions, Sphere Scrolls & Wands, 5 Wonder-forged Combinatorial Highlander Rings, and 100% custom-generated fantasy art.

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
- **Dual Maps & 3-Choice Underdark Dungeons (`mom_abyss_*.slc`):** 5-stage Abyssal portal progression, 4 Abyss wardens (2 Lich + 2 Vampire), interactive 3-choice Underdark Dungeons (`Breach & Fight`, `Search for Treasure`, `Scout & Bypass`), Expedition Torches, Dark Queen boss victory, and hero win progression.
- **15 Major Arcana Tarot Cards & Dark Queen Overlord Threat Deck (`mom_events.slc`):** 5-slot Major Arcana Tarot hand with custom card art (`'j'` -> `Fate Cards`) paired against a Dark Queen Overlord Threat deck (Wandering Monster, Shadow Ambush, Mana Drain) counterable by *The Hierophant* Astral Ward.
- **Universal Potions, Sphere Scrolls & Sphere Wands (`mom_items.slc`):** 6 color-coded universal Potions accessible via `'j'` -> `Potions` (`Healing`, `Iron Skin`, `Mana Surge`, `Acid`, `Speed`, `Strength`), plus **25 Sphere Scrolls** (`5`/Sphere) and **15 Sphere Wands** (`3`/Sphere) with upfront Mana build costs and reactive combat triggers.
- **5 Wonder-Forged Combinatorial Highlander Artifact Rings (`mom_items.slc`, `mom_artifacts.slc`, `mom_abyss_queen.slc`):** 5 unique Sphere Artifact Rings (`'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings`) forged via iconic Wonders with **3 iso-budget Age Curves (`2-3-1` Mid-Peak / `3-2-1` Front-Loaded / `1-2-3` Late-Scaler)**, an integer **Box-Cox ($\lambda = 0.25$) relative power budget** driven by world/player Wonders built, Age, relative research standing, and Mana pool, 525 unique budgeted combinatorial rolls (`+1/+2/+3` Stat Archetype + 15 Sphere Prefixes + 7 non-duplicating Mythic Suffixes), **10 two-color Venn-diagram overlap cascades**, **Triad Resonance** peak lock (`>= 3` Rings), and the **5-Ring Dark Queen Shatter** endgame victory.
- **Desert Rewards — Mana Stones, Buried Lamps & Genies (`goods.txt`, `mom_artifacts.slc`, `mom_events.slc`, `mom_magic.slc`):** Sand Dunes (`DESERT`) and Desert Hills (`BROWN_HILL`) now hold **Mana Stones** (`+6` bonus Mana/turn on top of the `+5` Mana Node yield), **4 Desert Relic Shrines** (`Claim Buried Lamp` / `Bind Desert Genie` / `Harvest Mana Stone`), ambient desert exploration finds (`12`-turn cooldown), `35%` desert goody-hut Lamp chance (`2%` elsewhere), `Djinn` + `Efreet` Lamp drops, and Veteran promotion for desert-trained Genies.
- **Abyss Strategic Resources & SLIC Mapping (`wldgen.cpp`, `mom_turns.slc`, `mom_events.slc`):** Plane 1 (**Abyss**) now upgrades/seeds strictly more **Mana Stones** (`>= p0 + 12`), **Mithril Ore** (`>= p0 + 6`), and **Adamantium** (`>= p0 + 6`) than Arcanus (zero impact on Plane 0 or vanilla single-plane games), while SLIC forging and upkeep checks cover both `MOUNTAIN` and `BROWN_MOUNTAIN` Mithril/Adamantium records plus `TERRAIN_HILL` Mana Crystal slot `4`.
- **Terrain Visual Polish & Popped Icons:** **75% re-imagined original + 25% feathered transparent overlay** across all variants of **Plains**, **Prairie** (`GRASSLAND`), **Sand Dunes** (`DESERT`), and **SPECIAL2** (`4/4`, `5/5`, `5/5`, `5/5` unique variants) with preserved native CTP2 `0..3` edge-transition markers and regenerated `m_transitions[from][to]` strips so borders blend seamlessly, paired with luminance-lifted/sharpened `UPNI01..23.tga` terrain icons and a cleaned, halo-free sparkly **Djinn** portrait (`ICON_UNIT_DJINN.TGA`).
- **44 Heroes & 172 Shipped Units & Items:** Summonable sphere/neutral heroes (`CantBuild`), rank-cast unit stats (`MaxHP` `10`–`100`), and full custom art across every unit, item, terrain, and tileset.

---

## Art & Spritesheets

Every icon and tileset shown to players is compiled from `Scenarios/mom/scen0000/` and audited by `python tools/dimension_sheets.py`:

| Part | Shown to players | Mod's own art | Stock game art | Missing | Hidden (not drawn) |
|---|---:|---:|---:|---:|---:|
| Units | 172 | 172 | 0 | 0 | 2 |
| Advances | 85 | 85 | 0 | 0 | 60 |
| Buildings | 21 | 21 | 0 | 0 | 0 |
| Wonders | 23 | 23 | 0 | 0 | 0 |
| Governments | 4 | 4 | 0 | 0 | 0 |
| Terrain | 23 | 23 | 0 | 0 | 3 |
| Tile improvements | 23 | 23 | 0 | 0 | 2 |
| Arcanus tileset | 25 | 25 | 0 | 0 | 0 |
| Abyss tileset | 26 | 26 | 0 | 0 | 0 |

### Units
![All 172 unit icons](docs/img/sheets/units.png)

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

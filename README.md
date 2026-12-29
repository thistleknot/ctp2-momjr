# ctp2-momjr — Master of Magic Total Conversion for Call to Power 2

**v9.1.0** — A fan-made Call to Power 2 (Apolyton Edition) fantasy total conversion inspired by classic **Master of Magic** (`MoMJR`), featuring 5 arcane spheres, 138 illustrated spells, 37 illustrated random events, 44 named Heroes & Wizards (`35` summonable Heroes + `9` Sphere Wizards), Dual Maps (Arcanus & mirrored Abyss/Hades with roaming Shades & magma rift vents), 15 illustrated Tarot & Overlord cards, 3-choice Underdark Dungeons, universal Potions, spellcaster-gated Sphere Scrolls & Wands, a **5-Ring Highlander collection endgame** (no single wizard casting *Spell of Mastery*), between-ages geological resource upheavals, complete unique biome tilesets (`gtset555/565.til`, `clones=0`), Aegean/Mediterranean world generation (canonical seed `42017`, Sicily + Strait of Messina), true Ravenloft `SwapTileRegionPlanes` with creeping blight, and 100% custom-generated fantasy art.

> **New Players:** Read the **[Quickstart & Player's Guide](QUICKSTART.md)** for installation (`mom.zip`), Apolyton Edition engine requirements, UI orientation (`j` Spellbook, `v` Dual Maps, City Build Queue, Great Library), and a full Age 1–5+ campaign walkthrough.

![Arcanus gameplay with radial Spellbook button, verdant Grassland/Plains overlays, rivers, and fantasy units](docs/img/arcanus_gameplay_v8.png)

### Live Gameplay Examples (`v9.1.0`)
| Arcanus Empire View (Mana Crystal & Radial Spellbook) | Magic Status Hub (`j` key — Live Mana & Artifacts) | Coastal Floating Island, Wetlands & Relics |
|---|---|---|
| ![Arcanus Empire View with Sorcery cities, Mana Crystal, and standalone Spellbook button](docs/img/gameplay_arcanus_spellbook_hud.jpg) | ![Magic Status Hub showing Mana 200/200, Net 34/t, Rung 1/5, Scrolls 1/5](docs/img/gameplay_magic_status_hub.jpg) | ![Floating island, wetlands, wildlife, relic shrine, and armies on Arcanus](docs/img/gameplay_floating_island.jpg) |

### UI & Spellbook Previews
| Magic Status Hub (`j` key or radial Spellbook icon) | Spellbook (`Cast a Working` — Rarity Picker) | Sphere Summoning (`Summon Creature`) |
|---|---|---|
| ![Magic Status Hub UI](docs/img/magic_status_v8.png) | ![Spellbook Cast a Working Rarity Picker](docs/img/spellbook_casting_v8.png) | ![Sorcery Summons Rung 1 UI](docs/img/summon_creature_v8.png) |

---

## Key Features

- **5 Arcane Spheres (`Life`, `Nature`, `Sorcery`, `Death`, `Chaos`):** Each sphere has its own research ladder, summonable creature roster, city blessings, and **`138` spells** (`31` Life, `32` Nature, `26` Sorcery, `23` Death, `26` Chaos) castable from the in-game **`j`** Magic Menu (`MagicMenu` -> `Cast a Working`). *(Adapted from Master of Magic & MtG color-wheel dynamics, `inspirations.md`.)*
- **Mana Economy & Upkeep:** Fixed `200`-mana base pool (`250` with a discovered `Lamp`), mana income from cities and mana nodes, and per-turn summon upkeep with AI magic support (`MomAiMagicTick`). *(Adapted from Master of Magic, `inspirations.md`.)*
- **Dual Maps & 3-Choice Underdark Dungeons (`mom_abyss_*.slc`):** 5-stage Abyssal portal progression, 4 Abyss wardens (2 Lich + 2 Vampire), interactive 3-choice Underdark Dungeons (`Breach & Fight`, `Search for Treasure`, `Scout & Bypass`), Expedition Torches, Dark Queen boss victory, and hero win progression. *(Dual planes adapted from Master of Magic; dungeon-delve loop adapted from Mage Knight & Underdark/LotR themes, `inspirations.md`.)*
- **15 Illustrated Tarot & Overlord Cards (`mom_events.slc`):** 5-slot Major Arcana Tarot hand with custom card art (`'j'` -> `Fate Cards`): `10` playable Major Arcana Fate Cards, `3` Dark Queen Overlord Threat cards (*Wandering Monster*, *Shadow Ambush*, *Mana Drain*) counterable by *The Hierophant* Astral Ward, `1` Dungeon Encounter card, and `1` Card Back. *(Adapted from Mage Knight & HoMM event decks, `inspirations.md`.)*
- **Universal Potions, Sphere Scrolls & Sphere Wands (`mom_items.slc`):** 6 color-coded universal Potions accessible via **`'j'` -> `Relics & Items` -> `Items` -> `Potions`** (`Healing`, `Iron Skin`, `Mana Surge`, `Acid`, `Speed`, `Strength`), plus **25 Sphere Scrolls** (`5`/Sphere, parchment scrolls bearing glowing sphere-colored spell-effect symbols) and **15 Sphere Wands** (`3`/Sphere, ornate arcane wands topped with sphere-colored faceted crystal gems shaped to each spell effect) with upfront Mana build costs and reactive combat triggers. *(Original mod design built on classic fantasy/HoMM item slots.)*
- **5 Wonder-Forged Combinatorial Highlander Artifact Rings (`mom_items.slc`, `mom_artifacts.slc`, `mom_abyss_queen.slc`):** 5 unique Sphere Artifact Rings (`'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings`) forged via iconic Wonders with **3 iso-budget Age Curves (`2-3-1` Mid-Peak / `3-2-1` Front-Loaded / `1-2-3` Late-Scaler)**, an integer **Box-Cox ($\lambda = 0.25$) relative power budget** driven by world/player Wonders built, Age, relative research standing, and Mana pool, 525 unique budgeted combinatorial rolls (`+1/+2/+3` Stat Archetype + 15 Sphere Prefixes + 7 non-duplicating Mythic Suffixes), **10 two-color Venn-diagram overlap cascades**, **Triad Resonance** peak lock (`>= 3` Rings), and the **5-Ring Dark Queen Shatter** endgame victory. *(LotR ring lore from `inspirations.md`; Box-Cox budget, Venn cascades, and Ring Codex are original mod creations.)*
- **Desert Rewards — Mana Stones, Buried Lamps & Genies (`goods.txt`, `mom_artifacts.slc`, `mom_events.slc`, `mom_magic.slc`):** Sand Dunes (`DESERT`) and Desert Hills (`BROWN_HILL`) hold **Mana Stones** (`+6` bonus Mana/turn on top of the `+5` Mana Node yield), **4 Desert Relic Shrines** (`Claim Buried Lamp` / `Bind Desert Genie` / `Harvest Mana Stone`), ambient desert exploration finds (`12`-turn cooldown), `35%` desert goody-hut Lamp chance (`2%` elsewhere), `Djinn` + `Efreet` Lamp drops, and Veteran promotion for desert-trained Genies. *(Original mod creation.)*
- **Abyss Strategic Resources & SLIC Mapping (`wldgen.cpp`, `mom_turns.slc`, `mom_events.slc`):** Plane 1 (**Abyss**) upgrades/seeds strictly more **Mana Stones** (`>= p0 + 12`), **Mithril Ore** (`>= p0 + 6`), and **Adamantium** (`>= p0 + 6`) than Arcanus (zero impact on Plane 0 or vanilla single-plane games), while SLIC forging and upkeep checks cover both `MOUNTAIN` and `BROWN_MOUNTAIN` Mithril/Adamantium records plus `TERRAIN_HILL` Mana Crystal slot `4`. *(Original mod & engine creation.)*
- **Terrain Visual Polish & Popped Icons:** **75% re-imagined original + 25% feathered transparent overlay** across **Plains**, **Prairie** (`GRASSLAND`), **Sand Dunes** (`DESERT`), **SPECIAL2**, **Wetlands** (`TERRAIN_SWAMP`, `13` variants), **Jungle** (`10` variants), and **Forest** (`15` variants) with preserved native CTP2 `0..3` edge-transition markers and regenerated `m_transitions[from][to]` strips so borders blend seamlessly, paired with luminance-lifted/sharpened `UPNI01..23.tga` terrain icons, cleaned cutout-halo-free unit art (**Djinn**, **Lamp**, **Apprentice**, **Griffin**, **Salamander**, **Jafar**, **Minion**, **Drow**, **Pegasus**, and Wizard-class units including **Mage** and **War Mage**), custom **Pitch** resource art (`UPGP001L.TGA`, `UPGI01.TGA`, `GG001.SPR`), and restored 4-legged **Centaur Bowman**. *(Original mod art & pipeline.)*
- **UI, AI Balance & Engine Stability (`v8.1.0`–`v8.6.1`):** Standalone radial **`SpellbookButton`** with tooltip/statusbar strings (`tips_str.txt`), Turn-1 `UNIT_PEASANTS` expansion unlock, activated `MomSphereRootGrant` root-advance grants, **`29` non-mortal summonable creatures locked to `CantBuild`** (city queues train mortal armies while Mana summons bring out planar/mythic creatures), **both Sorcery and Chaos** able to summon **`UNIT_DJINN`**, **between-ages geological resource upheavals** (`mom_geology.slc`), **Transylvanian Pact** for Death (while active, superstitious nomadic Barbarian armies without Werewolves have a **25% chance to stand down at each eligible attack or battle check**, ~44% combined if both checks occur independently during the same attack; city capture remains possible; slaying a Barbarian harvests `+15` Mana *Sacrificial Tribute*, capped at Mana max, but triggers *Bad Juju* breaking the truce for `25` turns or permanently after `3` sacrifices), rebalanced AI ranged/offense/defense build weights (`UnitBuildLists.txt`, `strategies.txt`), `tileutils_EncodeTile16` heap-corruption fix, and hardened SLIC event-handle guards. *(Original mod & engine fixes.)*
- **44 Named Heroes & Wizards & 172 Shipped Units & Items:** `35` summonable sphere/neutral Heroes (`CantBuild`) + `9` Sphere Wizards, rank-cast unit stats (`MaxHP` `10`–`100`), and full custom art across every unit, item, terrain, and tileset.

### Feature Origins (`inspirations.md` vs. Original Creations)

| Area | Source |
|---|---|
| 5-Sphere Magic, Enemy Pairs, Mana Economy, Summons, Dual Planes | Adapted from **Master of Magic** & **MtG** (`inspirations.md`) |
| 3-Choice Underdark Dungeons, Fame Milestones, Combined-Arms Morale | Adapted from **Mage Knight** & **LotR/Underdark** (`inspirations.md`) |
| Fate/Tarot Cards, Overlord Threat Deck, Reactive Item Slots | Adapted from **Mage Knight** & **Heroes of Might and Magic** (`inspirations.md`) |
| Box-Cox Highlander Rings & Venn Cascades, Desert Mana Stones/Lamps, Abyss Strategic Resource Enrichment, 75/25 Terrain Overlays, Standalone `SpellbookButton`, 100% Custom Art | **Original creations** for `ctp2-momjr` |

---

## Art & Spritesheets

Every icon and tileset shown to players is compiled from `Scenarios/mom/scen0000/` and audited by `python tools/dimension_sheets.py`:

| Part | Shown to players | Mod's own art | Stock game art | Missing | Hidden (not drawn) |
|---|---:|---:|---:|---:|---:|
| Units | 173 | 173 | 0 | 0 | 2 |
| Advances | 85 | 85 | 0 | 0 | 60 |
| Buildings | 21 | 21 | 0 | 0 | 0 |
| Wonders | 23 | 23 | 0 | 0 | 0 |
| Governments | 4 | 4 | 0 | 0 | 0 |
| Terrain | 23 | 23 | 0 | 0 | 3 |
| Tile improvements | 23 | 23 | 0 | 0 | 2 |
| Arcanus tileset | 25 | 25 | 0 | 0 | 0 |
| Abyss tileset | 26 | 26 | 0 | 0 | 0 |

### Units
![All 173 unit icons](docs/img/sheets/units.png)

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

> **Fantasy tile-improvement display names:** `TILEIMP_ADVANCED_FARMS` renders in-game as **Enchanted Terraces**, `TILEIMP_ADVANCED_MINES` as **Runic Shafts**, and `TILEIMP_RAILROAD` as **Enchanted Road**.

### Arcanus & Abyss Tilesets (Full Normalized & Inpainted `.til`)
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

---

## Trademark & Non-Affiliation Disclaimer

This project is an **unofficial, non-commercial fan mod** for *Call to Power 2*. It is not affiliated with, endorsed by, or sponsored by any rights holder. All third-party game titles, settings, mechanics, and trademarks referenced here or in [`inspirations.md`](inspirations.md) — including *Call to Power 2*, *Master of Magic*, *Magic: The Gathering*, *Mage Knight*, *Heroes of Might and Magic*, and *Dwarf Fortress* — are the property of their respective owners and are cited solely for attribution and inspiration. Historical/regional terms such as *Transylvania* refer to traditional Eastern European folklore rather than any proprietary campaign setting.

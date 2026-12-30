# Masters of Magic Junior (`MoMJR`) — Call to Power 2 Total Conversion

**Masters of Magic Junior (`MoMJR`) `v10.0.4`** is an unofficial fan-made fantasy total conversion for *Call to Power 2: Apolyton Edition*, inspired by classic *Master of Magic*. Found cities across two linked worlds (**Arcanus** and the **Abyss / Hades**), pick one of five wizard spheres, research magic, and summon creatures and heroes. Balance Mana income against summon and magic-item upkeep as Ages darken into the Long Eclipse, forge Hero-bound Artifacts from a 20-card HeroQuest-style deck, and gather all five Wonder-forged Highlander Rings (or slay the Dark Queen and seal the Abyssal Portal) to win — there is no solo *Spell of Mastery* victory.

[Quickstart](QUICKSTART.md) · [Installation](#installation) · [Key Features](#key-features) · [Cut Scenes & Fate Roadmap](docs/cut_scenes.md) · [Art & Spritesheets](#art--spritesheets) · [Changelog](CHANGELOG.md)

---

## Installation

> **Current public status (important):** `mom.zip` contains scenario data **only** — not the game executable. Dual Maps, the `j` Spellbook hotkey, and mirrored Abyss/Aegean map generation require a custom MoM-compatible Apolyton Edition engine binary, whose **public download link is pending (not yet published)**. See [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471) for upstream technical status. Until that binary is published, a fresh public download cannot run all custom-engine features on stock `ctp2.exe`.

**Install order:**
1. **Base game:** Install an owned copy of *Call to Power 2* (original retail/digital edition).
2. **Community patch:** Install *Call to Power 2: Apolyton Edition* ([civctp2/civctp2](https://github.com/civctp2/civctp2)) over the base game.
3. **Custom engine *(pending)*:** Back up `ctp2_program/ctp/ctp2.exe`, then replace it with the MoM-compatible engine binary once publicly released.
4. **Scenario pack:** Download **`mom.zip`** from the [**`v10.0.4` GitHub Release**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v10.0.4) and extract it into your CTP2 `Scenarios/` directory so `Scenarios/mom/packlist.txt` and `Scenarios/mom/scen0000/scenario.txt` exist.
5. **Launch:** Run `ctp2.exe` → **New Game** → **Scenario** → **The Masters of Magic Mod** → **Masters of Magic for CTP2**. Pick a wizard sphere, found your first city, and press **`j`** to confirm **MAGIC STATUS** opens.

**Uninstall:** Restore your backed-up `ctp2.exe` into `ctp2_program/ctp/` and delete `Scenarios/mom/`.

*Always start a new game after updating — CTP2 save files cache compiled SLIC scripts and database definitions.*

### Version & Compatibility Overview

| Build | Tarot Fate Deck | Cut Scenes | Notes |
|---|---|---|---|
| [**`v10.0.0` release zip**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v10.0.0) | **78-card deck** (`MomTarotOrder[78]` + `MomOmenPool[78]` DM rule) | **`5/5` Ring AVIs** (`Life`, `Nature`, `Sorcery`, `Chaos`, `Death`) + `MOM_RUNE_OF_RULERSHIP.avi` | Unified `'j'` `MagicMenu`, Wave 2 Artifacts (`20` HeroQuest cards), `1+2+3=6` Hero feats, `138/138` reachable spells, Dark Queen endgame & trading, Vampire Court, `Control Lycanthrope`, **`176/176` icons** (+`Muse`, `Cyclops`, `Mermaid Sirena`), `60/60` `WATER_BEACH`. |
| [**`v9.2.0` release zip**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v9.2.0) | **78-card deck** (`MomTarotOrder[78]` + `MomOmenPool[78]` DM rule) | `MOM_RUNE_OF_RULERSHIP.avi` Wonder proof | Full 3D animated unit kit (88/88 non-city non-item units), 173/173 RGB555 icons, Hero Trial-by-Fire, GL overhaul. |
| [**`v9.1.0` release zip**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v9.1.0) | 10 Major Arcana | `MOM_RUNE_OF_RULERSHIP.avi` Wonder proof | Previous tagged release ([Changelog](CHANGELOG.md)). |

---

![Arcanus gameplay with radial Spellbook button, verdant Prairie/Plains overlays, rivers, and fantasy units](docs/img/arcanus_gameplay_v8.png)

### Live Gameplay Examples (`v9.2.0`)
| Arcanus Empire View (Mana Crystal & Radial Spellbook) | Magic Status Hub (`j` key — Live Mana & Artifacts) | Coastal Floating Island, Wetlands & Relics |
|---|---|---|
| ![Arcanus Empire View with Sorcery cities, Mana Crystal, and standalone Spellbook button](docs/img/gameplay_arcanus_spellbook_hud.jpg) | ![Magic Status Hub showing Mana 200/200, Net 34/t, Rung 1/5, Scrolls 1/5](docs/img/gameplay_magic_status_hub.jpg) | ![Floating island, wetlands, wildlife, relic shrine, and armies on Arcanus](docs/img/gameplay_floating_island.jpg) |

### UI & Spellbook Previews
| Magic Status Hub (`j` key or radial Spellbook icon) | Spellbook (`Cast a Working` — Rarity Picker) | Sphere Summoning (`Summon Creature`) |
|---|---|---|
| ![Magic Status Hub UI](docs/img/magic_status_v8.png) | ![Spellbook Cast a Working Rarity Picker](docs/img/spellbook_casting_v8.png) | ![Sorcery Summons Rung 1 UI](docs/img/summon_creature_v8.png) |

---

## Key Features

- **5 Arcane Spheres (`Life`, `Nature`, `Sorcery`, `Death`, `Chaos`):** Research unique sphere ladders, summon planar creatures, cast city blessings, and wield **`138` illustrated spells** (`31` Life, `32` Nature, `26` Sorcery, `23` Death, `26` Chaos) from the **`j`** Spellbook.
- **Dynamic Mana Economy & Upkeep:** Base **`200` Mana** capacity expands with sphere Rung, discovered **Lamps**, held **Highlander Rings**, and card bonuses. Balance city and Mana Node income against per-turn summon upkeep.
- **Dual Maps, Mirrored Abyss & Sicily:** Explore **Arcanus** and its dark mirror, the **Abyss (Hades)** (`v` key), with 5-stage portal progression, 4 Abyss wardens, 3-choice Underdark Dungeons, **Expedition Torches**, and roaming **Hades Shades** (with Death/Dark-aligned divination). With the compatible engine build, the Abyss mirrors Arcanus coastlines/rivers with volcanic magma rift vents, and the Aegean map adds triangular **Sicily** across the **Strait of Messina**.
- **Tarot Fate Deck & Overlord Threats:** On `main`, hold up to 5 cards drawn from **22 Major Arcana** and **56 Minor Arcana** (*Wands*, *Cups*, *Swords*, *Pentacles*) via **`j` → Fate Cards** (`v9.1.0` ships the earlier 10-card deck). Separately, the Dark Queen draws from a 3-card **Overlord Threat Deck**. See [`docs/cut_scenes.md`](docs/cut_scenes.md) for the planned global decaying `5→3→2→1→1→1→1` deck and inter-Age cut scenes.
- **Potions, Scrolls & Wands:** Craft **6 universal Potions** (plus **Expedition Torches**), **25 Sphere Scrolls** (`5`/sphere), and **15 Sphere Wands** (`3`/sphere, 3 charges each). **Scrolls and Wands require a spellcaster** in the stack.
- **5 Highlander Artifact Rings:** Forge five unique sphere Rings via iconic sphere Wonders (**Celestial Beacon**, **Gaia's Shrine**, **Mystic X's Tower**, **Wall of Bone**, **Forge of Chaos**) and capture rival Rings in battle. Collect all five to trigger the **Dark Queen Shatter** endgame victory.
- **Ravenloft Mist Swaps & Creeping Blight:** Cities ceded to the Dark Queen swap planes with their surroundings (`3×3`, or `5×5` at population `5+`), seeding initial blight (`TERRAIN_DEAD`) that spreads each Age until the Abyssal Portal is sealed.
- **Desert Rewards & Abyss Resources:** **Sand Dunes** and **Desert Hills** hide **Mana Stones**, **4 Desert Relic Shrines**, **Buried Lamps**, and desert **Genies** (*Djinn* and *Efreet*). The Abyss seeds extra **Mana Stones**, **Mithril**, and **Adamantium**.
- **Full Fantasy Cast & Art Overhaul (`v10.0.0`):** **`44` named Heroes & Wizards** (`35` summonable Heroes with unique `GU200–GU230` 3D sprites + `9` Sphere Wizards), **new Greek-mythic trio (`Muse`, `Cyclops`, `Mermaid Sirena`, `GU231–GU233`)**, **`176` visible unit and item icons**, **`20` HeroQuest sphere-tinted Artifact cards**, **`5/5` Ring cut scenes** (`MOM_RING_LIFE/NATURE/SORCERY/CHAOS/DEATH.avi`), `60/60` `WATER_BEACH` tiles baked into `gtset565.til`, and unique biome tilesets across Arcanus & Abyss.
- **Wave 2 Artifacts, `1+2+3=6` Heroes & Unified `'j'` Menu:** `MomArtifactsView` (Sphere Polarity `100/50/0%`, Purify/Corrupt `21/34/55m`, Binomial copula dice, `Trigger × Rider × Cap` combat resolver, Heirloom Vault, 4-lane Hero Class-Lane rules), per-hero Fibonacci/Phi (`3-5 / 5-8 / 8-13`) milestones, `MomDarkQueenMenu` (Banishment, Spell of Return, Close Portal, sphere-compatible spell trading), `MomMagicPoolTick` (`1 mana/t` item upkeep, `40/30/30` Power-Split, `n*(n+1)` Casting Skill), Age 2 Volcanic Caldera ring + Long Eclipse `+6m/t` surge, Vampire Court anti-heroes (`Selene`, `Lilith`, `Vespera`, `Carmilla`, `Valentina`), `Control Lycanthrope`, and roaming Pact Obelisk.
- **Rules & Opening Walkthrough:** See the **[Quickstart & Player's Guide](QUICKSTART.md)** for win/loss conditions, the Age/Night/Fate table, **Transylvanian Pact** rules, **Agora / Bank Runs** (clamped to never exceed treasury), and summon-only creatures.

<details>
<summary><strong>Design Philosophy, Technical Notes & Balance Verification</strong></summary>

- **Utility-Multiplier Thesis ([`inspirations.md`](inspirations.md)):** Future Fate and event systems favor small, composable orthogonal tags (**Domain × Polarity × Tier**) driving a **Resonance Spectrum** (*Spark → Resonance → Convergence*; distinct from **Civ Alignment**), **Hierocles's dialectic** (discarded cards feed the deterministic **Abyssal Omen Pool**), and classic Little White Book spreads (*Horseshoe* 7-card / *Celtic Cross* 10-card). See [`docs/cut_scenes.md`](docs/cut_scenes.md).
- **`v9.1.0` Highlights:** Mirrored Abyss geography with magma vents, roaming Hades Shades, triangular Sicily, Ravenloft plane-swapping cities (`3×3` / `5×5`), spellcaster-gated scrolls and wands, boosted Life blessings, and clamped Bank Run losses. Full notes in [CHANGELOG.md](CHANGELOG.md).
- **Balance Verification (compatible `v4.7` aggregate):** `15/15` games completed in the `3×800×5` simulation battery (`44m17s`) with `slic_err=0`, `crashes=0`, `unexp_asserts=0`, `plane_ok=15/15`, and **`60/60` AI civilizations surviving** (`100%`).
- **Ring & Terrain Engineering:** Wonder-forged Rings roll across `525` combinatorial tuples (`+1/+2/+3` Stat Archetype × `15` Sphere Prefixes × `7` Mythic Suffixes) with 3 iso-budget Age curves, an integer Box-Cox (`λ = 0.25`) power budget, and 10 two-color Venn overlap cascades. Terrain tiles use 75/25 (and 25/75 Wetlands) overlays over preserved native CTP2 `0..3` edge-transition strips (`gtset555/565.til`, `clones=0`).
- **Upstream Engine PRs (tracked in [#471](https://github.com/civctp2/civctp2/issues/471)):** Draft PRs [#549](https://github.com/civctp2/civctp2/pull/549) (linear terrain gradient & river alpha-blend) and [#550](https://github.com/civctp2/civctp2/pull/550) (`RoundPercentReduction`/`RoundGold` SLIC fix).
</details>

---

## Art & Spritesheets

Every icon and tileset shown to players is compiled from `Scenarios/mom/scen0000/` and audited by `tools/dimension_sheets.py`:

| Part | Shown to players | Mod's own art | Stock game art | Missing | Hidden (not drawn) |
|---|---:|---:|---:|---:|---:|
| Units | 176 | 176 | 0 | 0 | 2 |
| Advances | 85 | 85 | 0 | 0 | 60 |
| Buildings | 21 | 21 | 0 | 0 | 0 |
| Wonders | 23 | 23 | 0 | 0 | 0 |
| Governments | 4 | 4 | 0 | 0 | 0 |
| Terrain | 23 | 23 | 0 | 0 | 3 |
| Tile improvements | 23 | 23 | 0 | 0 | 2 |
| Arcanus tileset | 25 | 25 | 0 | 0 | 0 |
| Abyss tileset | 26 | 26 | 0 | 0 | 0 |

*Note: `ICON_UNIT_SHADE.tga` currently uses a temporary defringed HoMM2 Ghost placeholder icon.*

### Units
![All 176 unit icons](docs/img/sheets/units.png)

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

> **In-game display names:** `Prairie` (Grassland), `Sand Dunes` (Desert), `Desert Hills` (Brown Hill), `Wetlands` (Swamp), **Enchanted Terraces** (`TILEIMP_ADVANCED_FARMS`), **Runic Shafts** (`TILEIMP_ADVANCED_MINES`), and **Enchanted Road** (`TILEIMP_RAILROAD`).

### Arcanus & Abyss Tilesets (Full Normalized & Inpainted `.til`)
![Arcanus tileset](docs/img/sheets/arcanus_tileset.png)
![Abyss tileset](docs/img/sheets/abyss_tileset.png)

---

### Feature Origins (`inspirations.md` vs. Original Creations)

| Area | Source |
|---|---|
| 5-Sphere Magic, Enemy Pairs, Mana Economy, Summons, Dual Planes | Adapted from **Master of Magic** & **MtG** ([`inspirations.md`](inspirations.md)) |
| 3-Choice Underdark Dungeons, Fame Milestones, Combined-Arms Morale | Adapted from **Mage Knight** & **LotR / Underdark** ([`inspirations.md`](inspirations.md)) |
| Fate/Tarot Cards, Utility-Multiplier Thesis, Overlord Threat Deck, Reactive Item Slots | Adapted from **Mage Knight**, **Heroes of Might and Magic**, **Hierocles** & **A.E. Waite LWB** ([`inspirations.md`](inspirations.md)) |
| Highlander Rings & Venn Cascades, Desert Mana Stones/Lamps, Abyss Strategic Resource Enrichment, Terrain Overlays, Standalone `SpellbookButton`, Custom-Generated Art | **Original creations** for **MoMJR** *(temporary HoMM2 Ghost placeholder for Shades)* |

---

<details>
<summary><strong>Contributor Control Plane & Build Commands</strong></summary>

Run from your CTP2 installation root with Python 3.10+. The scenario is data-driven from `Scenarios/mom/momjr_csv/` and `Scenarios/mom/mom_dimension_inventory.xlsx` via `tools/ctp2_generator.py`:

```powershell
# Rebuild scenario files from CSV/policy, validate all gates, and sync Excel
python tools\ctpedit.py mom-build
python tools\ctpedit.py sync-check
python tools\ctpedit.py excel-sync

# Regenerate README spritesheets and package mom.zip
python tools\dimension_sheets.py
python tools\build_mod_zip.py --repo Scenarios\mom --out Scenarios\mom\mom.zip
```

See [CHANGELOG.md](CHANGELOG.md) for release history, [`docs/cut_scenes.md`](docs/cut_scenes.md) for the inter-Age cut-scene spec, and `specs/` for system specifications. *(Legacy MkDocs pages under `docs/` still contain older v7.x guidance — such as buildable Settlers and *Spell of Mastery* — so rely on [QUICKSTART.md](QUICKSTART.md) for current gameplay rules.)*
</details>

---

## Trademark & Non-Affiliation Disclaimer

This project is an **unofficial, non-commercial fan mod** for *Call to Power 2*. It is not affiliated with, endorsed by, or sponsored by any rights holder. All third-party game titles, settings, mechanics, and trademarks referenced here or in [`inspirations.md`](inspirations.md) — including *Call to Power 2*, *Master of Magic*, *Magic: The Gathering*, *Mage Knight*, *Heroes of Might and Magic*, and *Dwarf Fortress* — are the property of their respective owners and are cited solely for attribution and inspiration. Historical/regional terms such as *Transylvania* refer to traditional Eastern European folklore rather than any proprietary campaign setting.

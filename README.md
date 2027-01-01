# Masters of Mystras - Hellas Campaign

An unofficial spinoff of the *Master of Magic* mod and original 4X game, built as a total conversion for *Call to Power 2: Apolyton Edition* with a slew of other inspirations — *Magic: The Gathering*, *Mage Knight*, *Dwarf Fortress*, *SimCity*, *Heroes of Might and Magic*, *The Sims*, classical Greek myth & history, and the Tarot.

[Quickstart](QUICKSTART.md) · [Latest Release (`v11.3.0`)](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.3.0) · [Art & Spritesheets](#art--spritesheets) · [Inspirations](inspirations.md) · [Changelog](CHANGELOG.md)

---

## Release & Requirements

> **Engine binary pending:** `mom.zip` contains scenario data only — not `ctp2.exe`. Dual planes, the `j` spellbook hotkey, and custom Aegean/Abyss map generation require a compatible Apolyton Edition binary tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471).

Download **`mom.zip`** from the [**`v11.3.0` Release**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.3.0) and see **[QUICKSTART.md](QUICKSTART.md)** for installation, controls, and opening turns. Always start a new game after updating.

---

## Features & Where They Come From

- **Five-Sphere Magic, Summons & Mana Upkeep** *(Master of Magic, Magic: The Gathering)* — Choose **Life**, **Nature**, **Sorcery**, **Death**, or **Chaos**, each with its own tech ladder, spellbook, summon roster, city-cap curve, and signature Wonder. Spells and summons unlock through advances in a unified Age-based tech tree, with ongoing mana upkeep capped against income.
- **Two Linked Planes & Night Cycles** *(Master of Magic, Ravenloft / Hades myth)* — Switch between **Gaia** and the **Abyss (Hades)** across paired portals. Longer nights cycle against daytime recovery, blight veins creep outward from the portal, and creatures of night suffer different daylight penalties on Gaia than in the Abyss.
- **Strategic Materials, Crafting & Forged Relics** *(Dwarf Fortress, Diablo / ARPG itemization)* — Cities tie recipes and guild unlocks to contested resources (**Mana Crystals**, **Mithril**, **Adamantium**, **Iron**, **Silver**, **Wizard's Leaf**, **Pitch**). Hero-bound Artifacts and the five **Sphere Rings** carry zero upkeep and roll traits by slot, tier, and alignment polarity.
- **Dungeons, Fame Milestones & Combined-Arms Morale** *(Mage Knight, Lord of the Rings / Underdark)* — Explore Underdark dungeons and enemy towers with optional expedition gear, earn Fame rewards, and stack distinct unit types for combat morale.
- **Empire Growth, Unrest & Civic Infrastructure** *(SimCity, Cradle / Ages of Man)* — Soft city-cap curves, banking/fiat stimulus risks, resource-linked trade, and city improvements reward planning your empire layout instead of mindless sprawl.
- **78-Card Tarot Fate Deck & Omen Pool** *(Tarot / A.E. Waite LWB, Mage Knight, Hierocles)* — Each Age deals from a full 78-card deck. Cards stay dormant until your first play sets your sphere anchor, preview their passive and exhaust effects before you commit, stack subtle hand bonuses, and feed your lowest unspent cards into the **Abyssal Omen Pool** on rollover.
- **Named Heroes, Traits & Cosmology** *(Classical Greece & Byzantium, The Sims, HoMM)* — Command heroes, mythic beasts, and a three-tier arcane caster ladder with class lanes, macro traits, and deterministic counters — framed across an Aegean/Mediterranean campaign of Sparta, Athens, Mystras, Thera, and Hades.
- **Full Custom Art & Cut Scenes** *(Original)* — Custom artwork across all nine asset dimensions, animated directional sprites, and campaign cut scenes.

---

## Art & Spritesheets

All player-facing art is compiled from `Scenarios/mom/scen0000/` and audited with `tools/dimension_sheets.py` (`0` stock art, `0` placeholders, `0` missing):

| Category | Shown | Custom Art | Hidden |
|---|---:|---:|---:|
| Units | 222 | 222 | 2 |
| Advances | 85 | 85 | 60 |
| Buildings | 25 | 25 | 0 |
| Wonders | 24 | 24 | 0 |
| Arcanus tileset | 25 | 25 | 0 |
| Abyss tileset | 26 | 26 | 0 |
| Governments *(collapsed)* | 4 | 4 | 0 |
| Terrain *(collapsed)* | 23 | 23 | 3 |
| Tile improvements *(collapsed)* | 23 | 23 | 2 |

### Units
![All 222 unit icons](docs/img/sheets/units.png)

### Advances
![All 85 advance icons](docs/img/sheets/advances.png)

### Buildings
![All 25 building icons](docs/img/sheets/buildings.png)

### Wonders
![All 24 wonder icons](docs/img/sheets/wonders.png)

### Arcanus & Abyss Tilesets
![Arcanus tileset](docs/img/sheets/arcanus_tileset.png)
![Abyss tileset](docs/img/sheets/abyss_tileset.png)

<details>
<summary><strong>Governments, Terrain &amp; Tile Improvements</strong></summary>

#### Governments
![All 4 government icons](docs/img/sheets/governments.png)

#### Terrain
![All 23 terrain icons](docs/img/sheets/terrain.png)

#### Tile Improvements
![All 23 tile improvement icons](docs/img/sheets/tile_improvements.png)
</details>

---

## Disclaimer

This is an **unofficial, non-commercial fan mod** for *Call to Power 2*. It is not affiliated with, endorsed by, or sponsored by any rights holder. All third-party titles, settings, and trademarks cited here or in [`inspirations.md`](inspirations.md) remain the property of their respective owners.

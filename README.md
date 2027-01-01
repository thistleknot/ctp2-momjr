# Masters of Mystras — Hellas Campaign

A fantasy total conversion for *Call to Power 2: Apolyton Edition*, pairing *Master of Magic*'s five-sphere magic strategy with a Mediterranean campaign set across **Gaia** and the **Abyss of Hades**.

Build an empire under one of five rival schools of magic, command heroes and mythic creatures across two linked planes, balance your mana economy against upkeep, and either forge the **Five Sphere Rings** or defeat the **Dark Queen** and seal the Abyssal Portal beneath **Mystras**.

[Quickstart](QUICKSTART.md) · [Latest Release (`v11.3.0`)](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.3.0) · [Art & Spritesheets](#art--spritesheets) · [Changelog](CHANGELOG.md) · [Contributing](docs/contributing.md)

---

## Release & Requirements

> **Engine binary pending:** `mom.zip` contains scenario data only — not `ctp2.exe`. Dual planes, the `j` spellbook hotkey, and custom Aegean/Abyss map generation require a compatible Apolyton Edition binary whose public download is tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471).

Download **`mom.zip`** from the [**`v11.3.0` Release**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.3.0) and see **[QUICKSTART.md](QUICKSTART.md)** for installation, controls, and your opening turns. Always start a new game after updating.

---

## What Makes It Different

- **Five Spheres of Magic:** Choose **Life**, **Nature**, **Sorcery**, **Death**, or **Chaos**, each with its own tech ladder, spellbook, summon roster, city-cap curve, and signature Wonder. Spells and summons unlock strictly through advances inside a unified Age-based tech tree.
- **Two Linked Planes:** Switch between **Gaia** and the **Abyss (Hades)** across paired portals. As the campaign escalates, longer nights cycle against daytime recovery, **blight veins** creep outward from the portal, and creatures of night answer differently to sunlight on Gaia than to the dark of the Abyss.
- **Mana Economy & Real Trade-offs:** Summoned creatures, wands, scrolls, and potions draw ongoing mana upkeep capped against your income. Forged **Artifacts** and the five **Sphere Rings** carry zero upkeep, pushing expansion toward contested resources like **Mana Crystals**, **Mithril**, **Adamantium**, and **Wetlands (Pitch)**.
- **Heroes, Relics & Mythic Campaigns:** Recruit classical and fantasy heroes with distinct class lanes, gear slots, and deterministic counters alongside mythic beasts, a three-tier arcane caster ladder, and an asymmetric **Death Pact** faction.
- **78-Card Tarot Fate Deck:** Every Age deals from a full 78-card deck. Cards stay dormant until your first play sets your sphere anchor, offer full previews before you keep or exhaust them, stack subtle passive bonuses across your hand, and feed your lowest unspent cards into the **Abyssal Omen Pool** on rollover.
- **Custom Art & Cut Scenes:** Complete custom artwork across all nine asset categories — units, advances, buildings, wonders, governments, terrain, tile improvements, and both tilesets — plus animated directional sprites and campaign cut scenes.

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

## Credits & Origins

| Area | Source |
|---|---|
| Five-sphere magic, mana economy, summons, dual planes | Inspired by *Master of Magic* & *Magic: The Gathering* ([`inspirations.md`](inspirations.md)) |
| Dungeons, fame milestones, combined-arms morale | Inspired by *Mage Knight* & *LotR / Underdark* ([`inspirations.md`](inspirations.md)) |
| Tarot Fate Deck, omen pool, relic slots | Inspired by *Mage Knight*, *Heroes of Might and Magic*, and classical sources ([`inspirations.md`](inspirations.md)) |
| Aegean-Hellas cosmology, Sphere Rings, custom art & sprites | Original work for **Masters of Mystras** ([`inspirations.md`](inspirations.md)) |

---

## Disclaimer

This is an **unofficial, non-commercial fan mod** for *Call to Power 2*. It is not affiliated with, endorsed by, or sponsored by any rights holder. All third-party titles, settings, and trademarks cited here or in [`inspirations.md`](inspirations.md) remain the property of their respective owners.

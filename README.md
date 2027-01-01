# Masters of Mystras - Hellas Campaign — Call to Power 2 Total Conversion

**Masters of Mystras - Hellas Campaign (`v11.0.6`)** is an unofficial fan-made fantasy total conversion for *Call to Power 2: Apolyton Edition*, fusing classic *Master of Magic* 5-sphere strategy with the Orphic/Aegean **Hellas** campaign. Found cities across **Arcanus** and the **Abyss (Hades)**, pick one of five wizard spheres, balance Mana against summon and item upkeep as Ages darken into the Long Eclipse, and gather all five Wonder-forged Highlander Rings — or slay the Dark Queen and seal the Abyssal Portal beneath **Mystras** (our Palanthas echo above Sparta) — to win. *(There is no solo **Spell of Mastery** victory.)*

[Quickstart & Full Install](QUICKSTART.md) · [Download `v11.0.6`](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.0.6) · [Art & Spritesheets](#art--spritesheets) · [Changelog](CHANGELOG.md) · [Contributing](docs/contributing.md)

---

## Current Release (`v11.0.6`)

> **Engine binary pending:** `mom.zip` contains scenario data **only** — not `ctp2.exe`. Dual Maps, the `j` Spellbook hotkey, and mirrored Abyss/Aegean map generation require a custom MoM-compatible Apolyton Edition binary whose **public download link is pending (not yet published)**. Technical status is tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471).

Download **`mom.zip`** from the [**`v11.0.6` GitHub Release**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.0.6) and follow **[QUICKSTART.md](QUICKSTART.md)** for full install steps, controls, opening turns, and rules. Always start a new game after updating.

---

## Key Features

- **5 Arcane Spheres & 3-Tier Caster Ladder:** Wield `Life`, `Nature`, `Sorcery`, `Death`, or `Chaos` (`138` illustrated spells + 30-spell parity pack) from the unified **`j`** `MagicMenu` hub; all 3 arcane tiers share flat `6` Atk (`Apprentice` Scrolls only → `Mage` Scrolls + Wands `1×` → **Tier 3 Caster Heroes / `Plethon` / `Lich`** Wands `2×` + free 0-mana innate spell + `mageRange = 2`). Buildable `Arch Mage` is retired in favor of Caster Heroes.
- **Rounded-Log Mana Upkeep & `50%` Cap:** Summons pay **`1, 1, 2, 2, 3`** mana/turn (`ceil(Rung / 2)`), Wands (`3` charges), Scrolls, and Potions pay `1`/turn, Artifacts & Rings pay `0`/turn, and combined upkeep is capped at **`<= 50%`** of gross mana income.
- **Dual Planes, Mystras Blight Veins & Two-Go Night Cycle (`1/1`–`5/5`):** Explore **Arcanus** and the **Abyss (Hades)** (`v`) with Ravenloft Mist swaps, Underdark Dungeons, a 12-round night cycle split into two goes (`0, 0, 1/1, 1/2, 2/3, 4/4, 5/5`), pulsing connected **Mystras Blight Veins** (our Palanthas echo — distance decay, log-scaled Queen power, `2×` blight healing, Skeleton guardian pickets), and the **5-Sphere Purification Pact** (`MomAbyssTier` `0..3` / `UNIT_INFERNAL_DEVICE` driving linear `heal_tiles` down to exact `0`).
- **Fibonacci `φ` Soft City Caps & Buildable Undead:** Soft city-cap drag replaces hard founding stops (`P0=8`, `Life=13`, `Nature=13`, `Sorcery=8`, `Chaos=8`, `Death=5` with `+3` Abyssal bonus on `TERRAIN_DEAD`, scaled by government and Wonders); `UNIT_ZOMBIES` and `UNIT_SKELETONS` are buildable alongside Death's Transylvanian Pact and `Milesian Physics` / **Mine Tracks** / **Runic Shafts** lore (`Great_Library.txt`, `tips_str.txt`).
- **Lilith (Cursed Daughter) & Vampire Court:** Age 3+ spawns **Lilith (Cursed Daughter)** leading the five Vampire Brides (`Lilith`, `Selene`, `Vespera`, `Carmilla`, `Valentina`), returning in Age 5 alongside the Dracula-tier Vampire Lord, plus Werewolves and `Control Lycanthrope`.
- **20 HeroQuest Artifact Cards & 5 Highlander Rings:** Equip Hero-bound Wave 2 Artifacts with Sphere Polarity (`100/50/0%`), Purify/Corrupt, and Heirloom Vault, and forge/capture the 5 Wonder-forged Highlander Rings to shatter the Dark Queen.
- **78-Card Tarot Fate Deck & Abyssal Omen Pool:** Draft from **22 Major** and **56 Minor Arcana** (`j` → **Heroes** → **Fate Cards**); discarded cards feed the deterministic DM Omen Pool alongside a 3-card Overlord Threat Deck.
- **Cut Scenes (`98/98` AVIs):** Wonder/Ring movies (including revamped `MOM_RING_NATURE.avi` wood/vines and `MOM_RING_SORCERY.avi` lapis/silver astrolabe), the 3-part **Plethon / Lich Hades / Thera** Age 6–7 arc (`MOM_PLETHON_THERA_DUEL.avi`, `MOM_PLETHON_ARRIVES.avi`, `MOM_PLETHON_DEPARTS.avi`), `MOM_RUNE_OF_RULERSHIP.avi`, and the **Dark Queen fade-in** `MOM_ABYSS_ECLIPSE.avi` (original preserved in `videos/legacy/`).
- **`197/197` Custom Icons & `60/60` Cream-Matched `WATER_BEACH` Tiles:** Dedicated RGB555 portraits for **Perseus**, **Lysander**, **Nitocris**, **Furies**, **Scylla**, and **Chimera** alongside `UNIT_HERO_PLETHON`, Dark Queen + Lich Hades portraits, `18` newly wired `84`-slot `FRPS` sprites (`GU238..GU266` — 3 Charites, 9 Muses, Nitocris, Perseus, Lysander, Furies, Chimera v5, Scylla) alongside `GU246` Valkyrie / `GU250` Sphinx, 4 new city improvement icons (`LONG_WALLS`, `OPUS_CAEMENTICIUM`, `OUTER_PORT`, `SEA_WALL`), and `100%` mod art across all 9 dimensions.

---

## Art & Spritesheets

Every icon and tileset shown to players is compiled from `Scenarios/mom/scen0000/` and audited by `tools/dimension_sheets.py` (`0` stock art, `0` missing; `ICON_UNIT_SHADE.tga` currently uses a temporary HoMM2 Ghost placeholder):

| Part | Shown | Mod Art | Hidden |
|---|---:|---:|---:|
| Units | 197 | 197 | 2 |
| Advances | 85 | 85 | 60 |
| Buildings | 25 | 25 | 0 |
| Wonders | 23 | 23 | 0 |
| Arcanus tileset | 25 | 25 | 0 |
| Abyss tileset | 26 | 26 | 0 |
| Governments *(collapsed)* | 4 | 4 | 0 |
| Terrain *(collapsed)* | 23 | 23 | 3 |
| Tile improvements *(collapsed)* | 23 | 23 | 2 |

### Units
![All 197 unit icons](docs/img/sheets/units.png)

### Advances
![All 85 advance icons](docs/img/sheets/advances.png)

### Buildings
![All 25 building icons](docs/img/sheets/buildings.png)

### Wonders
![All 23 wonder icons](docs/img/sheets/wonders.png)

### Arcanus & Abyss Tilesets
![Arcanus tileset](docs/img/sheets/arcanus_tileset.png)
![Abyss tileset](docs/img/sheets/abyss_tileset.png)

<details>
<summary><strong>Governments, Terrain & Tile Improvements</strong></summary>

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
| 5-Sphere Magic, Enemy Pairs, Mana Economy, Summons, Dual Planes | Adapted from *Master of Magic* & *Magic: The Gathering* ([`inspirations.md`](inspirations.md)) |
| Underdark Dungeons, Fame Milestones, Combined-Arms Morale | Adapted from *Mage Knight* & *LotR / Underdark* ([`inspirations.md`](inspirations.md)) |
| Tarot Fate Deck, Utility-Multiplier Thesis, Overlord Threats, Item Slots | Adapted from *Mage Knight*, *HoMM*, *Hierocles* & *A.E. Waite LWB* ([`inspirations.md`](inspirations.md)) |
| Highlander Rings, Desert Lamps/Shrines, Abyss Enrichment, Terrain Overlays, Custom Art | Original creations for **Masters of Mystras - Hellas Campaign** *(temporary HoMM2 Ghost placeholder for Shades)* |

---

## Trademark & Non-Affiliation Disclaimer

This project is an **unofficial, non-commercial fan mod** for *Call to Power 2*. It is not affiliated with, endorsed by, or sponsored by any rights holder. All third-party game titles, settings, mechanics, and trademarks referenced here or in [`inspirations.md`](inspirations.md) — including *Call to Power 2*, *Master of Magic*, *Magic: The Gathering*, *Mage Knight*, *Heroes of Might and Magic*, and *Dwarf Fortress* — are the property of their respective owners and are cited solely for attribution and inspiration. Historical/regional terms such as *Transylvania* refer to traditional Eastern European folklore rather than any proprietary campaign setting.

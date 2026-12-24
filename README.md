# ctp2-momjr — Master of Magic Total Conversion for Call to Power 2

**v7.2.0** — A Call to Power 2 (Apolyton Edition) total conversion inspired by **Master of Magic** (`MoMJR`), featuring 5 opposing arcane spheres, 135 spells, 44 heroes & champions, Dual Maps (Arcanus & Abyss), reactive combat items, fantasy trade goods, a standalone Spellbook UI button, and unified dark-fantasy artwork.

![Arcanus gameplay with restored National Manager, ornate Spellbook button, fixed ocean coastlines, Wave-3 terrain, and fantasy units](docs/img/arcanus_gameplay_wave3.jpg)

---

## Key Features & Provenance

| Feature | Source / Provenance | Summary |
|---|---|---|
| **5-Sphere Color Wheel & Asymmetrical Schools** | `inspirations.md` (MtG + Enneagram contraposition) | General empire/arcane tree + asymmetrical spheres (`Life`, `Nature`, `Sorcery`, `Chaos` = `3` spheres each; `Death` = `2` spheres) with Death Abyss mastery (immune to Dark Queen & non-Werewolf Barbarians, one-time temporary Vampire/Death Knight pact) and opposing-sphere immunity. |
| **Spells, Tech-Rung Unlocks & Standalone Spellbook UI** | Classic MoM + `MoMJR` (`mom_spells.slc`, `mom_msg.slc`, `Great_Library.txt`) | Deterministic tech-rung rarity unlocks (`Fire Bolt`, `Fireball`, `Lightning Bolt`, etc.) visible in Advance Great Library entries, castable via the ornate **`SpellbookButton`** (preserving `NationalManagementButton`) or **`j`** (`MagicMenu`); requires `aui_Ldl::Reload` ([civctp2#522](https://github.com/civctp2/civctp2/pull/522)). |
| **Mana Economy, Upkeep & AI Magic** | Classic MoM + `MoMJR` (`mom_magic.slc`, `mom_ai_magic.slc`) | Fixed `200`-mana base pool (`250` with a discovered `Lamp`), city/node mana income, per-turn summon upkeep with weighted insolvency disband, and AI spellcasting. |
| **Dual Maps & Abyss Campaign** | Classic MoM (Arcanus/Myrror) + `MoMJR` (`mom_abyss_*.slc`) | 5-stage Abyssal portal progression, 4 Abyss wardens (`2` Lich + `2` Vampire), dungeon tower encounters, and Dark Queen boss victory. |
| **44 Heroes & Champions** | Classic MoM roster + `MoMJR` (`Units.txt`, `mom_abyss_heroes.slc`, `mom_gating.slc`) | `35` `UNIT_HERO_*` (`CantBuild`, sphere-gated, Abyss-summoned) + `9` wizard/champion units (`Ariel`, `Jafar`, `Rjak`, `Tauron`, `Serena`, `Freya`, `Alorra`, `Warrax`, `Malleus`), unified in dark-fantasy oil-painted portraits. |
| **Reactive Combat Items & Stored-Charge Vessels** | `MoMJR` original (`mom_items.slc`, `specs/items-and-vessels.md`) | Potions auto-trigger in combat (`Potion of Healing` only below 50% HP); Scrolls & Wands (`Fireball`, `Lightning`) store up to 3 charges (`1` per city build, stacking into a single vessel per city) and expire at 0; `Ring of Might` grants a persistent `+3/+3` stack aura; `Lamp` (`GU154.SPR`) scaled down on-map. |
| **World Random Events & Fate / Astrology Cards** | `H:\mom-matching-decomp` (`EVENTS.C`) + `MoMJR` (`mom_events.slc`, `specs/events-cards-and-turns.md`) | 12 MoM world events (`Good/Bad Moon`, `Conjunctions`, `Mana Short`, `Meteor`, `Earthquake`, `Plague`, `Pirates`, `New Mine`) after Turn 5 paired with a shuffled 10-card Fate/Astrology deck drawn at start + each Age, playable once per Age from `MagicMenu -> Fate Cards`, and reacting automatically to matching world omens. |
| **Tiered Healing, Armsmaster XP & Enchantment Diplomacy** | `H:\mom-matching-decomp` & `H:\mom131-source-map` (`mom_turns.slc`, `mom_events.slc`) | Non-undead/non-Death units heal `1/20` (field), `1/10` (city), `1/6` (temple/cathedral), `1/5` (beside a `Healer`), or full (`Herb Mastery`); units gain passive Veteran promotion (`25%` beside Armsmaster heroes); Mithril/Adamantium forge Weapon Grades (`Veteran` / `+1/+1`); Noble (`+10g/t`) & Sage (`+6m/t`) hero perks; City Capture plunder & Fame; active workings apply diplomatic penalties and volcanoes cool (`2%`/turn). |
| **Fantasy Trade Goods** | `MoMJR` original (`goods.txt`, `gl_str.txt`) | Fantasy-themed strategic/trade resources (`Iron`, `Gold`, `Copper`, `Mithral`, `Adamantium`, `Pitch/Tar`, `Cotton`, etc.). |
| **Unified Dark-Fantasy Art & Tilesets** | `MoMJR` ComfyUI pipeline (`192.168.3.17:8188`) | Few-shot style-normalized units, advances, buildings, wonders, governments, 26 Abyss tiles, and 11 custom Arcanus tiles (with uniform shallow coastal water and restored stock `WATER_SHALLOW` / `WATER_DEEP`). |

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
| Terrain | 23 | 23 | 0 | 0 | 3 |
| Tile improvements | 23 | 23 | 0 | 0 | 2 |
| Arcanus tileset | 25 | 12 | 13 | 0 | 0 |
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

1. **Engine Binary:** Install the custom CTP2 Apolyton aggregate build (`ctp2.exe`, tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471) and [civctp2#522](https://github.com/civctp2/civctp2/pull/522)) into `ctp2_program/ctp/` for Dual Maps, scenario `.ldl` reload, the `j` Magic Menu, and Wave 9 SLIC builtins.
2. **Scenario Pack:** Unzip `mom.zip` into your CTP2 `Scenarios/` directory (so `Scenarios/mom/packlist.txt` and `Scenarios/mom/scen0000/` are in place).
3. **Launch:** Run `ctp2.exe` -> **New Game** -> **Scenario** -> **The Masters of Magic Mod**, pick your sphere tribe, and click the ornate **Spellbook** button (bottom-left of the radial wheel) or press **`j`** in-game for the Magic Menu.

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

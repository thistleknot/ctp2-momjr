# Masters of Mystras - Hellas Campaign (`v11.3.0`) — Quickstart & Player's Guide

Welcome to **Masters of Mystras - Hellas Campaign** for *Call to Power 2: Apolyton Edition*. This guide is the authoritative player reference for installing the mod, surviving your opening turns, and navigating a full Age 1–7+ campaign under **Kosmos** (the absent Prime Mover), across **Gaia** (the surface plane, internally Arcanus), **Mystras** citadel, and the **Abyss (Hades)** — unified Lich, underworld plane, and Full-Moon Night hinge opposite **Persephone (Day / Spring)**.

> **Version note (`v11.3.0`):** Download **`mom.zip`** from the [**`v11.3.0` GitHub Release**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.3.0). `v11.3.0` adds the **Tarot 3-State Resonance Loop** (readable `[Keep]` / `[Exhaust Now]` previews across all 78 cards, log-additive Passive Ensembles, lowest-2 Abyssal Omen Reserve, `125%` Exhaust Bursts for `25` turns), **full non-summon balance** (`5` Age-2/Vampire outliers + all `46` heroes in class HP bands), **Gaia daylight chip** (`Vampire` `2` HP/round, `Lich`/`Hades` `1` HP/round outside `TERRAIN_DEAD` and `MomAbyssNightActive`), **`+147` menu `Back` buttons**, synced Hellas cosmology in `Great_Library.txt` (with fixed `[END]` delimiters), dedicated sea-serpent **`ICON_CONCEPT_SPELL_NAGAS.tga`**, and `222/222` custom unit icons (`0` stock, `0` missing).

[How to Win / Lose](#how-you-win--how-you-lose) · [Installation](#1-requirements--installation) · [Controls](#2-controls--ui-orientation) · [First 5 Turns](#3-your-first-five-turns) · [Spheres](#4-choosing-a-wizard-sphere) · [Magic & Terms](#5-key-terms-mana-spellbook--tarot-deck) · [Rings & Items](#6-five-sphere-rings--magic-items) · [The Abyss](#7-dual-planes-the-abyss-hades--shades) · [Resources](#8-wetlands-resources--terminology) · [Ages & Night](#9-ages-28-days-of-night--fate-schedule) · [Troubleshooting](#10-troubleshooting--further-reading)

---

## How You Win / How You Lose

- **Win — Five-Ring Ascension *(non-Death)*:** Forge or capture all **5 unique Sphere Rings** once Abyss Stage 2+ opens to shatter the Dark Queen (**Tiamat**) automatically.
- **Win — Abyss Victory *(non-Death)*:** Defeat the **Dark Queen** (she rises after all 4 Abyss Wardens fall or at Abyss Stage 4) **and** seal the **Abyssal Portal**. *(Slaying her alone plateaus blight without ending the campaign.)*
- **Win — Abyss Mastery *(Death only)*:** Push the world to **Abyss Stage 4+** with **Abyss Pressure ≥ 80** while the Abyssal Portal remains unsealed.
- **Lose:** Lose all of your cities and units, or let a rival wizard achieve one of the victories above first. *(There is no solo **Spell of Mastery** victory.)*

---

## 1. Requirements & Installation

> **Important (download status):** `mom.zip` contains scenario data **only** — it does **not** include `ctp2.exe`. Dual Maps, the `j` Spellbook hotkey, Sicily/Aegean world generation, and the mirrored Abyss require the MoM-compatible Apolyton Edition engine binary, whose **public download link is pending (not yet published)** *(technical status tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471))*.

1. **Base game:** Install an owned copy of *Call to Power 2*.
2. **Community patch:** Install *Call to Power 2: Apolyton Edition* ([civctp2/civctp2](https://github.com/civctp2/civctp2)) over your base game.
3. **Custom engine *(pending)*:** Back up `ctp2_program/ctp/ctp2.exe`, then install the MoM-compatible engine binary into `ctp2_program/ctp/` once publicly published.
4. **Scenario pack:** Download **`mom.zip`** from the [**`v11.3.0` GitHub Release**](https://github.com/thistleknot/ctp2-momjr/releases/tag/v11.3.0) (or pull `main`) and extract it into your CTP2 `Scenarios/` directory so **`Scenarios/mom/packlist.txt`** and **`Scenarios/mom/scen0000/scenario.txt`** exist.
5. **Launch:** Run `ctp2.exe` → **New Game** → **Scenario** → **The Masters of Magic Mod** → **Masters of Magic for CTP2**.
6. **Verify:** Choose a wizard sphere *(Life is recommended for your first game; see §4)*, found your capital, and press **`j`** to confirm **MAGIC STATUS** opens.

**Uninstall:** Restore your backed-up `ctp2.exe` to `ctp2_program/ctp/` and delete `Scenarios/mom/`.

> **Always start a new game after updating.** CTP2 save files cache compiled SLIC scripts and unit/database definitions.

---

## 2. Controls & UI Orientation

| Action | Default Control |
|---|---|
| Open **Magic Status / Spellbook** | **`j`** or bottom-left radial Spellbook button |
| Switch between **Arcanus** & **Abyss (Hades)** | **`v`** |
| Cross a paired **Planar Portal** | Select an eligible army on the portal and press **`v`** |
| Cycle available units | **`o`** *(check the selected unit's name panel)* |
| Move selected unit | Numpad **`1–9`** (`5` excluded) |
| Auto-explore | **`i`** |
| Fortify / entrench | **`f`** |
| Found a city (**Peasants**) | **`b`** with **Peasants** selected |
| **City Status** / build queue | **`F2`** (or click a city) |
| **Great Library** | **`F5`** (or the open-book icon) |
| **Unit Status** | **`F8`** |
| End turn | **`Enter`** (or Turn button) |

> **Portal warning:** Pressing **`v`** while an eligible army is selected on a paired portal **moves that army between planes** (consuming its remaining movement). Deselect the army first if you only want to peek at the other map.

![Magic Status Hub UI](docs/img/magic_status_v8.png)
*(Legacy v8 capture shown above; `v11.1.0` uses the unified `MagicMenu` hub with live `Age | Phase | Moirai | Arete | Blight | Oaths` status line.)*

- **Magic Status (`j`):** Opens the unified **`MagicMenu`** hub (`5` arms, `Close` first):
  - **Heroes (`MomHeroesHub`):** Inspect **Artifacts & Vault**, draw **Fate Cards**, review **Status / Tags**, or cast **Control Lycanthrope** (`40` Mana — reclaims a feral barbarian Werewolf).
  - **Artifacts (`MomArtifactsView`):** View equipped/aligned/opposed counts, Heirloom Vault (`x/4`), total stat mod, and **Purify / Corrupt** unaligned artifacts (`21 / 34 / 55` Mana).
  - **Items (`MomRelicsHub`):** Manage **Artifacts** (Lamps + Sphere Rings; `0` Mana/t upkeep), city-crafted **Items** (Scrolls, Potions, and 3-charge Wands — **`1` Mana/turn upkeep** each, combined upkeep capped at **`<= 50%`** of gross mana income), **Alchemy (`2:1`)**, and **Status / Tags**.
  - **Spells (`MomSpellsCategoryHub`):** Organized into **4 categories**: **Summon Creatures**, **Divination / Arcane**, **Attack / Curse**, and **Protection / Boon** (`138` core illustrated spells plus the **30-spell parity pack: `Sorcery +4, Death +7, Chaos +4`**).
- **Great Library (`F5`):** Check unit stats, spell effects, and `[Resource Gate: ...]` requirements for specialist units (`Paladins`, `Crystal Golem`, `Iron Golem`, `Dwarf Runesmith`) and guild buildings (`Agora`, `Power Forge`, `Mechanicians' Guild`, `Beacon of Wisdom`).

![Spellbook Cast a Working Rarity Picker](docs/img/spellbook_casting_v8.png)

---

## 3. Your First Five Turns

*(Suggested opening — starting geography, resources, and units vary by map seed.)*

| Turn | Recommended action | Why |
|---|---|---|
| **1** | Press **`o`** until **Peasants** is selected, move near rivers/hills/forests if needed, and press **`b`** to found your capital. Press **`j`** to confirm **MAGIC STATUS** opens. | Founding your capital also auto-grants your sphere's root magic advance (**Rung 1**). |
| **2** | Click your capital (or **`F2`**), queue a **defender**, then queue **Peasants** to expand. *(Standard `Settler` units cannot be built — use **Peasants**.)* | Defend your capital before sending units out to explore. |
| **3** | Open **`j` → Heroes → Fate Cards** and return **2 cards** from your opening hand *(see §5 — read the discard warning first!)*. Press **`o`** and send a spare unit exploring with **`i`**. | Unlocks normal Tarot play and reveals nearby resources and dunes. |
| **4** | Open research and follow your sphere's magic ladder (`<Sphere> Magic` / `Sorcery` → `Lore` → `Adept` → `Mage` → `Wizard` → `Master`) alongside economy techs. | Advances raise your **Rung** (Mana cap + spell rarity) and your **Age** (§9). |
| **5** | Check **Net Mana/turn**, garrison strength, and future city sites near **Mana Crystals**, **Iron**, **Mithril**, or **Wetlands (Pitch)**. | Keeps upkeep positive and prepares resource-gated upgrades. |

**Empire Soft City Caps (Fibonacci `φ`):** Base thresholds are **`13`** (**Life**, **Nature**), **`8`** (**Sorcery**, **Chaos**), and **`5`** (**Death**, `+3` with an Abyssal city on `TERRAIN_DEAD`), scaled by government multiplier and `+1` per Wonder (max `+3`). Barbarians (`P0`) cap at **`8`**.

---

## 4. Choosing a Wizard Sphere

**Civ Alignment** reflects each sphere's moral identity (distinct from the Tarot **Resonance Spectrum** in §5):

| Sphere | Civ Alignment | Playstyle & Beginner Fit |
|---|---|---|
| **Life** | Good | **Recommended first game.** Resilient armies and strong anti-Abyss blessings (`Bless` `+4` def vs. Death/Chaos, `Lionheart` `+4` atk/def, `Righteousness` `+6` def vs. Death/Chaos). |
| **Nature** | Good / Neutral | Balanced growth, terrain synergy, **Wizard's Leaf** regeneration, and beast/elemental summons. |
| **Sorcery** | Neutral | Arcane utility, ranged control, and **Djinn** summoning (shared with Chaos). |
| **Chaos** | Neutral / Evil | High-tempo aggression, fire spells, Pitch-gated **Infernal Devices**, Night bonuses on Dead land, and **Djinn** summoning. |
| **Death** | Evil | **Advanced asymmetric faction** (`5` soft-cap, `+3` Abyss; `Death + Chaos` schools only). Thrives on `TERRAIN_DEAD`, communes with **Hades Shades**, and plays under the **Death Pact** below. |

<details>
<summary><strong>Death's Pact & Undead Rules</strong></summary>

- **Barbarian Stand-Down:** While the pact holds, superstitious Barbarian armies (without Werewolves) have a **`45%` chance to stand down at each eligible attack/battle check** (`~70%` combined if both fire). City capture remains possible.
- **Sacrificial Tribute (*Bad Juju*):** Slaying a Barbarian on **Death's own turn** grants **`+10` Mana** (capped at max), breaking the pact for **`10` turns** — **permanently after `8` sacrifices**. Defensive kills never break it.
- **Werewolves & Sentient Lords:** **Werewolves** always attack Death freely (countered by **Silver**). Sentient Lords (**Death Knight**, **Vampire Lord**, **Lich**) roll independent allegiance (`50%` pact / `50%` rival) and turn hostile at **`>= 5` sacrifices**. The **Dark Queen** stays non-hostile while aligned.
- **Temporary Summons & Regen:** Temporary **Vampire** (`6` turns) and **Death Knight** (`5` turns) summons defect when their pact expires. Undead regenerate in cities/territory and earn Veteran promotions.
</details>

---

## 5. Key Terms, Mana, Spellbook & Tarot Deck

### Core Terms (Read First)
- **Rung (`1–5`):** Your sphere's mastery tier, unlocked by researching your sphere's magic ladder (*Life Magic*, *Nature Magic*, *Sorcery*, *Death Magic*, or *Chaos Magic* is auto-granted for **Rung 1** once you found a city). Each Rung above 1 adds **`+50` Mana cap**, unlocks higher spell rarities, and boosts Hero stats (`+2` Power, `+5` Fortitude per Rung).
- **Mana:** Your arcane energy pool (`Cur / Max`) used to summon creatures, cast spells, and fuel magic items. Base cap is **`200`**, plus **`+50`** per Rung above 1, **`+50`** with a discovered **Lamp**, and **`+50`** per held **Sphere Ring**.
- **Net Mana (`Income − Upkeep`):** Mana gained each turn after paying upkeep on **summoned** creatures and crafted magic items. Summon upkeep uses the rounded-log curve **`1, 1, 2, 2, 3` Mana/turn** for Rungs `1–5` (`ceil(Rung / 2)`), **Wands** pay **`1`/turn total for 3 charges** (`0.33`/charge), **Scrolls & Potions** pay **`1`/turn each**, and **Artifacts & Rings pay `0`/turn**. Combined summon + item upkeep is capped at **`<= 50%` of gross Mana income** (`gross / 2`). *Example:* With **Mana `180/250`**, **Income `+34/t`**, one Rung-5 (`3`) + two Rung-3 (`2` each) + one Rung-1 (`1`) summon (`8/t`), plus one 3-charge Wand (`1/t`) and one Scroll (`1/t`), **Total Upkeep = `-10/t`** (under the `17/t` cap) and **Net Mana = `+24/t`**. Negative Net Mana drains your pool and eventually releases a summon.
- **Civ Alignment vs. Resonance Spectrum:** **Civ Alignment** is your wizard's moral faction (*Life* Good, *Nature* Good/Neutral, *Sorcery* Neutral, *Chaos* Neutral/Evil, *Death* Evil). **Resonance Spectrum** (*Spark → Resonance → Convergence*, planned in [`docs/cut_scenes.md`](docs/cut_scenes.md)) describes matching Tarot/world tags (*Domain × Polarity × Tier*) for combo bonuses — the two systems are separate.

### Unified MagicMenu Hub (`j`)
- **`j` → Heroes:** **Artifacts & Vault**, **Fate Cards**, **Status / Tags**, and **Control Lycanthrope** (`40` Mana).
- **`j` → Artifacts:** Hero-bound Wave 2 **Artifacts** (`20` relic cards), Heirloom Vault (`x/4`), and **Purify / Corrupt** (`21 / 34 / 55` Mana).
- **`j` → Items:** **Artifacts** (Lamps + Sphere Rings), city-crafted **Items** (Potions, Scrolls, Wands), **Alchemy (`2:1`)**, and **Status / Tags**.
- **`j` → Spells (4 categories):** **Summon Creatures** (up to your unlocked **Rung `1–5`**; `29` creatures are summon-only; both **Sorcery** and **Chaos** can summon **Djinn**), **Divination / Arcane**, **Attack / Curse**, and **Protection / Boon** (`138` core illustrated spells + **30-spell parity pack: `Sorcery +4, Death +7, Chaos +4`**).

### Current Tarot Fate Deck (`j` → `Heroes` → `Fate Cards`) — 3-State Resonance Loop
- **78-Card Deck & Omen Pool:** Each civ draws from **22 Major Arcana** (`1–22`) and **56 Minor Arcana** (*Wands*, *Cups*, *Swords*, *Pentacles*), with the **lowest-ranked `2` unspent cards** held in the **Abyssal Omen Reserve** and rolled into `MomOmenPool[78]` at Age rollover (biasing the next Age's first Minor draw).
- **Readable Previews (`[Keep]` / `[Exhaust Now]`):** Selecting any card slot (`1–5`) or **Inspect Next Card** opens **`MomCardPreview`** showing exact card name, **Upright/Reversed**, **Sphere**, **State & Synergy score**, **Passive Aura**, **`125%` Exhaust Burst**, and **`25`-turn duration** *before* anything is consumed.
- **Dormant → Passive Ensemble → `125%` Exhaust:** Dealt Age cards stay **Dormant** (zero passive bonus) until your first play breaks the Seal (`MomTarotAnchor`). Synergizing unspent cards stack **log-additive Passive Ensembles** (`floor(log2(1+w))`), while exhausting a card fires its one-shot effect plus a **`25`-turn empire-wide `125%` burst** and removes its passive.
- **Bonus Draws & Reactions:** Extra draws come from Dungeons, Baddie Towers, Fame milestones (`10/20/30`), and the *Ring of Fate*. **Major Arcana 1–10** also trigger automatic **Astrology Reactions** to matching World Omens.
- **Overlord Threat Deck:** Separate from your hand, whenever **Abyss Pressure** crosses `15, 30, 45...`, the Dark Queen plays one of **3 Threat cards** (*Wandering Monster*, *Shadow Ambush*, *Mana Drain*) — counterable by **The Hierophant**. Clearing Dungeons or Baddie Towers drains `-10` threat.

---

## 6. Five Sphere Rings & Magic Items

### Five Wonder-Forged Sphere Artifact Rings
Each sphere has one iconic Wonder that forges one of the world's **5 unique Sphere Rings** (*rolled stats + Sphere Prefix + 1 of 7 unique Mythic Suffixes: **Phoenix**, **Arcanist**, **Delver**, **Fate**, **Sovereign**, **Forge**, or **Slayer***; original design notes live in [`inspirations.md`](inspirations.md)). Inspect forged Rings under **`j` → `Items` → `Artifacts`**, and Hero-bound Wave 2 Artifacts under **`j` → `Artifacts`**.

| Sphere | Iconic Wonder | Prerequisite Advance | Production Cost | Forged Artifact |
|---|---|---|---:|---|
| **Life** | **Celestial Beacon** | **Life Lore** | `2800` | Unique **Sphere Ring** |
| **Nature** | **Gaia's Shrine** | **Nature Lore** | `2600` | Unique **Sphere Ring** |
| **Sorcery** | **Mystic X's Tower** | **Astrology** | `2400` | Unique **Sphere Ring** |
| **Death** | **Wall of Bone** | **Death Lore** | `2800` | Unique **Sphere Ring** |
| **Chaos** | **Forge of Chaos** | **Chaos Lore** | `2800` | Unique **Sphere Ring** |

- **Conquest & Stacking:** Defeating an enemy Ring-bearer transfers the Ring to you. Multiple Rings unlock **overlap cascades**, **Triad Resonance** (`>= 3` Rings: decay immunity + `+10` Mana/turn), and **5-Ring Convergence** (`+25` Mana/turn, Limited Wish, and **Dark Queen Shatter** victory).
- **Bonus Wonder Movie Proof:** Completing **Rune of Rulership** *(Prereq: **Rune Lore**, Cost `2700`)* is wired in `uniticon.txt:438` to [`MOM_RUNE_OF_RULERSHIP.avi`](scen0000/default/videos/MOM_RUNE_OF_RULERSHIP.avi) — the mod's **data-only Wonder movie proof**. See [`docs/cut_scenes.md`](docs/cut_scenes.md) for the inter-Age cut scene plan.

### Tactical Magic Items

| Item | Types | Mana cost (upfront) | Upkeep | Limit | Who can use it |
|---|---:|---|---|---|---|
| **Potions** | 6 | 10 | `1`/t each | 5 | **Universal** (any stack) |
| **Sphere Scrolls** | 25 (`5`/sphere) | 25 | `1`/t each | 5 | **Tier 1+ caster** (`Apprentice`+) |
| **Sphere Wands** | 15 (`3`/sphere) | 35 per charge | `1`/t total (**3 charges**) | 2 wands, **3 charges each** | **Tier 2+ caster** (`Mage`+; no `Apprentice`) |
| **Artifacts & Rings** | 20 cards + 5 Rings | Wonder / delve | **`0`/t** | Vault `4` | Equipped Heroes / Ring-bearers |

- **6 Universal Potions:** `Healing`, `Iron Skin`, `Mana Surge`, `Acid`, `Speed`, and `Strength` *(plus **Expedition Torches**, gated by Pitch/Wetlands)*.
- **3-Tier Arcane Caster Ladder (flat `6` Attack across all 3 tiers):** Caster power lives in held magic items and innate spells, not melee:
  - **Tier 1 — `Apprentice` (`15 HP / 6 Atk / 8 Def`):** **Scrolls only** (cannot fire Wands).
  - **Tier 2 — `Mage` (`20 HP / 6 Atk / 10 Def`), `War Mage`, `Warlock`, `Priest`, `Druid`:** **Scrolls + Wands (`1×` = `10` HP/shot)**.
  - **Tier 3 — 13 Magic Caster Heroes, `Plethon` (Age 6–7 Avatar), & `Lich` (`Hades`):** **Scrolls + Wands (`2×` = `5` HP/shot) + `mageRange = 2` + 1 free sphere innate spell per encounter** (`Life` 12 vs. evil / 6, `Nature` 8, `Sorcery` 10, `Chaos` 6+d9, `Death` 8 + heal 4). Buildable `UNIT_ARCH_MAGE` is retired in `v11.0.0`. Eligible magic Heroes: `Aerie`, `Elana`, `Greyfairer`, `Jaer`, `Malleus`, `Morgana`, `Mystic X`, `Ravashack`, `Reywind`, `Serena`, `Valana`, `Yramrag`, `Zaldron`, plus temporary Age 6–7 Avatar `Plethon`.
- **Consumption & Recharge:** Scrolls are single-use unless preserved by a Ring effect. Wands hold **3 charges** (`10` HP/shot for Tier 2; `5` HP/shot = **6 shots** for Tier 3); building a matching wand in the same city recharges an existing one up to the cap.

---

## 7. Dual Planes, the Abyss (Hades) & Shades

- Press **`v`** to switch between **Arcanus** and **the Abyss (Hades)**, or to cross a paired **Planar Portal** with a selected army.
- **Mirrored World & Sicily *(engine feature, not inside `mom.zip`)*:** The Abyss mirrors Arcanus coastlines and rivers as dead land, deep trenches, and volcanic **magma rift vents**. The Aegean/Mediterranean map also adds triangular **Sicily** across the **Strait of Messina**.
- **Gaia Daylight Chip (`MomAbyssStageTick`):** The Abyss is **Hades's (`Lich`)** sunlight. Outside `TERRAIN_DEAD` (`17`) when `MomAbyssNightActive == 0` (**Gaia daylight**), **`UNIT_VAMPIRE`** takes **`2` HP/round** chip and **`UNIT_LICH` (`Hades`)** takes **`1` HP/round** (clamped `>= 1` HP). During *28 Days of Night* (`MomAbyssNightActive == 1`), both take **`0`** daylight chip.
- **Hades Shades (Death & Dark-Aligned Divination):** Roaming Shades spawn near Abyss dungeon sites every **12 rounds** (up to **6 active**) using dedicated **`UNIT_SHADE`** (`GU267`). Moving a **spellcaster** onto a Shade as **Death** or a **Dark-aligned** civ communes once per round for **`+15` Mana** and **`+35` Gold**.
- **Underdark Dungeons & Expedition Torches:** Entering a dungeon offers **Breach & Fight**, **Search for Treasure**, or **Scout & Bypass**. Carrying **Expedition Torches** grants `+50%` delve Gold, `+15` Mana, and `50%` encounter bypass (`+25%` loot / `15` HP opening hit at Baddie Towers), plus `+1` Attack on Dead terrain at Night.
- **Abyssal Mist Swaps & Dead-Land Sustenance:** Aligned Death civs cede `max(1, floor(cities * 0.05))` weakest border city per Age (3+) into the Mist (floors at `1` lone tower), swapping a **`3×3`** region (**`5×5`** at pop **`5+`**) between planes and seeding `~50%` initial blight (`TERRAIN_DEAD`). Cities on Dead terrain yield **`+15` Gold/turn** for Death (or any civ importing **Soil**, **Coal**, or **Lumber**); unsupplied non-Death civs pay **`-10` Gold/turn**.

---

## 8. Wetlands, Resources & Terminology

### In-Game Display Names

| Familiar CTP2 Term | In-Game Masters of Mystras Name |
|---|---|
| Grassland | **Prairie** |
| Desert | **Sand Dunes** |
| Brown Hill | **Desert Hills** |
| Swamp | **Wetlands** |
| Advanced Farms | **Enchanted Terraces** |
| Advanced Mines | **Runic Shafts** |
| Railroad | **Enchanted Road** |

### Strategic Resources
Cities automatically unlock resource-gated units and guild buildings once a resource is mined locally (or imported by caravan). **Wetlands** include tar pits; **Pitch** spawns along Prairie / Sand Dunes / Wetlands borders, and **Wetlands within 2 tiles** (or Pitch) unlocks **Expedition Torches** and **Infernal Devices**.

| Resource | Terrain | Effect / Unlock |
|---|---|---|
| **Mithril** | Desert Hills | Unlocks **Paladins**, **Crystal Golems**, **Power Forge**; `+2` Defense & Veteran forging |
| **Adamantium** | Mountains | Unlocks **Iron Golems**, **Dwarf / Dark Dwarf Runesmiths**, **Mechanicians' Guild**; `+2` Atk / `+1` Def & Veteran forging |
| **Iron Ore** | Brown Mountains | `+1` Attack across armies |
| **Mana Crystal** | Hills | Unlocks **Beacon of Wisdom** (`+Mana`) |
| **Wizard's Leaf** | Forest | `+2` HP passive regeneration/turn for wounded mortals |
| **Silver** | Desert Hills / Brown Mountains | Essential Werewolf counter (`+2` damage; non-Silver deals `1`); guaranteed vein at Age 3 if none held |
| **Nightshade** | Wetlands | `+2` Attack for **Death** and **Chaos** |
| **Pitch** | Wetlands (tar pits) | `+2` Ranged Attack, counters Night penalty, unlocks **Torches** & **Infernal Devices** |

*Between-ages geological upheavals (`Age 2+`) enrich empty Arcanus tiles without overwriting existing deposits. **Fame** from Dungeons (`+2`), Baddie Towers (`+3`), and captures triggers rewards at `10/20/30` Fame; stacks of `3+` distinct unit types gain `+1` Combined-Arms Morale Attack.*

### The Agora, Fiat Debt & Clamped Bank Runs
- **The Agora (`Merchant's Guild`):** Requires **Gold** plus Mines within 2 tiles or local Gold collection.
- **Fiat Stimulus:** With **Economics**, Gold, and an Agora, gain **`+25` Gold/turn** per Agora — with a **`3%`/turn** risk of a **Bank Run** (blocked by *Bank Shield* Tarot effects). Losses cap at **`60` Gold** and are **clamped to your treasury** so gold never underflows below zero.

---

## 9. Ages, "28 Days of Night" & Fate Schedule

Researching advances moves **you** into the next Age. Two clocks run together:
- **Your personal Age** determines your **Fate Card draws** (and future inter-Age cut scenes in [`docs/cut_scenes.md`](docs/cut_scenes.md)).
- **The most advanced living civ's Age** drives the global **Abyss Night cycle** and Dark Queen escalation.

| Age | Advances Needed *(from prior Age)* | Night Cycle *(world clock)* | New Threats & World Changes | Fate Draw & Abyssal Omen Pool | What to Prepare |
|---:|---:|---|---|---|---|
| **1** | Start (`0`) | **0 of 12** *(Endless Day)* | Opening expansion | **5 cards** *(1M+4m; +1 public decree)* | Found capital with **Peasants**, secure **Iron** / **Wizard's Leaf**, draft opening hand |
| **2** | **`3`** | **0 of 12** *(Holding Eclipse omen; [`MOM_ABYSS_ECLIPSE.avi`](scen0000/default/videos/MOM_ABYSS_ECLIPSE.avi))* | **Abyssal Obelisk & Portal** open with holding Eclipse; geological upheavals begin | **3 cards** *(3m; +1 decree)* | Connect **Mithril**, **Adamantium**, and **Gold** caravans |
| **3** | **`3`** | **2 of 12** *(2 goes: 1/1)* | **Werewolves**, **Lilith (Cursed Daughter)** leading the **5 Vampire Brides** (*Lilith, Selene, Vespera, Carmilla, Valentina*; distinct from oceanic sea-siren `Sirena`), *Dark Omen* curses, Mist swaps start | **2 cards** *(2m; +1 decree)* | Secure **Silver** & **Pitch / Torches**; forge sphere **Rings** |
| **4** | **`2`** | **3 of 12** *(2 goes: 1/2)* | **Death Knight** rises (independent Lord) | **1 card** *(1M; +1 decree)* | Reinforce borders; clear Underdark Dungeons to trim threat |
| **5** | **`1`** | **5 of 12** *(2 goes: 2/3)* | **Vampire Lord** awakens **with returning Vampire Brides** (2-wave combo) | **1 card** *(1m; +1 decree)* | Supply Abyss outposts with **Soil / Coal / Lumber** |
| **6** | **`1`** | **8 of 12** *(2 goes: 4/4)* | **Lich (Hades)** emerges; deeper creeping blight | **1 card** *(1m; +1 decree)* | Consolidate Rings & prepare anti-undead armies |
| **7+** | **`1`** | **10 of 12** *(2 goes: 5/5, until portal sealed)* | **The Dark Queen (Tiamat)** walks Gaia | **1 card** *(1M; +1 decree; final 8 belong to Dark Queen)* | Unite all **5 Sphere Rings** or slay her & seal the portal |

> **Persephone (Day / Spring) ↔ Hades (Full Moon / *28 Days of Night*):** Starting in Age 3, every 12-round world clock splits **Hades / Full Moon** night into **2 goes** with at least **`1` Persephone / Day** cycle separating each run (`0, 0, 1/1, 1/2, 2/3, 4/4, 5/5`). At Age 7+ that plays as **5 nights, 1 day, 5 nights, 1 day**. During **Hades / Full Moon** (`MomAbyssNightActive == 1`), **one unified mana rule** drains **`-2` mana/t** (`-1/t` with Eleusinian Mysteries when `Arete >= 1`), lifting to **`0/t`** when **Persephone / Day** returns.

- **Night Modifiers (`TERRAIN_DEAD`):** Barbarians, **Death**, and **Chaos** gain **`+2` Atk / `+2` Ranged / `+2` Def**. **Life**, **Nature**, and **Sorcery** suffer **`-1` Attack** unless carrying **Pitch** or **Expedition Torches** (Torches flip it to **`+1` Attack**).
- **Three-Wizard Major Wish:** Once `3+` living wizards reach Rung `2+` in Age `3+`, a rare **Major Wish** cataclysm can open a **Domain of Dread** near borders.

---

## 10. Troubleshooting & Further Reading

- **`j` does not open MAGIC STATUS:** Confirm: (1) you launched the MoM-compatible engine binary (not stock `ctp2.exe`), (2) you selected **The Masters of Magic Mod → Masters of Magic for CTP2** in a **fresh** game, (3) `Scenarios/mom/packlist.txt` exists, (4) no modal dialog is currently blocking input, and (5) you tried clicking the bottom-left radial Spellbook button as well as pressing `j`.
- **Navigation & `Back` buttons:** Spellbook confirmations (`MomSpellConfirm_*`, `137` pages), `<5`-arm summon pickers (`MomSummonPick_*`, `10` pages), and core Magic hubs include **`Back`** buttons (returning to the parent hub). On the single 5-arm ceiling page (`MomSpellConfirm_9`, Planar Travel), `Close` returns directly to the Life hub.
- **Outdated `docs/` pages:** Legacy MkDocs pages under `docs/` still describe v7.x rules (buildable Settlers, *Spell of Mastery*). Use this guide and [README.md](README.md) instead.
- **Further Reading:** [README.md](README.md) (storefront, release status & 9 spritesheets) · [Contributing](docs/contributing.md) (build, sync-check & packaging) · [`docs/cut_scenes.md`](docs/cut_scenes.md) (inter-Age cut scenes, `MOM_RUNE_OF_RULERSHIP.avi` Wonder proof & decaying Fate deck spec) · [CHANGELOG.md](CHANGELOG.md) (release history) · [inspirations.md](inspirations.md) (design thesis & attribution)

---
description: 'Craftable items and discovered vessels (Lamps, Potions, Rings, Wands, Scrolls): pre-derived Sphere-gated roster, upfront Mana build costs, non-healing HP as charges, CantBeAttacked stack deployment, and vertical J-menu access.'
---

***definitions***

- :Vessel: is a unit representing a magic item or artifact (per [[earned-powers-and-counterplay]], because CTP2 has no inventory).
- :ChargeHP: is using `MaxHP` (`10` HP per charge) as a persistent, visible charge counter that never heals.
- :Consumable: is a 1-use :Vessel: (`MaxHP 10`) destroyed on activation (`KillUnit`).
- :MultiCharge: is a multi-use :Vessel: (`MaxHP 30` = 3 charges) that loses `10` HP per use and is destroyed when HP reaches `0`.
- :Lamp: is a discovered wildcard-wish :Vessel: (`UNIT_LAMP`). Never city-buildable; grants `3` minor wishes chosen at use time, then expires.
- :Potion: is a city-built universal :Consumable: alchemical :Vessel: (`MaxHP 10`, global cap `5` total across all potions, `10` Mana on build), activated via `'j'` -> `Potions` for a 1-turn stack buff (or reactive `<50%` HP heal / `StartCombat` Acid splash), and lootable on conquest.
- :Scroll: is a city-built Sphere-gated :Consumable: :Vessel: (`MaxHP 10`, `1` charge, global cap `5` units, `25` Mana on build, `5` per Sphere = `25` total), usable by any unit in combat before vanishing (Sorcery Ring can save 1/combat), and lootable on conquest.
- :Wand: is a city-built Sphere-gated :MultiCharge: offensive :Vessel: (`MaxHP 30`, up to `3` charges, global cap `2` units, `35` Mana per charge on build, `3` per Sphere = `15` total), usable only by Wizards and Spellcasting Heroes (`MomIsSpellcaster`), and lootable on conquest.
- :Ring: is one of **5 unique Wonder-forged Highlander Artifact Rings** (`UNIT_RING_MIGHT`, `1` per Sphere — NOT city-buildable; classified as an **Artifact Vessel** under `'j'` -> `Relics & Items` -> `Artifacts`), with eternal `+1/+2/+3` combinatorial Hero stats (`<= +3` hard cap), Age & Mana-store ForgePower scaling, multi-Age power decay (suspended by Triad Resonance), a unique budgeted combinatorial `(Stat Archetype, Sphere Prefix, Mythic Suffix)` roll per game, **10 two-color Venn-Diagram overlap cascades**, and **5-Ring Highlander Convergence** (Living Mana Stone + Limited Wish + Dark Queen Shatter Endgame). See [[highlander-rings-use-cases.md]].

***requirements***

**Magic SHALL be partitioned across five distinct lanes (no wildcard Scrolls/Wands — on-the-fly spell flexibility belongs exclusively to Mana Stones; Lamps and Highlander Rings are Artifact Vessels, not city-crafted items):**

| Lane | Source | Choice Timing | Uses | Upfront Mana Cost | Global Cap | Portable |
|---|---|---|---|---|---|---|
| **Cast Spells** (`J` menu) | Live mana pool + Mana Stones | At cast time (wildcard) | Unlimited (mana-gated) | Per spell | — | Global |
| **Lamps** (Artifact) | Rare Goody Hut / freed Efreet (`CantBuild`) | At wish time (`Riches`, `Power`, `Servant`) | 3 wishes (`MaxHP 30`), expires | `0` | — | Anchored (`MaxMovePoints 0`) |
| **Highlander Rings** (Artifact, `5` unique) | Wonder-forged (`1`/Sphere, never city-built) | Budgeted combinatorial roll (`+1/+2/+3` Stat + Sphere Prefix + unique Mythic Suffix) | Eternal (Age/Mana `ForgePower`, multi-Age decay, Triad immunity) | `0` (Wonder + Mana store scaling) | `5` world total (`1`/Sphere) | Borne Artifact (`CantBeAttacked`, lootable) |
| **Potions** (`6` universal) | City-built (Shields + Mana) | Pre-derived color-coded vial | 1 use (`MaxHP 10`) | `10` Mana | `5` total | Borne (`CantBeAttacked`) |
| **Scrolls** (`25` = `5`/Sphere) | City-built (Shields + Mana, `CivilisationOnly`) | Pre-derived Sphere spell | 1 use (`MaxHP 10`) | `25` Mana | `5` total | Borne (`CantBeAttacked`) |
| **Wands** (`15` = `3`/Sphere) | City-built (Shields + Mana, `CivilisationOnly`) | Pre-derived Sphere bolt | Up to 3 charges (`MaxHP 30`, +1/build) | `35` Mana/charge | `2` total | Borne (`CantBeAttacked`) |

**Universal Potions (`6` units, activated via `'j'` -> `Potions` 2-page menu for 1-turn buffs):**
- `UNIT_POTION_HEALING` (`ADVANCE_POTTERY`, **Blue**): Heal stack `+15 HP` (also reactive `<50% HP` in `RunCombat`).
- `UNIT_POTION_POISON` (internal ID kept for save compat; displayed as **Potion of Acid**, `ADVANCE_ALCHEMY`, **Yellowish**): `15` corrosive splash dmg in `StartCombat` or enemy `-2` Defense on activation.
- `UNIT_POTION_STRENGTH` (`ADVANCE_ALCHEMY`, **Red**): `+2` Attack to stacked allies for 1 turn.
- `UNIT_POTION_SPEED` (`ADVANCE_ALCHEMY`, **Bright Orange**): `+1` Movement (`+100` MP) to stacked allies for 1 turn.
- `UNIT_POTION_IRON_SKIN` (`ADVANCE_ALCHEMY`, **Silver**): `+2` Defense to stacked allies for 1 turn.
- `UNIT_POTION_MANA_SURGE` (`ADVANCE_ALCHEMY`, **Violet**): Instant `+30` Mana to `MomMagicCur[p]`.
*(Expedition Torches `UNIT_POTION_TORCH` remains dungeon/Abyss gear; `UNIT_POTION_GREEK_FIRE` remains build-blocked for save compatibility.)*

**Sphere-Gated Scrolls (`25` total = `5` per Sphere, `1` charge, any unit, `25` Mana):**
- **Life:** `STAR_FIRES` (`LIFE_MAGIC`), `BLESS` (`LIFE_MAGIC`), `DISPEL_EVIL` (`LIFE_LORE`), `HEROISM` (`LIFE_LORE`), `LIONHEART` (`LIFE_ADEPT`).
- **Nature:** `WEB` (`NATURE_MAGIC`), `EARTH_TO_MUD` (`NATURE_MAGIC`), `ICE_BOLT` (`NATURE_LORE`), `CRACKS_CALL` (`NATURE_LORE`), `PETRIFY` (`NATURE_ADEPT`).
- **Sorcery:** `CONFUSION` (`SORCERY`), `VERTIGO` (`SORCERY`), `PSIONIC_BLAST` (`SORCEROUS_LORE`), `LIGHTNING` (`SORCEROUS_LORE`), `BANISH` (`SORCERY_ADEPT`).
- **Death:** `WEAKNESS` (`DEATH_MAGIC`), `CLOAK_OF_FEAR` (`DEATH_MAGIC`), `BLACK_SLEEP` (`DEATH_LORE`), `LIFE_DRAIN` (`DEATH_LORE`), `BERSERK` (`DEATH_ADEPT`).
- **Chaos:** `FIRE_BOLT` (`CHAOS_MAGIC`), `SHATTER` (`CHAOS_MAGIC`), `FIREBALL` (`CHAOS_LORE`), `FLAME_BLADE` (`CHAOS_LORE`), `WARP_LIGHTNING` (`CHAOS_ADEPT`).

**Sphere-Gated Wands (`15` total = `3` per Sphere, `3` charges / `30` HP, casters only, `35` Mana/charge):**
- **Life:** `STAR_FIRES` (`LIFE_MAGIC`), `DISPEL_EVIL` (`LIFE_LORE`), `RADIANCE` (`LIFE_ADEPT`).
- **Nature:** `ICE_BOLTS` (`NATURE_MAGIC`), `WEBS` (`NATURE_LORE`), `PETRIFICATION` (`NATURE_ADEPT`).
- **Sorcery:** `PSIONIC_BLAST` (`SORCERY`), `LIGHTNING` (`SORCEROUS_LORE`), `MIND_STORM` (`SORCERY_ADEPT`).
- **Death:** `WEAKNESS` (`DEATH_MAGIC`), `LIFE_DRAIN` (`DEATH_LORE`), `BLACK_WIND` (`DEATH_ADEPT`).
- **Chaos:** `FIREBALLS` (`CHAOS_MAGIC`), `LIGHTNING_BOLT` (`CHAOS_LORE`), `DOOM_BOLTS` (`CHAOS_ADEPT`).

**`UNIT_LAMP` SHALL NOT be city-buildable.**
- `Units.txt`: `CantBuild` set, `EnableAdvance` omitted.
- Acquisition: rare Goody Hut discovery (`~5%` on `CAUSE_NEW_ARMY_GOODY_HUT` when player does not hold a Lamp) or freed when a bound `UNIT_EFREET` dies/disbands.
- Expiration: `MaxHP 30` (`10` HP per wish). `MomArtifactScan` clamps `UNIT_LAMP` HP to `MomLampWishes[p] * 10` on `BeginTurn` so city/tile healing never restores spent wishes.
- All craftable items (`Potions`, `Rings`, `Wands`, `Scrolls`) carry `CantBeAttacked`, `Civilian`, `CantCaptureCity`, `NoZoc`, `GoodyHutExcluded`, and `Borne` movement (`MaxMovePoints 400`).
- Scrolls and Wands reuse existing base `DefaultSprite` entries (`SPRITE_SCROLL_*`, `SPRITE_WAND_FIREBALLS`, `SPRITE_POTION_*`) while giving every vessel its own unique `ICON_UNIT_*.tga`.

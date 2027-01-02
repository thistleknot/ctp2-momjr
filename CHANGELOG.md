# Changelog

MoM (Masters of Magic) scenario for Call to Power 2. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Entries are grouped by
the dimension they touch, because the control plane is organised that way.

Only player-visible or tool-contract changes are listed. Byte-level regeneration
noise is not a change.

---

## [12.5.0] — 2027-01-01 — Fantasy Leader Pantheon, `GU304..GU316` Mythic `.SPR`s, Xenophon, Sea Peoples, Causal Trade Episodes, Diplomacy & Planar Faith Slice

**Minor release.** Delivers the full `v12.2–v12.5` Hellas expansion wave atop `v12.1.1`:

- **Leader Pantheon & Picker Art (`mom_*-diploflag.tga`, `packicon.tga`, `scenicon.tga`, `civ_str.txt`):** Replaced all 5 sphere leader diplomacy portraits (+ 5 mirror diploflags, `75,018` B RGB555) with fantasy-enhanced Caselli oil portraits matching **Tribes of Physis** (*Sophia*), **Tribes of Gaia** (*Europa*), **Tribes of Theourgia** (*Proclus*), **Tribes of Erebus** (*Minos*), and **Tribes of Chaos** (*Hephaestus*). Re-composited scenario picker art across the trimmed Hypatia backdrop (`10:30–1:30` arc).
- **14/14 Mythic Portraits + `GU304..GU316.SPR` (`Units.txt`, `uniticon.txt`, `wondericon.txt`, `newsprite.txt`):** Generated and installed all 14 dark-fantasy mythic portraits (`apple_of_discord` & `catoblepas` re-rolled cleanly), `13/13` `_A`/`_B` tray icon pairs, and **`13/13` strict `FRPS` `84`-slot `.SPR`s** (`GU304..GU316.SPR`, `edge=0, ij=0, bmin=1.0`, retiring every `# TEMP_PROXY_V121`/`V122` slot).
- **Tileset (`gtset555.til` → `gtset565.til`):** Added painterly Klein `imp 5` (`TILEIMP_FARMS`) and 8 harmonized `ConstructionTiles` (`3,4,6,7,12,13,15,16`), preserving custom imported towers `imp 79` & `imp 82` byte-exact.
- **Heroes & World Events (`mom_mythos_v121.slc`, `mom_v11_polis.slc`):** Added **`UNIT_HERO_XENOPHON`** (`ATK 42/DEF 46/HP 46`, *Anabasis* isolated rally/heal hook, 100% AI parity) and the **Sea Peoples** *White Walkers* domino + Homeguard levy (`MomSphere != 2` spares *Tribes of Gaia*).
- **Trade Drift & Causal Episodes (`mom_turns.slc`, `mom_items.slc`, `mom_episodes.slc`, `mom_campaign_v116.slc`):** Added **Tin** (`TERRAIN_TUNDRA_GOOD_THREE`), **Tyrian Purple / Murex Dye** (`TERRAIN_WATER_BEACH_GOOD_THREE`), and **Agora** (`TILEIMP_TRADING_POST` display text). Added flat 8-bit `MomSupplyMask[8]`, Strange-Mood `MomRingWonderForge` wiring, *Bronze Smithing*, *Agora Bazaar*, *Tyrian Purple & Sea Peoples*, and `k/3` Age mini geo-quests (`MomGeoQuestStepsLeft[8]`, `MomGeoQuestDone[8]`).
- **SLIC Event Expansion (`diplomacy.slc`, `mom_land_events.slc`, `mom_unit_upgrade.slc`, `mom_prestige.slc`, `mom_gating.slc`, `mom_heroic_momentum.slc`):** Sphere-driven diplomacy shadowing base `diplomacy.slc`, `CreateImprovement` / `CutImprovements` tile events, modal-free Bronze→Iron auto-upgrades (`GrantAdvance`), event-edge `MomPolisPrestige[8]` gating `WONDER_OIKOUMENE` (mirrored in `tools/ctp2_generator.py`), and `VictoryMoveOrder` heroic momentum (*Achilles*, *Xenophon*, *Sea Peoples*).
- **Planar & Faith Slice (`mom_func.slc`, `mom_abyss_*.slc`, `mom_prism.slc`, `mom_spellbook_cast.slc`, `mom_ai_magic.slc`, `mom_city_gods.slc`, `mom_hellas_laws.slc`, `mom_campaign_v116.slc`):**
  - *Silver-Cord Recall & Home-Plane Finality:* `MomLordDormantUntil[8]` + `MomLordFinalMask` (Arcanus kills trigger dormancy & quiet Death high-tier spells/summons; `DEAD 17` / caldera kills are permanent).
  - *Planar Field Magic Asymmetry:* depth-0 `MomIsDeepAbyss(loc)`, `MomHasPortalFortAnchor(p)`, `MomAbyssEgressBlocked(p, loc)`, deterministic `Primal` drift (`MomDeriveSeed`), and home-court abjuration drop on `TERRAIN_DEAD (17)`.
  - *Graduated Shrine Desecration & Hubris Omens:* `MomCityGodDesecrated[256]` + `MomGodPenanceStep[8]` across 8 `MomCityGodId` archetypes with Delphi & Red-Box reconsecration.
  - *Hades "Grey Gloom" Stay-Duration Fade:* `MomAbyssStayRounds[64]` (`>= 8r` on `DEAD 17` chips `2 HP` when `HP > 4`).
  - *`MomSealKeyMask[8]` Amulet-Fragment Boss Dials:* cleared Age chokepoints / geo-quests extend Queen wave cooldowns and reduce Abyss pressure.

### Verification
- `tools/ctpedit.py sync-check`: `ALL PASS` (Gates 1–34 + `test_mom_slic.py`)
- `tools/ctpedit.py excel-sync`: `sheets=62`
- `tools/dimension_sheets.py`: `9/9` dimensions `100%` custom mod art (`units: 245/245`, `wonders: 25/25`, `tile_improvements: 23/23`, `0` stock, `0` missing)
- `v12_5_0_final_1x100x1` (`--ai-p1`, `100t`, `ctp2-log.exe`): `1/1 PASS` (`844.0s`, `slic_err=0`, `crashes=0`, `unexp_asserts=0`, `plane_ok=1/1`; `P1:11, Gaia:11, Theourgia:11, Erebus:10 (peak 15), Chaos:2`; `mana:1->69, mithril:3->14, adamant:1->20`)

---

## [12.1.1] — 2027-01-01 — Restore Custom Towers (`imp 79`, `imp 82`), Refined `10:30–1:30` Hypatia Picker Art & README Cleanup

**Patch release.**

- **Tileset (`gtset555.til` → `gtset565.til`):** Restored both custom imported towers byte-exact from `v12.0.0` (`imp 79` `TILEIMP_PLANE_PORTAL` `1,530` B, `imp 82` `TILEIMP_FORTIFICATIONS` `1,590` B; `3,368,110` B, `counts=(290, 221, 407, 31, 167)`). All other `42` `v12.1.0` tileimp updates (`8`, `17`, `23`, `62`, `64`, `73`, `ROAD 200..217`, `MINE TRACKS 300..317`) remain intact.
- **Scenario Picker Art (`packicon.tga`, `scen0000/scenicon.tga`):** Tightened the 5 translucent Caselli leader portraits across the trimmed Hypatia backdrop into a balanced **`10:30, 11:15, 12:00, 12:45, 1:30`** arc (*Hephaestus · Minos · Sophia · Europa · Proclus*), leaving the School of Athens and Hypatia unobstructed (`160×120` 16-bit RGB555, `38,418` B).
- **Docs (`README.md`):** Merged the duplicate `Tile Improvements` table rows into one (`[V12_1_TILEIMPS_SHEET.png] · [tile_improvements.png]`).

---

## [12.1.0] — 2027-01-01 — 44 Custom Tile Improvements, Age 2–5 Chokepoints, 12 Mythic Units & Vessels, Knossos Labyrinth & Neoplatonism Pack

**Minor release.** Closes remaining map/audio seams, populates Ages 2–5 of the 7-Age campaign engine, adds 12 mythic units/vessels + Knossos Labyrinth Wonder, and integrates the 5-part Neoplatonism-inspired mechanics pack:

- **44 Live Tile Improvements (`gtset555.til` → `gtset565.til`, `V12_1_TILEIMPS_SHEET.png`):** Baked `8` bronze/Caselli Klein structures (`PLANE_PORTAL 79`, `FORTIFICATIONS 82`, `ADV FARMS 8`, `ADV MINES 17`, `TRADING_POST 23`, `NETS 62`, `FISHERIES 64`, `PORT 73`) plus `18` `ROAD` (`200..217`, fixing the giant grey slab bug) and `18` `MINE TRACKS` (`300..317`) — byte-exact `3,373,816` B, keeping `FARM 5`, `MINES 14`, and `NATURE_PRESERVE 27` intact. Replaced `SOUND_ID_ELEPHANT` → `SOUND_ID_CREATE_PARKS` (`GXXX05.WAV`) and `SOUND_ID_SCIFI_SCREEN` → `SOUND_ID_CAN_SOOTHSAY` (`GXXX12.WAV`) in `tileimp.txt`.
- **Age 2–5 Campaign Chokepoints & Light Theurgy (`mom_campaign_v116.slc`, `mom_prism.slc`, `scen_str.txt`):** Added *Clashing Rocks*, *Gorgon's Mirror & Grey Sisters*, *Thread of the Labyrinth*, and *Divert the Rivers* (each with 2 choices + `Inaction`, 100% AI parity, `12` strings), plus `Terrain Attunement` and `Offering Synthesis` (zero duplicate meters, `2` strings).
- **12 Mythic Units/Vessels + `WONDER_KNOSSOS_LABYRINTH` (`Units.txt`, `Wonder.txt`, `WonderBuildLists.txt`, `mom_mythos_v121.slc`):** Added `UNIT_SPARTOI`, `UNIT_CETUS`, `UNIT_CALYDONIAN_BOAR`, `UNIT_GRAEAE`, `UNIT_STYMPHALIAN_FLOCK`, `UNIT_CATOBLEPAS`, `UNIT_KHALKOTAUROI`, `UNIT_MARES_OF_DIOMEDES`, `UNIT_HELM_OF_HADES`, `UNIT_PALLADIUM`, `UNIT_KIBISIS_GORGONEION`, `UNIT_APPLE_OF_DISCORD` (on `# TEMP_PROXY_V121` sprites), and `WONDER_KNOSSOS_LABYRINTH` (added to `WONDER_BUILD_LIST_DEFENSE`). Fixed `MomMythosV121KillPre` (`ORDER_SETTLE` `-1` player index crash) via inline `vType` short-circuit.
- **Neoplatonism-Inspired Mechanics Pack (`mom_neoplatonism_v116.slc`, `scenario.slc`):** Added *The Return Debt*, *The Balanced Scale*, *Latent Memory Seeds*, *The Wild Tide*, and *The Unspent Well & Hero Calling* (`0` new DB records, `0` `UnitUserFlag` bits, `0` modals, `0` `KillUnit`, `100%` AI parity, `MomDeriveSeed(12)/(13)`, `>= 2 HP` floor).
- **Docs & Inventory:** Added Greek Myth Reference Index to `docs/future_features.md`; refreshed `mom_dimension_inventory.xlsx` (`sheets=62`) and `docs/img/sheets/*.png` (`9/9` dimensions `100%` mod art, `units: 244/244`, `wonders: 25/25`, `tile_improvements: 23/23`).

### Verification
- `tools/ctpedit.py sync-check`: `ALL PASS` (Gates 1–34 + `test_mom_slic.py`)
- `v12_1_0_final_1x100x1_r7` (`--ai-p1`, `100t`): `1/1 PASS` (`730.7s`, `slic_err=0`, `crashes=0`, `unexp_asserts=0`, `plane_ok=1/1`; `P1:11, Gaia:10, Sorcery:11, Death:8, Chaos:11`)

---

## [12.0.0] — 2027-01-01 — Hellas Total-Conversion Overhaul: 5 Caselli Leaders, 54/54 Goods, 232 Units/Heroes, Prism Magic, Anamnesis & 7-Age Campaign Engine

**Major release.** Full classical Aegean overhaul across art, magic, civic laws, combined-arms warfare, and replayable storytelling:

- **Five-Sphere Aegean Leader Pantheon (`civ_str.txt`, `mom_*-diploflag.tga`):** **Sophia** (*Tribes of Life*), **Europa** (*Tribes of Gaia*, Phoenician Elven Maenad), **Proclus** (*Tribes of Sorcery*), **Minos** (*Tribes of Death*), and **Hephaestus** (*Tribes of Chaos*) — all 5 diplomacy portraits repainted in cohesive oil/Caselli style (`75,018` B RGB555, clean symmetric rounded corners).
- **Total-Conversion Map Art (`54/54` Goods + `Farm`):** All **`54/54` `GG*.SPR`** map goods replaced with custom Caselli resources (`FRPS` `stype=7`, tight `0x0E` shadow, incl. 7-pointed leaf `GG021` Pipeweed, Copper/Mithril/Iron/Coal/Adamantium ores, Heartroot, Sea Silk, Octopus, Jellyfish, Camel, Walrus, Buffalo) plus warm sage/wheat/sienna **`TILEIMP_FARMS`** baked into `gtset555.til` → `gtset565.til`.
- **232/232 Units & Heroes (`GU187`, `GU249`, `GU269–GU270`, `GU286–GU303`):** Rebuilt red-winged 3D `DARK_QUEEN` (`GU187`), `14` lean `7.5`-head humanoids, `7` untangled Bronze-Age/mythic units (`ACHILLES`, `LEONIDAS`, `ARTEMIS`, `PERICLES`, `CYNISCA`, `ALCIBIADES`, `HARPY`), `7` era/tone rebuilds (`DRYAD`, `DAIMON`, `NYMPHS`, `MERFOLK`, `SPEARMEN`, `SWORDSMEN`, `Alexios`), `Death Knight` skull restore & resized `Lamp`, plus **Phase B combined-arms/naval/hero wave** (`HOPLITE`, `SPARTAN_PHALANX`, `PHALANGITE`, `LEGION`, `BALLISTA`, `QUINQUEREME`, `TROJAN_CHARIOT`, `ICARUS`, `ALEXANDER`, `JASON`, `HERACLES`, wired `MEDUSA`, `Trireme` → `SEAFARING`) with `36` tone-gated RGB555 TGAs wired in `uniticon.txt`.
- **3-Layer Prism Magic, `Anamnesis` & Summon Previews (`mom_prism.slc`, `mom_msg.slc`, `mom_summon.slc`):** `Primal` (wild splash, `-25%` mana) · `Measured` (deterministic, earns Divination charges) · `Engineered / Theurgy` (`1.5×` pierce, veteran summons, Tarot flips, blocked by Oracle Silence). Self-rewarding 3-step **`Anamnesis`** ritual (`Esoteric Knowledge` → `Speak with Dead` → `Transmigration`) granting a Tier 4 **2nd spell slot** (`+25%` / `-12.5%` trade-off, refuses bound/immortal heroes). Added **`33` `MomSummonConfirm_*`** preview dialogs with inline `<g:ICON_UNIT_*.tga>` portraits, live stats, and `[Info]` (`LibraryUnit`). Fixed `6` live magic bugs (`Fireball`/`Lightning` text, `Call the Void` `killCount`, `8` Very-Rare `pi<6`, `mom_ai_magic.slc`, `MomTarotBurstRev`, `*_COMMON_A1`/`BOUND` refund).
- **Hellas Laws, 5-Verb Mythic Ledger & 7-Age Campaign Engine (`mom_hellas_laws.slc`, `mom_mythos_v115.slc`, `mom_campaign_v116.slc`):** `11` classical laws (Delphi sanctuary vault, Delian echo, `Kleos`/`Nostos`, `Xenia`, `Lethe`/`Mnemosyne`, `Charon's Obol`, `Two Strifes`, Winter Hearth, Poseidon/Proteus, `Split the Egg`, `Maenad`), **Salamis** coastal `UNIT_WARSHIP` loop & real **Ostracism** tooth, **`JASON`** & **`ALEXANDER`** identities, Delphi **Atonement** & **Last-Resource Grace**, **`IMPROVE_CITADEL_FOUNDRY`** in-place Floating Island upgrade, **`Theft at Mecone` (Prometheus)**, **`Pandora's Jar` & `Pandora's Box` + *Elpis***, **`Persephone`** seasonal enmity, **`Boon of Typhon`**, **`Altar of World Relics`** (`1→3→6` loop), **`Gordian Knot`**, reversible 1-Age **`MomHeroLostUntilAge[64]`**, and the **2-Tier `7`-Age Campaign ↔ Red-Box `1d10` Adventure Engine** (100% AI parity, zero modals, zero new DB records).
- **Docs & Release Hygiene:** Rewrote `README.md` & `QUICKSTART.md` and refreshed `packlist.txt` / `scenario.txt` with clean player-facing blurbs.

---

## [11.3.0] — 2027-01-01 — Tarot 3-State Loop, Hero/Outlier Balance, Gaia Daylight Chip, `Back` Buttons & Nagas Icon

**Minor release.** Includes all `v11.2.0` work (published tag `v11.2.0` had no GitHub Release asset) plus:
- **Tarot 3-State Resonance Loop (`mom_events.slc`, `scen_str.txt`):** Readable `[Keep]` / `[Exhaust Now]` previews across all 78 cards, Dormant until Seal Break (`MomTarotAnchor`), log-additive Passive Ensembles (`floor(log2(1+w))`), lowest-2 Abyssal Omen Reserve rollover + bias, `125%` Exhaust Bursts (`25` turns), and AI parity. Fixed `15` bare `return;` statements (`return 0;`).
- **Full Non-Summon Balance (`Units.txt`):** Rebalanced `5` Age-2/Vampire outliers (`INFERNAL_DEVICE`, `DEATH_KNIGHT`, `WARLOCK`, `WAR_TROLL`, `VAMPIRE` `46/48 HP50`) and all `46` `UNIT_HERO_*` into class HP bands (Warriors `46–54`, Hybrids `40–44`, Casters/Rogues `34–38`).
- **Gaia Daylight Chip (`mom_abyss_stage.slc`):** Outside `TERRAIN_DEAD` (`17`) when `MomAbyssNightActive == 0`, `UNIT_VAMPIRE` takes `2` HP/round and `UNIT_LICH` (`Hades`) takes `1` HP/round (clamped `>= 1` HP).
- **`Back` Buttons (`+147`):** Added across `MomSummonPick_*` (`10`) and `MomSpellConfirm_*` (`137`) alertboxes and upstream `tools/ctp2_generator.py`.
- **Cosmology Lore & `[END]` Fix (`Great_Library.txt`):** Synced `DARK_QUEEN`, `LICH`, `SIRENA`/Lilith, `PHANES`, and `VAMPIRE` entries and restored `30` missing `[END]` delimiters (`UNIT_SHADE_*` through `UNIT_NYX_*`, fixing `greatlibrary.cpp:264` `k_MAX_GL_ENTRY` overflow).
- **Art & Docs:** Dedicated sea-serpent `ICON_CONCEPT_SPELL_NAGAS.tga` (`uniticon.txt:656`), thematic mission statement in `scenario.txt`, refreshed `README.md`, `QUICKSTART.md`, and all `9/9` sprite sheets (`222/222` units, `0` stock, `0` missing).

### Verification
- `tools/ctpedit.py sync-check`: `ALL PASS` (Gates 1–34 clean)
- `tools/dimension_sheets.py`: `9/9` dimensions `100%` mod art (`222/222` units)
- `tools/ctpedit.py excel-sync`: `sheets=62`
- `v11_3_0_ai_1x100x1_r3` (`--ai-p1`, `100t`): `1/1 PASS` (`rc=0`, `8m 54s`, `slic_err=0`, `crashes=0`, `P1:11, P2:11, P3:11, P4:8, P5:11`)

---

## [11.2.0] — 2027-01-01 — 5-Sphere Spirit Roles, Phanes/Nyx, 5 Sphere Wands, Tray Icons & `Age -> Advance -> Unlock`

**Minor release.** Adds 6 new units (`UNIT_SHADE`, `UNIT_DRYAD`, `UNIT_DAIMON`, dual-sphere `Life ∩ Nature` `UNIT_NEMEAN_LION`, `UNIT_PHANES`, `UNIT_NYX`), re-themes `UNIT_PHANTOM_WARRIORS` to **Aetherial Warriors** (`GU267`), splits `GU198.SPR` into **5 sphere-distinct Wands (`GU274..GU278`)** across all 15 wands, installs **`416` `32×24` / `24×18` RGB555 bottom-tray icons**, restores `v8.4.3` `DARK_QUEEN` & `LICH` portraits, restyles **`MUSE_CLIO`** (`muse_clio_v2`), remediates **`Age -> Advance -> Unlock`** across all 138 core spells / 16 v10 bonus spells / disaster counters / dead tech chains, and fixes `5/5` non-short-circuit `IsPlayerAlive && HasAdvance` guards in `mom_v11_polis.slc`.

### Verification
- `tools/ctpedit.py sync-check`: `ALL PASS` (Gates 1–34 clean)
- `tools/dimension_sheets.py`: `9/9` dimensions `100%` mod art (`222/222` units, `LargeIcon` fix)
- `tools/ctpedit.py excel-sync`: `sheets=62`
- `v11_2_0_ai_1x100x1_r2` (`--ai-p1`, `100t`): `1/1 PASS` (`slic_err=0`, `crashes=0`, `P1:11, P2:6, P3:12, P4:11, P5:9`)

### Known Cosmetic Follow-Up (`v11.2.1`)
- Realign the 10 Nano Banana waist-up Graces/Muses (plus `CALLIOPE`/`CLIO` crop) and charcoal-grey Wave A/`PHANES` backgrounds onto pure `#000000` full-body Klein style.

---

## [11.1.0] — 2027-01-01 — Wave A Hellas Roster, Oikoumene Wonder & Persephone/Hades Hinge

**Minor release.** Expands the Hellas Campaign with 7 Wave A units, the `Oikoumene` World Wonder, a unified Persephone (Day/Spring) ↔ Hades (Full Moon/Night) mana rule, a live `'j'` `MagicMenu` status line, and single-voice Hellas naming across player-facing docs. (`scenario.slc` remains at `45` modules; `UNIT_HELL_HOUNDS` and unified `Hades` remain intact; `Phanes` / `v11.2.0+` mechanics deferred.)

### Added
- **Wave A Roster (`7` units in `Units.txt`, `uniticon.txt`, `gl_str.txt`, `Great_Library.txt`) + real RGB555 `160×120` TGAs:**
  - `UNIT_TALOS` (`ADVANCE_SORCERY_MAGE`, `CantBuild`, Land, `32/42 FP=2 ARM=2 HP=56`, `pwr=420`, `SPRITE_IRON_GOLEM`, `ICON_UNIT_TALOS.tga`).
  - `UNIT_CHARYBDIS` (`ADVANCE_CHAOS_MAGE`, `CantBuild`, Sea, `30/38 FP=2 ARM=1 HP=58 MOV=100`, `pwr=394`, `SPRITE_SCYLLA`, `ICON_UNIT_CHARYBDIS.tga`).
  - `UNIT_TELCHINES` (`ADVANCE_SORCERY_ADEPT`, buildable, Land, `16/22 FP=1 ARM=1 HP=28 Cost=240`, `SPRITE_DWARF_RUNESMITH`, `ICON_UNIT_TELCHINES.tga`).
  - `UNIT_MAENAD` (`ADVANCE_NATURE_ADEPT`, buildable, Land, `22/14 FP=1 ARM=1 HP=26 Cost=220`, `SPRITE_DRUID`, `ICON_UNIT_MAENAD.tga`).
  - `UNIT_TRITON` (`ADVANCE_LIFE_MAGE`, `CantBuild`, Sea, `24/28 FP=1 ARM=1 HP=42 MOV=300`, `SPRITE_MERFOLK`, `ICON_UNIT_TRITON.tga`).
  - `UNIT_PROTEUS` (`ADVANCE_SORCERY_ADEPT`, `CantBuild`, Sea, `18/22 FP=1 ARM=1 HP=36 MOV=300 VIS=3`, `SPRITE_MERFOLK`, `ICON_UNIT_PROTEUS.tga`).
  - `UNIT_CERBERUS` (`ADVANCE_DEATH_MASTER`, `CantBuild`, cap `1`, Land, `46/48 FP=2 ARM=1 HP=60 MOV=100`, `pwr=564`, `SPRITE_HELL_HOUNDS`, `ICON_UNIT_CERBERUS.tga`; separate from `UNIT_HELL_HOUNDS`).
- **World Wonder `WONDER_OIKOUMENE` (`Wonder.txt`, `wondericon.txt`, `uniticon.txt`, `gl_str.txt`, `Great_Library.txt`, `mom_gating.slc`):** `ADVANCE_NAVIGATION`, `ProductionCost 3600`, `GoldPerWaterTradeRoute 12`, `IncreaseRegard 25`, `NoPollutionUnhappiness`, `+1` soft city-cap bonus in `MomCityCapFor`, real `ICON_WONDER_OIKOUMENE.TGA`.
- **`'j'` `MagicMenu` live status line (`mom_func.slc`, `mom_magic.slc`, `mom_v11_polis.slc`, `mom_msg.slc`, `scen_str.txt`):** Shows `Age | Persephone/Day` vs. `Hades/Full Moon | Moirai | Arete | Blight | Oaths` using hoisted scalar display vars (`MomAgeDisp`, `MomMoiraiDisp`, `MomOathsDisp`), keeping exact `5` alertbox arms (`Close` first).
- **Persephone Spring Event TGA:** Installed `MOM_EVENT_PERSEPHONE_SPRING.tga` (`160×120` RGB555) wired to `MOM_MSG_ABYSS_DAWN_BREAKS`.

### Changed
- **Single Persephone (Day/Spring) ↔ Hades (Full Moon/Night) mana rule (`mom_abyss_stage.slc`, `mom_v11_polis.slc`, `scen_str.txt`):** Removed the contradictory `+6 mana/t` Night surge in `mom_abyss_stage.slc`; `mom_v11_polis.slc` is now the sole mana authority (`-2/t` during Hades / Full Moon, `-1/t` with Eleusinian Mysteries when `Arete >= 1`, `0/t` during Persephone / Day / Spring).
- **Single-voice Hellas naming (`README.md`, `QUICKSTART.md`, `scenario.txt`):** Replaced/softened franchise echoes (`Takhisis`, `Palanthas`, `Morgoth`, `Ravenloft`, `Highlander`, `Dracula`, `HeroQuest`) in player-facing docs in favor of `Tiamat` / Dark Queen, `Gaia`, `Mystras`, unified `Hades`, and `Kosmos`; `inspirations.md` retains attribution echoes.

### All Incorporated Features *(Running Signature)*
- [README.md — Key Features](https://github.com/thistleknot/ctp2-momjr/blob/v11.1.0/README.md#key-features) · [QUICKSTART.md](QUICKSTART.md) · [CHANGELOG.md](CHANGELOG.md)

---

## [11.0.6] — 2026-12-31 — Audit Stabilization, Metatron Rebalance & 18 Dedicated FRPS Unit Sprites

**Patch.** Applies stabilization and hygiene fixes from the Opus & Astra blind audits, rebalances `UNIT_METATRON`, cleanly separates Death (`4`) vs. Chaos (`5`) truce checks, and wires `18` staged `FRPS` `84`-slot unit sprites (`GU238..GU266`).

### Fixed
- **`mom_v11_polis.slc` (Valkyrie, Metatron, Muses, Graces & HUD sync):**
  - Opened `MomV11ValkyrieReclaim` (`BattleAftermath`) to all `5` spheres with `MomValkyrieGlobalCnt < 2` and `curRound >= MomValkyrieCooldown[bOwner]`, incrementing `MomValkyrieGlobalCnt` and setting `MomValkyrieEarned[bOwner] = 1` (added `curRound = GetCurrentRound()`).
  - Moved Valkyrie `12t` cooldown from spawn to **loss detection** (`MomValkyrieEarned[p] == 1 && MomValkyrieOwner[p] == 0`, resetting `MomValkyrieEarned[p] = 0` to prevent deadlock).
  - Added `MomMetatronActive` + `MomMetatronCooldown` (`24t` loss cooldown) to stop instant turn-after-turn `UNIT_METATRON` reprinting.
  - Moved `MomMuseClaimed` / `MomMuseLiveSlot` assignment inside `if (CityIsValid(capC))` via `mPicked` so invalid capitals never orphan a Muse slot.
  - Gated Choral Harmony (`+2 mana/t`) on `graceMuted == 0`.
  - Raised unique/wild `uScanCap` from `200` → `512` (Graces/Muses/Valkyries/Metatron scan and Player 0 Cyclops/Siren scan).
  - Synced `MomMagicCurDisp = MomMagicCur[p]` for human players across Muse/Choral, Clotho, Atropos, Melpomene, and Stygian mana updates.
  - Documented `MomFuriesCurseEnd` as a write-only marker (active penalty is `MomGraceMutedUntil` + `UNIT_FURIES`).
- **`mom_death_pact.slc` (`FinishAttack` + `Battle`):** Split `hitsDeath` (sphere `4` only — nomadic `P0` stand-down & `MomDeathSacrifices`) from `hitsBroker` (spheres `4 || 5`, both cities and units — transactional Dark Queen broker truce when `MomMistPactBroken == 0`).
- **`mom_v10_spells_balance.slc`:** Nested the non-short-circuit `u.valid && u.type` guard on L90 (`Control Lycanthrope`) and reconciled inverted comments on `Blood Tithe` (`-10m`), `Abyssal Pact` (`-25m`), and `Wildfire` (`-15m`) to match actual code debits (no mana math changed).

### Changed
- **`Units.txt` (`UNIT_METATRON`):** Rebalanced from `Attack 62 / Defense 68 / Firepower 3 / Armor 2 / MaxHP 90` → **`Attack 56 / Defense 62 / Firepower 2 / Armor 2 / MaxHP 74`** (`UNIT_HELL_HOUNDS` preserved intact).
- **`README.md`:** Fixed stale `v11.0.1` body/download links → `v11.0.6`.

### Added
- **18 Dedicated `FRPS` `84`-Slot Unit Sprites (`GU238..GU266`, `newsprite.txt`, `Units.txt`):** Installed and wired `GU238` (`SPRITE_HERO_NITOCRIS`), `GU242` (`SPRITE_HERO_PERSEUS`), `GU244` (`SPRITE_HERO_LYSANDER`), `GU247` (`SPRITE_FURIES`), `GU251` (`SPRITE_CHIMERA` v5), `GU252` (`SPRITE_SCYLLA`), `GU255..GU257` (3 Charites), and `GU258..GU266` (9 Olympian Muses, `Calliope = 266`).

### All Incorporated Features *(Running Signature)*
- [README.md — Key Features](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.6/README.md#key-features) · [QUICKSTART.md](QUICKSTART.md) · [CHANGELOG.md](CHANGELOG.md)

---

## [11.0.5] — 2026-12-31 — Greek-Mythic Pantheon Overhaul (Graces, Muses, Moirai, Furies, Valkyries)

**Minor patch.** Overhauls the five interlocking Aegean mythic entities into one cohesive, zero-sum, AI-parity ecosystem (incorporating independent Opus & Astra design reviews):

### Added & Changed
- **3 Globally Unique Charites (`UNIT_GRACE_AGLAIA`, `UNIT_GRACE_EUPHROSYNE`, `UNIT_GRACE_THALIA`):** Dedicated `160×120` RGB555 portraits (`38,418` B each). Max `1/civ`, `3` total across `5` civs, won via balanced `2-of-5` domain milestones with rotating `sOff` tie-break (`Thalia` scaled to `MomCityCapFor(p)`), spawned only during **Clotho Spin**, reclaimed only during **Atropos Cut**. Distinct auras (muted at `Arete == 0` or `6t` Oath-break mute).
- **9 Globally Unique Olympian Muses (`UNIT_MUSE_CALLIOPE` .. `UNIT_MUSE_URANIA`):** Dedicated `160×120` RGB555 portraits (`Calliope` temp until redraw after HTTP `429` reset). Replaces the `12`-Muse reused choir (`max 2/civ`, `9` global). Splits `MomMuseLiveCnt` from `MomMuseOwner` (fixes the `OracleSilence` cap-leak bug). `+3 mana/turn` baseline + domain passives using verified builtins (`Event:AddHappyTimer`, mana, gold, Kleos, Coalition cohesion, Zodiac resonance, Melpomene anti-Fury catharsis).
- **Choral Harmony:** Holding `>= 1` Grace AND `>= 1` Muse alive on active `Arete` grants `+2 mana/turn`.
- **Moirai's Loom (`MomFateOf`):** Replaced per-turn `m % 3` flicker with **3-phase 12-round cycle (`4` turns each):** `0..3` Clotho (Spin), `4..7` Lachesis (Measure), `8..11` Atropos (Cut). Live `MomActiveElement = MomActiveZodiac % 4` (`Fire/Earth/Air/Water`).
- **Targeted Oath-Avenger Furies (`mom_death_pact.slc` + `mom_v11_polis.slc`):** Exempted `UNIT_FURIES` from `MomBarbNoAtkDeath` (`FinishAttack` + `Battle`) and `MomDeathSacrificeTribute` (`+10 mana` pinata fix). Added `MomFuriesCurseEnd[8]`, `MomGraceMutedUntil[8]` (`6t` mute on break), `3` Furies during Lachesis Measure, and Melpomene catharsis (`-1` Fury + `+8 mana`).
- **Cross-Sphere Zero-Sum Valkyries:** Removed `Life/Nature` sphere lock → open to all `5` spheres, global cap `2`, `12t` loss cooldown, `MomValkyrieEarned[p]` tracked.

### All Incorporated Features *(Running Signature)*
- [README.md — Key Features](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.5/README.md#key-features) · [QUICKSTART.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.5/QUICKSTART.md) · [CHANGELOG.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.5/CHANGELOG.md)

---

## [11.0.4] — 2026-12-31 — Cross-Dimension Audit Fixes

**Patch.** Fixes real mismatches surfaced by the post-`v11.0.3` cross-dimension audit across build lists, unit balance, tribe personalities, and non-short-circuit SLIC guards.

### Fixed
- **`UnitBuildLists.txt`:** Removed `9` entries referencing `6` `CantBuild` units (`UNIT_DEMON`, `UNIT_DRACOLICH`, `UNIT_UNDEAD_DRAGON`, `UNIT_WRAITH`, `UNIT_BONE_GOLEM`, `UNIT_LICH`).
- **`Units.txt` (`UNIT_DWARF_CROSSBOW`, `UNIT_DARK_DWARF_CROSSBOW`):** Dialed Tier-0 buildable crossbows from `Attack 19 / Defense 13 / Firepower 2` (`pwr=64.0`) → **`Attack 15 / Defense 12 / Firepower 1`** (`pwr=27.0`), matching `ShieldCost 270` vs. `Minotaur Crossbow` (`pwr=21.0`).
- **`civilisation.txt` (`TRIBES_DEATH #4`):** Swapped `PERSONALITY_NADER` (`Alignment: Good`, `STRATEGY_ECONOMIC_DEFAULT`) → **`PERSONALITY_VLADIMIR_THE_GREAT`** (`Alignment: Evil`, `STRATEGY_MILITARIST_DEFAULT`, `Conquest: Agressive`, `Trustworthiness: Chaotic`).
- **Non-short-circuit SLIC guards:** Converted risky `&&` player/alive guards into nested `if` blocks in `mom_abyss_portal.slc`, `mom_abyss_wardens.slc`, `mom_abyss_curses.slc`, `mom_abyss_dungeons.slc`, and `mom_geology.slc` (leaving `mom_ai_magic.slc` and `u.valid` bulk sweeps for a follow-up if needed).
- **Verified intentional (unchanged):** `Advance.txt`'s `115` duplicated self-prereq lines are how MoM disables base-game techs (`GLHidden`, `GoodyHutExcluded`); `UNIT_HERO_BRAX_THE_DWARF`, `UNIT_DEATH_KNIGHT`, `UNIT_MEDUSA`, and `UNIT_METATRON` are all `CantBuild`.

### All Incorporated Features *(Running Signature)*
- [README.md — Key Features](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.4/README.md#key-features) · [QUICKSTART.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.4/QUICKSTART.md) · [CHANGELOG.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.4/CHANGELOG.md)

---

## [11.0.3] — 2026-12-31 — Wild Cyclops Age-1 Balance Fix

**Patch.** Fixes the Age-1 roaming `UNIT_CYCLOPS` wiping multiple undefended early cities solo (also the primary cause of `t=50-70` `p1_defeated` sim wipes).

### Fixed
- **`mom_v11_polis.slc:1719`:** Delayed wild `Player 0` Cyclops/Siren encounters from **`curRound >= 16` every `16` turns** → **`curRound >= 64` every `24` turns** (Age 2+ / mid-game).
- **`Units.txt:8455-8460` (`UNIT_CYCLOPS`):** Dialed stats from `Attack 42 / Defense 30 / Firepower 2 / Armor 2 / MaxHP 48` → **`Attack 26 / Defense 20 / Firepower 1 / Armor 1 / MaxHP 34`** (threatening classical brute that `2-3` garrison units can defeat, not a solo 2-city deleter).

### All Incorporated Features *(Running Signature)*
- [README.md — Key Features](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.3/README.md#key-features) · [QUICKSTART.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.3/QUICKSTART.md) · [CHANGELOG.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.3/CHANGELOG.md)

---

## [11.0.2] — 2026-12-31 — Transactional Dark Queen Broker Pact & Skeleton-Picket Kinship

**Patch.** Refines the Dark Queen from an unconditional undead ally into an immortal, multi-archetype **power broker** across **both Chaos and Death**, and grants Tribe of Death safe passage past Portal **Skeleton guardian pickets** on blighted tiles while the pact holds.

### Changed
- **Skeleton-Picket Kinship (`mom_death_pact.slc`):** `UNIT_SKELETONS` standing on `MomIsBlightedTile == 1` now grant safe passage to Tribe of Death in both `FinishAttack` and `Battle` while `lordPactHolds == 1 && MomDeathSacrifices < 5 && MomMistPactBroken == 0`.
- **Transactional Dark Queen Broker Pact (`mom_death_pact.slc`):** Replaced the unconditional Death ↔ Dark Queen truce with a conditional broker truce (`MomMistPactBroken == 0`) extended to **both Death (`MomSphere == 4`) and Chaos (`MomSphere == 5`)** — reflecting that the Dark Queen leverages both currents without being undead herself.
- **Cosmology (`AGENTS.md`):** Recorded the Jungian/Dragonlance multi-archetype framing (`Dark Queen = Takhisis/Hekate/Tiamat/Hera`, `Chaos = Sargonnas`, `Hades` channeled with the Death/`Morgoth` current).

### All Incorporated Features *(Running Signature)*
- [README.md — Key Features](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.2/README.md#key-features) · [QUICKSTART.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.2/QUICKSTART.md) · [CHANGELOG.md](https://github.com/thistleknot/ctp2-momjr/blob/v11.0.2/CHANGELOG.md)

---

## [11.0.1] — 2026-12-31 — Engine/SLIC Stability, Fibonacci Soft City Caps, Abyssal Blight Veins, Dark Queen Eclipse Fade-In & 6 Dedicated Portraits

**Patch.** Hardens companion-engine and SLIC stability, replaces hard founding stops with Fibonacci `φ` soft city caps, deepens the **Palanthas Blight Veins** and **5-Sphere Purification Pact** co-op loop, wires **Mine Tracks** / **Milesian Physics** lore and the **Dark Queen fade-in** Eclipse cut scene, and swaps in `6` dedicated RGB555 hero/mythic portraits.

### Fixed
- **Engine Stability *(companion `civctp2-test-agg` binary, not inside `mom.zip`)*:** Fixed dangling handle crash in `ArmyData.cpp:3179` / `GameObj.cpp`, continent recompute `dynarr.h:97` fault across `wldgen.cpp` / `slicfunc.cpp`, `k_MAX_ARMY_SIZE=12` teleport overflow in `ArmyData.cpp:9198/10622`, and `GEA_Improvement` exclusivity in `Player.cpp:5938` (`ImprovementAddTurn`).
- **SLIC Stability (`mom_items.slc`, `mom_ai_magic.slc`, `mom_death_pact.slc`):** Fixed non-short-circuit `IsHumanPlayer` guards (`mom_items.slc:337,1217,1241`), broke the AI full-mana deadlock and added `P0` war check (`mom_ai_magic.slc`), and guarded `!unit[0].valid` plus `< MomMagicMax/2` truce check (`mom_death_pact.slc`).

### Changed
- **Buildable Undead & Fibonacci `φ` Soft City Caps (`mom_gating.slc`, `Units.txt`):** Made `UNIT_ZOMBIES` and `UNIT_SKELETONS` buildable and replaced hard player founding stops / conquest auto-raze with graduated Fibonacci `φ` soft-cap drag (`P0=8`, `Life=13`, `Nature=13`, `Sorcery=8`, `Chaos=8`, `Death=5` with `+3` Abyssal bonus on `TERRAIN_DEAD`; scaled by government multiplier and `+1`/Wonder up to `+3`).
- **Abyssal Co-op, Blight Veins & 5-Sphere Purification Pact (`mom_climate.slc`):** Pulsing connected blight veins with Manhattan distance decay, log-scaled Dark Queen spread power, `MomAbyssTier` `0..3` / `UNIT_INFERNAL_DEVICE` purification triggers, linear `heal_tiles` restoration driving blight down to exact `0`, `2×` blight-tile healing for undead/blight healers, and Skeleton guardian pickets.

### Added
- **Cosmology & Great Library Lore (`Great_Library.txt`, `gl_str.txt`, `tips_str.txt`):** Documented **Mine Tracks**, **Runic Shafts** (`Mithril`/`Adamantium`), and **Milesian Physics** across Great Library entries and loading/gameplay tips.
- **Dark Queen Fade-In Eclipse Cut Scene (`scen0000/default/videos/MOM_ABYSS_ECLIPSE.avi`, `3,040,180` B):** Replaced the eclipse clip with the Dark Queen fade-in cut while preserving the original verbatim at `scen0000/default/videos/legacy/MOM_ABYSS_ECLIPSE_pre_queen.avi` (`1,856,892` B).
- **6 Dedicated RGB555 Unit Portraits (`uniticon.txt`, `docs/img/sheets/units.png`):** Wired dedicated `ICON_UNIT_*.tga` portraits for **Perseus** (`HERO_PERSEUS`), **Lysander** (`HERO_LYSANDER`), **Nitocris** (`HERO_NITOCRIS`), **Furies** (`FURIES`), **Scylla** (`SCYLLA`), and **Chimera** (`CHIMERA`).

### All Incorporated Features *(Running Signature)*
- **5 Arcane Spheres & 3-Tier Caster Ladder** (`Life`, `Nature`, `Sorcery`, `Death`, `Chaos`; `138` spells + `30`-spell parity pack; unified `'j'` `MagicMenu`; Tier 3 Caster Heroes / `Plethon` / `Lich`, retired buildable `Arch Mage`) · **Rounded-Log Mana Upkeep (`1, 1, 2, 2, 3` + `50%` cap)** · **Dual Planes & Two-Go Night Cycle (`1/1`–`5/5`)** with **Palanthas Blight Veins** & **5-Sphere Purification Pact** · **Fibonacci `φ` Soft City Caps** · **20 Wave 2 HeroQuest Artifacts & 5 Wonder-Forged Highlander Rings** · **78-Card Tarot Fate Deck & Abyssal Omen Pool** · **Aegean-Mediterranean Cosmology (`Mystra`) & 3-Part Plethon/Hades/Thera Arc** · **Lilith (Cursed Daughter) & Vampire Court + Werewolves / `Control Lycanthrope`** · **`98/98` Cut Scenes** · **`197/197` Custom Icons (`100%` mod art across all 9 dimensions) & `60/60` Cream-Matched `WATER_BEACH` Tiles**.
- **Reference:** [README.md — Key Features](README.md#key-features) · [QUICKSTART.md](QUICKSTART.md) · [CHANGELOG.md](CHANGELOG.md)

---

## [11.0.0] — 2026-12-31 — Tier 3 Caster Heroes, Plethon Age 6–7 Arc, 60/60 Beaches, 98/98 Cut Scenes & Aegean Cosmology

**Major.** Retires buildable `UNIT_ARCH_MAGE` in favor of Tier 3 Caster Heroes, adds the 3-part **Plethon / Lich Hades / Thera** Age 6–7 arc, unifies the 5-sphere Aegean-Mediterranean cosmology (with `Mystra` and Tarot → Noosphere bridge), ships `60/60` cream-matched `WATER_BEACH` tiles and `98/98` cut scenes, and hardens live SLIC/simulation stability.

### Added
- **Tier 3 Caster Heroes & Signature Relics (`mom_v11_heroes.slc`, `mom_v11_polis.slc`, `mom_heroes.slc`, `mom_artifacts_wave2.slc`):** Lifts Caster Heroes + `UNIT_LICH` to `MomCasterTier == 3` (`mageRange = 2`, `2×` Wands, free 0-mana innate cast), retires buildable `UNIT_ARCH_MAGE` (`CantBuild` + removed from `UnitBuildLists.txt`), adds **Stave of Plethon**, **Bow of Artemis**, and **Sword of Alcibiades**, per-body 2-hit mortality (`MomHeroSaved[50]`), and safe solo-caster replacement in *Trial by Fire*.
- **Plethon Age 6–7 Arc (`mom_abyss_portal.slc`, `Units.txt`, `uniticon.txt`):** Adds `UNIT_HERO_PLETHON` (`MomCasterTier == 3`, exempt from hero cap/lethal-save/vault), spawning on Age 6 first Night (AI parity), reclaiming the Stave, bouncing off the Abyssal Portal, and departing on Age 7 first Daylight leaving the Stave behind.
- **Cut Scenes (`98/98` total):** Adds 3-part Plethon/Hades/Thera arc (`MOM_PLETHON_THERA_DUEL.avi`, `MOM_PLETHON_ARRIVES.avi`, `MOM_PLETHON_DEPARTS.avi`) plus revamped `MOM_RING_NATURE.avi` (wood/vines) and `MOM_RING_SORCERY.avi` (lapis/silver astrolabe).
- **Dark Queen, Lich Hades, Plethon & SF3D Sprite Art:** Bakes 5 Dark Queen/Lich TGAs (`ICON_UNIT_DARK_QUEEN.tga`, `SPRITE_DARK_QUEEN.tga`, `MOM_EVENT_DARK_QUEEN_SUMMONED.tga`, `ICON_CONCEPT_DARK_QUEEN.tga`, `ICON_UNIT_LICH.tga`), `ICON_UNIT_HERO_PLETHON.tga`, 4 new improvement icons (`LONG_WALLS`, `OPUS_CAEMENTICIUM`, `OUTER_PORT`, `SEA_WALL`), and live `84`-slot SF3D sprites (`GU246.SPR` Valkyrie, `GU250.SPR` Sphinx, `GU251.SPR` Chimera).

### Changed
- **`60/60` Cream-Matched `WATER_BEACH` Tiles (`gtset555.til` → `gtset565.til`, `3,367,802` B):** Completes all 60 beach slots via the Phi-66 `sd_xl_turbo` pipeline with cream-sand tone match, preserving all `< 4` stencil masks and `45` stock transitions (`100%` mod art across all 9 dimensions).
- **Aegean-Mediterranean Cosmology & City Pools (`tribe_cities.csv`, `civ_str.txt`, `mom_events.slc`, `mom_noosphere.slc`):** Unified 5-sphere pools (`Life=Doric/Sparta`, `Nature=Phoenician`, `Sorcery=Ionian-Anatolian/Mystra`, `Chaos=Syracusan/Sicilian`, `Death=Post-Thera Minoan`), deduped `civ_str.txt` (`4310 → 4203`), and added Tarot → Noosphere accumulator bridge (`MomTarotNooLum/Shd/Gno`).

### Fixed
- **Live SLIC Stability:** Fixed `mom_turns.slc:305` non-short-circuit `su.valid && su.owner == p`, guarded empty `city[0]` in `mom_city_race.slc:223` & `mom_city_gods.slc:156`, moved `CreateUnit(UNIT_LAMP)` after `KillUnit` in `mom_artifacts.slc:121`, guarded `_PlayerGold` & `-1` bounds in `mom_v11_polis.slc`, deferred `RunCombat post` `KillUnit`s to `BattleAftermath post`, and fixed `p1_def=1` false-positive in `tools/sim/run_sim.py`.

---

## [10.0.5] — 2026-12-30 — Exact Phi-79 Active `WATER_BEACH`, `Lilith (Cursed Daughter)`, 30-Spell Parity & Docs Consolidation

**Patch.** Replaces all `19` active `WATER_BEACH` shoreline tiles using the verbatim 10-pass `PHI79` recipe on clean stock inputs (zoom-cropped + de-weighted `m_transforms`), renames `UNIT_SIRENA` to `Lilith (Cursed Daughter)`, brings `Sorcery`/`Death`/`Chaos` to `30` spells each, and applies the unanimous Opus + Astra docs cleanup.

### Added
- **15-Spell Parity Pack (`mom_v10_spells_balance.slc`, `scenario.slc`, `scen_str.txt`):** Brings **Sorcery (`26→30`, `+4`)**, **Death (`23→30`, `+7`)**, and **Chaos (`26→30`, `+4`)** up to parity with Life (`30`; Nature remains `32`) with `0` new GPU renders (reuses `UNIT_PHANTOM_WARRIORS`, `UNIT_WEREWOLF`, `UNIT_SKELETONS`, `UNIT_WRAITH`, `UNIT_HELL_HOUNDS`).
- **Contributor Guide (`docs/contributing.md`):** Relocated build, `sync-check`, `dimension_sheets`, `build_mod_zip`, technical, balance, Ring, and upstream PR documentation out of `README.md`.
- **Mythopoetic Epic-Cycle Canon (`docs/future_features.md`):** Opus + Astra reviewed 2-wave Hero Pantheon (`Leonidas, Cynisca, Artemis, Heracles, Pericles, Perseus, Alcibiades, Achilles, Nitocris, Lysander`), 5-sphere signature Arch-Mages, Dark Queen/Hades/Artemis, and Ring of Gyges spec (queued for `v11.0.0`).

### Changed
- **`19/19` Exact `PHI79` Active `WATER_BEACH` Tiles (`gtset555.til` → `gtset565.til`, `3,367,802` B):** Regenerated `13` + all `18` active `m_transforms` shoreline slots from clean `ds._diamond_to_image` stock inputs using the verbatim 10-pass `Zoe-Depth + Canny` `PHI79` pipeline with deterministic `(26, 140, 486, 373)` zoom-crop (preserving `< 4` stencil masks), de-weighted `m_transforms` rows `102`/`104` (fixing `80%` repeat clumping), and refreshed `docs/img/sheets/arcanus_tileset.png` (`9/9` dimensions = `100%` mod-owned art).
- **`UNIT_SIRENA` → `Lilith (Cursed Daughter)` (`gl_str.txt`, `Great_Library.txt`, `scen_str.txt`):** Preserves existing Vampirella art with zero GPU work, frames her as the Dark Queen's sacrificed daughter (dark mirror of Iphigenia), and clears the duplicate `Vespera` name collision with Abyss Warden Lich Vespera.
- **Opus + Astra Docs Consolidation (`README.md`, `QUICKSTART.md`):** Slimmed `README.md` (`153 → 90` lines) into a crisp storefront (minor sheets collapsed under `<details>`, stale `v8`/`v9.2.0` embeds removed) and synced `QUICKSTART.md` to current rules (`1, 1, 2, 2, 3` mana upkeep + `50%` cap, flat `6` Atk caster ladder, unified `'j'` `MagicMenu`, `Lilith`, `30`-spell parity).

---

## [10.0.4] — 2026-12-30 — `MomArtRunCombat` Crash Fix & Clean `WATER_BEACH` Outliers

**Patch.** Fixes the live `MomArtRunCombat` `ArmyIsValid` SLIC error and replaces 12 outlier `WATER_BEACH` tiles (`1360` blue splatter, `1325` rectangular slab, and 10 boxy pool rims).

### Fixed
- **`MomArtRunCombat` SLIC Error (`mom_artifacts_wave2.slc`):** Guarded `if (!ArmyIsValid(army[0])) { return CONTINUE; }` *before* assigning `atkArmy = army[0];`, eliminating `'MomArtRunCombat#atkArmy' and 'noname' are of different types`.
- **`WATER_BEACH` Outlier Tiles (`gtset555.til` → `gtset565.til`):** Replaced `12` outlier diamonds (`1360` blue splatter glyph, `1325` sharp rectangular slab, and `1301, 1303, 1306, 1318, 1328, 1335, 1341, 1359, 1362, 1383`) with clean natural sandy shoreline donors (all `< 4` stencil mask words preserved byte-exact).

---

## [10.0.3] — 2026-12-30 — Arcane Caster Ladder, Rounded-Log Mana Upkeep, Eclipse Cut Scene & Clean Plains 110

**Patch.** Fixes the inverted Apprentice/Mage/Arch Mage ladder, switches summon upkeep to a rounded-log curve (`1, 1, 2, 2, 3`) capped at `50%` of gross mana income, ships `MOM_ABYSS_ECLIPSE.avi`, and replaces the `PLAINS` creek variant (`tnum=110`).

### Added
- **Holding Eclipse Cut Scene (`scen0000/default/videos/MOM_ABYSS_ECLIPSE.avi`, `1,856,892` B):** `480×288 @ 24fps`, `124f`, `MJPEG q=4 + PCM 22050Hz` — total solar eclipse holding over jagged stormy mountains while a molten abyssal portal erupts in the caldera below.
- **Tiered Caster Item Access & Innate Sphere Spells (`mom_func.slc`, `mom_items.slc`):** Added `MomCasterTier(u)`:
  - `Tier 1` (`Apprentice`): Scrolls only (no Wands)
  - `Tier 2` (`Mage`, `War Mage`, `Warlock`, `Priest`, `Druid`, 13 caster Heroes): Scrolls + Wands (`1×` = `10` HP/shot)
  - `Tier 3` (`Arch Mage`, `Lich`): Scrolls + Wands (`2×` = `5` HP/shot) + **1 free sphere innate spell/encounter** (`Life` 12/6, `Nature` 8, `Sorcery` 10, `Chaos` 6+d9, `Death` 8 + heal 4)

### Changed
- **Flat-`6` Attack Arcane Caster Ladder (`Units.txt`):** `Apprentice` (`15 HP / 6 Atk / 8 Def`), `Mage` (`20 HP / 6 Atk / 10 Def`), `Arch Mage` (`30 HP / 6 Atk / 12 Def`) — all firepower lives in held magic items and innate spells.
- **Rounded-Log Mana Upkeep & `50%` Cap (`mom_magic.slc`, `mod_policy.json`):** Summons pay **`1, 1, 2, 2, 3` mana/turn** (`ceil(rung / 2)`, matching `MomSummonCost` refund on insolvency); Scrolls, Wands (`3` charges for `1`/t), and Potions pay `1`/turn; Artifacts/Rings exempt (`0`/t); combined upkeep capped at `grossGen / 2`.
- **Non-Capital Artifact Wonder & Mana Stone Sacrifice Spec (`docs/future_features.md`):** Recorded upfront cost design rule (bar capital so Wizard's Tower stays active; consume nearby Mana Stone).

### Fixed
- **`PLAINS` Creek Variant (`tnum=110`, `gtset555.til`):** Replaced the high-contrast dark green creek/scar with a horizontally flipped clean meadow copy of `tnum=108` (all `< 4` stencil mask words preserved). *(Note: close `ctp2.exe` before re-running `convert_til_555_to_565.py` if live-locked on Windows.)*

---

## [10.0.2] — 2026-12-30 — Two-Go Night Cycle (`1/1`–`5/5`) & Age 5 Vampire Court Combo

**Patch.** Splits every Age 3+ 12-round Night Cycle into 2 distinct goes separated by at least 1 day cycle, and pairs the Age 5 Vampire Lord with returning Vampire Brides plus eclipse-end weakening recall.

### Changed
- **Two-Go Night Cycle (`mom_abyss_stage.slc`, `QUICKSTART.md`):** Replaced single-block Age 3–7+ night windows with exact two-go schedules per 12 rounds (`0, 0, 1/1, 1/2, 2/3, 4/4, 5/5` — always `>= 1` day cycle between goes). Age 7+ now runs **5 nights, 1 day, 5 nights, 1 day** instead of 10 consecutive nights followed by 2 days.
- **Age 5 Vampire Court Two-Wave Combo & Recall (`mom_v10_court.slc`):** When the Vampire Lord awakens in Age 5+ (`MomAbyssStage >= 3`), he re-summons the 5 Vampire Brides (`UNIT_SIRENA`) alongside him in staggered L-shaped offsets even if the Age 3 wave fell. When daylight returns between goes (`MomAbyssNightActive == 0`), surviving Brides weaken non-lethally (`DamageUnit(u, 4)`, floor `10 HP`).

---

## [10.0.1] — 2026-12-30 — Unique-Hero Dedupe Guard & Rimless WATER_BEACH Re-Bake

**Patch.** Fixes duplicate unique Heroes across all spawn paths and removes faint inner bevel rims from the `60` `WATER_BEACH` tiles.

### Fixed
- **Duplicate Unique Heroes (`mom_heroes.slc`):** Added same-turn `BeginTurn` roster dedupe inside `MomHeroFeatTick` (`if (MomHeroOwner[fSlot] == fp && MomHeroSeen[fSlot] == curRound)`) with deferred `KillUnit(fDupUnit)` outside the scan loop — prevents duplicates (e.g. `* Rakir: 4`, `* Bahgtru: 2`) regardless of spawn source.
- **`WATER_BEACH` Inner Bevel Rims (`gtset555.til` → `gtset565.til`, `3,367,802 B`):** Replaced `crop_diamond_from_klein`'s dark-threshold bbox (which kept the grey studio backdrop) with a saturated-core + `8%` inward inset crop across all `60` `WATER_BEACH` tiles. Visually verified rimless in `docs/img/sheets/arcanus_tileset.png`.
- **Companion Binary Note (not inside `mom.zip`):** Rebuilt `ctp2-log.exe` (`B9E7D053...`) from `civctp2-test-agg` to match `SetPlayerSkillLeft` / `CTP0067` for `death` `t=350` repro triage (`civ3log000.txt` caps at `~2 MB`; `death` reached `t=100` cleanly with `0` SLIC errors).

---

## [10.0.0] — 2026-12-30 — Unified MagicMenu, Wave 2 Hero Artifacts (20 Cards), 1+2+3=6 Hero Feats, 5/5 Ring Cut Scenes, Mythic Trio, 60/60 WATER_BEACH & Vampire/Lycanthrope Court

**Major.** Headline `v10.0.0` release delivering the unified `'j'` `MagicMenu` hub, Wave 2 Hero Artifacts & Heirloom Vault, per-hero `1+2+3=6` Ages milestones, Wave 3A magic economy (`40/30/30` Power-Split, `n*(n+1)` Casting Skill, `1 mana/t` item upkeep, Magic Nodes), Dark Queen endgame & sphere-compatible spell trading, `138/138` reachable spellbook confirmations, `35/35` bespoke Hero 3D sprites + 3 new Greek-mythic units (`Muse`, `Cyclops`, `Mermaid Sirena`), `20` HeroQuest sphere-tinted Artifact cards, `5/5` Ring cut scenes, `60/60` `WATER_BEACH` tiles, Volcanic Caldera & Long Eclipse, Vampire Court anti-heroes, `Control Lycanthrope`, and roaming Pact Obelisk.

### Added
- **Unified `'j'` `MagicMenu` Hub (`mom_msg.slc`, `scen_str.txt`):** `5`-arm top-level hub (`Close`, `Heroes` → `MomHeroesHub`, `Artifacts` → `MomArtifactsView`, `Items` → `MomRelicsHub`, `Spells` → `MomSpellsCategoryHub` with 4 categories: `Summon`, `Divination / Arcane`, `Attack / Curse`, `Protection / Boon`).
- **Artifacts Wave 2 (`mom_artifacts_wave2.slc`, `scenario.slc`):** Save-safe `MomArtTier/Sphere/Roll/Used/StatMod[140]` + `MomVaultTier/Sphere/Roll[32]`, Sphere Polarity (`100/50/0%`, Purify/Corrupt `21/34/55m`), Binomial coin-flip copula dice (`3-5 / 5-8 / 8-13`), composable `Trigger x Rider x Cap` `RunCombat` resolver, 4-lane `MomArtSlotAllowed(lane, slot)` Class-Lane Card Deck rules, and `MomArtifactsView` alertbox.
- **Vampire Court, Lycanthropes & Roaming Pact Obelisk (`mom_v10_court.slc`):** 5 unique lesser Vampire anti-heroes (`Selene`, `Lilith`, `Vespera`, `Carmilla`, `Valentina` — avoiding `HERO_MORGANA_THE_WITCH`) in staggered L-shaped offsets, Dracula-tier Vampire Lord (`55/60/75`), 1-pop Blood Tithe full-heal, safe count-drop Hero Turning (`MomV10PrevHeroAlive[8]`), fast-healing Werewolves (`+6 HP/t`, no extra Abyssal strength), `Control Lycanthrope` (`40m` alertbox), and roaming Pact Obelisk (`MomPactObelisk*`).
- **Volcanic Caldera & Long Eclipse (`mom_abyss_portal.slc`, `mom_abyss_stage.slc`, `mom_abyss_wardens.slc`):** Age 2 caldera ring eruption (`Terraform(..., 5)`) + Mana Stone seed, Long Eclipse `+6m/t` surge, and active-volcano attrition ring (`30%` chance of `4 HP` burn, clamped `>= 1 HP`).
- **Dark Queen Endgame & Spell Trading (`mom_dark_queen.slc`):** Banishment (`180m`), Spell of Return (`160m`), Close Portal (`350m`, Age `5+`), sphere-compatible multi-sphere spell trading, and AI parity (`MomDarkQueenAITick`).
- **3 New Greek-Mythic Units (`GU231–GU233.SPR`, `Units.txt`, `uniticon.txt`, `newsprite.txt`, `gl_str.txt`):** `UNIT_MUSE` (`GU231.SPR`, `16/22/28/RNG 2`), `UNIT_CYCLOPS` (`GU232.SPR`, `42/30/48/RNG 3`), and `UNIT_MERMAID_SIRENA` (`GU233.SPR`, `24/26/30/MOV 3`), plus `UNIT_SIRENA` renamed to `Vespera (Cursed Muse)` (`32/34/42`). **`176/176` mod-owned icons** in `docs/img/sheets/units.png`.
- **20 HeroQuest Artifact Cards + Menu/Eclipse TGAs:** 4 masters (`weapon` sword 180°+mirror, `armor` bronze plate mirror, `shield`, `staff` mirror) × 5 spheres exported as exact 16-bit RGB555 `MOM_ART_*.tga`, plus `MOM_MENU_HEROES_HUB.tga`, `MOM_MENU_SPELLS_HUB.tga`, `MOM_OMEN_LONG_ECLIPSE.tga`.
- **5/5 Ring Cut Scenes (`scen0000/default/videos/`):** Added `MOM_RING_SORCERY.avi` (`2.78 MB`), `MOM_RING_CHAOS.avi` (`2.41 MB`), and `MOM_RING_DEATH.avi` (`1.90 MB`) (`480×288 @ 24fps`, `124f`, `MJPEG q=4 + PCM 22050Hz`) alongside `Life` and `Nature`.
- **`60/60` `WATER_BEACH` Tiles (`gtset555.til` → `gtset565.til`, `3,367,802 B`):** Baked using locked 10-pass `sd_xl_turbo` `Zoe-Depth + Canny` `79%` Phi-ladder; JEV adjacency clean (`0` `WATER_BEACH` in worst-24 rejects).
- **Great Library Wave 3B (`Great_Library.txt`) & `docs/future_features.md`:** Crafting recipes (`Building x Good-Class x Output`), Artifact axes, upkeep, spellbook categories, and post-`v10.0.0` roadmap.

### Changed
- **Per-Hero `1+2+3=6` Ages Milestones (`mom_heroes.slc`, `Units.txt`, `gl_str.txt`):** Individual `MomHeroSpawnAge/Tier/GearMask/Owner/Seen/Saved[35]`, Fibonacci/Phi `3-5 / 5-8 / 8-13` rolls, derived living Focus mana (`+3/+5/+8`), `ZBRangeAttack` (`1-4`) on `21/35` heroes, and `"* "` prefix on all `35` hero names.
- **Wave 3A Magic Economy (`mom_magic.slc`, `mom_func.slc`):** `1 mana/t` item upkeep (`UNIT_POTION_GREEK_FIRE` / `UNIT_POTION_TORCH` added), `ReqEffectEvaluator`, Magic Nodes (`MomMeldNode`/`MomWarpNode`/`MomCleanseNode`), `n*(n+1)` Casting Skill, `40/30/30` Power-Split, `MomComputeDispelChance`, `PlayerResourceState` sync, and `MomEnchantStack[135 -> 140]`.
- **Spellbook Completeness (`mom_spellbook_*.slc`):** `138/138` confirms reachable (Chaos Uncommon p4 + Life Very Rare p4), `13` `CreateBuilding` mana-check fixes, `9` stub upgrades, `3` stand-in upgrades (`Crusade`, `Eternal Night`, `Meteor Storm`).
- **Sim Harness (`tools/sim/run_sim.py`, `run_parallel_sims.py`):** Added `--ai-p1` (`/attach 1`) and raised `stall_limit` to `900s` (`snap_interval * 36.0`) for 5-wide `750t` sweeps.

### Fixed
- `mom_artifacts.slc` `MomArtifactScan`: deferred `KillUnit(lampToKill)` outside forward `GetUnitByIndex` loop (`Value out of bounds`).
- `mom_artifacts_wave2.slc`: renamed reserved keyword `trigger` → `doTrigger`.
- `mom_v10_court.slc`: replaced `KillUnit` `MomV10HeroTurnWatch` (`player[0] == -1` error) with `MomV10PrevHeroAlive[8]` count-drop.
- `mom_heroes.slc`: removed non-ASCII em-dash comment and added `sameType > 1` + `savedP` guard in `MomUniqueHeroCap`.
- `Units.txt`: fixed `UNIT_MUSE` (`UNIT_CATEGORY_GENERIC`) & `UNIT_MERMAID_SIRENA` (`UNIT_CATEGORY_NAVAL`) and removed duplicate blocks.

---

## [9.2.0] — 2026-12-29 — Full 3D Animated Unit Kit, 173/173 RGB555 Icons, 78-Card Tarot Omen Pool, Hero Trial-by-Fire & Great Library Overhaul

**Minor.** Completes the full directional + animated 3D unit sprite roster (`88/88` non-city non-item units via TripoSplat + StableFast3D PBR + `rigid_hover` Flying Citadel), replaces all unit portraits (`173/173` mod-owned 16-bit RGB555 `ICON_UNIT_*.tga`), wires the 78-card Tarot Fate Deck with the `2`-Omen vs. `1`-Deck DM turn rule, adds the Hero Genesis "Trial by Fire" formula, gates Floating Island & Scrolls, enforces AI/item/ring/synchronicity parity, and overhauls the Great Library.

### Added
- **Full 3D Animated Unit Roster (`GU*.SPR`, `42` full + `42` mini = `84` slots per sprite):** TripoSplat approved set, `Floating Island` (`GU188.SPR`, `rigid_hover` Dragonlance citadel), `40` native Klein-9B `512×512` → StableFast3D PBR units (including gleaming `iron_golem` `GU128.SPR`), `4` held non-human TripoSplat units (`air_elemental`, `behemoth`, `demon`, `storm_giant`), and TripoSplat pass-2 replacements (`sprites` `GU189.SPR`, `treant` `GU156.SPR`, `pegasus` `GU133.SPR`).
- **86 New Unit Portraits (`ICON_UNIT_*.tga`):** `160×120` uncompressed 16-bit RGB555 (`bpp=16, desc=0x00, bit15=0`); `docs/img/sheets/units.png` refreshed (`173/173` mod art, `0` stock, `0` missing).
- **78-Card Tarot Fate Deck & Abyssal Omen Pool (`mom_events.slc`, `mom_func.slc`):** `MomTarotOrder[78]` + `MomOmenPool[78]` circular queue + `MomDmPlayOmenPool()` (`2`-Omen vs. `1`-Deck DM turn rule) and 16 Rider-Waite card visuals.
- **Hero Genesis "Trial by Fire" (`mom_heroes.slc`):** Field-or-city combat promotion decoupled from Barracks with scarcity curve (`66/33/17/8/4/0`), Age modifier (`1-2:0, 3-4:+10, 5-7:-10`), happiness bonus (`+5%`/pt above `72`, cap `+20%`), casualty-ratio weighting, strict real-combat filter, and one-time D&D birth rolls (`3d6` / `3d6+2` / `4d6-drop-lowest+2`, cap `18`).
- **Docs & Playbooks:** `docs/cut_scenes.md`, `docs/playbooks/cut-scenes.md`, `docs/playbooks/power-tier-gating-v9.3.md`, `MOM_RUNE_OF_RULERSHIP.avi` Wonder movie proof (`uniticon.txt:438`), polished `README.md` & `QUICKSTART.md`, and utility-multiplier thesis in `inspirations.md`.

### Changed
- **Earned-Option Gates:** `Floating Island` gated to Age ≥ 3 (`mom_summon.slc`, `mom_spellbook_cast.slc:1355`). Scrolls split into 10 basic (`IMPROVE_LIBRARY`) and 15 powerful (`IMPROVE_UNIVERSITY`).
- **Great Library P0/P1/P2 Overhaul (`Great_Library.txt`, `gl_str.txt`, `concept.txt`):** 5-sphere spellbook index (`138/138` spells), 12 blank pages fixed, synced `85/85` advances / `5/23` wonders / `158` unit stats / `130` prereqs, rewrote 28 goods & 25 sci-fi concepts & 126 stubs, and added 6 headline Concept pages.
- **AI/Item/Ring/Synchronicity Parity:** AI casts `MomCastFlameStrike`/`MomCastDemonStrike`, bounded AI item supply, AI Lamp wishes, safe `BattleAftermath` Ring capture, gated Shatter, targeted vessels consume before damage.

### Fixed
- **8 non-short-circuiting `&& ... MomTarotReversed[x - 1]` array-bounds bugs** in `mom_events.slc` (lines `279, 374, 816, 1005, 1061, 1135, 1170, 1257`).
- Hoisted `MomMasterSeed` and `MomAbyssSealed` to `mom_func.slc:18-20`.
- Fixed bare `return;` in `void_f`, `MomAbyssNightSuppress` persistence, and Pentacles `<=100g`.

---

## [9.1.0] — 2026-12-28 — Ravenloft Plane Swap, Hades Shades & Abyss Mirror, Sicily/Aegean Map v4.7, Spellcaster Scroll Gating & Life Blessing Bias

**Minor.** True cross-plane Ravenloft swaps (`SwapTileRegionPlanes`), mirrored Abyss/Hades with roaming Shades & Death/Dark-Queen divination, volcanic rift vents, triangular Sicily across the Strait of Messina, spellcaster-only scroll gating, Life blessing bias, Bank Run `Gold.cpp:180` clamp, and a full `3×800×5` (`15/15`, `60/60` AI survived) balance pass on canonical seed `42017`.

### Added
- **Hades Shades & Dark Queen / Death Divination (`mom_abyss_dungeons.slc`, `mom_func.slc`, `ICON_UNIT_SHADE.tga`):** Roaming player-`0` Shade stacks (`UNIT_PHANTOM_WARRIORS` stand-in until `UNIT_SHADE` T20 sprite) spawn near Abyss dungeon sites every 12 rounds (up to 6 active). Death (`MomSphere == 4`) and Dark-aligned complicit civs (`MomCoalitionAlign == 1`) moving a `MomIsSpellcaster` unit onto a Shade commune for `+15` mana and `+35` gold once per round.
- **Defringed HoMM2 Ghost placeholder icon (`ICON_UNIT_SHADE.tga`):** `160×120` uncompressed 16-bit RGB555 (`38,418 B`).
- **Monetary Policy Playbook (`docs/playbooks/monetary-policy-v9.2.md`):** Deferred `v9.2.0` design (`Gold Standard` / `Fiat (Stable)` / `Debase Coinage`, inflation drift, bank-run scaling, AI heuristic, and verified SLIC constraints).
- **Aegean Reference Image (`docs/img/ref_aegean_features_annotated.png`) & `docs/map-contract-uc.md` updates.**

### Changed
- **Spellcaster-only scroll gating (`mom_items.slc`):** Opening-salvo scroll checks (attacker & defender) and active scroll buttons (`ID_MOM_MSG_BTN_SCR_FB`, `ID_MOM_MSG_BTN_SCR_LT`) now require `MomIsSpellcaster` (matching wands: 8 base casters + 13 spellcaster-motif heroes).
- **Life blessing bias (`mom_spellbook_cast.slc`):** `Bless` (`+3 → +4` vs. Death/Chaos), `Lionheart` (`+3 → +4` atk & def), and `Righteousness` (`+5 → +6` vs. Death/Chaos).
- **Shared declaration hygiene (`mom_func.slc`, `mom_death_pact.slc`):** Hoisted `int_t MomCoalitionAlign[8];` into `mom_func.slc` before `mom_abyss_dungeons.slc` (fixes Gate 29 include-order check).
- **Sim harness (`tools/sim/run_sim.py`):** Updated `PLANE_GOODS_RE` to accept `[DualMaps] Mirrored Plane 0 -> Plane 1 (...)`.

### Fixed
- **Bank Run treasury clamp (`mom_turns.slc:226`):** Clamped negative `AddGold(p, -brPen)` debit with `PlayerGold(p)` to prevent `Gold.cpp:180` underflow asserts.

### Engine Aggregate Notes (`civctp2-test-agg` `v4.7`, not inside `mom.zip`)
- **Sicily + Strait of Messina (`wldgen.cpp`):** Triangular Sicily hugging Italy's toe (`Messina (0.316, 0.710)`, `Trapani (0.196, 0.728)`, `Syracuse (0.300, 0.788)`) across a 1–2 tile Strait of Messina.
- **Abyss Mirroring & Magma Rift Vents (`wldgen.cpp`):** `World::GeneratePlane(1)` now mirrors Plane 0's exact coastlines/rivers onto abyssal variants (`TERRAIN_DEAD`, `TERRAIN_BROWN_HILL`, `TERRAIN_BROWN_MOUNTAIN`, `TERRAIN_WATER_TRENCH`, `TERRAIN_WATER_RIFT`) plus ~3% deterministic `TERRAIN_WATER_VOLCANO` rift vents.
- **Upstream Draft PRs opened:** [#549](https://github.com/civctp2/civctp2/pull/549) (linear terrain gradient & river alpha-blend) and [#550](https://github.com/civctp2/civctp2/pull/550) (`RoundPercentReduction`/`RoundGold` SLIC arg index & float division fix).

### Balance Verification (`v4.7`, `3×800×5`, seed `42017`)
- `15/15` games complete (`44m17s`), **`slic_err=0` | `crashes=0` | `unexp_asserts=0` | `plane_ok=15/15` | `wiped=0` (`60/60` AI survived, `100%`)**.
- AI sphere end/peak cities: Life `9.25 / 10.33`, Nature `8.92 / 10.42`, Sorcery `11.17 / 11.17`, Death `6.58 / 8.08` *(cap `10`)*, Chaos `8.33 / 9.42`.

---

## [9.0.0] — 2026-12-28 — Complete Biome Tileset, Aegean/Mediterranean Map Generator v3.0, Native Terrain Transitions, Core SLIC Systems & Sim Harness

**Major.** Complete unique land biome tileset overhaul, Aegean/Mediterranean `v3.0` causal world generator, native transition/beach/`hdata` restoration, 9 new SLIC modules, P0/Death balance fixes, and upgraded sim harness (`Final-SDL` `MOM_SNAP_FILE` fast polling + 10 verified P1 actuators).

### Added

- **Complete Unique Land Biome Tileset (`gtset555.til` → `gtset565.til`, `3,309,444 B`, `clones=0`):** Curated unique variants baked across every land biome (`PLAINS 13/13`, `TUNDRA 9/9`, `GLACIER 5/5`, `GRASSLAND 14/14`, `DESERT 5/5`, `SWAMP 12/12`, `JUNGLE 9/9`, `MOUNTAIN 15/15`, `HILL 13/13`, `BROWN_HILL 5/5`, `BROWN_MOUNTAIN 6/6`, `FOREST 13/13`), plus `WATER_SHALLOW` replacements (`WS_01/03/05/06/08`).
- **New Gameplay & World SLIC Modules (`scen0000/default/gamedata/`):**
  - `mom_heroes.slc` — 1 unique demi-god hero per civ cap (`MomCivHeroClaimed[]`) + passive `+5 Mana/turn` advisor tick when scarred; one-time `MomItemLethalSave` recall escape in `mom_items.slc` (1 HP, scarred, `-50%` atk/def, teleport to capital; 2nd lethal hit = permanent death).
  - `mom_city_gods.slc` — 8 Tolkien-style inactive patron-god city archetypes seeded deterministically by `MomDeriveSeed(9)`.
  - `mom_catalysts.slc` — 4 sibling `0..100` telos catalysts (`Schism`, `Arcane Exhaustion`, `Total War`, `Ascension`).
  - `mom_city_race.slc`, `mom_climate.slc`, `mom_coalition.slc`, `mom_noosphere.slc`, `mom_sympathy.slc`, `mom_synchronicity.slc`.
- **Scenario-Local Map UI Layout (`custommap.ldl`):** Matching `default` and `english` copies + `32` keys in `scen_str.txt` to eliminate stale base-game shadow crashes (C++ slider bindings pending).
- **Map Spec, Contract & Visual Anchors:** `docs/map-contract-uc.md` (`UC-MAP-001` checklist + hard gates `G1–G6` + DSPy reward `R`, baseline seed **`42017`**), `docs/img/ref_mediterranean_archipelago.jpg`, and `docs/img/ref_mediterranean_annotated.png`.
- **Sim & Bridge Tooling (`tools/sim/`):** `sensenova_ctp2_bridge.py` + `SENSENOVA_SETUP.md` (offline bridge & `--p1-backend sensenova` wiring; cascaded `ambiguous` margin hook); 10 verified UI-grounded P1 actuators in `human_driver.py` (`queue_defender`, `queue_unit_alt`, `queue_settler`, `rush_buy`, `settle_city`, `auto_explore`, `fortify_guard`, `disperse_stack`, `cast_magic_menu`, `end_turn`).

### Changed (Engine Binary `civctp2-test-agg`, `v3.0` trio)

- **Aegean / Mediterranean Map Generator (`wldgen.cpp`, `arch == 5`):** Canonical template (`MOM_MAP_CANONICAL=1` / `MOM_MAP_SEED=42017`, `oceanEdge=0`, `mirrorU=false`, `warpAmp=0.055f`) featuring open **upper-left NW sea**, open **upper-right Black Sea**, protected **Bosphorus strait** (`bsDist < 0.032f`), enclosed **Alpine lake**, **slim Italy boot** separated cleanly from Greece by **Ionian/Otranto mouth**, **Peloponnese** connected to **Boeotia/Attica** via an exact **`2×2` diagonal Corinth isthmus saddle** (`dx=-8..0`, walkable + sailable diagonally), **Corsica/Sardinia/Sicily/Crete/Cyclades/Rhodes**, and **North Africa / Egypt** hints; 1-pass isometric 4-neighbor coastline smoother; `TERRAIN_WATER_KELP` kept `>= 2` tiles offshore; preserves warm ochre `TERRAIN_BROWN_HILL` so `Mana Stone` spawns on both Plane 0 and Plane 1.
- **Tileset Engine (`tiledmap.cpp`, `tileset.cpp`, `greatlibrary.cpp`, `astar.cpp`, `NationalManagementDialog.cpp`):** Excluded `TERRAIN_WATER_BEACH` (`13`) from `GetVariantPool()` / `SelectWangVariant()` (`tiledmap.cpp:1451`) so stock `m_transforms` orientation stays intact; C++14 Wang-tile edge matcher & anti-clumping for interior biomes; alphabetical Great Library search sort; A* `0.95f` heuristic scale + `4×` reopen floor; safe return when `NationalManagementDialog` tab listboxes are transiently hidden.

### Fixed

- **Restored `45` stock `WATER`/`WATER_BEACH` `m_transitions` byte-exact** from `ctp2_data`.
- **Restored stock spatial texture variance across all `176` land `m_transitions` pairs** (`std = 3.1–4.0 → 10.0–35.5`) and **all `14` same-biome `*99` buffer tiles** (calm `0.45×` stock delta — eliminates flat gutters & crunchy hay across all biomes).
- **Unmasked `MOUNTAIN` (`8`), `BROWN_HILL` (`18`), and `BROWN_MOUNTAIN` (`19`) native `< 4` bottom transition feathering** (`12,396` opaque `hdata` pixels cleared; `4px` checkerboard skirt on `BROWN_MOUNTAIN 19`).
- **`Mana Stone = 0` regression fixed:** verified live in `v3.0` Wave 1 (`plane_ok = 5/5`, `p1` mana `12–25`).
- **Death & P0 balance (`mom_gating.slc`, `mom_death_pact.slc`):** P0 capped at `6` cities (`Death=8`, others `13`); Transylvanian Pact stand-down restored to `45%` (`~70%` combined). AI survival jumped to **`20/20` (`0` wiped)** in `v3.0` Wave 1 (`slic_err=0`, `crashes=0`).
- **Sim Harness (`run_sim.py`, `run_parallel_sims.py`, `human_driver.py`):** fixed `P1_DEAD_MARKER` (`Num=0`), tightened `P1_DEFEAT_RE`, added `_p1_eliminated_from_snap` + `_max_turn_from_snap` fallback, closed early-death `SIM_PASS` loophole, removed `DipWizard.ViewButtons.RejectButton` & trailing `esc`, lowered `--headless` poll sleep `0.8s → 0.08s`, forwarded `--exe`/`--headless`/`--p1-backend`/`--snap-file`/`--jev-weights`/`--snap-interval`, hardened `CityStatusWin` wait (`0.15s → 0.60s`).

---

## [8.6.1] — 2026-12-27 — Unique Tribe Portrait Filenames (Fix Vanilla Flag Cache Collision)

**Patch.** Pure-scenario fix; save-compatible with `v8.4.0`–`v8.6.0`.

### Fixed

- **Empire Picker Tribe Portraits (`civ_str.txt`, `mom_*-diploflag.tga`):** Copied all 5 existing tribe portraits verbatim to unique `mom_life-diploflag.tga`, `mom_nature-diploflag.tga`, `mom_sorcery-diploflag.tga` (Jafar), `mom_death-diploflag.tga`, and `mom_chaos-diploflag.tga` filenames and updated `*_DIPLOMAT_FLAG` in `civ_str.txt` so vanilla CTP2's bare-filename `s_flagThumbnails` cache (`bb1e6c01c`) can never display a stock flag (e.g., Saudi Arabia for Tribes of Sorcery) over a MoM portrait. Originals kept in place for backwards compatibility.

---

## [8.6.0] — 2026-12-26 — 138 Spell & 36 Event Artworks, Summon Confirm Modals, Unit Fixes & Coalition/Regen Systems

**Minor.** Major art drop + summon confirmation UX + Regenerate/Banish & Coalition gameplay; save-compatible with `v8.4.0`–`v8.5.0`.

### Added

- **138 Custom Spell Artworks (`MOM_SPELL_000.tga`–`MOM_SPELL_137.tga`, `160×120`, 16-bit RGB555 `desc=0x0`, `38,418` B each):** Generated locally via Klein (`klein_flux3_mom_blend.api.json`) across all 5 spheres (`31` Life, `32` Nature, `26` Sorcery, `23` Death, `26` Chaos) and wired via `<g:...>` tags in `scen_str.txt` spell-confirmation descriptions. Hand-crafted re-rolls replaced 4 flagged images (*Altar of Battle*, *Gaia's Blessing*, *Flying Fortress*, *Wraith Form*).
- **36 New Random Event Artworks (`37` total `MOM_EVENT_*.tga`, `160×120`, 16-bit RGB555 `desc=0x0`, `38,418` B each):** Covered Abyssal Obelisk progression, Pact events, Age 3–7 escalations, Dark Queen, Dark Omen Curse / Transformation, Coalition announcements, Major Wish, Astrology Reaction, City Plunder, Night/Dawn, Resource Discovery/Exhaustion, and Bank Run; wired via `<g:...>` tags in `scen_str.txt`. Re-rolled 7 Mist-bled images as pure text-to-image Klein.
- **Summon Description & Artwork Confirmation (`mom_summon.slc`, `scen_str.txt`, `tools/wire_summon_confirm.py`):** Rewired `94` summon buttons across all sphere rung pages to open `20` `MomSummonConfirm_UNIT_*` modals showing unit name, sphere, `ATK | DEF | MOV`, flavor blurb, and `<g:ICON_UNIT_*.tga>` before spending Mana (`ID_MOM_SUMMON_BTN_CANCEL_CLOSE` declared first for tail-drop safety).
- **Regenerate / Banish & 3-Civ Coalition Systems (`mom_death_pact.slc`, `scen_str.txt`):**
  - Trolls (Fire: Pitch/Chaos), Werewolves (Silver), and Vampires/Sirenas (Sunlight/Sacred Flame: Life/Pitch) reform at 50% HP after 4 turns when slain without their bane.
  - `MomCoalitionTick`: 3-civ Dark Ascendancy vs Dawn Coalition stacked-odds buff/pressure trigger with transition-only player notifications.
- **Tooling:** Added `tools/gen_spell_event_art.py`, `tools/wire_summon_confirm.py`, `tools/sim/surrogate_sim.py`, and turbo headless flags in `tools/sim/bench_turns.py`.

### Changed

- **Beginner `TIME_SCALE` (`DiffDB.txt`):** Adjusted to `7/5/4/3` (`0/150/350/600`) to match Difficulty 2's ~850–960t calendar runway.

### Fixed

- **`ICON_UNIT_PEASANTS.tga` & `SPRITE_PEASANTS.tga`:** Removed studio-grey halo fringe (`195`/`259` px removed, `43`/`38` px feathered) while preserving the full steel axe head/poll.
- **`ICON_UNIT_DARK_DWARF_WARRIOR.tga` & `SPRITE_DARK_DWARF_WARRIOR.tga`:** Matched Bahgtru's low diagonal forward-right battle-axe stance via Klein while preserving armor, helm, beard, shield, and pure `#000000` background.
- **`docs/img/sheets/tile_improvements.png`:** Masked `0x7C1F` magenta chroma-key cleanly in `tools/dimension_sheets.py` (`e9e2449`).

---

## [8.5.0] — 2026-12-26 — Wave 1 Sirena-Style Unit Recast & Style-Tier Ledger

**Minor.** Art upgrade + Excel style-evolution ledger; save-compatible with `v8.4.0`–`v8.4.3`.

### Added

- **Excel Style-Evolution Ledger (`mom_dimension_inventory.xlsx` → `units`):** Added `style_tier`, `style_score`, `style_anchor`, `style_pass`, and `style_sha` scoring units objectively against **`UNIT_SIRENA` (`Tier S` master anchor)** (`border_clean`, `grey_halo_px`, Laplacian edge detail, saturation restraint).

### Changed

- **Wave 1 Sirena-Style Recast (`9` worst-scoring units, `ICON_UNIT_*.tga` + `SPRITE_*.tga`, `160×120`, 16-bit RGB555 `desc=0x0`, `38,418` B each):** Recast `APPRENTICE`, `MINION`, `STEAM_CANNON`, `HELL_HOUNDS`, `WYVERN`, `AIRSHIP`, `WARLOCK`, `INFERNAL_DEVICE`, and `WAR_MAGE` using `UNIT_SIRENA` as master style anchor and each unit's own PNG as geometry/identity reference.
  - Objective tier shift: `A: 16 | B: 18 | C: 50` → **`A: 17 | B: 24 | C: 43`** (`+7` graduated out of `Tier C`).
  - Regenerated `docs/img/sheets/units.png` (`173/173`, `0` stock/placeholder/missing).

---

## [8.4.3] — 2026-12-26 — Dark Queen Wing Polygon & Dark Dwarf Warrior Axe Fix

**Patch.** Art fixes only; save-compatible with `v8.4.0`–`v8.4.2`.

### Fixed

- **`ICON_UNIT_DARK_QUEEN.tga` & `SPRITE_DARK_QUEEN.tga`:** Removed flat off-black `RGB(16, 16, 16)` polygon under her left wing (`987` px / `1,262` px) via BFS from `#000000` background while preserving her purple dress (`RGB(24, 16, 32)`) and red wings (`160×120`, 16-bit RGB555 `desc=0x0`, `38,418` B each).
- **`ICON_UNIT_DARK_DWARF_WARRIOR.tga` & `SPRITE_DARK_DWARF_WARRIOR.tga`:** Repositioned battle axe blade to face forward-right (matching his gaze and spiked shield) with identical armor/beard/lighting and a pure `#000000` background (`160×120`, 16-bit RGB555 `desc=0x0`, `38,418` B each).
- Regenerated `docs/img/sheets/units.png` (`173/173`, `0` stock/placeholder/missing).

---

## [8.4.2] — 2026-12-26 — Storm Drake Grey-Halo Cleanup

**Patch.** Art fix only; save-compatible with `v8.4.0`/`v8.4.1`.

### Fixed

- **`ICON_UNIT_STORM_DRAKE.tga` & `SPRITE_STORM_DRAKE.tga`:** Removed studio-grey rim speckles (`82` px / `243` px via strict rim-only pass `sat <= 14, lum 70–155, >= 2` black neighbors) and applied `35%` low-saturation outer-edge feathering (`891` px / `585` px), preserving all white-blue wing/horn/chest highlights (`160×120`, 16-bit RGB555 `desc=0x0`, `38,418` B each).
- Regenerated `docs/img/sheets/units.png` (`173/173`, `0` stock/placeholder/missing).

---

## [8.4.1] — 2026-12-26 — Tile-Improvement Icon Transparency Fix (`UPTI*.tga`)

**Patch.** Art fix only; save-compatible with `v8.4.0`.

### Fixed

- **11 MoM `UPTI*.tga` Tile-Improvement Icons (`UPTI01`, `UPTI02`, `UPTI04`, `UPTI05`, `UPTI07`, `UPTI08`, `UPTI10`, `UPTI12`, `UPTI13`, `UPTI28`, `UPTI29`):** Converted outer dark/black box backgrounds to stock CTP2's **`0x7C1F` magenta chroma-key** and set TGA descriptor **`desc=0x01`** (`40×30`, 16-bit, bit 15 = `0`) via border flood-fill, eliminating black boxes behind Farm and sibling tile-improvement buttons while preserving interior shading. Refined slate-blue backgrounds on `UPTI04`/`UPTI07` and dark-shadow preservation on `UPTI28`/`UPTI29`.
- Regenerated `docs/img/sheets/tile_improvements.png` (`23/23`, `0` stock/placeholder/missing).

---

## [8.4.0] — 2026-12-26 — Sirena, Age 3–7 Abyssal Escalation, The Mist, Dark Queen Court, Endgame Balance & `MOM_SNAP` Telemetry

**Minor.** New unit + art + SLIC mechanics + full endgame balance overhaul + compact telemetry tooling. Requires a NEW game for updated `Units.txt`, `Advance.txt`, `age.txt`, `Wonder.txt`, `UnitBuildLists.txt`, and `mom_*.slc` scripts.

### Added

- **`UNIT_SIRENA` & Custom Art (`Units.txt`, `uniticon.txt`, `gl_str.txt`, `ICON_UNIT_SIRENA.tga`, `SPRITE_SIRENA.tga`, `MOM_EVENT_MIST.tga`):** Tail-appended lesser blood-sucking vampire (`CantBuild`, reusing `SPRITE_VAMPIRE` map sprite) and custom `160×120` 16-bit RGB555 event/unit art (`38,418` B each).
- **Silver Counter (`mom_turns.slc`, `mom_spellbook_cast.slc`):** Added `MomPlayerHasSilver[8]` (checking `TERRAIN_BROWN_HILL_GOOD_TWO`, `TERRAIN_BROWN_MOUNTAIN_GOOD_TWO`, `TERRAIN_BROWN_MOUNTAIN_GOOD_FOUR`) and Silver-vs-Werewolf combat rules (non-Silver deals `1` damage; Silver grants `+2`).
- **Age 3–7 Stacking Abyssal Escalation & Sentient Lord Self-Will (`mom_abyss_wardens.slc`, `mom_death_pact.slc`):** Non-despawning escalation (`Age 3` Werewolf + Sirena + guaranteed Silver fallback; `Age 4` Death Knight; `Age 5` Vampire Lord; `Age 6` Lich; `Age 7` Dark Queen) and independent per-lord allegiance (`MomLordUnit[16]`).
- ***Dark Omen* Curses & *The Dark Queen's Song* (`mom_abyss_curses.slc`, `scen_str.txt`):** Age 3+ curses (`8` turns on Arcanus → Werewolf) silenced on `TERRAIN_DEAD` (`17`), curable permanently by sacrificing the smallest city to Player `0`.
- ***The Mist*, Creeping Blight & Asymmetric Dead-Land Sustenance (`mom_death_pact.slc`, `mom_turns.slc`, `mom_geology.slc`):** Aligned Death cedes weakest border city per Age (`3+`) with `4` defenders and `TERRAIN_DEAD` ring (floored at `1` Lone Tower), `5%`/Age irreversible Creeping Blight until sealed, immediate Death undead food independence (`ModifyCityFood` `+10` base / `+16` on `TERRAIN_DEAD`) + `+15g`, and bounded KDE per-age geological emergence curves.
- **Expanded Lore & Specs (`inspirations.md`, `QUICKSTART.md`, `specs/abyss-use-cases.md`):** Added *LotR*, *GRRM*, *Dragonlance*, *Golarion*, *Domains of Dread*, and *Al-Qadim* inspirations, updated player guidance, and appended `v8.4.0` Addendum (`AB-REQ-20..26`, `D-30..32`, `SUC-ABY-20..22`).
- **Compact Sim & Telemetry Tooling (`tools/sim/bench_turns.py`, `tools/sim/endgame_report.py`, `tools/sim/summarize_snaps.py`, `mom_telemetry.slc`):** Pairs with the Path B `MOM_SNAP` 25-turn JSONL emitter (`0.00 MB` `civ3log*.txt`, `~46 KB` per `400t` run).

### Changed

- **Endgame Age Pacing & Deadlock Fix (`age.txt`, `Advance.txt`, `Great_Library.txt`):** Lowered `NeedAdvances` to `0/3/3/2/1/1/1/1/1/1` (eliminating the Age 5–7 faction-gating deadlock) and rescaled `145` advance costs monotonically (`500..1200` → `9500..12000`; `87` `Great_Library.txt` `Cost:` lines synced).
- **3-Civ Coalition Dark Queen & Warden Scaling (`mom_abyss_wardens.slc`, `mom_abyss_stage.slc`, `mom_baddie_towers.slc`, `mom_abyss_queen.slc`, `mom_summon.slc`):** Removed `UNIT_DARK_QUEEN` from Chaos's summon pool and duplicate Age-7 spawn; removed `WONDER_RUNE_OF_RULERSHIP` premature-spawn/instant-win shortcuts; raised stage-scaled `p0` cap (`24 → 50 / 140 / 220`); widened Warden land search (`<=12`) with strict `.valid` capture and `4` escorts + `+12` atk/def; added `16`-unit initial Abyssal Court + **`6`-unit 5-turn court reinforcement waves** while the Queen lives.
- **Death Parity & Dark Regen (`UnitBuildLists.txt`, `mom_turns.slc`, `mom_death_pact.slc`):** Added Death units (`SKELETONS`, `ZOMBIES`, `WRAITH`, `BONE_GOLEM`, `LICH`, `DEMON`, `DRACOLICH`, `UNDEAD_DRAGON`); enabled real dark regen (`maxHP/12` open, `maxHP/6` in Death cities/`TERRAIN_DEAD`); added `MomActiveTurnPlayer` guard so defensive kills don't break the truce; tuned truce break `25t → 10t`, Lord-hostility `sac >= 2 → >= 5`, permanent break `sac >= 3 → >= 8`.
- **Highlander Rings & Dynamic Mana Cap (`Wonder.txt`, `mom_func.slc`, `mom_magic.slc`, `mom_events.slc`):** Aligned all 5 Ring Wonders to `AGE_THREE` (`2400–2800` shields) and wired single-writer `MomMagicMax[p] = 200 + (rung-1)*50 + Lamp*50 + Rings*50 + MomMagicBonusMax[p]`.

### Fixed

- **SLIC Short-Circuit Assert (`mom_death_pact.slc`, `mom_abyss_curses.slc`):** Nested `.valid` checks before `.location` to eliminate `SlicBuiltin.cpp:210 Assertion (res) Failed` (`0` hits in `nature` `100/100` `ctp2-log.exe` verification).

### Verification

- **Static Gates:** `sync-check` (`ALL PASS`), `gate_mana_upkeep.py` (`0` violations), `gate_ai_magic.py` (`0` violations).
- **3-Stage Ladder (`sweep_v840_full_s*`):** Stage 1 (`3×50t`, `15/15 PASS`), Stage 2 (`3×100t`, `15/15 PASS`, `0.75` city spread), Stage 3 `r1` (`200/200`, `0.50` city spread, `SlicBuiltin.cpp:210` fixed & verified `0` hits in `nature` `100/100` `ctp2-log.exe`).
- **Post-Overhaul `400t` `MOM_SNAP` Sweep (`v8.4.2`, `Final-SDL`, `0.00 MB` `civ3log`):** `death` completed **`400/400` (`0.81 t/s`)** reaching **Age 7** across all 4 AI civs, **Abyss Stage 4**, **`4/4` Wardens**, **`3/3` Rings forged & held**, **`521` mana**, and idle `p1` Death `sac=0`; `chaos` reached `T350` (**Age 6, Stage 3, `3/3` Rings, `p0` `31c/350p/88u/2,495 HP`, *The Mist* live**); `sorcery` reached `T225` (*The Mist* live, `1/1` Ring, `300` mana).

---

## [8.3.0] — 2026-12-26 — Summon-Only Creatures, Geological Upheavals, Shared Djinn, Transylvanian Pact & IP Disclaimers

**Minor.** Gameplay + SLIC + Art + Balance + Docs. Requires a NEW game for updated `Units.txt`, `UnitBuildLists.txt`, and `mom_geology.slc` scripts.

### Added

- **Between-Ages Geological Resource Upheavals (`mom_geology.slc`, `scenario.slc`, `scen_str.txt`):** On each new age (`2..10`), an `85%` chance triggers one of `4` rotating upheaval archetypes (*Deep Mantle Upthrust*, *Cooling of Old Magma*, *Planar Ley-Line Surge*, *Subsidence & Mire Seepage*) that probes up to `160` random Arcanus land tiles (`O(1)` bounded) and plants themed deposits strictly where `HasGood(loc) < 0` so existing resources never disappear or get overwritten.
- **3-Stage Balance Ladder Verification (`sweep_v830_*`, `40` runs / `160` AI sphere-games, `concurrency=5`):**
  - Stage 1 (`3×50t`, `25%` Pact): `14/15` pass (`r1 nature` idle P1 defeat at `T46`), `0` SLIC errors, `0` crashes, `0` unexpected asserts.
  - Stage 2 (`3×100t`, `25%` Pact): **`15/15` pass**, `0` SLIC errors, `0` crashes, `0` unexpected asserts; `T100` cities clustered in `9.08–10.33` (`Death 9.42`).
  - Stage 3 (`2×200t`, `25%` Pact): **`10/10` finished** (`9/10` harness ok; `1` non-fatal vanilla `Gold.cpp:180` assert on `civ_life_r2` at `200/200`), `0` SLIC errors, `0` crashes, `40/40` AI survival; `T200` spread **`0.89` cities** (`Death 10.40`, `Chaos 10.67`, `Nature 11.00`, `Life 11.20`, `Sorcery 11.29`), **`0` non-mortal summons** built in city queues, `Catapult` `5.3%`.
- **Trademark & Non-Affiliation Disclaimers (`README.md`, `inspirations.md`):** Added explicit non-affiliation notices citing third-party titles purely as inspirations, and clarified the **5-Ring Highlander collection endgame** (no single wizard casting *Spell of Mastery*).

### Changed

- **29 Non-Mortal Summons Locked to `CantBuild` (`Units.txt`, `UnitBuildLists.txt`):** Locked all `29` planar/spirit, mythic/undead/construct, and low-tier summoned creatures to `CantBuild` (record order preserved at `174` records) and removed `44` entries from `UnitBuildLists.txt` (`AIR: 14→4`, `DEFENSE: 50→33`, `OFFENSE: 50→33`). All `10` mortal faction troops remain buildable.
- **Dual-Sphere `UNIT_DJINN` Summoning (`mom_summon.slc`, `tools/gate_ai_magic.py`):** Added `UNIT_DJINN` to Chaos's Rung `4` & `5` summon pools (with explicit `shared_allow` exception in `gate_ai_magic.py`) so **both Sorcery and Chaos** can summon a Djinn.
- **Transylvanian Pact Rename & Tuning (`mom_death_pact.slc`, `README.md`, `QUICKSTART.md`):** Renamed *Barovia Pact* → **Transylvanian Pact** (traditional Eastern European folklore) and dialed both stand-down checks from `Random(100) < 45` → `Random(100) < 25` (`~44%` combined if both fire independently).
- **Holistic Genie / Lamp Lore (`gl_str.txt`):** Updated `DESCRIPTION_UNIT_{LAMP,DJINN,EFREET}` and `UNIT_{LAMP,DJINN,EFREET}_SUMMARY` to reflect the `+50` Mana pool, 3 minor wishes, Desert Relic Shrines, `35%` desert hut rate, Veteran desert awakening, and shared Sorcery/Chaos summoning.

### Fixed

- **Demon Grey Halo Cleanup (`ICON_UNIT_DEMON.tga`, `SPRITE_DEMON.tga`):** Removed `983` background studio-grey px and feathered `215` rim px (`RGB(123,123,123): 36 → 0`, `38,418` B RGB555).
- **Lamp Spout Lip & Edge Feathering (`ICON_UNIT_LAMP.tga`, `SPRITE_LAMP.tga`):** Repaired the chip on the spout lip, filled `7` 1px edge dings, and applied 15% outer-edge smoothing across `865` rim px (`38,418` B RGB555).

---

## [8.2.1] — 2026-12-26 — Wetlands 25/75 Original Blend & Mini Icon Fix

**Patch.** Art fix. Save-compatible with `v8.2.0` (no SLIC, unit-stat, or AI data changes).

### Fixed

- **Wetlands (`TERRAIN_SWAMP`, `btype=6`) blend ratio (`gtset555.til`, `gtset565.til`):** Corrected the Wetlands admixture from `75% mod / 25% original` to **`25% mod / 75% original`** across all `13` variants (`17,280` px per file, re-blended cleanly from pre-blend `51a63eb`), restoring the bright green-and-blue marsh water look.
- **Wetlands mini terrain icon (`UPNI06.tga`):** Updated the `40×30` 16-bit RGB555 icon (`2,418` B) to match the `25% mod / 75% original` Wetlands tile (replacing the dark tar-pit icon). Regenerated `docs/img/sheets/{arcanus_tileset,terrain}.png`.

---

## [8.2.0] — 2026-12-26 — Pitch Resource Art, Wetlands Rename, 75/25 Terrain Overlays & Unit Halo Cleanup

**Minor.** Art + Strings + Docs. Save-compatible with `v8.1.x` (no SLIC, unit-stat, or AI data changes).

### Added

- **Custom Pitch Resource Art (`TERRAIN_SWAMP_GOOD_ONE`):** Added custom hand-painted isometric Swamp Pitch tar-pit art — `UPGP001L.TGA` (`160×120` 16-bit RGB555, `38,418` B), `UPGI01.TGA` (`160×120` 16-bit RGB555, `38,418` B), and `GG001.SPR` (`10,082` B `FRPS` v1.3, `_SPRITEFILETYPE_GOOD = 7`).

### Changed

- **Pitch & Wetlands Display Strings (`gl_str.txt`, `goods.txt`, `tips_str.txt`, `Great_Library.txt`):** Overrode `TERRAIN_SWAMP_GOOD_ONE` display name to **`Pitch`** (matching existing SLIC `MomPlayerHasPitch` mechanics), renamed `TERRAIN_SWAMP` player-facing text from `Swamp` to **`Wetlands`** (keeping the internal `TERRAIN_SWAMP` DB ID intact), updated terraform tooltip/statusbar strings, and aligned the Wetlands `Goods:` list in `Great_Library.txt` to `Pitch / Rice / Wild Mana / Nightshade`.
- **75/25 Terrain Overlays (`gtset555.til`, `gtset565.til`):** Applied the `75% mod / 25% original` admixture in-place across all `38` variants of **Wetlands** (`btype=6`, `13` variants), **Jungle** (`btype=7`, `10` variants), and **Forest** (`btype=22`, `15` variants), preserving all `1,245` native `0..3` edge-transition markers verbatim in each `.til` file (`58,962` px blended per file).

### Fixed

- **Studio-Grey Halo & Shadow Cleanup (8 TGAs):** Cleaned leftover flat `RGB(123, 123, 123)` studio-grey background blobs and floor shadow strips across both `ICON_UNIT_*` and `SPRITE_*` pairs for **`MAGE`** (`-196` px), **`WAR_MAGE`** (`-139` px), **`DROW`** (`-101` px), and **`PEGASUS`** (`-728` px + `34` faint bottom shadow px), preserving beards, robes, armor, staves, and hooves.

---

## [8.1.1] — 2026-12-26 — Barovia Pact Documentation & Final Balance Sweep Validation

**Patch.** Docs + Simulation Harness + Balance Validation. Save-compatible with v8.1.0 (no SLIC/unit/AI data changes).

### Added

- **Final balance validation (`sweep_200t_v810`, 2×200t + 1×100t per civ, `concurrency=5`):** All `15/15` scheduled simulation runs passed the configured acceptance criteria across five spheres (`11/15` reached their scheduled turn targets and `4/15` ended after P1 defeat markers). All `60/60` AI sphere observations retained cities in the closing observation window. Recorded `0` SLIC errors, `0` crashes, `0` stalls, `0` unexpected assertions, and `15/15` plane-goods checks. Death led early expansion (T50 mean `8.00` vs `4.98` across the other four spheres), while late-game city counts converged near `10.5`–`11.0`. Catapults accounted for `1.71%` (`96/5,615`) of logged unit queue attempts. Magic-event counts (`2`/run) do not distinguish init lines from live casts and are inconclusive. Known engine AI assertions (`insert_ok` concentrated in `civ_death_r2`, `1,685/2,818`) remain deferred. *(Metrics derived from engine logs: unit builds are queue attempts, city-turn totals are city-analysis log lines, end-city counts cover the final six logged turn indices, and peak-city counts are distinct city-name tokens encountered.)*

### Changed

- **Barovia Death Pact documentation (`README.md`, `QUICKSTART.md`, `CHANGELOG.md`):** Reconciled stand-down probability wording to match `mom_death_pact.slc` — **45% chance per eligible attack or battle check** (~70% combined if both checks fire independently during the same attack), no city-capture forcefield, `+15` Mana *Sacrificial Tribute* (capped at Mana max), and *Bad Juju* breaking the pact for `25` turns (permanently after `3` sacrifices).
- **Simulation & UIWalk harness documentation/upgrades (`tools/sim/run_sim.py`, `tools/sim/run_parallel_sims.py`, `tools/uiwalk/uiwalk.py`):** Documented engine-log metric definitions and caveats without altering JSON schemas or pass criteria, and included the concurrency-5 semaphore sliding-window pool, `--turn-schedule`, incremental log tailing, and named-mutex (`Local\MoM_UIWalk_InjectFile_Lock`) injection serialization.

---

## [8.1.0] — 2026-12-26 — Barovia Death Pact, AI Balance Overhaul, Spellbook UI & Redesigned Scrolls/Wands

**Minor.** Gameplay + Art + Balance + Docs. Requires a NEW game for updated SLIC/unit/AI data.

### Added

- **Desert Rewards:** Mana Stones (`+6` Mana/turn bonus), 4 Desert Relic Shrines, Buried Lamps, ambient desert finds (`12`-turn cooldown), `35%` desert goody-hut Lamp chance, and Desert Genies (`Djinn` + `Efreet` drops).
- **Plane 1 (Abyss) Strategic Resource Enrichment (`wldgen.cpp`):** Guarantees Abyss spawns strictly more Mana Stones (`>= p0 + 12`), Mithril Ore (`>= p0 + 6`), and Adamantium (`>= p0 + 6`) than Arcanus.
- **Barovia Death Pact (`mom_death_pact.slc`):** While the pact is active, superstitious Barbarian armies (without Werewolves) have a **45% chance to stand down at each eligible attack or battle check** (~70% combined if both checks occur independently during the same attack). City capture remains possible. Slaying a Barbarian harvests **`+15` Mana** (*Sacrificial Tribute*, subject to the Mana cap) but triggers **"Bad Juju"**, breaking the pact for `25` turns (permanently after `3` sacrifices). The Dark Queen remains non-hostile.
- **Spellbook UI Strings & Fresh Screenshots:** Added missing `STATUSBAR_SHORTCUTPAD_SPELLBOOK_BUTTON` and `TOOLTIP_SHORTCUTPAD_SPELLBOOK_BUTTON` strings (`tips_str.txt`), corrected README/QUICKSTART counts (`138` spells, `44` Heroes & Wizards, `15` Tarot & Overlord cards, Scrolls cap `5`), and added 4 true-color `v8.1.0` gameplay/Spellbook screenshots (`arcanus_gameplay_v8.png`, `magic_status_v8.png`, `spellbook_casting_v8.png`, `summon_creature_v8.png`).

### Changed

- **Redesigned 25 Sphere Scrolls & 15 Sphere Wands:** 4×-supersampled icons with consistent sphere colors (Gold/Emerald/Cyan-Blue/Violet/Crimson-Red); Scrolls carry glowing spell-effect symbols on parchment and Wands feature ornate dark-wood shafts topped with sphere-colored faceted crystal gems shaped to each spell effect (`38,418` B RGB555).
- **Unit & Terrain Art Polish:** Restored 4-legged dappled-grey `Centaur Bowman` from intact ancestor `bak-20260927-173131` (floor shadow/white specks removed), despeckled 12 unit icons (`Djinn`, `Lamp`, `Apprentice`, `Griffin`, `Salamander`, `Jafar`, `Minion`, `Drow`, `Arch Mage`, `Mage`, `War Mage`, `Warlock`), and shipped 75/25 terrain overlays (`Plains`, `Grassland`, `Desert`, `SPECIAL2`).
- **AI Expansion & Unit Build Rebalance:** Unlocked `UNIT_PEASANTS` on Turn 1, reordered `AdvanceLists.txt`, removed `UNIT_CATAPULT` from `UNIT_BUILD_LIST_OFFENSE`, adjusted `STRATEGY_DEFAULT` to `0.30 / 0.50 / 0.20` (Offense/Defense/Ranged), and tuned early Death unit stats (`Units.txt`).

### Fixed

- Activated deadlocked `MomSphereRootGrant` (`mom_magic.slc`, removing premature rung-1 seed in `MomMagicPoolTick`), fixed `tileutils_EncodeTile16` heap corruption (`tileutils.cpp`), added SLIC event-handle guards across 6 `.slc` files, fixed `TERRAIN_HILL` Mana Crystal slot `4` and `BROWN_MOUNTAIN` Mithril/Adamantium SLIC checks, upgraded `run_parallel_sims.py` to a semaphore sliding-window pool, and fixed BGR→RGB screenshot saving + resize shape guard in `run_sim.py`.

---

## [8.0.0] — 2026-12-25 — Item Ecosystem Overhaul & Combinatorial Highlander Rings

**Major.** Gameplay + UI + Art. Requires a NEW game: saves cache compiled SLIC and unit DB entries.

### Added

- **5 Wonder-Forged Combinatorial Highlander Artifact Rings:** Reclassified Rings as **Artifact Vessels** under `'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings`, replacing city-built `UNIT_RING_MIGHT` charges with 5 unique Sphere Artifacts forged on Wonder completion (`WONDER_MYSTIC_XS_TOWER`, `WONDER_GAIAS_SHRINE`, `WONDER_WALL_OF_BONE`, `WONDER_FORGE_OF_CHAOS`, `WONDER_CELESTIAL_BEACON`). Each Ring grants eternal `+1/+2/+3` combinatorial Hero buffs (`<= +3` hard cap), scales initial `ForgePower` (`1..3`) with forging Age and Mana store, decays across later Ages unless stabilized, and rolls a unique budgeted tuple across 525 archetypes (5 Stat Archetypes × 15 Sphere Prefixes × 7 non-duplicating Mythic Suffixes: *Phoenix*, *Arcanist*, *Delver*, *Fate*, *Sovereign*, *Forge*, *Slayer*).
- **Venn-Diagram Overlap Cascades, Per-Ring Codex Inspection & 5-Ring Endgame:** Holding Rings from multiple Spheres triggers **10 two-color Venn-diagram overlap cascades**, **Triad Resonance** (`>= 3` Rings: multi-Age decay immunity + `+10` Mana/turn), and **5-Ring Highlander Convergence** (Living Mana Stone `+25` Mana/turn, `'j'` **Limited Wish**, and the **Dark Queen Shatter** victory path). Every forged Ring's Sphere, Age, Power Tier, Stat, Prefix, owner, and Mythic Suffix is inspectable in the **Ring Codex** under `Artifacts`.
- **6 Color-Coded Universal Potions & `'j'` -> `Potions` Menu:** Added `Potion of Healing`, `Potion of Iron Skin`, `Potion of Mana Surge`, `Potion of Acid`, `Potion of Speed`, and `Potion of Strength` with custom icons and dedicated Magic Menu access.
- **25 Sphere Scrolls (`5`/Sphere) & 15 Sphere Wands (`3`/Sphere):** Expanded city-craftable reactive combat items with upfront Mana build costs, custom art, and Great Library documentation (`131` -> `172` shipped unit icons).

### Changed

- **Unit Art Convergence & Documentation:** Aligned Dwarf Warrior/Crossbow/Runesmith and Dark Dwarf Warrior/Crossbow art to Brax/Dark Dwarf style, removed grey halos on Treant/Mage/Centaurs/Alorra, synced `README.md` Art & Spritesheets counts (`172` units, `23/23` terrain & tile improvements, `25/25` Arcanus tiles, `26/26` Abyss tiles), and updated in-game version strings (`packlist.txt`, `scen0000/scenario.txt`).

---

## [7.5.0] — 2026-12-24 — 15 Major Arcana Tarot Deck, 3-Choice Underdark Dungeons & Expedition Torches

**Minor.** Gameplay + Art. Tag `v7.5.0` (`9c3ccff`).

### Added

- **15 Major Arcana Tarot Cards & Dark Queen Overlord Threat Deck:** Expanded Fate Cards into a 5-slot Major Arcana Tarot hand (10 playable Arcana cards with custom `MOM_TAROT_*.tga` art, card back, and Inspect view) paired with a 3-card Overlord Threat deck (Wandering Monster, Shadow Ambush, Mana Drain) counterable by *The Hierophant* Astral Ward.
- **3-Choice Underdark Dungeons:** Vault encounters now present three tactical options: `Breach & Fight`, `Search for Treasure` (Gold + Tarot card or guardian trap), and `Scout & Bypass` (`+Gold`, `+1` Fame, `-5` Threat).
- **Cross-Game Loops & Expedition Torches:** Wired Fame milestone payouts (`10/20/30` Fame) and `20+` Fame `+1/+1` mastery, Combined-Arms Morale (`+1` Attack for `3+` distinct unit types), elemental adjacency resource seeding, rare Desert (`3%`), and Tar Pits–gated **Expedition Torches** (consumed on dungeon/tower entry for `+50%` loot, `+15` Mana, `50%` encounter bypass, and `+1` Night Attack).

### Fixed

- Restored 121 unit TGAs, repacked shrub-free Desert and Tar Pits Swamp into `gtset555.til` and clean RGB565 `gtset565.til` while preserving dense Forest canopy, tuned AI expansion, and verified 5/5 sphere simulations.

---

## [7.4.0] — 2026-12-24 — Multi-Sphere Schools, MoM Events, Resource Gating & Quickstart Guide

**Minor.** Gameplay + UI + Docs. Tag `v7.4.0` (`e74944c`).

### Added

- **Multi-Sphere Schools & Unified Magic Menu:** Adopted `3/3/3/3/2` sphere school distribution, added tactical Fireball/Lightning spells and Death Abyss mastery / Barbarian pact (`mom_death_pact.slc`), unified `SpellbookButton` and `'j'` hotkey on `MagicMenu` with spell rarity, item counts, and 80×60 SLIC menu art.
- **Events, Progression & Economy Loops:** Added MoM random World Events/Omens, Fate/Astrology deck, Mithril/Adamantium weapon grades, city capture plunder/fame, Noble/Sage hero perks, tiered healing, Armsmaster XP, enchantment diplomacy, stateless combat buffs, Abyss night cycle, and Fiat/Agora economy.
- **Resource Gating, Terrain Icons & Quickstart:** Added strategic resource gating, `23/23` custom terrain and tile-improvement icons, `QUICKSTART.md`, parallel simulation runner (`run_parallel_sims.py`), and 200-turn campaign screenshots; merged `fix/uiwalk-mouse-flood` onto `main`.

### Changed

- Renamed Abyss tilesets to `plane1_{555,565}.til`, normalized Dwarf/Dark Dwarf/Hero/Spearmen/Swordsmen art scale, downscaled Lamp and magic items to `52%`, darkened dense Forest canopy, and rebuilt rolling Hill tiles.

---

## [7.3.0] — 2026-12-22 — Wave-3 Few-Shot Art Convergence & Standalone SpellbookButton

**Minor.** Art + UI. Tag `v7.3.0` (`7686bbb`).

### Added

- **Standalone `SpellbookButton`:** Restored stock `NationalManagementButton` (removing shadowed `upcb11*.tga`) and placed a standalone ornate `SpellbookButton` at `(6, 130)` inside `ControlPanelWindow`/`ShortcutPad`.

### Changed

- **3-Pass Few-Shot Art Convergence:** Completed 20-sample 3-pass convergence across units, governments, buildings, wonders, unique advances, and dark-fantasy `HERO_` portraits; rescaled Drow and Dark Dwarves/Dwarves/Goblin; shipped uniform coastal/ocean tiles and Wave-3 terrains.

### Fixed

- Defringed exterior and interior light-gray cutout halos across 123 unit TGAs and updated `README.md` with Wave-3 gameplay screenshot and feature provenance.

---

## [7.2.0] — 2026-12-21 — Abyss Portals, Great Library Lore Overhaul, Logging-SDL Balance & Reactive Items

**Minor.** Gameplay + Lore + Art + Tooling. Tag `v7.2.0` (`12d9740`).

### Added

- **Abyss Portal Campaign & Pact:** Made the Abyssal Obelisk unbuildable, appearing in Age 2 as an unexplored stargate and spawning bounded monster waves in Age 3; added named Abyssal Wardens, Two-Avatar Portal Pact (Raistlin–Crysania Concord), dungeon combat payouts, and famine expiry.
- **Reactive Combat Items & Auto-Explore:** Gated craftable items across Ages 1–7 with reactive combat triggers, imported 35 MoM hero portraits, added city/good `.SPR` sprites, strategic goods, stone-fort goody huts, `ORDER_AUTO_EXPLORE` (`ButtonLocation 10`), and 15% epsilon-greedy AI magic exploration (`MomAiMagicTick`).
- **Logging-SDL Simulation & Class Balance:** Added `run_sim.py` and balance audit scripts, class-balance revisions 1–3, Monarchy/Republic/Theocracy `3/5/8/13` phi city caps, `CivilisationOnly`, Centaur/Minotaur asymmetry, and `GoodyHutExcluded`.

### Changed

- **Great Library & 2e Lore Overhaul:** Added 2e-style Player's Guide to Arcanus & the Abyss; rewrote 143 unit/hero/glyph stubs, 82 proxy-unit histories, 48 spell descriptions, and item lore; cross-correlated advances with unlocked units, items, buildings, wonders, spells, and tile improvements.
- **Wave-2 Art & 16-bit TGA Pipeline:** Repacked Wave-2 Arcanus terrain tiles, upgraded `packicon.tga`, fixed bottom-origin TGA orientation, and standardized 16-bit RGB555/ARGB1555 output.

### Fixed

- Hardened SLIC `KillUnit`/`CaptureCity`/`BeginTurn` handlers with nested `.valid` and `IsPlayerAlive` guards across `mom_abyss_*.slc` and `mom_items.slc`.

---

## [4.0.0] — 2026-08-05 — artifacts are vessels, and the magic UI is one tree

**Major.** Gameplay + UI + tools. Requires a NEW game: saves cache compiled SLIC.

This is the release the `spec(v4)` commits were written against. It breaks with
3.x in four places a save cannot survive: a tribe's sphere is now derived from
its civilisation rather than its seat, magic is reached through one tree instead
of two parallel systems, artifacts exist as owned objects on the map, and the
menu system was rebuilt rather than patched — every message the player reaches
through is newly declared, so the old message IDs a save caches are gone.

### The anchor

**Artifacts are vessels, not powers.** The lamp is the first one: a thing that
sits on the map, is owned by whoever holds it, and can be taken. Every rule in
the new system falls out of that one decision — the genie is BOUND to a vessel,
banished to `Site` when unowned, and never destroyed; a wish spends from the
holder's pool, not from a hidden budget; capture moves the artifact because
capture moves the unit carrying it. Nothing needed a special case.

### Added

- **Artifacts and wishes** (`mom_artifacts.slc`, newly included by
  `scenario.slc`). The lamp grants Riches, Power, Servant, or Artifacts. Wishes
  are enumerated and consumed; the panel reads its counts from the vessel rather
  than from per-player scratch state.
- **`mom_summon.slc` and `mom_ai_magic.slc`** split out of the magic core and
  wired into `scenario.slc`. Same behaviour, separable surfaces.
- **One magic tree.** `j` opens the hub; the control-panel button is a shortcut
  into the same hub rather than a second, divergent entry point. The spellbook
  arms bind to their own labels instead of inheriting the layer's.
- **The menu system was rebuilt, not patched.** Every arm the player can reach —
  hub, spellbook, summon, artifacts, wishes, store — is declared once with its
  own message and its own button labels. Previously arms inherited text from the
  layer that opened them, which is why the wrong string appeared depending on how
  you arrived. Close is now always the first arm declared, and no menu exceeds
  the five-arm alertbox ceiling; both rules are enforced by the build rather than
  by care. New menus this cycle: artifacts, wishes, the wish-grant arms, and the
  summon menus for the Death and Chaos additions.
- **Death gains Skeletons, Dracolich, Death Knight and Lich**, with real
  sprites rather than placeholder art.
- **Chaos gets the WildRoll** — a demon or an angel, and the player does not
  choose which.

### Changed — breaking

- **A tribe's SPHERE now follows its CIVILISATION, not its player seat.** The
  seat assumption was inlined at five further sites in the SUMMON lane; all
  five now use the predicate. Verified across all five tribes over 250 turns.

### Fixed

- **Advances that listed themselves as their own prerequisite could never be
  researched.** `ADVANCE_AGRICULTURE` was the visible case — the generator
  emitted a self-prereq, and the engine treats an unmet prereq as unmet forever,
  so the button was live but the research never landed. The generator now drops
  self-prereqs and the validator refuses to emit one again.
- **Advanced farm tile improvements were gated behind an advance that could not
  be reached**, for the reason above.
- **The Lamp shipped as a warrior with the wheels taken off** — it carried a
  combat unit's template rather than a vessel's.
- **The preflight blamed the wrong monitor**, and assumed stock string keys form
  a family; `ID_BUTTON_BACK` does not exist.
- **Three defects the static gates could not see**, plus gates so two of them
  cannot recur: the alertbox five-arm ceiling (MEASURED, not assumed) and the
  Close-first rule now fail the build.

### Tools

- **`validate_scenario.py` grew gates for the failure modes this cycle actually
  produced**: unbalanced quotes in `scen_str.txt`, stray newlines swallowing the
  following key, self-prerequisites, dangling advance references, and unit
  category/flag combinations that cannot be built.
- **`uiwalk` probes** for the artifact and wish panels, so the panel contract is
  checked against a running game rather than by reading.

---

## [3.11.0] — 2026-08-03 — a fixed pool, and a price that varies by tribe

**Minor.** Gameplay. Requires a NEW game: saves cache compiled SLIC.

### The anchor

**Every civ's mana pool is now a fixed 200.** It used to vary — Life 200 /
Nature 220 / Sorcery 260 / Death 240 / Chaos 300 — and it varied *in the same
direction* as the generation multiplier (`MomMagicSchoolPct` 100/110/125/115/140),
so Chaos held 50% more mana AND earned 40% faster: two advantages stacking
multiplicatively. Worse, the SMALLEST cap silently dictated the price ceiling for
everyone.

A fixed pool decouples the dials and gives one constant to express every other
number against — the player always knows they have 200, and every cost is legible
as a fraction of it.

### Changed

- **Summon price = `(45 + 30 * rung) * MomSummonCivPct / 100`.** The rung curve
  shipped in 3.10.0 is unchanged and still does the work it did; the civ
  percentage multiplies on top of it.

  | civ | pct | r1 | r2 | r3 | r4 | r5 | r5 as % of pool |
  |---|---|---|---|---|---|---|---|
  | Chaos | 92 | 69 | 96 | 124 | 151 | 179 | 90% |
  | Nature | 68 | 51 | 71 | 91 | 112 | 132 | 66% |
  | Life | 64 | 48 | 67 | 86 | 105 | 124 | 62% |
  | Sorcery | 54 | 40 | 56 | 72 | 89 | 105 | 53% |
  | Death | 54 | 40 | 56 | 72 | 89 | 105 | 53% |

  **The percentages are derived, not chosen.** Each is that sphere's own roster
  cost at equal rung against the all-sphere mean (Chaos creatures are 1.39x the
  mean, Death 0.81x), rescaled so the dearest civ's rung-5 creature costs 179 —
  90% of the fixed pool. Cheapest summon in the game is 40, dearest 179, and every
  civ can afford its own best creature.

  **Two dials, deliberately separable.** RUNG is knowable before you click — it is
  your own ladder position. CIV is a fixed property of your tribe. What the roll
  *returns* stays unknown; that is the spin, and it is not the price.

  Death and Sorcery land on the same 54 because their rosters genuinely cost the
  same at equal rung. Their distinction is meant to come from other dials, not
  from a number invented to separate them.

### Fixed

- Corrects a claim in the 3.10.0 entry: the 195 ceiling was justified there by the
  per-sphere caps, which no longer exist. The ceiling is now set by the fixed 200
  pool and the dearest civ percentage.

### Added (gates)

- `gate_mana_upkeep.py` assertion 13 extended: every site applying the rung curve
  must also apply `MomSummonCivPct`. Proven by removing the civ scale from one of
  the four sites and watching it fail — matching only the rung half would let a
  partial edit through, which is the same shape as the flat rate it replaced.

### Verified

In-frame at 3900BC, playing Life (pct 64) at rung 1: *"You begin the summoning...
Mana: 22 / 200"* — `75 * 64 / 100 = 48` charged against a 200 cap. All five pools
read under 200.

Rungs 2-5 remain unobserved; they are thousands of science away and out of reach
of a short run.

---

## [3.10.0] — 2026-08-03 — a summon costs what it is worth

**Minor.** Gameplay. Requires a NEW game: saves cache compiled SLIC.

### The defect

Every summon cost a flat **75 mana**, at every rung:

| rung | creature | shields | mana |
|---|---|---|---|
| 1 | Phantom Warriors | 150 | 75 |
| 1 | Warbears | 350 | 75 |
| 3 | Storm Giant | 1500 | 75 |
| 5 | Storm Drake | 4000 | 75 |

A **27x swing in value at one price**. Upkeep had scaled with rung since v3.5.0,
so acquisition was the missing half of that system — and the gap pushed play the
wrong way: summoning was poor value at rung 1 and absurd value at rung 5.

### Changed

- **Summon price is `45 + 30 * rung` → 75 / 105 / 135 / 165 / 195.**

  The ceiling is load-bearing, not taste: `MomMagicSchoolGrant` caps pools at
  Life 200 / Nature 220 / Sorcery 260 / Chaos 300, so a price above 200 would put
  rung 5 permanently beyond Life's reach.

  **The gate uses the ladder rung; the debit uses the rolled rung.** A roll can
  return any creature at or below the caster's rung, so requiring
  `45 + 30 * MomSphereRung` up front guarantees whatever comes back is
  affordable — a click can never be consumed by a summon that cannot be paid for
  — and you then pay for what you actually got.

  All four sites use one expression: human gate (button body), human debit
  (`MomSummonOrderTick`), AI gate and AI debit. The AI must not play a cheaper
  economy than the player; that exact divergence already bit this mod once on the
  upkeep rate.

- The summon arm no longer misquotes its own price. `"Summon Creature (75)"`
  became false the moment price scaled; the arm is now `"Summon Creature"` and
  the price appears on the panel's rung line and in the refusal message.

### Fixed

- `MOM_MSG_SUMMON_NOMANA` hardcoded "A creature costs 75". It now reads the live
  price.

### Added (gates)

- `gate_mana_upkeep.py` assertion 13: the price must derive from the rung at
  BOTH the gate and the debit of BOTH paths, and no bare `75` may survive on the
  summon path. Proven by reintroducing a flat 75 in the AI debit and watching it
  fail, then restoring.

### Known

- **Button labels do not interpolate.** `{Scalar}` substitution works in message
  bodies but a `MOM_MSG_BTN_*` label renders the literal braces — measured, both
  surfaces in one frame. Arms must be static strings.
- The curve is verified at **rung 1 only** (in-frame: "a creature of your rung
  costs 75, and you hold 50"). Rungs 2-5 are thousands of science away and were
  not reachable in a short run; the arithmetic is `45 + 30*r`, the behaviour at
  those rungs is unobserved.

---

## [3.9.0] — 2026-08-03 — a tribe begins knowing its own sphere

**Minor.** Gameplay + tooling. Requires a NEW game: saves cache compiled SLIC.

### The defect

A tribe's own magic sat 27 advances and ~19,300 science away, because
`ADVANCE_*_MAGIC` hangs off `ADVANCE_GRAND_MASTERY` and nothing anywhere granted
it. The player met this as "You have not yet learned the magic of your sphere" in
3675BC. Removing the v3.2.0 rung floor in 3.7.0 fixed a real tech-tree bypass and
exposed what the floor had been imitating: a starting-advance mechanism that was
never built.

### Changed

- **Tribes start holding their sphere root.** `MomSphereRootGrant`
  (`mom_magic.slc`) grants `ADVANCE_LIFE_MAGIC` / `NATURE_MAGIC` / `SORCERY` /
  `DEATH_MAGIC` / `CHAOS_MAGIC` to players 1..5. It is guarded on
  `MomSphereRung[p] < 1`, which `MomSphereRungTick` clears on the grant — the
  guard latches itself, so no separate latch array is needed and no new SLIC
  state was added.

  **Verified for Nature and Sorcery**, both of which hold summoned creatures by
  turn 20 — far too early to have researched a 1035-science root. **Death shows
  rung-0 behaviour for a full 200 turns and is unexplained**; see *Known* below.
  Ship this knowing the grant is not confirmed for every tribe.
- **The five rung-1 creatures are buildable at the sphere root**, not the lore
  advance. Previously a Warbears cost 1970 science to BUILD and nothing but mana
  to SUMMON; both now open together, so the choice is an honest trade of 75 mana
  plus preparation against 350 shields. Only these five `EnableAdvance` values
  move (`LIFE_LORE` → `LIFE_MAGIC`, and the four siblings). The creature is still
  production-gated by its shield cost.

  This also closes a gap measured across the AI build lists: before it, **no
  tribe had a single racial unit buildable under 455 science**, so every early
  army was neutral Spearmen and Swordsmen and the only sphere-flavoured units on
  the map were summoned ones.

### Fixed (harness)

- **The 200-turn probe could not boot.** `full_game_v3.json` prologue step 27 was
  a posted click at (600,6). The identical ping had been diagnosed as fatal and
  migrated to `hover` in the per-turn cycle only; the prologue's copy survived,
  in the same file, under a comment reading "This is the ONLY posted click in the
  file". Every run died `0xC0000005` right after the main-menu shot — at HEAD,
  with the mod reverted, in every scenario. Now `hover`, and two consecutive
  200-turn runs complete.
- `uiwalk.scenario_pack_index()` derives the scenario row instead of pinning it.
  The engine sorts the picker **case-insensitively**, so `mom` is row 3; a pinned
  row was correct but unverifiable, and "correcting" it to 5 loaded `smm`.
- `probe_long_game.py` gains `PROBE_OBSERVE=1`: no posted clicks at all, for
  displays where the engine letterboxes its 800x600 UI and any posted click
  faults.
- New `tools/uiwalk/probe_scenario_list.py` — captures the picker without
  selecting, since `inject_select`'s `SelectItem` has no bounds check.

### Added (gates)

- `validate_scenario.py` gate 29 `check_slic_arrays_declared`: an undeclared SLIC
  **array** is a hard "Symbol is undefined" error at load, unlike a scalar, which
  the engine silently auto-creates — one reached the operator as a load-time
  modal. Catchable statically, so it should never reach a playtest again.

  It also checks declaration **order** against the real `#include` sequence in
  `scenario.slc`: a use in a file that loads before the declaring file is the
  same hard error, and the first draft of `MomSphereRootGrant` had exactly that
  (`mom_turns.slc` include 49 reading `MomSphereRung[]` from `mom_summon.slc`
  include 54). Proven against a 4-case battery — clean tree passes, the ordering
  bug fails, an undeclared array fails, restored tree passes.

### Known, measured, NOT fixed

Two 200-turn runs (see `lessons_learned.md`):

- **AI armies are majority-summoned** — Nature 26/46 (57%), Sorcery 30/43 (70%),
  stable t80→t200. The AI summons on a 70% per-turn roll whenever solvent, with
  no bound relative to army size. A ratio cap is a design decision, not a bug fix.
- **Death never summons**, holding exactly its 240 mana cap from t20 to t200. The
  income-only-gate hypothesis was patched, tested, **falsified**, and reverted.
  Affordability and an empty pool are both eliminated; the surviving hypothesis is
  that `MomSphereRung[4]` is still 0, i.e. the sphere-root grant above does not
  reach Death. The next step is to READ that variable — the probe samples
  per-player mana but not rung — rather than infer it from behaviour again.
- **Chaos never plays** — 0 units and 0 mana in all ten samples, so player 5 never
  takes a turn. Starting placement in the map, not SLIC.

---

## [3.8.0] — 2026-08-02 — unit stats are rank-cast from the source, not multiplied

**Minor.** Data. Every combat unit's stats change; saves keep whatever the
database said when they were made.

### The defect

The port rescaled civ2 stats with flat multipliers:

```python
attack    = attack_raw * 5
defense   = max(5, def_raw * 5)
hp        = 10              # hp_raw parsed, then DISCARDED
```

Three consequences, all of them the balance complaint:

- **Linear multiply lets the top run away.** civ2's attack median is 5.5, so x5
  pinned most of the roster at 5–30 while a 15a Great Wyrm reached 75. The gap
  between a dragon and an army grew without bound instead of saturating.
- **The floor crushed the bottom.** civ2's defence median is 2–3, so
  `max(5, d*5)` put nearly every buildable unit at 5–15 and threw away the real
  spread the source has — War Troll 5d, Iron Golem 5d, Ariel 8d all collapsed
  together. This is why built units looked like they had no armour: they had it
  in the source, and the map destroyed it.
- **MaxHP shipped as a literal 10 on every unit.** civ2 carries a real durability
  axis, 1h Spearmen through 6h Great Wyrm, and the port parsed `hp` only to pick
  a sprite size before writing the constant. The engine *does* honour MaxHP
  (`UnitData.cpp:6256`); stock CTP2 simply never varies it. A dragon died as fast
  as a peasant.

### Changed

Stats are now **rank-cast**: each unit is placed by its rank position within the
civ2 distribution, then re-cast onto a CTP2 target range anchored so source
min/median/max land exactly on target min/median/max. The ordering is the
original designer's; only the range and the curve are ours.

The warp is `smoothstep`, `w = p²(3−2p)` — its gradient rises to a peak at the
midpoint and decays after, so power climbs steeply out of the trash tier then
saturates. Massed cheap units stay relevant against a top-tier creature.

```
              before            after
SPEARMEN       5/  5/10/1     10/ 10/10/1
CATAPULT      30/  5/10/1     45/ 10/10/1
WAR_TROLL     25/ 25/10/1     54/ 43/35/1     <- buildable, real armour
GUARDIAN_SPT   5/ 25/10/1     10/ 43/35/1
ARCHANGEL     60/ 60/10/2     92/100/20/5
GREAT_WYRM    75/ 45/10/2    100/ 87/60/5
INFERNAL_DEV 495/  5/10/1    100/ 10/10/1     <- outlier tamed
                                (attack/defense/HP/firepower)
```

Resulting spread: attack 10–100 (median 35), defence 10–100 (median 15), **HP
10–60 across 5 distinct values**, firepower 1–6.

Targets live in `mod_policy.json` under `unit_stat_scaling.stat_curve`.
Attack/defence/firepower use **stock CTP2's own min/median/max**, so nothing
lands outside a range the engine already ships. HP has no stock spread to match —
stock is flat 10 on all 74 units — so its target preserves the *source* ratios
instead: civ2's 1/2/6 becomes 10/20/60, floor left at today's universal value so
no unit loses HP.

Infernal Device's 99a (at cost 480, 6.6× the next attack for a seventh of the
price) is excluded when measuring the source distribution, so one broken row
cannot stretch the scale for everyone. It is still cast — it just no longer
defines the maximum.

### Tooling

- `validate_scenario.py` gate 28: no combat stat may collapse to a single value
  across the roster, and none may exceed stock CTP2's own maximum. Proven to
  reject a re-flattened MaxHP before being trusted. A stat with one distinct
  value is a dropped column, not balance.

## [3.7.0] — 2026-08-02 — summoning costs what building costs

**Minor.** Behavioural. Old saves are unaffected because they cache compiled
SLIC; the change applies to new games.

### The imbalance

The same creature cost **1970 science to build and 0 science to summon**:

```
SPEARMEN       150 shields   ADVANCE_WARRIOR_CODE   (start advance)
CENTAURS       250 shields   ADVANCE_SHAMANISM      (455 science)
WARBEARS       350 shields   ADVANCE_NATURE_LORE    (1970 science)
```

`MomSummonRoll` floored the ladder rung at 1, so every tribe had rung-1
summoning from turn one and the summon path skipped the tech tree entirely. A
tribe's only sphere-flavoured units were therefore ones it *could never have
built* — which is why the Tribes of Nature arrived at your border as three
identical Warbears, over and over.

The floor was added in 3.2.0 against "a tribe that starts holding its sphere root
never fires the `GrantAdvance` that would raise it off 0". **That premise is
false here** — nothing in the scenario grants a `*_MAGIC` or `*_LORE` advance and
there is no starting-advance mechanism, so no tribe ever starts holding its root.
It guarded a case that does not exist, and cost a whole tech gate.

### Changed

- **A tribe cannot summon until it researches its sphere's magic.** Rung 0 now
  falls through every band, `MomSummonRoll` returns 0, and the pool is not
  debited. For Nature that is 1035 science — still earlier than the 1970 needed
  to *build* a Warbears, so magic still reaches the creature first. It is simply
  no longer free.
- **The panel reports rung 0 honestly** instead of claiming "rung 1 of 5" while
  every summon silently failed.
- **The arm explains itself.** Clicking Summon with no magic learned now says so,
  ahead of the no-mana and already-preparing branches.

### Fixed

- **The 3.6.1 leader names were applied to generated files and reverted by the
  next regeneration.** `civilisation.txt` and `civ_str.txt` are generator-owned.
  The generator already emitted `_LEADERF_NAME` whenever `players.csv` carried a
  `civ2_leader_female` value — the column was simply blank for four realms and a
  duplicate ("Freya") for Nature. Sophia / Raven / Zarah / Kali / Ignara now live
  in the control plane and survive regeneration.

### Verified in game

Headless, new game, 20 turns, no SLIC errors:

```
Mana 100/100  inc 29 - up 0 = 29  rung 0
units   3 4 5 0 0
summon  0 0 0 0 0
mana    100 60 52 100 0
```

Summon counts are zero for every tribe and mana **accumulates** instead of
draining from turn ~5, while AI unit counts still grow — the armies are now
city-built.

### Known open

- The rung-1 pool is still one creature per sphere, so variety returns as a
  question once the gate is judged in play.
- Summon price is still flat 75 mana for anything from 150 to 4000 shields of
  value. Pricing by rung is designed but not implemented.
- The creature power curve is linear (attack 5 → 75 in even steps) with **flat
  HP 10 on every unit**. A saturating curve with a counter class is the intended
  direction, not yet started.

## [3.6.1] — 2026-08-02 — every realm has a queen

**Patch.** Data only. No save impact; the name is read at display time.

### The change

Picking a female leader gave you the male leader's name. Four of the five realms
pointed `LeaderNameFemale` straight at the `_LEADERM_NAME` key, and the fifth
(Nature) pointed at a `_LEADERF_NAME` string whose value was just "Freya" again —
so the female slot was male-aliased everywhere, by wiring rather than by accident.

Each realm now has a distinct leader per gender:

| realm | male | female |
|---|---|---|
| Life | Ariel | **Sophia** |
| Nature | Freya | **Raven** |
| Sorcery | Jafar | **Zarah** |
| Death | Rjak | **Kali** |
| Chaos | Tauron | **Ignara** |

Raven and Kali are Master of Magic wizards, so they share the roster the five
existing names came from. Sophia, Zarah, and Ignara are new — the canon has no
unused female wizard for those spheres.

### Files

- `scen0000/english/gamedata/civ_str.txt` — added four `_LEADERF_NAME` strings,
  replaced Nature's duplicate value
- `scen0000/default/gamedata/civilisation.txt` — repointed `LeaderNameFemale`
  for Life, Sorcery, Death, and Chaos off the male key

### Known open

The new-game screen still defaults to **Alexander**. `civilisation.txt` defines
six civs while `civ_str.txt` retains the full stock CTP2 table, so the picker
falls back to stock Greek. Unrelated to these strings; not fixed here.

## [3.6.0] — 2026-08-01 — summoning takes preparation

**Minor.** Additive. Old saves load; a save made before this has nothing
preparing, which is the same state as a fresh game.

### The change

A summon used to resolve on the next `BeginTurn` regardless of what was rolled,
so a Great Wyrm and a Warbears arrived on exactly the same schedule and there was
nothing to plan around. Committing a summon now debits the mana, rolls the
creature, and starts a **countdown equal to its sphere rung**:

| rung | creature tier | turns |
|---|---|---|
| 1 | Warbears, Guardian Spirit | **1** — unchanged from before |
| 3 | Behemoth, Demon | 3 |
| 5 | Great Wyrm, Archangel | **5** |

This is deliberately not a second helping of upkeep. **Upkeep bounds how many
creatures you can keep; preparation bounds how fast you can get them.**

- **One at a time.** An order placed while a countdown runs is refused, with a
  message saying how many turns remain. That is what makes it a plan rather than
  a queue.
- **No cancel.** The mana is committed when the clock starts. A commitment you
  can walk away from for free is not a commitment.
- **The AI plays the same rules** — it goes through the same state machine rather
  than spawning directly, so one writer owns placement, ledgering and timing for
  both sides and the two paths cannot drift apart.
- **The panel shows the countdown**, replacing the standing note about upkeep
  rates (the rate is still readable from the income arithmetic on the line above).
  The alertbox is fixed height and silently drops overflow, so lines are
  exchanged rather than added.

### Fixed

- **Headless runs froze at first AI contact.** The turn cycle swept three modals
  and had no `DipWizard` sweep at all, so a 700-turn run stalled dead at turn 55.
  Earlier 200-turn runs never reached contact, which is why it never showed —
  *a cycle validated at one horizon is not validated at a longer one.* Confirmed
  fixed: the re-run reached turn 85 and exited clean.

### Tooling

- `tools/gate_mana_upkeep.py` assertion 9: the countdown is seeded from the rung,
  pending is cleared on arrival (otherwise the creature respawns every turn
  forever), the arrival branch is mutually exclusive with commit (otherwise a
  rung-1 preparation is invisible), both the button and the AI refuse a second
  order while preparing, and the AI no longer spawns directly. Each proven to
  fire against its specific defect before being trusted.
- `tools/uiwalk/probe_summon_prep.py`: samples the panel **every turn** across a
  commit, because a rung-1 countdown is one turn long and any coarser cadence
  steps straight over the mechanic and sees nothing.
- `tools/uiwalk/probe_long_game.py` + `probe_slic/mom_probe.slc`: a read-only
  per-tribe sampler that surfaces AI mana, unit counts and creature counts onto
  the human panel, since the harness reads pixels and no AI's state is ever
  rendered. Install is idempotent at startup — a probe killed mid-run skips its
  `finally` and leaks its instrument into the scenario.

---

## [3.5.0] — 2026-08-01 — mana is an economy: creatures cost upkeep, not just a deposit

**Minor.** Additive. Old saves load and keep playing; creatures summoned before
the upgrade are simply untracked and are never charged, so nothing a save is
holding becomes invalid.

### The defect

Summoning cost **75 mana once and nothing afterwards**. That gave mana exactly
one sink, the sink was repeatable, and nothing bounded it — so a tribe with no
other use for the pool accumulated an unbounded pile of identical creatures. At
sphere rung 1 a Nature tribe's pool is `[Warbears]`, one creature, which is why
the report was *"I've still only seen one unit type from tribes of nature."*

The build lane was **not** the cause this time — v3.3.0 holds. Both gating walls
are exclusion-shaped, so Nature can research every mundane advance and build all
13 of its own units plus every neutral one. What flooded the map was the summon
lane, by accumulation.

### Added

- **Mana upkeep.** Summoned creatures cost mana every turn they live, scaled by
  the sphere rung they were rolled at (`rung x 2`), so a rung-5 Great Wyrm is a
  real commitment and a rung-1 Warbears is cheap. Income minus upkeep is the net.
- **Buildings generate mana.** Each sphere's own thematic buildings — Wizard's
  Fortress, Primal Source, Beacon of Wisdom, Mechanician's Guild, Merchant's
  Guild, plus a smaller second tier — add to the tally, so a tribe can *invest*
  in income instead of only waiting on population. Deliberately the same
  buildings the sphere already rewards on construction, not a second table.
- **Hard insolvency, weighted by upkeep.** When upkeep outruns income and the
  pool cannot pay, one creature is released — chosen by a random draw
  **weighted by its own upkeep**, so the hungrier the creature the likelier it
  is to evaporate. A rung-5 Great Wyrm is five times as likely to go as a rung-1
  Warbears; among nine cheap creatures and one dear one, the dear one carries
  **35.7%** of the risk. At most **one per turn**, so a deficit bleeds off
  gradually instead of wiping an army in a tick. Weighted rather than
  last-in-first-out because the creature most likely to go is then also the one
  that frees the most mana — the pool recovers fastest — and because a
  positional rule lets you shield an expensive creature by summoning a cheap one
  after it. **None of this happens unless you over-summon.**
- **The MAGIC STATUS panel shows the whole ledger** — income, upkeep and net on
  separate lines — so a pool that stops growing is legible rather than
  mysterious, and the arithmetic is checkable at a glance.
- **The AI now checks sustainability, not affordability.** It summons only while
  projected net income stays non-negative; when it cannot feed another creature
  it banks, and its production goes where it should — city units, the mainstay.

### Fixed

- **`CityHasBuilding` takes a QUOTED string**, unlike the `UnitDB(UNIT_X)` /
  `AdvanceDB(ADVANCE_X)` family. The bare form is a runtime *"Wrong type of
  argument"*, not a compile error, so the first cut of the building tally was
  byte-stable and passed **every** static gate, `mom_audit.py` (0 FAIL) and
  `backcast_slic.py --check` while being completely dead. Only the running game
  caught it.
- **`gate_ai_magic`'s pool parser** split the whole of `mom_summon.slc` and
  attributed every trailing `UnitDB(...)` to the last sphere block — so adding
  the upkeep rate table after the roll made it report Chaos rolling 16 other
  spheres' creatures. It now scopes to `MomSummonRoll`'s body.

### Tooling

- `tools/gate_mana_upkeep.py` (gate 27): ledger sizing, spawn-call arity,
  clear-on-invalid in the scan, bounded disband, call depth <= 1, no user call
  nested in another's argument list, quoted-ident builtins, and an
  upkeep-weighted disband draw. Proven to reject the pre-fix tree at **12
  violations** before being trusted; each later assertion proven to fire against
  the specific defect it describes.
- `tools/uiwalk/probe_mana_upkeep.py`: headless in-game probe of the panel
  arithmetic.
- `tools/test_disband_weighting.py`: the roulette draw ported verbatim from SLIC
  and measured over four varied ledgers, including the sparse and all-equal
  cases. Insolvency is genuinely hard to reach in play — a summon needs 75
  banked mana and each creature lowers net income, so a rung-1 tribe walks net
  down to exactly zero and can never bank 75 again — so the selection maths is
  tested directly rather than waited for.

---

## [3.4.0] — 2026-07-29 — the sentinel wonders are gone, and the panel says which rung

**Minor.** Additive plus a content removal that no save can be holding: the five
wonders culled were never buildable.

### Removed

- **The five `x`-sentinel wonders.** `Xlighthouse`, `Xapollo Program`,
  `Xstatue Of Liberty`, `Xwomens Suffrage`, `Xcure For Cancer` came from MOMJR's
  `Rules.txt` as `xLighthouse, 20, 0, no,` — the `x` name prefix **and** the `no`
  never-buildable sentinel — and neither lane excluded them, so they shipped with
  the sentinel baked into the display name. Not cosmetic-internal as previously
  filed: the Great Library's Warrior Code page listed all five to the player as
  wonders it enables (measured in-game, `runs/20260729-174823`).

  `wonders.csv` turned out to have an `IncludeInMoM` column that the generator
  **never reads** and that is `True` on all 28 rows — the intended exclusion
  mechanism did not exist. Culled at the control plane instead. **28 → 23
  wonders**, which is the count gate 24's own docstring already claimed. Zero
  `WONDER_X` references remain anywhere in `scen0000`; GL sections, `gl_str` keys
  and icons went with them.

### Added

- **The MAGIC STATUS panel now shows your sphere rung.** *"Sphere rung: 1 of 5 -
  a summon rolls over every rung you have reached."* Since 3.2 the summon draws
  from every rung unlocked, and the player had no way to see which pool that was
  — at rung 1 a sphere offers exactly one creature, which looks identical to the
  bug 3.2 fixed. Verified on screen, `runs/20260729-181301-summonvar/menu_t144`.

- **Gate 25 rejects the civ2 `x` sentinel** in any wonder ident or display name.
  Proven against the pre-cull tree first: **10 FAILs**, 5 idents + 5 names.

### Verified through the headless harness

- **Summoning works end to end.** Turn 144: multiple **Guardian Spirit** stacks
  standing on tiles *around* Eudoria — the caster's own sphere creature, placed by
  the occlusion-safe neighbour search rather than stacked on the capital. The arm
  click, the order surviving the turn boundary, and the spawn are all confirmed.
- **Summon variety is still not observed, and now we know why:** the panel read
  `Sphere rung: 1 of 5` at turn 144. At rung 1 a sphere's pool is exactly one
  creature *by design* — the 5×4 grid widens with the ladder — and the seat never
  researched up it. What remains unproven is only the rung ≥ 2 behaviour, which
  the static gate covers.
- Byte-stable; all scenario gates, faction gating 71/0, ai/summon, GL 784/784,
  `mom_audit` 0 FAIL.

### Harness (no player-visible effect)

- **The map edge-scrolled for entire runs.** CTP2's aui polls the **real** cursor
  via `GetCursorPos`, never our posted `WM_MOUSEMOVE`; with the window stashed
  past the right edge of a three-monitor desktop, the operator's cursor mapped to
  client `x = -584` and the engine scrolled left every frame. It never stopped
  because edge-scroll runs only while the window holds `SDL_WINDOW_INPUT_FOCUS`,
  which `_spoof_focus()` set before every input and nothing ever cleared.
  `_drop_focus()` now releases it after each input. Measured: 10 consecutive
  turns at exactly (0.0, 0.0) map translation, and the clock still advances
  4000BC → 3725BC.

---

## [3.3.0] — 2026-07-29 — a tribe can finally build its own troops

**Minor.** Additive: 3.2.0 saves load unchanged. 23 units move from a magic
ladder rung back onto the mundane advance MOMJR always specified for them, so a
tribe gains access earlier — nothing is removed, renamed or repriced.

### Fixed

- **Every sphere unit was locked behind the magic ladder, so tribes had no
  troops.** All 13 Nature units required `NATURE_LORE` — 1865 science, itself
  behind `GRAND_MASTERY` and `ELDRITCH_LORE`. Photographed in the Build Manager
  at turn 1: Eudoria's Units tab offered exactly **two** items, `Spearmen` and
  `Peasants`. Seventy-eight turns later the same capital reported *"There are
  already twelve units in that city, which is the maximum allowable units per
  tile"* — twelve identical Spearmen, because Spearmen was effectively the only
  choice. Reported in play 2026-07-28 as "the tribes of nature would only ever
  spawn one unit"; the previous release wrongly attributed that to the summon.

  **Cause.** 3.0's prereq rewrite pushed *every* sphere'd row onto a ladder rung
  derived from its cost. That is right for a fantastic creature and wrong for a
  racial troop, and MoM's design turns on exactly that distinction: troops are
  **built** in cities and are the mainstay, creatures are **summoned**. MOMJR
  already encodes which is which, in `advance_code_map.csv`'s `unit` lane —
  Centaurs → `SHAMANISM`, Elven Archers → `PANTHEISM`, Minotaur →
  `WARRIOR_CODE`, War Troll → `LEADERSHIP`, against Warbears → `NATURE_LORE`,
  Cockatrice → `NATURE_ADEPT`, Great Wyrm → `NATURE_MASTER`. The cost-derived
  tier is now a last resort rather than the default.

  **23 normal / 20 fantastic.** Centaurs now cost 455 science (`SHAMANISM`,
  AGE_ONE, no prerequisites) instead of 1865-behind-two-roots, and **Minotaur is
  buildable on turn one** — `WARRIOR_CODE` is a start advance. Racial troops stay
  faction-walled, so only Nature fields Elven Archers.

- **The summon pool collapsed 34 → 20**, the clean 5 spheres × 4 rungs grid.
  Centaurs and Elven Archers are no longer summonable, which was the other half
  of the same report: summoning a racial troop never made sense.

### Fixed (regressions caught during this change)

- The wall infers a block's sphere by reverse-looking-up its gate advance in the
  ladders. Once racial troops gated on mundane advances that belong to no ladder,
  the lookup returned nothing and **23 units silently fell out of
  `mod_CanCityBuildUnit`** — the wall dropped from 87 idents to 59 and every
  tribe could build them. `gate_faction_gating`'s A9 caught it. The sphere is now
  recorded at classification time instead of inferred.
- **A9 itself was rewritten.** Its premise — "sphere'd but on a mundane advance
  ⇒ every tribe reaches it" — held only while every sphere'd block was forced
  onto a rung. There are two independent gates: the advance, and the SLIC wall.
  It now asserts *sphere'd ⇒ walled*, and was re-proven by deleting Centaurs from
  the wall and watching it fail.

### Verified through the headless harness

- **Build Manager, turn 1** (`runs/20260729-173656`): Units tab photographed.
- **Great Library, Warrior Code page** (`runs/20260729-174823`), reached by
  `press: BuildEditorWindow.LibraryButton` and following the `Requires:`
  hyperlink — the engine rendering the live DB back: *"Warrior Code needs no
  prior research and is available from the first turn... It enables the units
  **Minotaur**, Peasants and Spearmen."*
- Generator byte-stable; all scenario gates pass; `gate_faction_gating` 71
  targets / 0 violations; `gate_ai_magic` PASS; GL 784/784; `mom_audit` 0 FAIL.

### Known open

- The five `x`-sentinel wonders are **player-visible**, not just internal: the
  Warrior Code page lists "Xapollo Program, Xcure For Cancer, Xlighthouse,
  Xstatue Of Liberty and Xwomens Suffrage" among the wonders it enables.
- Summon variety is still not observed on screen. The 78-turn probe clicked the
  arm 13 times and captured the SLIC reply *"You lack the mana for a summoning.
  A creature costs 75, and you hold 58"* — so the arm body runs and the economy
  is live — but early turns lacked mana and by the time the pool filled, the
  capital had hit the twelve-unit tile cap so no summon could land. **The build
  bug was masking the summon test.** Worth re-running now that cities are not
  jammed with Spearmen.

---

## [3.2.0] — 2026-07-29 — the ladder starts mattering, and the AI starts casting

**Minor.** Additive: 3.1.1 saves load unchanged and still make sense. Nothing is
renamed, repriced, or deleted — but the AI now spends a resource it previously
banked forever, so a save carried across this line will play differently from here.

### Fixed

- **Every sphere summoned exactly one creature, forever.** `MomSummonOrderTick`
  resolved the 75-mana summon through five CONSTANTS, one per player index.
  Nature was hardwired to `UNIT_WARBEARS` — **cost 4, the cheapest of its 13
  units** — so researching `NATURE_LORE → ADEPT → MAGE → WIZARD → MASTER` changed
  nothing about what mana bought, and 12 Nature creatures were unreachable by
  summoning. The six-rung ladder that 2.0 and 3.0 built was decorative *for the
  mod's headline feature*. Reported in play 2026-07-28.

  The summon now rolls, weighted, over every rung the caster has unlocked: the
  newest rung takes the widest band and older rungs keep a floor, with the bands
  cut from the *count* of unlocked rungs so adding a rung cannot leave a dead one.
  A fresh Nature tribe already rolls over Centaurs / Elven Archers / Warbears with
  no research at all. Heroes are excluded — unique tribe leaders, not summonable
  troops — via a new `unit_roles.heroes` roster in `mod_policy.json`.

- **The AI accrued mana every turn and could never spend a point of it.**
  `MomMagicPoolTick` accrues for all five sphere players, human or not, but
  `MomSummonChoice[p]` — the only thing that authorises a summon — was set in
  exactly ONE place: a **button body**, which only a human click reaches. So every
  AI tribe banked to the 100 cap and sat there for the whole game, and the ten
  `IsHumanPlayer` guards in the magic modules only ever *suppressed* output for
  the AI rather than substituting an action. The mod's headline system was a
  human-only privilege — and part of why two long headless runs ended when the
  script ran out rather than when the game did.

- **Summon result messages no longer name the creature.** Naming was safe while
  the summon was fixed; "Warbears lumber out" while a Great Wyrm stands in the
  capital is worse than saying nothing, and SLIC can only interpolate plain
  `{scalar}` — a unit index is not a name.

### Added

- **`mom_ai_magic.slc` — the AI's magic brain.** One `BeginTurn` handler, bound
  `p >= 1 && p <= 5` first and `!IsHumanPlayer` guarded, running a rule ladder over
  war state (`AtWarWith`) and pool level with `Random(100)` breaking ties so two AI
  tribes do not act identically. It pays the **same** 75/50 prices the human pays,
  and reuses `MomSpawnSphereUnit` so its summons get the same occlusion-safe
  placement instead of stacking on the capital tile. No `Message()` on this path —
  a messagebox aimed at an AI player is the message-queue overflow AV.

- **`mom_summon.slc` (generated) — rung tracking and the weighted roll.** The rung
  is read back off each unit's *existing* gate advance, so the summon table and
  `mom_gating.slc` cannot disagree about which rung owns a creature.

- **Gate 26 — `tools/gate_ai_magic.py`.** Asserts behaviour rather than reference
  integrity, because both defects above were invisible to every existing gate:
  nothing dangled. Checks that no sphere can roll another's creature or a hero,
  that every sphere offers more than one creature, that every ident is a live
  block, that the AI handler is bounded and AI-only, and that every roll band
  terminates at 100. **Each of those six assertion classes was proven to fire
  against a deliberately broken file before the fix was accepted.**

### Notes on what this cost to get right

- **`HasAdvance` was rejected despite 700+ uses across the other mods.** All of
  them pass a bare `ID_ADVANCE_*`, and the engine **silently auto-creates unknown
  symbols** — an unresolvable name returns a permanent *false* rather than erroring
  — while `validate_all_surfaces.py`'s surface-7 regex is anchored `\bADVANCE_` and
  cannot match inside `ID_ADVANCE_`. Nothing in the repo would have caught the
  typo. Rungs are tracked by comparing `value[0] == AdvanceDB(...)`, which is
  covered.
- Two self-inflicted defects were caught by instruments, not review: `;` is not a
  comment in a string table (`#` is) and killed the load until the native-dialog
  error channel named the exact line; and rung 0 owns no creature, so every tribe
  at game start would have summoned *nothing* while the arm still looked
  affordable — fixed at both the root mapping and with a floor in the roll.

### Known open — what is NOT proven in a running game

Both features below are verified **statically** (generated pools, seven gate
assertions each proven against a broken file) and the SLIC layer is verified to
load and run clean across 25 headless turns with **zero SLIC errors**. Neither
has been observed happening on screen.

- **Summon variety is unproven in-game.** Three probe attempts failed, all on one
  root cause, all recorded in `tools/uiwalk/probe_summon_variety.py`'s parked
  header: a hardcoded arm coordinate was swallowed by a `Message()` window
  stacked above the alertbox; dismissing that at the measured close point opened
  the OPTIONS menu instead, because the constant is only valid while a box is up;
  and the frame-measuring third attempt found `0 buttons` because the MAGIC
  STATUS box never opened at all in that driver. Its fall-through clicks panned
  the map once per attempt — the operator watched the view scroll in a loop. The
  blocker is upstream of the click (`j` not raising the menu from that driver,
  while the same keypress works from a steps JSON), so it is a harness defect,
  not a mod one.
- **AI mana spending is not observable at all** by this harness: the pool renders
  for the human alone, and the harness reads pixels only.

---

## [3.1.1] — 2026-07-29 — every wonder message printed its name twice

**Patch.** No rule, cost, age, or save-format change — 3.1.0 saves load
unchanged. A string the engine has always looked for was simply absent, so a
message that was already supposed to read correctly now does.

### Fixed

- **`Bardic CollegeBardic College`.** Every wonder message rendered the wonder's
  name twice, concatenated with nothing between — seen in the wild on the
  rival-wonder warning. `#ARTICLE` is not a computed article: it is an
  **ident-suffix lookup**, and the engine resolves
  `{wonder[0].name#ARTICLE}` by reading `<IDENT>_ARTICLE` out of `gl_str.txt`,
  falling back to the *name* when the key is missing. Eleven messages in
  `info_str.txt` are written as two adjacent interpolations —

  ```
  WONDER_STARTED "... has begun work on {wonder[0].name#ARTICLE}{wonder[0].name}."
  ```

  — so one missing key doubles the name in all of them: `WONDER_BUILT`,
  `WONDER_BUILT_QUEUE_EMPTY`, `WONDER_STARTED`, `WONDER_STOPPED`,
  `WONDER_ALMOST_FINISHED`, `WONDER_COMPLETE_OWNER`, `WONDER_COMPLETE_ALL`,
  `WONDER_DESTROYED`, `WONDER_OBSOLETE`, `NANITE_DEFUSER_ELIMINATES_NUKES`,
  `PROTECTED_FROM_CONVERSION_BY_WONDER`. The base tree ships 30 of these keys and
  wonders are the only database that uses the modifier; MoM's `gl_str.txt`
  overrides the base file and shipped **zero**.

  **Two independent lanes were broken, and fixing either alone leaves the bug.**
  `_prune_gl_strings` deleted every *inherited* key, because a trailing
  `_ARTICLE` never matched a keep-id — so `WONDER_PYRAMIDS_ARTICLE` read as an
  orphan, and anything written later would have been pruned straight back out.
  Meanwhile the wonder writer never emitted MoM's *own*. The pruner now
  normalises `_ARTICLE` to its owning ident, exactly as it already did for a
  leading `DESCRIPTION_`, and the writer derives the article from the display
  name: `""` when the name is already definite or possessive, `"the "`
  otherwise. That reproduces the base game's own convention
  (`WONDER_THE_APPIAN_WAY_ARTICLE ""`, `WONDER_ARISTOTLES_LYCEUM_ARTICLE ""`,
  `WONDER_PYRAMIDS_ARTICLE "the "`). Derived rather than authored in a csv
  column, so renaming a wonder cannot desync the two.

  Now reads *the Bardic College*, *the Guild of Legends*, *The Parthenon*,
  *Gaia's Shrine*.

### Added

- **Gate 25 — `check_wonder_articles`.** Asserts the *result* rather than either
  lane: every `WONDER_*` block has an article key, and no article key outlives
  its wonder. Proven against the unfixed tree **before** the fix was written —
  28 FAILs, one per wonder. A gate that has never rejected anything is not
  evidence.

### Known open

- Five wonders still display a literal `X` — `Xlighthouse`, `Xapollo Program`,
  `Xstatue Of Liberty`, `Xwomens Suffrage`, `Xcure For Cancer`. Traced to civ2
  source `Rules.txt:251,267,269,273,275`, where MoMJR marks them
  `xLighthouse, 20, 0, no,` — the `x` name prefix *and* the `no` never-buildable
  sentinel. They are correctly disabled in the scenario (`EnableAdvance ==
  ObsoleteAdvance`, no effects, absent from every AI build list, and gate 24
  already enforces that), so this is cosmetic residue on the Great Library page
  only.
- The fix is verified statically, not on screen. The message fires only when a
  rival starts a wonder, which cannot be triggered on demand, and the harness
  reads pixels only.

---

## [3.1.0] — 2026-07-27 — the victory nobody could reach

**Minor.** 3.0.x saves load unchanged and every rule, cost and age is untouched.
It is not a patch because it restores a whole system rather than repairing one
value: the AI can now build wonders at all, which means the scenario's win
condition exists for the first time.

### Fixed

- **No AI player could build any wonder, so the game had no winner.** All seven
  lists in `aidata/WonderBuildLists.txt` shipped empty. The reason was sound —
  an empty scenario override stops the engine falling back to stock aidata,
  whose wonder idents do not exist in the MoM WonderDB and would dangle — but
  the engine picks wonders for an AI goal *only* from these lists. Empty meant
  none of the 23 live MoM wonders was ever a candidate. And since
  `EndGameObjects.txt` makes the victory *hold `WONDER_RUNE_OF_RULERSHIP` for 10
  turns*, an AI-only game had **no reachable terminal state except the year
  2300**. The lists are now derived from the generated `Wonder.txt` — which
  keeps the original guarantee, because every ident is read out of the
  scenario's own database — and each wonder is filed by its own effect lines, so
  it re-files itself when its effects change instead of drifting from a
  hand-typed roster. 23 live wonders across 7 lists; the 5 self-obsoleting `X*`
  stubs are excluded.

- **A rival's diplomatic proposal froze the turn loop indefinitely.** A tribe
  demanding tribute opens a modal `DipWizard` window, and END TURN never fires
  again. The headless harness now rejects it every turn. Reject, never accept:
  an unattended playthrough must not hand over gold.

### Verified

- **The scenario now ends.** A headless playthrough on the fixed scenario
  reached a terminal state — `DEFEAT` at **turn 390 / 1505AD**, score 4380 — the
  first time any run has ended because the *game* ended rather than because the
  script ran out. Attribution is by controlled experiment, one variable: the same
  walk against a scenario whose wonder lists were emptied again played
  **420/420 turns with no endgame window and no stalls**. Populated lists end the
  game; empty lists do not. (One run per arm, different maps — the direction is
  the prediction, not a rate.)

- **Where the game actually ends on the clock**: `DiffDB.txt` TIME_SCALE runs
  20 yr/turn to turn 150, then 10, 5, 2, and 1 from turn 600, so
  `END_OF_GAME_YEAR 2300` falls at **turn 1000**. Turn 200 is 500BC and turn 600
  is 1900AD — no 200- or 600-turn script could ever have ended the game on time.

### Added

- **Gate 24, `check_wonder_build_lists`.** Asserts that every ident in the AI
  lists is a real `Wonder.txt` block, that no self-obsoleting stub is offered,
  that every live wonder appears in at least one list, and that the wonder named
  by `EndGameObjects.txt` is among them. Validated against the pre-fix scenario
  first, where it produced **24 failures** — a gate that has never rejected
  anything is not evidence.

- **`tools/balance_report.py`** — the first check in this repo that asks whether
  the mod is *fair* rather than whether it is *legal*. Cost-efficiency outliers
  on a median/MAD band over log(power/cost), sphere parity, and a stat-twin
  check for units with an identical combat line at very different prices.
  Reports; does not gate.

- **`tools/uiwalk/detect_endgame.py`** — tells an ENDING apart from a FREEZE.
  Both produce identical zero-delta frames, so `decode_run.py` reported the
  first real ending this project has ever reached as its worst failure class
  (`STALLED at 117 checkpoints`). This reads the `VictoryWindow` title strip
  instead. Validated both directions: it finds the ending at turn 390, and
  reports no ending for the run that genuinely froze.

- **`tools/uiwalk/make_full_game.py`** — the full-game walk is generated from a
  turn count instead of being a hand-maintained 1553-element JSON pinned at 200
  turns. Reproduces the verified 200-turn file body-identically.

### Known open

- **All 55 units have `MaxHP 10`.** The civ2 source spreads hp across `1h..6h`;
  the port flattens it, so durability differentiates nothing. This is the
  largest dimension lost in the conversion and is **not** fixed here.
- `UNDEAD_DRAGON` costs 1200 against `STORM_DRAKE`'s 4000 for an identical
  60/30/10/2 line. Faithful to the civ2 source, which prices it 3 where Storm
  Drake is 14 — an upstream MoMJR authoring bug, carried correctly.
- `INFERNAL_DEVICE` delivers ~15x the median combat value per shield.
- Sphere totals span 2.56x (chaos 1165, death 455); rosters span 1.86x.
- `ADVANCE_RUNE_LORE` unlocks the victory wonder at **AGE_TWO of seven** and is
  ungated, so the win is available before most of the magic ladder exists.
- `BattleViewWindow.ExitButton` still does not close the battle view.

## [3.0.1] — 2026-07-27 — the diplomacy screen every tribe could not open

**Patch.** No rule, cost, age, or save-format change — 3.0.0 saves load
unchanged. One shipped art reference was wrong for all five tribes, and the
harness that proves a playthrough could not survive its own success.

### Fixed

- **Every tribe's diplomacy parchment pointed at art that does not exist.**
  `civilisation.txt` shipped `Parchment` 42–46 for the five tribes.
  `dipwizard.cpp:2673` builds the diplomacy background filename at *runtime* as
  `UPDG%02d.tga` from that field, so there is no database reference to dangle
  and no existing gate could see it. A regex scan of every
  `ctp2_data/**/*.zfs` returns exactly `updg01`–`updg41` plus `updg99` — so all
  five tribes resolved to a missing Targa, i.e. a native load-error modal that
  stops the engine's message pump. Fixed in the control plane
  (`tools/momjr_csv/players.csv` → 3 / 7 / 19 / 31 / 39).

  This is the failure mode worth remembering: the symptom is a frozen frame
  with nothing in the console, because the modal *is* the freeze. It survived
  three releases for exactly that reason.

### Added

- **Gate 23, `check_parchment_range`** — every `Parchment` must be in 1–41 or
  99. Written, then run against the known-bad `civilisation.txt` **before** the
  fix was generated; the first version used a `^(\w+)\s*\{` block regex and
  *passed* the bad file, because block headers here carry a trailing `#N` and
  open the brace on the next line. Rewritten line-wise and re-proven at 5
  FAILs. A gate that has never rejected anything is not evidence.

### Harness

Ships in `tools/uiwalk/`; no scenario data touched.

- **The per-turn ping lost its button.** An injected `enter` only advances the
  turn if a mouse message reached the engine — but it does not need a *button*.
  The old ping was a real click on "inert" top-bar chrome at a pinned
  `(600, 6)`; once a DPI-scaled display became primary, that pixel was no
  longer inert and three consecutive runs died `0xC0000005` on the first click.
  Replaced with a button-free `WM_MOUSEMOVE` (`hover` verb) aimed by `fx`, a
  fraction of the live client width. **Aim derived from the live frame is safe;
  aim pinned to a pixel is not.** Result: **200 turns, 4000BC → 150AD**, five
  times the previous 40-turn ceiling, zero stalls across 100 checkpoints.
- **`decode_run.py` cried STALL on a healthy run.** Its 2000px threshold was
  fitted on five-turn checkpoints; applied per-turn, a camera parked over
  unexplored ocean legitimately redraws only the build counter (~300–1200 px).
  The bug the decoder exists to catch produced *byte-identical* frames, so the
  bar is now 100. A threshold carries the sampling density it was measured at.
- **Shots are sorted numerically.** `100_turn190.png` sorts before
  `66_turn122.png` as a string, so the first run past 99 checkpoints silently
  reported its last turn as 188 and compared its tail out of order.
- **Teardown kills the game on the abort path.** `kill()` derived the PID from
  a window handle that is already dead when a run aborts, so it terminated
  nothing and left a window on screen. The PID is now captured at window
  acquisition.

### Known open

Both harness-side, neither blocks a full playthrough:

- `BattleViewWindow.ExitButton` does not close the battle view, though the path
  matches `battleview.ldl:149`. Turns still advance; the frame stays occluded.
- The SLIC alertbox is never dismissed — one message persisted from turn 124
  through turn 200.

---

## [3.0.0] — 2026-07-27 — the Renaissance cap actually applies

**Major.** 2.0 announced "mundane tech ends at the Renaissance." It did not. The
cap was written, shipped, and enforced nothing — so 3.0 is the release where the
2.0 headline becomes true. Ages 5–7 are now magic-only, verified in-game.

The version bump is not ceremonial. Five advances change age, and one changes
cost by 60% (Ecognomics 3900 → 2425), so a 2.x research plan no longer costs what
it did and a 2.x save references the old bands.

### Fixed

- **The Renaissance cap was dead code.** `_relayout_advance_ages` decided
  "is this advance mundane?" with `ident in momjr` — i.e. "did MoM author it?"
  MoM authored essentially the entire tree, so that test was true for nearly
  every ident and the mundane branch never ran. **Ecognomics, Sanitation, Sea
  Lore, Greater Fauna Lore** (AGE_FIVE) and **Sea Mastery** (AGE_SIX) had drifted
  above the cap on depth banding alone. The discriminator is now a derived
  *magical closure* — is this a sphere-ladder rung, or does it transitively
  require one — which is also self-consistent with the no-advance-below-its-
  parent guarantee, since a mundane advance's prerequisites are mundane by
  construction. Post-fix distribution: AGE_ONE 35, TWO 43, THREE 19, FOUR 28,
  FIVE 5, SIX 7, SEVEN 7. Every one of the 19 advances above AGE_FOUR is
  magical.
- **`mom_sphere_home.slc` was written when its policy was off.** The emit block
  sat nested under the age-re-layout branch, so any run that re-aged anything
  wrote a SLIC file citing five `ADVANCE_HOME_*` that only exist when
  `sphere_home_exclusivity` is enabled — five dangling advance refs, the
  mom-db-error crash class. The sever pass ran *earlier* in the same run, so the
  mod only looked self-healing because a second generator run cleaned up after
  the first. Now guarded on the policy flag; one run is clean.
- **`mom_audit.py` reported a phantom missing building.** `IMPROVE_X` was
  harvested out of a documentation comment in `mom_func.slc`. SLIC text is now
  comment-stripped before idents are harvested. Audit: 65 PASS / **0 FAIL**.

### Added

- **Gate 22 — `check_renaissance_age_cap`** in `validate_scenario.py`. Reads the
  *shipped* `Advance.txt` and re-derives the magical closure independently of the
  writer, so the gate and the generator cannot agree on the same mistake. Control
  run against the pre-fix artifact: 5 FAILs, matching the 5 known strays.
- `ADVANCE_ECOGNOMICS_HISTORICAL` prose in `gl_descriptions.csv` (it was a stub).
- `tools/uiwalk/steps/newgame_gl_age_cap.json` — headless confirmation walk.

### Decided (previously open, now closed)

- **Ecognomics is native MoM, not a CTP2 import.**
  `H:\games\civ2\MOMJR\MOMJR\Rules.txt:107` — `Ecognomics, 4, 1, Uni, Ban`,
  i.e. University + Banking, exactly what the Great Library now shows. It stays.
- **`FUTURE_TECHNOLOGY` at AGE_SEVEN is correct.** Also MoM-native
  (`Rules.txt:174`), and its prerequisites are `DEATH_WIZARD` + `CHAOS_LORE`, so
  it is magical by closure, not a stray modern leftover.
- **`PrerequisiteBuilding` chains stay at 0.** Stock CTP2 ships 49; MoM ships
  none. This is faithfulness, not a gap: civ2's `@IMPROVE` record has four fields
  — name, cost, upkeep, *advance* prereq — and no building-prerequisite concept
  exists in the source at all. Not a todo.

### Verified

Headless, in-game, Great Library STATISTICS pane (run `20260727-082211`):
Ecognomics **Cost 2425 / Age 4**, Sanitation 1825/4, Sea Lore 2735/4,
Sea Mastery 3095/4, Greater Fauna Lore 2735/4. Plus byte-stable double
generator run, `validate_scenario` all gates, `gate_faction_gating` 0/71
violations, `gate_gl_descriptions` 784/784, `backcast_slic --check` current.

---

## [2.0.0] — 2026-07-26 — faction gating + age re-layout

**Major.** The five tribes are now distinct in the data, not just in SLIC's
player index, and the tech tree ends at the Renaissance with the Masters of Magic
ladder spread across Ages 5–10.

The version bump is not ceremonial — 2.0 breaks compatibility three ways. Saves
from 1.x reference 113 advances, 6 governments and 17 tile improvements that no
longer exist. Any downstream edit to `units.csv` or `improvements.csv` needs the
new `sphere` column. And content that was buildable by everyone in 1.x is now
gated per tribe, so a 1.x build order may no longer be legal.

Planned in
`~/.claude/plans/synchronous-petting-naur.md`; postmortem in `PLAN.md`.

### Added

- **`mod_CanPlayerHaveAdvance` / `mod_CanCityBuild{Unit,Building,Wonder}`** —
  generated `scen0000/default/gamedata/mom_gating.slc`, `#include`d from
  `scenario.slc`. Because `mod_CanPlayerHaveAdvance` sits inside `GiveAdvance`,
  one function fences research, huts, conquest, spy steal, diplomacy and the
  Great Library. Generated, never hand-edited.
- **`sphere` as a first-class control-plane column** on `units.csv` and
  `improvements.csv` (`life|nature|sorcery|death|chaos|neutral`), plus
  `unit_factions.csv` as the reviewable curated taxonomy. In the data plane
  `sphere` means *who may build it*; in SLIC it means *who gets a bonus* — a
  neutral building with a per-sphere bonus is correct, not a contradiction.
- **`tools/gate_faction_gating.py`** — 9 assertions over the ladder, the sphere
  matrix and the generated SLIC. Assertion 5 (every ident in `mom_gating.slc`
  exists in the generated DB) is the one that matters: a typo there is a silent
  no-op, the worst failure mode available. Registered in `validate_scenario.py`
  as `check_faction_gating`.
- **Gate 11, `check_effective_tree_advance_refs`** — scans the tree the engine
  will *actually load* (scenario override else base) for dangling references
  across 13 record families. See the DB-Error section below.
- **Buildings and wonders now carry a sphere**, so tribe identity extends past
  units.

### Changed

- **Age layout.** Age 1 ancient mundane + the two magic roots; Ages 2–4
  classical/medieval/renaissance mundane paired with `*_MAGIC` / `*_LORE` /
  `*_ADEPT`; Ages 5–7 `*_MAGE` / `*_WIZARD` / `*_MASTER`; Ages 8–10 the MoM
  capstones. **Mundane tech ends at Age 4.** Age is derived from the ladder rung,
  so a rename cannot desync it.
- **Prereq rewrite.** A unit or improvement with a real sphere is re-anchored
  onto that sphere's rung, tier from existing cost banding; `neutral` rows keep
  their prereq. Without this the re-layout moves nothing — content follows its
  enabling advance, so 20 of the 33 Age-1 units were only ever going to leave Age
  1 by being re-anchored. The pass runs after the unit mask and cost retune and
  before `gl_descriptions.apply_descriptions`, which quotes the prereq in derived
  prose.
- **SLIC sphere matrix completed.** Chaos gained its four missing branches
  (grant-building, milestone building + unit, build-burst); Death gained
  `MomCountDeathFoci`. `mom_msg.slc` spawns now use the occlusion-safe placement
  from `MomSpawnSphereUnit` instead of the raw city tile.
- **`p <= 5` bound** added at the eight lower-only guard sites. It cannot fire
  today — `civilisation.txt` ships only BARBARIAN plus the five tribes — which is
  exactly why it is there for whoever adds a civ next.
- Four stale `slic_purpose.json` descriptions corrected; `slic_inventory.csv`
  gained a `sphere` column so these gaps are machine-visible next time.

### Removed

- **113 advances** (71 modern, ~30 `*_WAW` junk, 11 modern pollutants). Zero kept
  advances had a deleted prerequisite — the cut was clean at the tree level. All
  fallout below is downstream citation, not tree damage.
- **6 modern governments** (Communism, Corporate Republic, Democracy, Ecotopia,
  Fascism, Technocracy, Virtual Democracy). Anarchy, Monarchy, Republic and
  Theocracy survive, which is the correct set for a Renaissance cap.
- **17 industrial/modern tile improvements** (undersea everything, maglev, radar,
  air bases, hydroponic farms, listening posts, …). Basic infrastructure is
  untouched: Farms, Advanced Farms, Mines, Road, Railroad, Nets, Fisheries, Port,
  Fortifications, Trading Post and the five vegetation terraforms all remain.
- Authored HISTORICAL Great Library text for the deleted advances, pruned from
  `gl_descriptions.csv`.

### Fixed — the DB-Error modal class (all three, one root cause)

Every *"X not found in Y database"* modal traced to the same defect: **static
gates only inspected files the scenario overrides, but the engine loads the
base-tree copy of any gamedata file the scenario does not ship.** Deleting 113
advances and 17 tileimps turned every base-tree file citing a deleted ident into
a load-killing landmine that no gate could see.

| Modal | Base-tree file | Fix |
|---|---|---|
| icon lookup | `ADVANCE_NA` sentinel's fallback icon | restore `ICON_ADVANCE_DEFAULT` — the prune ate it because `ADVANCE_DEFAULT` is not a live advance |
| "Industrial Revolution not found in Advance database" | `Pop.txt` | re-anchor `POP_LABORER` → `ADVANCE_CONSTRUCTION`, `POP_MERCHANT` → `ADVANCE_TRADE` |
| "Listening Post not found in terrainimprovement database" | `aidata/ImprovementLists.txt` | re-anchor `IMPROVEMENT_LIST_MISC` → `TILEIMP_TRADING_POST` |

Re-anchor rather than delete — an empty AI list is an untested engine path.
Both fixes are generator passes (`_scrub_dead_advance_surfaces`,
`_scrub_dead_tileimp_surfaces`) that pull the base file into the scenario and
rewrite it, so they cannot rot.

Two traps that cost hours and are now documented:

- The engine prints the **display name**, not the ident, so grepping "Industrial
  Revolution" finds nothing.
- The engine **aborts on the first dangling reference only**, so launching the
  game discovers them one at a time at ~5 minutes each. Using the game as the
  scanner was the method defect; gate 11 replaces it with one read-only sweep.

Gate 11 needs two scopings to reach zero false positives: restrict to files the
engine genuinely parses (base `Improve.txt`, `endgame.txt`, `order.txt`, the
`*icon.txt` exports and `Units_{historic,release}.txt` all carry dead refs and
are inert — `uniticon.txt` is the sole runtime icon DB), and **strip `//`
comments before tokenising**, since `aidata/strategies.txt` lists seven deleted
governments entirely inside comments.

### Fixed — other

- `WONDER_GNOME_TREASURY` re-anchored to `ADVANCE_BANKING`; `NATURE_PRESERVE` to
  `ADVANCE_NATURE_MAGIC`; `ADVANCED_MINES` to `ADVANCE_ALCHEMY`; the seven
  terraform improvements onto the Nature ladder, which turns an orphan cleanup
  into a faction-identity win.
- `UNIT_SETTLER.ObsoleteAdvance` cleared.
- `assign_unit_factions.py` no longer reads a `source` column that
  `units.csv` never had — its `base`/`gated` split was degenerate. Dead
  `STARTER_COST` removed.
- `check_effective_tree_advance_refs` walked `scen.parents` upward instead of
  indexing a fixed depth. The fixed index assumed an absolute path, and
  `--scenario scen0000` is relative, so the guard returned early and **silently
  disabled the entire gate**. A gate that cannot fail is worse than no gate —
  always run the negative control.

### Verification

Generator exit 0 and byte-stable on rerun across `Advance.txt`, `Units.txt`,
`buildings.txt`, `ImprovementLists.txt`, `Pop.txt`, `mom_gating.slc`.
`gate_faction_gating` 71 targets / 0 violations; `gate_gl_descriptions` 784/784;
`validate_scenario --scenario scen0000` all gates. Negative control on the
unfixed tree returned exactly one failure — the reported bug — and zero false
positives. Headless boot reaches turn 1, 4000BC, no modal, no leaked processes.

### Known open

- **AI research thrash** unmeasured past turn 1. Denying an advance the AI has
  committed to may loop its selection rather than redirect it, and no SLIC hook
  observes AI goal-picking, so this needs a live game to ~turn 40.
- **`uiwalk.py` abort teardown** logs *"leaving it running"* instead of killing
  the process. It did not fire on the last run, but the path that leaked
  `ctp2.exe` processes is unchanged.

---

## Earlier work

Condensed from commit history; grouped by what broke rather than by date.

### Art and sprites

- **Unit sprite extent and anchor are one coupled bug** — anchoring on the pixel-
  mass centroid with extent at p85 makes units draw centre-mass. Changing extent
  without the anchor moves the unit off its tile. (`b6542ed`, `5f17ef4`)
- **Spearman missing from the map** — the engine reads *both* `GU%.2d.SPR` and
  `GU%.3d.SPR`; the builder wrote only one name. (`b212730`)
- **Icon over-zoom** — the extractor was a third, unaccounted producer of icon
  art. Uniform median==max across 55 files was the tell that a normalisation
  step, not source variance, was responsible. (`ca7ee5f`)
- `units.csv` gained an explicit `art_cell_index`; the old `cell_index` was live
  and wrong. (`f676469`)

### Pipeline and build

- **Buildings were all 1-turn builds** — the age-band cost rescale ran ~1300
  lines *before* the ingest that overwrites `buildings.txt`. Pass ordering, not
  arithmetic. (`b94b679`)
- **SLIC became a control-plane dimension**, flowing backward into the xlsx
  (one tab per dimension, cells holding real source). (`58d497f`, `4ff7b7d`)
- `mom.zip` is the **mod**, not the repo — the repo holds the code.
  (`770dbd8`)

### Magic and gameplay

- **Life could raise zombies** — summons are now gated to the caster's own
  sphere. (`b64eda1`)
- **Summoning priced at 75 mana**, with the pool accumulating instead of
  self-discharging. The old pool-overflow auto-summon had made the spellbook
  unaffordable by construction. (`8a9b1a3`, `f552582`)

### Harness

- **Alertbox arms are clickable** at the frame-measured centre — this retracts
  the earlier "posted buttons are lethal" claim. Dismissal aims at the
  last-declared arm. (`8b3c81d`, `783386f`, `d6baefb`)
- Headless steps that **observe** building turn counts in the Build Manager,
  rather than asserting against goldens. (`41b04d3`)

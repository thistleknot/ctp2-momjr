# Future Features — Scenarios\mom

## Individual Per-Unit Hero XP & Dynamic Level Tracking

- **Status:** **`m_battlesWon` IMPLEMENTED** in `H:\Games\civctp2-test-agg` (building now); dynamic `* # <Name>` UI formatter still deferred (static `* ` prefix active in `gl_str.txt`).
- **Implemented engine fields & SLIC builtins (`#if USE_FORMAT_67`):**
  - `UnitData::m_battlesWon` (auto-incremented in `armyevent.cpp` for every surviving combat unit with `GetAttack() > 0 || GetDefense() > 0` on the winning side).
  - `GetUnitBattlesWon(unit) -> int`
  - `SetUnitBattlesWon(unit, count) -> int`
- **Still deferred:**
  - Dynamic unit-name prefix **`* # <Name>`** (e.g., `* 5 Aerie`, `* 8 Alorra`, `* 13 Torin`) formatted at runtime by the UI draw path (`gl_str.txt` is static at load time and can only show `* <Name>`).

## Pocket Battles Army Formations (`ArmyData::m_formation`)

- **Status:** **Shelved / Deferred** (keep combat streamlined until core game loop is locked).
- **Design:** Single `sint32 m_formation` enum on `ArmyData` (default `0`, serialized under `USE_FORMAT_67`), exposed via `SetArmyFormation(army, f)` / `GetArmyFormation(army)` SLIC builtins:
  - `0` — **Standard:** Stock CTP2 front/flank/ranged resolution.
  - `1` — **Shield Wall:** Frontline defense bonus, shields ranged/heroes; **counters Wedge**, weak to **Skirmish**.
  - `2` — **Wedge / Charge:** First-strike melee punch; **counters Skirmish**, weak to **Shield Wall**.
  - `3` — **Skirmish / Pincer:** Flank & ranged weight, spreads damage; **counters Shield Wall**, weak to **Wedge**.
- **Open design constraints before revisiting:**
  - **Fog of war & scouts:** Enemy formations need a visibility rule (hidden under fog / revealed by scouts or adjacent vision; falls back to `Standard`).
  - **Reform cost:** Changing formation likely consumes movement or a turn to avoid free zero-cost stance dancing.
  - **Artifacts & items:** Decide whether held spell artifacts / wands / scrolls take special formation slots or stay neutral.
  - **Low-friction UX:** Default to firing first / auto-suggest top-k formation advice before combat so players never get bogged down in mandatory clicks.
- **Why upstream-safe:** Passes the 3-question PR gate (generalizable across every historical/fantasy Civ mod, non-duplicative, novel combat-layer utility SLIC cannot express).

## Capital-Channeled Magic & Regional Magic Supply Network

- **Status:** Design captured 2026-12-29 (queued for **post-`v9.3.0`**; ask Opus + Astra for parity review before coding).
- **Hard Strategic Trade-off (Capital vs. Empire):**
  - **Capital (`Wizard Tower`) channels overland spells:** Commits production/research turns into mana packages to cast tiered spells over `N` turns — competing directly with normal buildings/wonders in the capital (and rewarding relocating the capital near **Mana Stones**!).
  - **Interruptible Concentration:** Attacks on or adjacent to the casting capital interrupt/delay the channel (forfeit turn progress or reset countdown), rewarding perimeter defense and giving rivals real counterplay. *(AI parity without JEV: simple safety gate — AI channels only when garrisoned and unthreatened.)*
  - **Regional Cities (distributed magic economy):**
    - `University` → crafts **Scrolls / Potions**
    - Nearby `Mana Stones` + building → crafts **Wands** + extra mana/turn (`+6` already live in `mom_magic.slc`)
    - Full `Building × Good-Class` chain → eligible for the **Age-Ending Artifact Wonder**

## Dwarf-Fortress Material Ladder & Age-Separating Forge Wonders

- **Status:** Design captured 2026-12-29 (queued for **post-`v9.3.0`** wave — keep current `3×800×5` balance test clean).
- **Core Loop (KISS — two Wonder themes, zero micro-management):**
  - **World material scarcity (`goods.txt`):**
    - **Copper:** common, used for arrows & early fittings.
    - **Tin / Bronze:** mid-tier, used for scale, bronze plate, and bronze boots.
    - **Rare Iron:** scarce, primarily traded from Dwarves, reserved for masterwork swords.
  - **Cartesian Artifact Packages (`Slot × Tier/Material × Polarity` — examples only, not locked names):**
    - Treat specific item names (`Blade`, `Aegis`, `Boots`, `Relic`, `Copper`, `Bronze`, `Iron`) as **starter semantic skins** over 3 discrete axes (`4 slots × 3 scarcity tiers × 3 alignment polarities`), not hardwired limits.
    - Tightened **`Slot` axis** (dropping filler `Accessory` — Potions/Wands stay standalone consumables):
      - `Weapon`: melee (non-ranged) vs. ranged (targeted/sniping posture)
      - `Armor`: body protection (`Def / HP`)
      - `Shield`: `2:1` pairing (trades off dual-wield/ranged posture)
      - `Staff`: infinite-charge focus capped at **3 charges per combat** (up to 3× volley, then melee fallback)
      - *Baseline rule & Magic Menu taxonomy:* Every hero assumes baseline `Weapon + Armor`. The `'j'` Magic Menu groups cleanly into **Heroes** (tier + base vs. buffed stats + open artifact slots), **Artifacts** (salient hero-bound shields/armor/weapons/staves, owner-bound until death), and **Magic Items** (standalone accessories/consumables: **rings, wands, potions, scrolls** — rings remain the tradeable relics).
      - *Shaped distribution & Diablo 3 generation rule:* Both **unit milestone buffs** (`3-5 / 5-8 / 8-13`) and **forged artifacts** derive stats from **shaped dice / normal-distribution rolls** influenced by `class + race + civ`. Players craft a generic **Artifact** (not a chosen sword/armor/staff); which open slot fills and how high it rolls depends on crossing a threshold conditioned on environmental state (**civ sphere, open hero slots, and Research diverted into Wonder production** via `MomPowerResPool[p]` -> `SetCityProdBonus(city, bonus)` in `feat/city-slic-prod-gold-happy-mods`).
  - **Magic Item Mana Upkeep & Unified Spellbook Hub:**
    - **Log-scaled summon upkeep (`v10.0.3`):** Rungs `1–5` pay **`1, 1, 2, 2, 3` mana/turn** (rounded log curve replacing `rung × 2`). Total summon + magic-item upkeep is capped at **`<= grossGen / 2` (`50%` of gross mana income)**.
    - **Wand economy (`v10.0.3`):** Every **scroll, wand, and potion** carries **`1 mana/turn`** upkeep — so a **3-charge Wand (`1` mana/turn = `0.33`/charge)** is **3× more economical** than holding 3 loose Scrolls (`3` mana/turn).
    - **Infinite-charge exemptions:** Hero-bound **Artifacts** and **Highlander Rings** pay **`0` mana/turn upkeep** (paid upfront via the non-capital Mana Stone sacrifice below).
    - Top-level **`'j'` Magic Menu** serves strictly as the clean inventory/hub across magic dimensions (**Heroes**, **Artifacts**, **Magic Items**, **Spells**).
    - Unify `Summon` + `Spells` under a single **`Spells`** entry (`Spellbook` button) split into 4 crisp categories: **`Summon`**, **`Divination`**, **`Attack`**, and **`Protection`**.
    - Armor: `Leather` / `Scale` / `Bronze Plate`
    - Boots: `Leather` / `Bronze`
    - Weapons: `Copper-tipped` / `Bronze` / `Dwarven Iron`
  - **Infrastructure & Geography Gate (`CityCollectingGood` gap -> upstream `CityHasGood` PR):**
    - **`CityCollectingGood(city, good)` ignores imported trade-route goods:** `slicfunc.cpp:4241` (`Slic_CityCollectingGood::Call`) reads `(*city.CD()->GetCollectingResources())[good]` only (or `GetLocalResourceCount(good)` under `CTP1_TRADE`), omitting `m_buyingResources` and `m_sellingResources`.
    - **#1 proven upstream C++ PR gap:** Expose **`CityData::HasNeededGood`** (`CityData.cpp:6844-6848`, `m_buyingResources + m_collectingResources - m_sellingResources > 0`) as SLIC builtin **`CityHasGood(city, good)`** to drive the reusable recipe rule: `(Building Gate) + (Good Class: Catalyst / Ore / Herb-Reagent / Arcane Stone) -> (Output Class: Age Ring / Artifact / Magic Item)`. Specific items (*Mana Stones*, *Copper/Bronze/Iron*, *Wizard's Leaf -> Wand of Fire*) are illustrative bindings, not hardcoded one-offs.
  - **Age-Ending Artifact Wonder (non-capital + Mana Stone sacrifice, demarcates each Age):**
    - **Non-capital only:** Bar the **capital** from building an Artifact Wonder so the capital's **Wizard's Tower** stays dedicated to active spellcasting.
    - **Mana Stone sacrifice:** Completing the Age's **Artifact Wonder** in an eligible non-capital city **consumes an adjacent/local Mana Stone** to pay upfront for the **infinite-charge, `0`-upkeep** **Age Ring** + **`N` hero-bound Artifacts** (`Slot × Tier/Material × Polarity`, auto-filled with zero micromanagement) — telling a cohesive geographic story at every era boundary.
  - **Great Library Recipe Docs, Modular Art & Bound Spells:**
    - Document every smelting/crafting dependency in the **Great Library** (Dwarf Fortress–style, e.g. *Wizard's Leaf* → Wand of Fire, *Mana Stones + Bronze/Iron* → Artifact Wonder) so players & AI know exact unlock paths.
    - Use generic art per item `Slot` tinted/styled by magic **sphere** (`Life` gold/ivory, `Nature` emerald, `Sorcery` sapphire, `Chaos` crimson, `Death` obsidian/violet) with a small **school emblem badge** — neutral masters → instantly readable sphere-flavored TGAs paired with a templated text blurb injecting the exact rolled values.
    - **Completed neutral masters (`25` sphere-tinted icons):** `weapon` (sword), `bow`, `armor` (bronze plate), `shield`, `staff`.
    - **Queued additions (right after `task-12091` TripoSplat finishes on `p5200`):** `axe`, `morningstar`, `crossbow`, plus `scale` and `leather` armor variants layered behind the bronze plate.
    - **Class-Lane Card Deck Trade-offs (keep cards high-level; niche items like daggers stay charged one-off magic items):**
      - **Pure Warrior:** Weapons (`melee` / `ranged`) + Armor up to Heavy Plate + Shield; **no Staves**.
      - **Pure Wizard:** Up to **`3` Staves** + enchanted **Robes** (padded-leather protection / riders like Invisibility or Teleport); **no Weapons**.
      - **Hybrid (`Wizard/Warrior` / `Bard`, e.g. `Valana`):** Up to **`1` Staff** + Weapons + Armor capped at **Leather**; **no Heavy Plate** *(one shared system lane — no duplicate Bard rule)*.
      - **Cleric:** Weapons + Armor + up to **`1` Staff** (classic armored divine caster).
      - **Rogues / Assassins / Ninja** (`Spyder`, `Theria`, `Tumu`, `Shin Bo`)**:** Weapons + Leather only (**no Staves**).
    - **Bound Spells (`1/encounter`):** Artifacts can carry an **Age-appropriate, sphere-aligned spell** with limitless lifetime charges capped at **`1` use per encounter** (distinct from **`Staff`** at **`3/combat`**), keeping power balanced and fairly shared across eligible alignments.
    - **Composable Signature-Effect Grammar (`Trigger × Rider × Cap` — emergent, not one-offs):**
      - `Trigger`: `On-Initiative / First-Strike`, `On-Hit`, `On-Lethal / Threshold`, `On-Cast`, or `Passive`.
      - `Rider`: `Stat Mod`, `Heal / Escape`, `Elemental / Bonus Volley`, `Status Tag`, or `Free Sphere Spell`.
      - `Cap`: `1/encounter` (artifact default), `3/combat` (staff cap), or `1/lifetime` (lethal-save class).
      - *Illustrative instances only:* an armor auto-healing/warding at **`HP <= 25%`** (`On-Threshold x Heal x 1/encounter`, keeping it distinct from the 1/lifetime lethal-save escape), or a fire-tipped bow striking first without a flame source (`On-Initiative x Elemental/Volley x capped`).
  - **Two Supporting Wonder Themes (optional split):**
    - **Forge** *(Weapon Wonder)*: unlocks/feeds Weapon artifacts to eligible living heroes via `MomHeroGearMask[35]` + `ModifyUnitStat` (melee sword, endless wand-staff, or ranged bow/crossbow).
    - **Armory** *(Armor Wonder)*: unlocks/feeds Armor & Boots artifacts to eligible living heroes (chest/helm/boots/shield grouped lightly, e.g. `4:2` or `3:1` armor:weapon ratio so the game auto-fills remaining slots with zero player micromanagement).
  - **Fallen Hero Inheritance & Corruption:** When a hero dies, their forged artifact can be **handed down** to an ally or **captured by the enemy** — an opposed-alignment captor must **corrupt** (or purify) the relic before repurposing it at full power (ties directly into the Alignment & Resonance Spectrum).
  - Heroes remain *eligible* for forged Age artifacts without guaranteed drops beyond their base `1+2+3=6` Ages stat bump.
- **Converged Wave 2/3 Artifact Spec (Opus + Astra):**
  - **Flat save-safe SLIC arrays:** `ArtTier[140]`, `ArtSphere[140]`, `ArtRoll[140]`, `ArtUsed[140]` (35 heroes x 4 slots) plus `Vault[32]` for fallen/unclaimed/captured relics.
  - **Stat rolling:** Binomial coin-flip copula dice (bounded, bell-shaped rolls without floating-point deps).
  - **Alignment polarity scaling:** **`100% / 50% / 0%`** effectiveness for aligned / neutral / opposed wielders (opposed relics require corruption/purification before full output).
  - **Distinct survival triggers:** Armor reactive trigger fires at **`HP <= 25%`** (1/encounter) so the 1/lifetime lethal-save escape (`MomHeroSaved[35]`) stays separate.
  - **Ranged archetype check:** Use **`ZBRangeAttack >= 1`** to identify archer/caster heroes instead of hardcoded unit lists.
  - **City production hook:** Rename planned `ModifyCityProd` builtin to **`SetCityProdBonus`** (`feat/city-slic-prod-gold-happy-mods`).
- **Live Hero Ledger Design (Wave 1, `mom_heroes.slc`):**
  - Tracking individual unit XP/kill counts in SLIC requires fragile per-unit ledger arrays that drift across save/load and death events.
  - Instead, `mom_heroes.slc` uses each living hero's **`GetPlayerAge(p)`** delta (`agesHeld = fAge - MomHeroSpawnAge[slot]`) on a **`1+2+3=6` Ages** curve:
    - **`agesHeld >= 1` (`I Proficient` / Tier 1):** Phi roll `3-5` (Move `1` tile)
    - **`agesHeld >= 3` (`II Experienced` / Tier 2):** Phi roll `5-8` (Move `1` tile)
    - **`agesHeld >= 6` (`III Master` / Tier 3):** Phi roll `8-13` (Move `2` tiles)
  - Stats are applied directly to living unique heroes via `ModifyUnitStat(u, statId, delta)` (zero `KillUnit` clones, zero `Units.txt` duplication, unlike Ages of Man IV's `AOM_ELITE.slc`).
  - Plain SLIC `int_t` arrays (`MomHeroSpawnAge[35]`, `MomHeroTier[35]`, `MomHeroGearMask[35]`, `MomHeroOwner[35]`, `MomHeroSeen[35]`, `MomHeroSaved[35]`, `MomHeroPendingSlot[8]`, `MomHeroPendingTier[8]`) serialize natively with zero extra save-format changes.
  - Unit user flag `8` (unused on units; city bit `8` is Wall of Fire) marks registered hero bodies so dead/respawned heroes reset their row cleanly and unseen rows clear on turn scan.
  - Hero Focus mana income is derived per turn from currently living Focus-bit heroes (`(MomHeroGearMask[s] / 4) % 2 == 1`), dropping immediately on hero death (replaces the removed cumulative `MomHeroFeatMana` / `MomMagicBonusMax` leak).
  - All 35 hero display names in `gl_str.txt` use the static ASCII-safe prefix **`* `** (ready for `#` to be injected if dynamic level formatting is ever added to the engine).

## Dramatic Abyss Portal Geography, Volcanic Hazard Ring & Roaming Mist Obelisk

- **Status:** Design captured 2026-12-29 (queued for **post-`v9.3.0`**; do not edit live `mom_abyss_*.slc` during active balance sweeps).
- **Thematic Goal:** Make the Abyss portal entrance and Dark Queen arrival feel like a dramatic geographic landmark descending into Hades — rewarding **Flying Citadels** (`UNIT_FLOATING_ISLAND`) and mountain-traversing units while giving pact-makers a high-risk alternate route.
- **Composable Hooks on Existing `mom_abyss_portal.slc` / `mom_abyss_queen.slc`:**
  1. **Volcanic Mountain Caldera (`MomAbyssPortalTick`):** When `PlacePlanePortal(portalLoc)` succeeds (or the Dark Queen enters), fire a dramatic SLIC eruption event around `(MomAbyssPortalX, MomAbyssPortalY)` raising a ring of mountain/volcano terrain (using `ChangeTerrain` / existing *Raise Volcano* pattern) so ground stacks cannot walk straight in without **flying units** (e.g., **Griffin**, **Pegasus**, **Wyvern**, **Storm Drake**, **Flying Citadel**), **`Flight`-enchanted stacks** (`[FLY]`), **mountain-traversing units**, or **terraforming a pass** through the mountain (e.g., `Change Terrain` / *Earthquake* breach).
  2. **Active-Volcano Attrition Ring (`BeginTurn` / `MoveUnits`):** Any non-flying, non-immune unit standing on or crossing the caldera ring around the Abyss portal rolls a random chance of **volcanic damage** (`DamageUnit(u, delta)` — leaving lethal protection/healing items relevant!).
  3. **Roaming Secondary Obelisk on Pact (`MomPactActive == 1`):** While a pact is active, a secondary roaming Obelisk drifts with **Mist** toward a target city to seize/corrupt it, creating a temporary flank portal / bypass route to the other plane — giving players a strategic choice: **forge a Flying Citadel / mountain force** to breach the main caldera, **exploit the pact's roaming obelisk**, or **hold the line** until the rift seals.
- **Existing anchors to reuse (zero duplicate state):**
  - `MomAbyssPortalX`, `MomAbyssPortalY`, `MomAbyssPortalInit`, `MomAbyssGuardianUnit` (`mom_abyss_portal.slc`)
  - `MomPactActive`, `MomPactPlayerA`, `MomPactPlayerB` (`mom_abyss_portal.slc`)
  - `MomDarkQueenState`, `MomAbyssSealed` (`mom_abyss_queen.slc`)
  - Existing *Raise Volcano* terrain-mutation pattern (`mom_spellbook_cast.slc` spell ID `126`)
- **Live 7-Age Portal Progression (`MomAbyssStage` in `mom_abyss_stage.slc` / `mom_abyss_wardens.slc`):**
  - **Age 1 (`Stage 0`):** Dormant (no portal, `0` pressure, daylight).
  - **Age 2 (`Stage 1`):** Portal unveiled (Minotaur guardian, `0` pressure — proposed slot for **volcanic caldera unveiling** + **mixed-blessing Mana Stones** sprouting as arcane energy leaks; nothing hostile exits yet, safe for exploration).
  - **Age 3 (`Stage 2`, `+1/t`, 6/12 Night):** **Werewolf + Sirena** + guaranteed **Silver vein** + 4 Warden sites (2 Lich, 2 Vampire).
  - **Age 4 (`Stage 2`):** **Death Knight** (stacking; nothing despawns).
  - **Age 5 (`Stage 3`, `+2/t`, 8/12 Night):** **Vampire** + **Close Portal** unlocked for players (`350m`).
  - **Age 6 (`Stage 3`):** **Lich** + **Close Portal** unlocked for AI (`400m`).
  - **Age 7 (`Stage 4`, `+3/t`, perpetual Night):** **Dark Queen** (`mom_abyss_queen.slc`).
- **"Silver Cord" (proposed tether while `MomAbyssSealed == 0`):** Keep the portal open until sealed; while unsealed, it anchors blight, leaks extra **Mana Stones** (mixed blessing), and stabilizes cursed creatures (Werewolves, Vampires, Undead). Sealing the portal snaps the cord.
- **Lycanthropes & `Control Lycanthrope` spell (post-`v10.0.0`):** Treat Werewolves/Lycanthropes (Age 3+ Abyss escalation alongside the guaranteed **Silver vein**) as **cursed former Heroes** roaming feral — attacking **everyone**, including Dark Queen units, with bonus hatred/priority against **Vampires** (*"dropping a stick of dynamite in the Abyss"*). **Power parity:** Werewolf `≈` lesser Vampire (`~3x` mortal soldiers); Werewolves **heal faster**, while Vampires are **less intimidated in the Abyss** (where Werewolves gain no extra strength). Chaos can curse a Hero (**temporary on Arcanus, permanent in the Abyss** until **`Control Lycanthrope`** reclaims the former Hero).

## Vampire Court Hierarchy, Phi Monster Curve & Mythic Muses

- **Status:** Design captured 2026-12-29 (queued for **post-`v9.3.0`**, after `WATER_BEACH` completes on `192.168.3.17`).
- **Live gap `[observed]`:** `UNIT_SIRENA` (`22/24/28`) and `UNIT_VAMPIRE` (`30/35/35`) currently share `SPRITE_VAMPIRE` with only a `~1.35x` power gap.
- **Proposed split (zero waste on existing art):**
  1. **5 Unique Lesser Vampires (Anti-Heroes / Cursed Muses, *Lord Soth* / *"Nazgul of Dracula — undead Valkyries"* archetype):** **`Selene`**, **`Lilith`**, **`Vespera`**, **`Morgana`** *(note: `HERO_MORGANA_THE_WITCH` already exists in Sorcery — consider `Carmilla`, `Morrigan`, or `Nyx` to avoid name collision)*, and **`Valentina`** — acting as the **tragic fallen-champion anti-hero mirror** to player Heroes (reusing `UNIT_SIRENA`'s existing great art without regen, and freeing **`Sirena`** for a true sea-mermaid unit).
  2. **Dracula-tier Vampire Lord:** Keep the brides as mid-Age **cursed muses** (`22/24/28`), and scale the single late-Age **Vampire Lord** boss up to **`~5x` effective threat** on a **`phi`-stepped monster difficulty curve** across Ages 3 -> 7.
  3. **Coordinated Squad-Sweep AI (Anti-Hero Waves):** Rather than random wandering or single-file trickling, arriving anti-hero/Valkyrie waves sweep territory in coordinated layers — **2–3 unit squads** moving in a staggered **L-shaped formation** (no more than `2` tiles apart, `1`-tile spacing between members) to screen, flank, and rake territory as one aggregate plan (avoiding both AoE clumps and piecemeal deaths).
  4. **Late-Age *"28 Days of Night"* Power Anchor & Shock-and-Awe Loop:**
     - **Counterplay:** **Divination** spells/wards can detect or slow them in the shadows.
     - **Power budget (late Age):** Each lesser Vampire `~3x` a Spearman/Swordsman mix (`5` brides = **`~15` unit-equivalents**); the **Dracula-tier Vampire Lord** arriving immediately behind them (even if the 5 are defeated) doubles the offensive (**`~30` unit-equivalents**).
     - **Hero Turning:** Defeating/capturing a living player Hero **converts** it into a Dark Queen/Barbarian (`p0`) undead/vampire variant instead of simply killing it.
     - **City Defection (default over razing):** Captured towns switch allegiance to `p0` (recoverable later) rather than vanishing; vampires **sacrifice `1` pop** to **full-heal** the entire squad before the next turn's push.
     - **Spawn & Omen:** Direct SLIC summon tied to the **28 Days of Night** cycle (`MomAbyssNightActive`, no LOS-to-Abyss requirement) — preceded by a prolonged **Eclipse** omen that lingers across the world, temporarily amplifying magical power / mana surging through the open portal (*"at what cost?"*).
  5. **New `Muse` magical unit (art queued after `WATER_BEACH`):** Greek-mythic support/enchantment unit (light counterpart / cursed mirror to the Vampire Lord's brides).
  6. **New `Cyclops` mythic siege unit (art queued after `WATER_BEACH`):** Not yet in `Units.txt` or `inspirations.md`; classic Greek Mythology + HoMM boulder-throwing / mountain giant (natural ranged siege & caldera-biome fit alongside `Minotaur`, `Hydra`, and `Griffin`).

## Classical / Peloponnesian Mythopoetic Hero Pantheon (Planned Art & Systems)

- **Thesis:** Use CTP2's own mechanics (walls, defection, eclipse, Sicily, loyalty, chokepoints) as the medium to enact classical history — *original names*, zero textbook filler.
- **Pipeline:** Follow the locked **3-stage Hero/Unit "full kit"** (`1` `512×512` master portrait → `1` TripoSplat 3D mesh on `p5200` → `84`-slot CPU Blender `.SPR` + `160×120` 16-bit RGB555 icon). Reuse existing `GU234–GU239` slots.

| Hero | Sphere Fit | Class-Lane | Mechanical Verb (Engine Expression) | Visual Portrait Brief (`512×512` Oil / Painted Fantasy) |
|---|---|---|---|---|
| **Leonidas** | **Life** *(Sparta)* | Pure Warrior | **Thermopylae:** defense spike when outnumbered or holding a mountain pass, strait, or bridge | Weathered bronze Corinthian helmet with crimson horsehair crest, deep scarlet cloak, battered round bronze hoplon shield marked with `Λ`, iron dory spear, grim sunlit ridge backdrop |
| **Brasidas** | **Life** *(Sparta)* | Pure Warrior | **Momentum / Deep Raid:** shock & mobility bonus far outside home borders (amphibious flank campaigns) | Lean dynamic Spartan commander mid-stride in lacquered bronze cuirass, wind-swept dark crimson mantle, agile bronze spear raised, sunlit Aegean headland behind him |
| **Gylippus** | **Life** *(Sparta / Sicily)* | Pure Warrior | **Savior of Syracuse:** bonus defense & morale when reinforcing a besieged city (mirrors triangular Sicily map) | Sea-salted Spartan tactician on a limestone harbor bastion, bronze helmet tucked under arm or worn open-faced, weathered slate-blue + crimson cloak, distant trireme sails in haze |
| **Pericles** | **Sorcery** *(Athens)* | Cleric / Civic Strategist | **Polis Anchor:** steadies unrest/upkeep & fortifies the capital holding the Wizard's Tower; tested by Plague & Eclipse | Regal bearded Athenian statesman wearing iconic raised bronze Attic helmet, draped ivory-and-sapphire himation over light bronze scale, holding scroll & civic staff, marble Acropolis dusk |
| **Lysander** | **Sorcery / Death** *(Sparta Fleet)* | Hybrid (`Warrior/Rogue`) | **Aegospotami:** naval/coastal ambush & blockade supremacy; cold opportunistic strategist | Sharp-eyed Spartan nauarch in dark oiled bronze armor and slate-indigo sea cloak, curved kopis sword, misty dark-teal harbor lantern light |
| **Alcibiades** | **Chaos** *(Defector)* | Hybrid (`Rogue/Bard`) | **Fluid Loyalty:** shaped advantage roll (`max(r1, r2)`) + **defection on break** (flips banners instead of dying cleanly) | Charismatic young Athenian aristocrat in gilded sculpted cuirass, flowing crimson-and-gold chlamys, lion-motif shield, sly half-smile under warm Mediterranean storm-break light |

- **Bonus Eclipse Tie-in (*Nicias* archetype):** Consider pairing **Sorcery** with a cautious **Nicias**-style admiral/general whose stack hesitates or suffers a morale lock during the first turn of an active **Long Eclipse** — directly echoing the lunar eclipse at Syracuse.
- **Five Sphere-Tribe Identities (Mythopoetic Epic Cycle):**
  - **Life = Doric** *(oligarchic virtue is right)*
  - **Nature = Phoenician** *(Elves, Dwarves)*
  - **Sorcery = Ionian** *(Athenian polis, philosophy, sea empire)*
  - **Chaos = Roman** *(might is right — Dwarves, Dark Dwarves, Goblins)*
  - **Death = Dark Egyptian** *(underworld necropolis — syncretizing the Egyptian Book of the Dead, Tibetan Bardo Thodol, and Greek Orphic/Hades myths)*
- **Mythic Antagonists, Deities & Virtue as Cosmic Foil:**
  - **Dark Queen:** alluded to as dark projections of **Hekate, Tiamat, and Hera**, yet fundamentally misunderstood (*GoT White Walker* nuance — creature of her environment, driven by *will to power* to master her own destiny).
  - **Lich:** **Hades himself**.
  - **Goddess:** **Artemis** (moon & hunt counterweight to the Long Eclipse and Lycanthropes).
  - **Ring of Gyges (Invisibility):** ship as an **Alignment-cost ambush bonus** enacting *"what you do when no one is looking"* (true stealth requires an engine PR; static `Stealth` is visible only to Settlers).
- **Opus + Astra Reviewed 2-Wave Hero Lock (`0` overlaps with existing `35`):**
  - **Wave 1 (`1`/sphere = `5` Heroes; widen `mom_heroes.slc` 35-slot tables + Trial-by-Fire pool first):**
    - **Life:** **Leonidas** *(pass last stand)*
    - **Nature:** **Artemis** *(moon & anti-lycanthrope hunt; distinct from `Shuri`/`Alorra`/`Marcus`)*
    - **Sorcery:** **Pericles** *(polis / Wizard's Tower anchor)*
    - **Chaos:** **Alcibiades** *(1× defect to Barbarians `p0` only, guarded vs Vampire Bride trigger)* — *or **Coriolanus** if strictly Roman*
    - **Death:** **Nitocris** *(Herodotus's Dark Egyptian queen — sacrifice `1` pop to damage adjacent stack)*
  - **Wave 2 (`5` Heroes + `Medusa`):**
    - **Life:** **Cynisca** *(Spartan Olympic chariot victor replacing Athena — stack ward / mobility aura, NO healing)*
    - **Nature:** **Heracles / Melqart** *(demi-god, Phoenician syncretism)*
    - **Sorcery:** **Perseus** *(held until `Medusa` ships; 1 fixed anti-gaze verb)*
    - **Chaos:** **Achilles** *(capped `~53/47`, excluded from lethal save, deterministic ranged-unit heel bypass)*
    - **Death:** **Lysander** *(Death's ranged/ambush hero, Plutarch Siwa/Ammon link; fills `Tumu` gap)*
  - **5-Sphere Signature Arch-Mage Heroes (auto-trigger effects deducting small mana automatically):**
    - **Life:** **White Mage** *(Dragonlance White Robes alignment — oath-bound auto-ward/cleanse post-battle)*
    - **Nature:** **Elven Arch-Mage** *(Gandalf wandering-sage echo — auto-bolsters/wards in wild terrain)*
    - **Sorcery:** **Archimedes** *(polymath siege-mage — auto-fires wall/armor-piercing volley; note historically Syracuse was Doric/Corinthian, kept here as Ionian/Sicily syncretism)*
    - **Chaos:** **Mad-Lab Maverick** *(neutral Tony Stark / hyper-systematic utilitarian technocrat — pure optimization over sentiment, auto-overcharges item/volley at a small cost)*
    - **Death:** **Necromancer** *(underworld Bardo/Book-of-the-Dead threshold — small auto-chance to raise `UNIT_SKELETONS` from defeated foes post-battle)*
    - *Check overlap before adding:* map against existing `mom_heroes.slc` casters (`Elana`/`Serena`, `Greyfairer`, `Zaldron`, `Yramrag`, `Ravashack`) — upgrade those archetypes or give distinct Tier-3 identities.
  - **Modern folklore archetype inspirations:** intelligent gadget/techno-wizard-warrior (*Batman*), tragic Bards/singers (*Kurt Cobain*, *Marilyn Monroe*), and *Marvel* superheroic folklore as structural touchstones.
- **Creature Art Queue (`post-v10.0.5`):**
  - **New:** **`Medusa`** (Gorgon gaze; pairs directly with **Perseus**).
  - **Fix:** **`Cyclops` (`GU232.SPR`)** — current art reads like a two-eyed ogre throwing a rock; regenerate master portrait with an unmistakable **single centered eye**, then re-run `TripoSplat -> 84-slot Blender .SPR`.
- **Estimated GPU budget (`11` empty slots needed for 10 heroes + Medusa, queued after `WATER_BEACH`):** Wave 1 (`5` portraits + `5` TripoSplat meshes ≈ `~41 min` `p5200` + Blender `~4 min`); Wave 2 + Medusa (`~49 min` `p5200` + Blender `~5 min`).

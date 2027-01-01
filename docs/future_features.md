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
- **Pipeline:** Follow the locked **3-stage Hero/Unit "full kit"** (`1` `512×512` master portrait → `1` TripoSplat 3D mesh on `p5200` → `84`-slot CPU Blender `.SPR` + `160×120` 16-bit RGB555 icon). Reserve empty **`GU234–GU244`** slots (`11` slots: `10` heroes + `Medusa`; `Cyclops` reuses `GU232.SPR`; verified zero collisions in `.tmp\v11_batch\slot_map.md`).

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

### `v11.0.0` Locked Roster Stats, Class-Lanes & Deterministic Counters (`T1C.1`)

All stat targets are calibrated against live `Scenarios\mom\scen0000\default\gamedata\Units.txt` hero baselines (`73 HP`, `FP 2`, `ARM 1`, `MOV 2`, `Vision 2`, casters `23/35–47`), `UNIT_CYCLOPS` (`42/30/48/RNG 3/FP 2/ARM 2`), and `UNIT_VAMPIRE` (`55/60/75/FP 2`). Core `T1A.2b` predicates (from `Hellas_Spec.md` / `Hellas_Balance_Plan.md`): **Arete & Hubris** (`[0..3]`, starts `2`, Moirai Reading `±1`/Age), **Boss *Ichor* Death-Throe** (`1` guaranteed free counter-strike on final HP band for `Vampire Lord`, Abyss Wardens, `Medusa`, `Dark Queen`), **Bloodied** (`curHP <= ceil(maxHP / 2)`), and **Frontline Protection** (melee hits tanks before squishy casters unless Flying, Phasing, or Ranged).

#### Mythopoetic Heroes (`10` Units — `GU234–GU238` Wave 1, `GU240–GU244` Wave 2)

| Wave | Slot | Hero (Key Draft) | Sphere / Culture | Class-Lane | Target Stats (`ATK/DEF/RNG/FP/ARM/HP/MOV/Vis`) | Non-Overlapping Signature Verb | Deterministic Counter / Cost |
|---|---|---|---|---|---|---|---|
| W1 | `GU234` | **Leonidas** (`UNIT_HERO_LEONIDAS`) | Life / Doric | Pure Warrior | `44/58/0/2/2/73/2/2` | **Thermopylae:** defense spike when holding mountain pass, strait, or bridge, or when outnumbered; strengthens once Bloodied (`<= ceil(maxHP/2)`). | Bypassed by ranged siege/flank volleys, Flying encirclement, or leaving the chokepoint; zero mobility/raid bonus. |
| W1 | `GU235` | **Artemis** (`UNIT_HERO_ARTEMIS`) | Nature / Phoenician | Hybrid (`Archer/Hunter`) | `46/42/3/2/1/73/2/2` | **Lunar Hunt:** bonus damage & tracking against Lycanthropes / Werewolves; dampens Long Eclipse morale penalty on her tile. *(Gate: mortal option **Atalanta**, see Paidea #3.)* | Vulnerable to armored anti-ranged shock units closing past Frontline Protection; bonus applies only to beasts/lycanthropes/eclipse. |
| W1 | `GU236` | **Pericles** (`UNIT_HERO_PERICLES`) | Sorcery / Ionian | Cleric / Civic Strategist | `24/52/2/2/1/73/2/2` | **Polis Anchor:** while garrisoned in the capital holding the Wizard's Tower, steadies unrest/upkeep and reinforces city wall defense. | Loses full civic aura whenever outside the capital; Plague/Eclipse events stress the city (optional Nicias lunar-eclipse hesitation pairing). |
| W1 | `GU237` | **Alcibiades** (`UNIT_HERO_ALCIBIADES`) | Chaos / Roman *(Gate 1 alt: **Coriolanus**)* | Hybrid (`Rogue/Bard`) | `48/38/1/2/1/73/3/2` | **Fluid Loyalty:** shaped advantage roll (`max(r1, r2)`) + **1× defection to Barbarians (`p0`)** instead of dying cleanly when broken. | Guarded against `mom_v10_court.slc` Vampire Bride count-drop false spawn; shifts Hubris (`Arete` floor can drop to `0`); defects at most once (`1×` lifetime). |
| W1 | `GU238` | **Nitocris** (`UNIT_HERO_NITOCRIS`) | Death / Dark Egyptian | Cleric / Cursed Ruler | `34/46/2/2/1/73/2/2` | **Drowned Hall (Vengeance):** sacrifices **`1` city pop** (friendly city) to inflict guaranteed retaliation damage on an adjacent enemy stack. | Hard city-population cost per trigger; cannot fire from uninhabited wilderness or kill the last pop of a size-`1` city. |
| W2 | `GU240` | **Cynisca** (`UNIT_HERO_CYNISCA`) | Life / Doric | Pure Warrior / Charioteer | `38/50/0/2/2/73/3/2` | **Olympic Ward:** stack ward (damage mitigation) + `+1` stack mobility aura across open plains/roads. **Strictly NO healing.** | Zero sustain/recovery; rough terrain (mountains/swamps/volcanoes) suppresses chariot mobility aura; countered by attrition & poison. |
| W2 | `GU241` | **Heracles / Melqart** (`UNIT_HERO_HERACLES`) | Nature / Phoenician | Pure Warrior | `54/48/0/2/2/78/2/2` | **Twelve Labors:** bonus strike vs Mythic Beasts & Bosses (`Hydra`, `Minotaur`, `Cyclops`, `Medusa`, Abyss Wardens) when unshielded. | No bonus vs mortal infantry or civic garrisons; susceptible to *Ichor* death-throe retaliation and cursed/poisoned wounds (no lethal save). |
| W2 | `GU242` | **Perseus** (`UNIT_HERO_PERSEUS`) | Sorcery / Ionian | Hybrid (`Warrior/Rogue`) | `42/44/1/2/1/73/2/2` | **Indirect Strike:** fixed anti-gaze verb canceling **`Medusa`'s** petrification while carrying the **`Mirrored Shield`**. | Narrow specialist — bonus does nothing against non-gaze threats; loses gaze immunity if disarmed/lacking the shield. |
| W2 | `GU243` | **Achilles** (`UNIT_HERO_ACHILLES`) | Chaos / Roman | Pure Warrior | `53/47/0/2/1/73/2/2` *(capped `~53/47`)* | **Pelion Wrath:** peak melee shock paired with **Peleus's Spear** (wounds resist normal healing) and Bloodied rage. | **Excluded from `MomHeroSaved` (NO 1/lifetime lethal save)**; **deterministic ranged-unit heel bypass** (`ZBRangeAttack >= 1` strikes ignore melee armor/ward mitigation). |
| W2 | `GU244` | **Lysander** (`UNIT_HERO_LYSANDER`) | Death / Dark Egyptian *(Plutarch Siwa/Ammon)* | Hybrid (`Rogue/Warrior`) | `46/38/2/2/1/73/2/2` | **Aegospotami:** ranged/coastal ambush supremacy and blockade bonus along coast/sea-border tiles; fills Death's `Tumu` ranged/assassin gap. | Loses ambush modifier inland on open plains or when revealed by Divination wards; fragile in prolonged frontal melee. |

#### Mythic Bosses, Fixes & Relics (`Medusa`, `Cyclops`, `Ring of Gyges`)

| Unit / Relic | Slot | Live / Target Stats (`ATK/DEF/RNG/FP/ARM/HP/MOV/Vis`) | Signature Verb / Role | Deterministic Counter / Cost |
|---|---|---|---|---|
| **Medusa** (`UNIT_MEDUSA`) | `GU239` *(new)* | `48/50/2/2/1/72/2/2` *(Abyss/Mythic Boss)* | **Petrifying Gaze:** ranged paralyze/stat-lock vs units attacking without gaze immunity; triggers **Boss *Ichor* Death-Throe** (`1` free counter-strike on final HP band). | **Perseus** + **`Mirrored Shield`** cleanly negates gaze; indirect artillery/spell volleys avoid direct line-of-sight lock. |
| **Cyclops** (`UNIT_CYCLOPS`) | `GU232` *(re-roll in-place)* | `42/30/3/2/2/48/2/2` *(unchanged live stats)* | Mountain/caldera boulder siege giant; visual fix replaces two-eyed ogre with unmistakable **single centered eye**. | Cunning/ambush (`Odysseus` lore anchor), high-mobility flankers closing inside `RNG 3`, anti-giant spears. |
| **Ring of Gyges** *(Artifact)* | Item / `mom_artifacts_wave2.slc` | Relic accessory (no standalone combat body; `0` upkeep) | **Unseen Hand:** **Alignment-cost ambush bonus** (no static `Stealth` flag — static `Stealth` is visible only to Settlers in CTP2). Enacts *"what you do when no one is looking."* | Shifts **Arete / Hubris** (`[0..3]`) downward on abusive ambush choices; revealed/negated by Divination wards. |

#### 5-Sphere Signature Arch-Mage Upgrades (`T2B.3`, Gate 2: Upgrade vs New Unit)

Exact live `mom_heroes.slc:491-507` `arch == 3` caster rows (plus `UNIT_HERO_SERENA_THE_HEALER` at `23/47/RNG 2/73 HP` for Life comparison) mapped to auto-trigger sphere verbs that automatically deduct a small mana fee (`0` silent freebies):

| Sphere | Live `arch == 3` Hero (`Units.txt` Stats) | Slot | Arch-Mage Archetype | Auto-Trigger Verb (Small Mana Deduction) | Deterministic Counter / Limit |
|---|---|---|---|---|---|
| **Life** | `UNIT_HERO_ELANA_THE_PRIESTESS` (`23/47/RNG 4/73 HP`, alt: `SERENA` `23/47/RNG 2`) | `GU206` (`GU97`) | **White Mage** *(Dragonlance White Robes)* | Post-battle auto-ward / cleanse on Bloodied ally (`curHP <= ceil(maxHP/2)`), deducting small Life mana. | Fails silently if mana < fee; no offensive burst; countered by silencing/mana-drain or instant burst past Bloodied. |
| **Nature** | `UNIT_HERO_GREYFAIRER_THE_DRUID` (`23/47/RNG 3/73 HP`) | `GU208` | **Elven Arch-Mage** *(wandering sage)* | Auto-bolsters/wards stack when fighting in wild terrain (forest, jungle, hills, mountain), deducting small Nature mana. | Inert on cleared farmland, urban tiles, or open roads; suppressed by mana shortage or terrain clearing. |
| **Sorcery** | `UNIT_HERO_ZALDRON_THE_SAGE` (`23/35/RNG 2/73 HP`) | `GU230` | **Archimedes** *(Ionian/Sicily syncretism)* | Auto-fires wall/armor-piercing siege volley during city or armored-stack engagements, deducting small Sorcery mana. | Requires mana fee & clear target; fragile (`DEF 35`) if Frontline Protection is bypassed by Flyers/Ranged. |
| **Chaos** | `UNIT_HERO_YRAMRAG_THE_WARLOCK` (`23/47/RNG 4/73 HP`) | `GU229` | **Mad-Lab Maverick** *(utilitarian technocrat)* | Auto-overcharges equipped item or volley for extra burst, deducting small Chaos mana + slight recoil/Hubris risk. | Risk of backfire/self-chip and Hubris pressure on repeated overcharges; dry mana disables auto-fire. |
| **Death** | `UNIT_HERO_RAVASHACK_THE_NECROMANCER` (`23/47/RNG 4/73 HP`) | `GU216` | **Necromancer** *(Bardo / Book of the Dead)* | Small auto-chance post-battle to raise `UNIT_SKELETONS` from defeated foes, deducting small Death mana. | Blocked by zero mana, Sacred/Life anti-raise wards, or non-corporeal/undead-only targets. |

*Gate 2 note:* Default recommendation is to upgrade these `5` live `arch == 3` heroes in place (`0` extra sprite slots needed); creating separate Tier-3 units remains deferred unless simulation shows hero-pool dilution.

### `Hellas_Complete_Game.md` (`Paidea`) Transfers (`T1C.4`)

Source: `C:\Users\user\Documents\wiki\rpg\hellas\Hellas_Complete_Game.md` (`Paidea` — §VII/§X, Monster/Artifact/Women/Antagonist registries; verified lines cited below).

1. **Typhon under Mount Etna** *(lines 1739, 1756, 3133–3135)* — 100-headed primordial storm/fire titan imprisoned under Mount Etna whose rage drives eruptions. **CTP2 transfer:** geographic anchor for the **Sicily** map archetype and the **Abyssal Caldera** volcanic eruption ring (`mom_abyss_portal.slc`, Age 2+ hazard).
2. **Medea & Clytemnestra framing** *(lines 3098–3107)* — Medea (*"not a villain; she is a wronged woman with power"*) and Clytemnestra (vengeance for sacrificed **Iphigenia**, Furies vs Athena's court replacing blood vengeance with law). **CTP2 transfer:** frames the **Dark Queen** as a tragic *will-to-power* archetype rather than flat evil, and anchors **Lilith (`UNIT_SIRENA`, Cursed Daughter)** as the dark mirror of Iphigenia.
3. **Atalanta** *(lines 3092–3095)* — mortal huntress abandoned at birth, fastest runner in Greece, Calydonian Boar Hunt, won by Aphrodite's golden apples. **CTP2 transfer:** **mortal huntress option** for the Wave 1 Nature hero slot if operators prefer zero deity power-scale clash with **Artemis** (`GU235`).
4. **Odysseus** *(lines 1760, 2514, 3011–3015)* — Rogue/Wizard trickster patron usable in every era (*"Nobody"* against Polyphemus; *nekyia* summoning the dead). **CTP2 transfer:** narrative connective thread linking three live assets: **`UNIT_CYCLOPS` / Polyphemus (`GU232.SPR`)**, **`UNIT_MERMAID_SIRENA` / Sirens (`GU233.SPR`)**, and **Hades Shades / Nekyia** underworld encounters.
5. **5 Cost-Bearing Divine Artifacts** *(lines 1845–1852, 2590 — every gift carries a structural price, never flat power creep)*:

| Artifact | Hellas Source (`Paidea`) | Mechanical Effect | Binding Cost / Constraint |
|---|---|---|---|
| **Aegis** | Line 1845 *(Athena / Zeus)* | Terrifies foes (`MND` save / morale-action loss in stack shock). | **Only lent, never kept** (temporary loan / returns after Age or covenant breach). |
| **Mirrored Shield** | Lines 1757, 1848, 3027, 3149 *(Athena -> Perseus)* | Enables safe engagement of **`Medusa`** / gaze-based monsters without petrification. | **Specific counter only**; useless against non-gaze threats. |
| **Peleus's Spear** | Lines 1851, 2590 *(Chiron -> Achilles)* | Deals wounds that cannot be healed normally (Epidaurus resurrection/only-the-spear lore anchor). | **Cuts both ways** — the wielder can also be bound by the unhealable-wound condition. |
| **Golden Fleece** | Lines 1852, 3118 *(Ares / Colchis)* | Heals all wounds on one hero; at full campaign scale, **restores a dead city**. | **Full-campaign MacGuffin** (multi-turn Colchis arc), never a casual single-dungeon drop. |
| **Thunderbolt (fragment)** | Line 1847 *(Zeus)* | High-impact ranged strike (`TN 11`), destroys target/charge on hit. | **Single use, unretrievable**, and **wielder takes 1 wound / recoil damage regardless of hit**. |

## 3-Basin Aegean-Sicily & `R2` Even-Row Seam Guard Topology (`T5.6`)

- **Status:** Design spec captured for `v11.1` (`wldgen` / `ctp2-map-atlas` reference; no baked `1,977`-tile import or Y-axis donut torus wrap).
- **Source:** `aegean-map.html` (Opus + Astra consensus review).
- **Hard Map-Generation Constraints:**
  - **`R2` Even-Row Seam Guard (`ROWS % 2 == 0`):** Every generated Aegean-Sicily grid must enforce an even row count so staggered isometric hex/diamond rows align cleanly without odd-row seam drift across map stitching.
  - **Water-Only Edge Buffer:** Surround all four map boundaries with an explicit water-only margin so coastal cliffs, harbors, and island ridges never clip against the world border.
- **3-Lobe Basin Proportions:**
  - **West Basin (Sicily):** Triangular island anchor (Syracuse / Mount Etna caldera tie-in with Typhon eruption ring) separated by a narrow choke strait.
  - **Central Mass (Greece / Peloponnese):** Continental spine linked across the Isthmus by chokepoints suitable for Thermopylae and blockade play.
  - **East Basin (Aegean Archipelago):** Scattered island stepping stones rewarding naval projection, `IMPROVE_HARBOR` / `IMPROVE_PORT` chains, and coastal ambush heroes.
- **Named Landmark Hooks (Zero New DB Records Required):**
  - **Corinthian Diolkos:** Isthmus portage / strait toll chokepoint (pairs with `T5.6` coastal blockade pressure).
  - **Thera:** Volcanic caldera island hazard (eruption/abyssal omen site).
  - **Epidaurus:** Healing sanctuary site (pairs with wounded-recovery themes and `Peleus's Spear` lore).
  - **Samothrace:** Mystery initiation shrine (northern Aegean coastal landmark).
  - **Styx / Lethe:** Underworld oath and memory river markers (thematic anchor for `T5.2` Stygian Oath and Erinyes pact breaks).
- **Deferred Relic Trio (Held Until Gear Slots Are Unsaturated):**
  - **Caduceus:** Herald/diplomacy immunity & oath-mediation relic.
  - **Winged Sandals:** Mobility / strait-crossing burst relic.
  - **Ariadne's Thread:** Labyrinth / Abyss portal extraction & anti-loss guide relic.

## Wave 7 Deferred Landmarks, 5-Zone Abyss & Oracle Network (`T7.5`)

- **Status:** Design notes deferred past Wave 7 (zero new `UNIT_*`, `IMPROVE_*`, `WONDER_*`, or `.til` records in `v11` Wave 7).
- **Generalized Thucydides Laws of War (Active in `mom_v11_polis.slc`):**
  1. **Distance-from-Supply Law (Overextension):** Force projection weakens with distance across hostile/open space without a local friendly harbor/port, turning systemic crises (e.g., Long Eclipse) into attrition on overextended expeditions.
  2. **Land-Sea Asymmetry & Exposed Chokepoint Law:** Fleets caught in coastal/strait water far from friendly harbors or adjacent to rival territory during transition rounds suffer ambush vulnerability.
  3. **Fear, Honor, and Interest (Pretext Law):** Geopolitical tension supplies motive first; leaders (`MomPretextState[8]`) manufacture honor/insult, impiety, or liberation pretexts for the masses.
- **Deferred 3 Asymmetric Relics (requires open gear slots / item hooks):**
  - **Caduceus:** Diplomatic truce immunity, herald passage, and Stygian Oath mediation.
  - **Winged Sandals:** Burst mobility and exposed-strait bypass.
  - **Ariadne's Thread:** Safe extraction from Abyssal portals / caldera mazes without stack loss.
- **Deferred 5-Zone Abyss Topology (requires dedicated underworld map layer):**
  - **Styx:** Oath-binding river boundary and Erinyes pact toll crossing.
  - **Lethe:** Memory/status-clearing river ford (strips temporary curses and buffs).
  - **Asphodel:** Neutral shade plains for lingering fallen armies and necromancy encounters.
  - **Elysium:** Blessed Arete-gated sanctuary zone for virtuous heroes and final recovery.
  - **Tartarus:** High-pressure containment pit anchoring Titan/boss seals and maximum attrition.
- **Deferred 4-Node Oracle Network (extends active `WONDER_ORACLE`):**
  - **Delphi:** Panhellenic decree peek and pilgrimage hub (central mountain seat).
  - **Dodona:** Northern oak/storm omen grove tied to weather and naval risk forecasts.
  - **Didyma:** Eastern coastal sanctuary favoring Ionian sea-lane and trade foresight.
  - **Claros:** Western/Anatolian prophetic spring focusing on plague, eclipse, and pretext reveals.
- **Deferred Terrain-Event Triggers (requires `wldgen` / fixed map coordinates):**
  - **Corinthian Diolkos:** Isthmus overland portage shortcut linking two sea basins with controllable strait-toll chokepoint logic.
  - **Thera:** Volcanic caldera island hazard capable of triggering regional eruption, ashfall, and sea-lane disruption omens.

## *Tactical Advance* Mechanics — Hex/Formation Wish-List vs. Stack-Native Candidates

- **Source:** `C:\Users\user\Documents\wiki\games\tactical advance\Tactical Advance.pdf` (Joshua Laferriere, 20pp).
- **Status:** Documented 2026-12-31 for future directions; **none scheduled** in current `v11.x` scope.

### Deferred / Skipped for Stock CTP2 (Requires Hexes, Formations & Skirmish Layer)

Incompatible with CTP2's C++ stack-combat resolver as shipped — revisit **only** if a future engine/sequel adds hex grids, discrete formations, and skirmish sub-phases:

- **90° card taps:** Exhaust/ready facing-and-action orientation per unit card.
- **Front/Rear line width swaps:** Positional rank swapping and frontage control during combat.
- **Wound / bleed-out d6 rerolls:** Per-figure multi-state wound tracks with bleed-out survival checks.
- **Retaliatory-action queues:** Nested interrupt/reaction stacks between colliding units.

### SLIC-Friendly Stack-Native Candidates (Compatible With Current CTP2)

1. **Sacrifice Resource (`p.19`):** Burn `1` carried item to buff the entire stack for `1` turn.
2. **Camping Penalty (`p.3,8`):** An idle / all-fortified empire turn grants a rival a free draw/unit.
3. **Fortification Ambush (`p.8`):** `+1 DV` plus `1` free opening strike on adjacent enemy entry.
4. **Lord Aura (`p.20`):** `+1` Hit/HP to the accompanying stack while the hero/lord remains alive.
5. **Suit-as-Sphere Resonance (`p.20`):** Map suit/sphere resonance directly to stack modifiers (`Diamonds +AV`, `Spades +DV`, `Clubs +Dmg`, `Hearts +Hit`).

## Tarot 3-State Resonance Loop (Dormant → Passive Ensemble → 125% Exhaust)

- **Status:** Design captured 2026-12-31 (`v11.3.0` candidate; replaces generic index-slop Tarot UI in `mom_events.slc`).
- **Core Loop (zero upfront discard modal, zero runaway multiplication):**
  1. **Dormant until first play (Seal Break):** Dealt Age cards grant **zero** passive bonuses until the player activates their **first card** of the Age, which sets their **sphere-affinity anchor** (reranking the remaining hand by synergy).
  2. **Readable preview (`[Keep]` / `[Exhaust Now]`):** Every card displays **Name · Upright/Reversed · Passive Aura · Exhaust Burst · Duration** before consumption.
  3. **Passive Ensemble (all but lowest `2`):** Synergizing unspent cards stack **soft, local auras** via **log-additive integer summation** (e.g., `+1` move near capital), avoiding multiplicative runaway in SLIC. The **lowest-ranked `2` cards** stay dormant as the **Abyssal Omen Reserve** and, on Age rollover, feed the Omen Pool and bias **next Age's draw**.
  4. **Exhaust Burst (`125%` spike for `>= 1/10` of Age turns):** Exhausting a card swaps its soft passive for a **temporary empire-wide burst** (e.g., `+3` move empire-wide for `25` turns). Once exhausted, the card and its passive are removed while the remaining hand keeps stacking its soft auras.


## Queued Hero: **Jason** (`UNIT_HERO_JASON` — Captain of the Argo)

- **Status:** Design captured `2027-01-01` (ready to wire after `145c6b31` finishes current batch).
- **Sphere / Culture:** `Sorcery` (or `Nature ∩ Sorcery` coastal/Aegean) · **Class-Lane:** Hybrid (`Warrior / Captain`, *Argo* expedition leader).
- **Target Stats (matching `v11.3.0` Hero HP bands):** `ATK 44 / DEF 40 / RNG 1 / FP 2 / ARM 1 / HP 42 / MOV 3 / Vis 2` (fast expedition leader, balanced under `ACHILLES`/`HERACLES`).
- **Signature Verb — *Golden Fleece / Argonauts*:** Grants embarkation/naval-raiding speed bonus along coastal/sea lanes and links directly to the **Golden Fleece** campaign relic (Colchis arc) and **Orphic crew** (*Phineus / Harpies / Symplegades*).
- **Deterministic Counter / Cost:** Loses full command aura far inland away from coast/river hexes or without allied escort; tied to **Medea** / *Argo* oath-break Hubris risk.
- **Art Direction:** Young Greek Bronze-Age captain, golden-trimmed **Iolcus bronze cuirass**, weathered **sea-blue & crimson chlamys cloak**, **Argonaut bronze sword/xiphos**, **leather Greek sandals**, single **golden ram-fleece shoulder mantle**, lean `~7.5`-head proportions matching `PERSEUS` / `LYSANDER` / `ACHILLES`.


## Phase C disposition (2027-01-01)

Use existing identities for Plato (`ZALDRON`), Hierocles (`UNIT_ARCH_MAGE`), Hypatia (`MUSE_URANIA`/`AERIE`), Aristotle (`REYWIND`/`MALLEUS`), Orpheus (artifact/Muse), and Odysseus (`SPYDER`/`MARCUS`). Socrates remains an event or decree rather than a unit. Defer Cercopes until a distinct pilfer action is established. Defer the separate Flying Citadel unit swap until a cargo-safe engine operation exists. These are planned aliases and dispositions, not claims that all player-facing names already changed.

## Queued Creature: **Cercopes** (`UNIT_CERCOPES` — Twin Tricksters)

- **Status:** Design captured `2027-01-01` (ready to wire after `145c6b31` finishes current batch).
- **Sphere / Culture:** `Chaos` (or `Nature ∩ Chaos` R1 trickster/scout).
- **Target Stats:** `ATK 8 / DEF 10 / FP 1 / ARM 0 / HP 18 / MOV 3 / Vis 3` (`CantBuild` summon/wild encounter).
- **Lore Hook:** Mischievous twin trickster spirits of classical Greek folklore who stole from **Heracles** before being caught hanging upside-down from his shoulder pole (*"beware the Black-Bottomed One"*).
- **Art Direction:** Pair of wiry, grinning Bronze-Age Aegean twin trickster spirits (satyr/monkey-nimble stance, ragged leather tunics, bronze trinkets/daggers, mischievous eyes, pure `#000000`, locked MoM painterly style).


## Queued Hero: **Icarus** (`UNIT_HERO_ICARUS` — Winged Scout of Crete)

- **Status:** Design captured `2027-01-01` (ready to wire after `145c6b31` finishes current batch).
- **Sphere / Culture:** `Sorcery` (or `Nature ∩ Sorcery` airborne scout; Minoan/Crete heritage via **Daedalus**).
- **Target Stats (matching `v11.3.0` Hero HP bands):** `ATK 28 / DEF 26 / RNG 0 / FP 2 / ARM 0 / HP 34 / MOV 4 / Vis 4` (**Air**, fast recon specialist — fragile in melee).
- **Signature Verb — *Wax & Feathers (Hubris)*:** Long-range airborne vision (`Vis 4`, `MOV 4`) crossing mountains and straits. **Cost:** flying too aggressively during high solar/daylight turns (**`MomAbyssNightActive == 0`**, or repeating max-move flights without resting) risks **wing-melt chip damage** and raises **Hubris**!
- **Deterministic Counter / Cost:** Fragile (`HP 34`, `ARM 0`), hard-countered by ranged archers/flyers and daylight overextension; safe during `MomAbyssNightActive == 1` or when resting inside friendly city borders.
- **Art Direction:** Lean athletic young Greek youth of Crete, billowing **feathered wings bound with honey-amber beeswax & leather straps** across bare shoulders, simple ivory **Minoan linen chiton**, bronze bracers, leather sandals, pure `#000000`, `~7.5`-head painterly style matching `PERSEUS` / `LYSANDER` / `ACHILLES`.


## Queued Tier-3 Alexandria Arch-Mages (`Sorcery`)

- **Status:** Design captured `2027-01-01`.
- **`Hypatia of Alexandria`** (`UNIT_HERO_HYPATIA`): Classical Neoplatonist mathematician, astronomer, and `Sorcery` Arch-Mage (`ATK 24 / DEF 40 / RNG 2 / FP 2 / ARM 1 / HP 36 / MOV 2 / Vis 3`). Bonus to research/divination & astrolabe wards; fragile in melee, symbolic martyr against zealot mobs.
- **`Heracles / Hierocles of Alexandria`** (`UNIT_HERO_HIEROCLES`): Late-antique Alexandrian Neoplatonist & Tarot-dialectic Arch-Mage (echoes the *Hierocles* Omen-Pool dialectic already anchored in `AGENTS.md`; `ATK 24 / DEF 42 / RNG 2 / FP 2 / ARM 1 / HP 36 / MOV 2 / Vis 2`). Interacts with **Abyssal Omen Pool** / `Mnemosyne` foresight.
- **Note on `Gunther the Barbarian`:** Currently shared as alias by `UNIT_HERO_HERACLES`; either relabel `Gunther` → **`Ajax`** / **`Diomedes`** (keeping `Heracles` unique) or **`Hercules`** if kept distinct.
- **Athenian Academy Trio (Tier-3 `Sorcery` / `Life` Arch-Mages):**
  - **`Socrates`** (`UNIT_HERO_SOCRATES`): *Elenchus* — strips rival `Pretext` / raises `Arete` checks inside allied territory (`ATK 14 / DEF 32 / HP 32 / MOV 2 / Vis 2`). **Cost:** outspoken gadfly risks unrest/hemlock trial if `Arete == 0`.
  - **`Platon the Philosopher`** (`UNIT_HERO_PLATO`): *Academy / Forms* — boosts **Tarot** Passive Ensemble resonance & `Mnemosyne` foresight near the capital (`ATK 18 / DEF 38 / RNG 1 / HP 36 / MOV 2 / Vis 2`). **Cost:** civic bonus weakens when pulled far from the capital.
  - **`Aristotle`** (`UNIT_HERO_ARISTOTLE`): *Lyceum / Empiricism* — boosts natural-resource/building discovery & **Milesian Physics** craft output; pairs with `Heracles`/military tutoring (`ATK 20 / DEF 38 / RNG 1 / HP 36 / MOV 2 / Vis 3`). **Cost:** zero mysticism/mana spike bonus vs. pure casters.
- **`Alexander the Great`** (`UNIT_HERO_ALEXANDER`): `Chaos ∩ Life` conquering commander (tutored by **`Aristotle`**, echoing **Achilles**; `ATK 52 / DEF 46 / RNG 0 / FP 2 / ARM 2 / HP 50 / MOV 3 / Vis 3`). **Verb — *Gordian Thrust*:** shock/mobility momentum when pushing past `Distance >= 12` from capital (`Kleos` multiplier). **Cost:** severe `Nostos` / overextension unrest & succession strain after sustained conquest without returning home or pausing.


## Queued Classical Greek Infantry Duo (`Athenian Hoplite` & `Spartan Phalanx`)

- **Status:** Design captured `2027-01-01` (ready to wire after `145c6b31` finishes current batch).
- **`UNIT_HOPLITE` (`Athenian Hoplite`):** Civic citizen-soldier (`Sorcery` / shared early-classical advance). Balanced `ATK 18 / DEF 24 / FP 1 / ARM 1 / HP 26 / MOV 2`. Linothorax cuirass, Attic/Corinthian bronze helm, **painted owl/olive-branch bronze aspis**, *dory* spear & *xiphos*.
- **`UNIT_SPARTAN_PHALANX` (`Spartan Phalanx`):** Elite Doric shield-wall (`Life` / `ADVANCE_WARRIOR_CODE`+`TACTICS`). Heavy `ATK 20 / DEF 34 / FP 1 / ARM 2 / HP 34 / MOV 1` — interlocked crimson **lambda (`Λ`) bronze aspis shield wall**, **chokepoint/defense bonus**, pairs cleanly with **`Leonidas`** (*Thermopylae*).


## Queued Abyss Invasion Combined-Arms Ladder & `Floating Island → Flying Citadel` Upgrade

- **Status:** Design captured `2027-01-01` (`v11.4.0` military & siege milestone).
- **Heavy Classical/Hellenistic Infantry Progression:**
  - `Hoplite` *(Athenian civic frontline)* → `Spartan Phalanx` *(lambda shield wall)* → **`Phalangite`** (`UNIT_PHALANGITE`, Macedonian long-*sarissa* pike block) → **`Legion`** (`UNIT_LEGION`, late-stage armored Abyss expeditionary cohort with entrench/siege utility).
- **Siege Support:** `Catapult` + **`Ballista`** (`UNIT_BALLISTA`, precision torsion artillery strong vs. heavy monsters, wardens, and fortified approaches).
- **Two-Stage `Floating Island → Flying Citadel` Upgrade:**
  - **Stage 1:** Summon `UNIT_FLOATING_ISLAND` (Sorcery R3 airborne transport platform).
  - **Stage 2:** Build a dedicated city improvement (**`IMPROVE_CITADEL_FOUNDRY`** / *Sky-Citadel Works*, parallel to *City Walls* for airborne rock). Moving a `Floating Island` to a city holding that building promotes it into a fortified **`UNIT_FLYING_CITADEL`** (armored bombardment carrier — the flagship for crossing the volcanic Abyss caldera ring!).


## Queued Sub-Faction Flavor: **Troy (`Wilusa / Ilion`)** — Late Bronze Age Anatolia

- **Status:** Design captured `2027-01-01`.
- **Sphere Placement:** **Sorcery (Ionian-Anatolian geography)** — Troy sits directly on the northwest Anatolian/Hellespont coast, while sharing **Doric (`Life`) honor/defense cousin resonance** (*high-`Arete` city-wall defense*, **Hector**, **Aeneas**).
- **Era & Gear (Late Bronze Age, ~13th–12th c. BCE — *500 years before Classical hoplites!*):**
  - Chariot-supported bronze infantry blending **Anatolian (Hittite)** and **Aegean (Mycenaean)** gear: **scaled bronze corselet**, **figure-8 / tower oxhide shield**, **crested Mycenaean boar-tusk or bronze helm**, **bronze-tipped thrusting spears & khopesh/sickle blades**, and **two-horse Anatolian war chariots** carrying driver + archer/lancer.
- **Candidate Unit:** **`Trojan Chariot`** (`UNIT_TROJAN_CHARIOT`, Bronze Age mobile shock/archer chariot, pairing cleanly alongside **`Hector`**).


## Queued Specialist Tier: **Pre-Socratic / Milesian & Diviner Advisors** (Non-Combat / Decree Tier)

- **Status:** Design captured `2027-01-01` (keeps the 5-hero war cap crisp — implement as **2nd/3rd-order Advisors / Oracle Patrons / Cult Lenses** rather than extra combat bodies!).
- **`Apollonius of Tyana`:** Already live as relabel of **`UNIT_HERO_MALLEUS_THE_MAGICIAN`**.
- **Milesian Physics Trio** *(already anchored in `AGENTS.md`)*:
  - **`Thales of Miletus`** (*all is water*): coastal/harbor/river yield & `Sea-Curse` / eclipse prediction.
  - **`Heraclitus of Ephesus`** (*panta rhei / fire*): flux, `Noosphere` `Enantiodromia`, and `Two Strifes` timing.
  - **`Anaximander`** *(over `Anaximenes` for cartography & *apeiron* cosmology; `Anaximenes` = optional *pneuma* / `Aetherial` resonance)*.
- **`Parmenides of Elea`** (*unchanging Being*): `Mnemosyne` / stability anchor resisting blight & chaos flux.
- **`Pausanias`** (*geographer & diviner*): Delphi / Panhellenic sanctuary bonus & ruin/dungeon discovery.

- **3-Layer Philosophy → Magic Projection** *(the prism model — not strictly tied to separate Age bands)*:
  1. **Milesian / Pre-Socratic (*Primal / Wild — The Prism / Principle Substrate*):** *Thales, Anaximander, Anaximenes, Heraclitus, Parmenides* — raw elemental specialist magic with **wild-magic variance** (analogous to an *AD&D 2e* elementalist/wild-mage vs. an engineered theurgist): foundational world-laws (water, *apeiron*/stars, *pneuma*/aether, flux/`Enantiodromia`, Being/`Stasis`).
  2. **Athenian Classical (*Measured — Analyzing the Projections*):** *Socrates, Plato, Aristotle* — crowds knowledge work in the center (busy measuring the spectrum; **biggest expansion into *Divination***): civic law, dialectic, taxonomy, Tarot resonance, empirical crafting, `Pretext`/`Arete` checks, and *telos*. *(**Archimedes** sits right on the **Measured → Engineered cusp**.)*
  3. **Middle / Neoplatonic (*Engineered — Reified Magic / Causal Telos*):** *Apollonius of Tyana, Hypatia, Hierocles of Alexandria, Dionysius, Plethon of Mystra* — precision **engineered** *theurgy* (**spinoff of *Divination***), reverse-engineering Aristotle's *telos* into a **causal telos** by manipulating the **inputs entering the prism** (e.g., not merely summoning "the dead," but summoning/beseeching a **specific named soul**; Omen-Pool dialectic; Abyss/Planar rituals).
  - **Core Balance Trade-off:** **Raw unbridled blast radius & potential power** (*Milesian / Primal*, e.g., *Fireball*) ↔ **hyper-specific targeted precision & control** (*Neoplatonic / Engineered*, e.g., *Flaming Sword*). Neither strictly dominates the other.


## Converged 3-Layer Prism Magic Contract (`Astra 6691e8ba` + `Opus 54ce2434`, `2027-01-01`)

- **Status:** Design converged & queued for **`v11.4.0` Magic Overlay** (0 new DB records, 0 `UnitUserFlag` bits — all `32/32` occupied!).
- **State (`mom_prism.slc`, flat `int_t[8]` only):**
  - `MomPrismMode[8]`: `0 = Primal` (*Milesian / Wild*), `1 = Measured` (*Athenian / Divination*), `2 = Engineered` (*Neoplatonic / Theurgy*).
  - `MomDivined[8]` (`0..2` charges): **fueled by `Delphi`, `Arcane Sight`, `Chrono Ward`, and `Measured` casts**; **spent by `Engineered` / *Theurgy*** (hard-blocked by `MomOracleSilence != 0`), making *Theurgy* a true mechanical spinoff of *Divination*.
- **Triangle Trade-Off (neither strictly dominates):**
  - **`Primal`:** `-25%` cost, splashes up to `3` enemies (`50..150%` wild roll), cross-sphere wild summon drift, small clamped recoil (`>= 2 HP`).
  - **`Measured`:** `100%` deterministic, `0%` recoil, generates **`+1 MomDivined[p]`** + `+1 SP` echo.
  - **`Engineered`:** Spends **`1 MomDivined[p]`** + `+25%` cost → single-target `1.5×` pierce (ignores Resist Magic flag `29`), exact pick + `SetVeteran`, flip 1 Reversed Tarot card Upright, zero mana forfeit on `BOUND` casts, and **Named-Soul Beseeching** (`MomHeroOwner`/`MomHeroSeen` + `MomOmenPool`).
- **UI (`MomSpellsCategoryHub`, `5/5` arms, `CLOSE` first):** Replace the 3 fake category redirects with `[Close]`, `[Summon]`, `[Primal]`, `[Measured / Divination]`, `[Engineered / Theurgy]`.
- **Live Bugs Caught by Both Auditors (Fix Alongside):** `Fireball (#121)`/`Lightning Bolt (#125)` `10` vs `20`/`30` text drift; `Call the Void (#131)` `killCount` loop collision; `pi < 6` on 8 Very-Rare mana-drain spells; `mom_ai_magic.slc` `p <= 5` cap + retiring legacy `MomSpellAICast`; wiring dead `MomTarotBurstRev[p]`; `4` non-Sorcery hubs skipping `*_COMMON_A1`; `BOUND` mana forfeiture on `MomNoRequiredUnit`.

### Spell: *Anamnesis* — Soul-Fusion Ritual (Trill / Raistlin & Fistandantilus, 2027-01-01)
- **Locked until all 3 precursor steps are completed** (steps listed explicitly in the spell's description/tooltip; **100% AI parity** — AI civs know how to fulfill the 3-step objective too).
- **Target requirement:** Must bind a **prior dead hero** (from `MomHeroOwner` / `MomHeroSeen` / `OmenPool`), never an arbitrary unit.
- **3-Step Self-Rewarding Precursor Chain (`0` new DB records, `0` `UnitUserFlag` bits):**
  - *AI-design principle:* Every step grants an **intrinsically valuable buff on its own**, so AIs climb the chain naturally without needing multi-step lookahead planning.
  1. ***Esoteric Knowledge* — Contact Neutral `DAIMON` (general buff):** *Summoning* a `DAIMON` stays `Chaos`-exclusive (or supplied by Chaos), while **contacting** one is fair game for **all civs**. Reward by itself: general knowledge/research/mana bonus.
  2. ***Speak with Dead* — Shade Seance (targeted buff):** Directly castable by **`Chaos` & `Death`/Necromancy**; other civs can obtain it via **found Scrolls, Wands, or Potions** in towers/ruins (**NOT Rings — Rings must be forged!**). Reward by itself: targeted knowledge buff (e.g., unlocks a random next adjacent available technology). Reuses **`mom_prism.slc` Mode 2 (`Engineered / Theurgy`)**.
  3. **Gaia *Transmigration* (`Life` / `Nature` sphere — also findable as a Scroll):** Reward by itself: restores/fortifies a living unit while opening the soul-fusion vessel.
- **Final Unlock — *Anamnesis* (All Civs, One-Time Charge, Once per Hero):**
  - Available to **every civ**, **only** after all 3 steps are complete (otherwise hidden/locked).
  - **One-time charge:** casting consumes the ritual state — repeat all 3 steps to cast again.
  - **Once per hero:** no hero can receive *Anamnesis* twice (tracked in the widened `[64]` flat hero ledger — zero `UnitUserFlag` bits).
  - Pick a **prior dead hero** to fuse into a living **existing hero**.
- **Exact Stat Trade-off (Raistlin Deal — higher ceiling, real cost):**
  - **`+25%` delta** on the dead hero's strength/primary stats (via `ModifyUnitStat` + `SetVeteran`), raising the host's upper ceiling above normal limits.
  - **`-12.5%` penalty** on a **single unrelated / lowest stat** of the host (the Raistlin sacrifice — aggregate net gain stays positive, never free).
- **Synergy Bonus — 2nd Spell Slot (New 4th Hero Tier):**
  - The interplay of the two fused souls unlocks a **thematically appropriate bonus spell** (Raistlin's "seeing decay in real time" — separate from artifacts).
  - Granted **in addition to** any spell the hero already knows → **up to `2` spell slots per hero, each usable once per encounter**, effectively creating a **Tier 4 hero class** above the existing 3 levels.
  - Tracked via flat `int_t` arrays — zero DB bloat.

### Evolving Philosopher Wonders ("Altar of World Relics") & 5-Leader Pantheon (2027-01-01)
- **Locked 5-Sphere Leader Pantheon (`civ_str.txt`):** **Life** = `Sophia` · **Nature** = `Europa` (Phoenician Elven Maenad, mother of Minos) · **Sorcery** = `Proclus` · **Death** = `Minos` (spared in Thera fall by pact with Hades) · **Chaos** = `Hephaestus` (cast-out smith-god of Etna's volcanic forges; `Empedocles` woven into Evolving Wonders/heroes; **`Boon of Typhon`** queued as a high-risk Chaos spell bargaining with the dragon under Etna — massive storm/volcanic power at a recoil/Abyss-pressure cost; **`Gift of Prometheus`** queued as sister stolen-fire bargain — instant adjacent advance / science+forge burst at the price of a **living hero being abducted to the Abyss** echoing Persephone/Hades, driving the **structural `Nature` vs. `Death` mythic enmity**). Keeps `Plethon` clean for Age 6–7 wormhole arc, and keeps `Heracles`/`Achilles`/`Leonidas`/`Jason`/`Alexander`/`Icarus`/`Artemis` unique on the map.
- **Zero-Bloat CYOA Pattern (reuses `WONDER_ORACLE` Wooden Walls vs. Cross the Halys; `0` new DB records, `0` `UnitUserFlag` bits, `100%` AI parity):**
  - **Patron Choice at Build (`int_t[8]`):** Dedicate a key Wonder / Academy to a philosopher's doctrine (*whose ideas get promoted at the Altar of World Relics*):
    - **Primal / Milesian:** `Thales` (water-mana & wild flux), `Heraclitus` (panta rhei combat momentum), `Anaximander` (cosmology/void sight)
    - **Measured / Classical:** `Socrates` (Elenchus vs. Hemlock / Arete clarity), `Plato` (Forms / ideal city bonus), `Aristotle` (taxonomy / Divination & tech)
    - **Engineered / Late Antique:** `Plotinus` (The One / mana efficiency), `Iamblichus` (ritual Theurgy charges), `Hypatia` (archive/relic synergy), `Posidonius` (World-Soul / sea & astral resonance)
  - **Branching Crisis Milestones:** Every 1–2 Ages, fire a 2-choice dilemma that **mutates the Wonder's live passive empire buff** — expressing actual philosophy at empire scale instead of turning philosophers into robed spearmen.
  - **Closed Evolving Feedback Loop (not static buffs):**
    1. *Doctrine → Action:* Each patron tracks real empire deeds (e.g., `Thales`/Primal = wild casts + coasts; `Aristotle`/Measured = Divination charges + techs; `Plotinus`/`Iamblichus`/Engineered = Theurgy casts + relics; `Socrates` = `Arete` + kept oaths).
    2. *Action → Maturity:* Crossing deed thresholds (`1 → 3 → 6`) evolves the live passive bonus and opens a CYOA fork (*stay pure* vs. *synthesize into the next Prism layer* vs. *compromise for power at an `Arete` cost*).
    3. *Excess → Cosmic Foil:* Pushing a doctrine too far triggers backlash (`Socrates` → Hemlock check at `Arete == 0`; `Primal` → recoil / Abyss pressure; `Engineered` → Oracle Silence lock), feeding directly back into `MomPrismMode[8]`, `MomDivined[8]`, `MomArete[8]`, and the Abyssal Omen Pool.
- **Wonder Concept — *Pandora's Box* (`Antikythera / Lament Configuration` Cube, 2027-01-01):**
  - **Visual:** Weathered bronze mechanical **Antikythera-geared puzzle cube** (echoing *Hellraiser*'s Lament Configuration) glowing faintly amber through geometric seams — pure Chaos / late-bronze dread.
  - **Mechanics (Damage + Harnessed Knowledge + *Elpis*/Hope):** Completing it spills **collateral dread across every civ** (reversed cards into `MomOmenPool[78]` + Abyss pressure/damage pulse) **while granting the builder harnessed forbidden knowledge** (science/mana burst + Primal/Engineered synthesis upside). Leaves **Hope (*Elpis*)** at the bottom as a last-stand grace floor when `MomArete == 0`.
- **Reversible Setbacks, *Gordian Knot* & Red-Box Age Adventure Engine (2027-01-01):**
  - **No permanent mythic loss (1-Age minimum setback):** Abducted/torn/bound heroes (*Dionysus torn asunder*, *Prometheus* chained, *Atlas* bearing the sky) are held in flat `MomHeroLostUntilAge[64]` for **at least 1 Age** — always recoverable in a later Age. Immortal/bound heroes **cannot** be consumed by `Anamnesis` while merely bound/missing (only truly dead mortal/fallen heroes qualify).
  - **Wonder Concept — *Gordian Knot*:** Patience/Measured unlock (`+1 Divined`, `+1 Arete`) vs. **`Alexander` cuts the knot** (instant war/advance/momentum spike at a Hubris/`Arete` cost).
  - **SLIC Red-Box Age Adventure Generator (`DD_Basic_Dungeon_Generation_Crystallized.md`):** Once per Age, roll 1 bounded scenario template (`1d10`: *Exploring the Unknown, Chaotic Outpost, Recovering Ruins, Ancient Evil, Lost Shrine, Quest, Escape, Rescue Prisoners, Magic Portal, Lost Race*) via `MomDeriveSeed`, **cast eligible live actors/cities/relics dynamically** into its slots, and resolve rooms/beats with the **Two-Roll Stocking table** (`d6` Content: `1–2` Monster, `3` Trap, `4` Special, `5–6` Empty × `d6` Treasure: `50%/33%/17%`). Bounded, replayable, pure `int_t`, 100% AI parity.
  - **2-Tier Campaign ↔ Adventure Architecture (`7` Ages, Zero Spaghetti):**
    - *Outer Layer (Campaign Level):* Across **7 Ages**, each Age holds **up to `3` macro paths** (including **Inaction as its own recorded branch**) and **`3–5` serial chokepoints**. Choices (e.g., *Alcibiades/Helen scandal*, *Delphi seizure*, *Crossing the Halys*, *Stolen Fire*) collapse into compact compounding **campaign-state tags** (`int_t` bitmask — zero exponential tree bloat) that carry narrative/geopolitical ripples into later Ages.
    - *Inner Layer (Adventure Level):* Those outer tags **filter which Red-Box `1d10` scenarios & live actors are eligible** during that Age — coherent macro history driving varied micro adventures every campaign.
- **Additional Theurgy Source Reference (Inspiration Only — Never Copied Into Mod):** `https://theourgia.org/wordpress/catechism/` (added 2027-01-01 for future `v11.6.0` magic/theurgy inspiration).
- **Greek Myth Reference Index (Inspiration Only — Never Copied Into Mod):**
  - *Bestiaries / Raw Lore:* Theoi Bestiary (`https://www.theoi.com/greek-mythology/bestiary.html`), Theoi Fantastic Creatures (`https://www.theoi.com/greek-mythology/fantastic-creatures.html`), Apollodorus *Bibliotheca* (`https://topostext.org/work/150`), *Library Epitome* (`https://topostext.org/work/837`).
  - *Public Domain Texts:* Bulfinch (`https://standardebooks.org/ebooks/thomas-bulfinch/bulfinchs-mythology`), Padraic Colum *Golden Fleece* (`https://www.gutenberg.org/ebooks/37881`), Charles Kingsley *The Heroes* (`https://www.gutenberg.org/ebooks/677`).
  - *Michael Gibson Visual Ref:* Internet Archive (`https://archive.org/details/godsmenmonstersf00gibs`).

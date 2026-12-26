# Masters of Magic (CTP2) — Quickstart & Player's Guide

Welcome to **Masters of Magic (`MoMJR`)** for **Call to Power 2: Apolyton Edition**. This guide walks you through installing `mom.zip`, orienting yourself in the UI, and surviving a full Age 1–5+ campaign.

---

## 0. Installation & Engine Base
- **Apolyton Edition Build:** Built on **Call to Power 2: Apolyton Edition (`civctp2` `test/integrated-7e22871bc-redux-hires`)** with `USE_FORMAT_67` save compatibility, Dual Maps (`MAP_PLANES 2`), and SLIC combat/gating hooks (`mod_UnitAttack`, `mod_UnitRangedAttack`, `mod_UnitDefense`, `mod_CanCityBuild*`).
- **How to Unpack `mom.zip`:**
  1. Download **`mom.zip`** from the repository root (`main` branch).
  2. Extract it directly into your Call to Power 2 `Scenarios\` folder (e.g. `H:\Program Files(x86)\Activision\Call To Power 2\Scenarios\`), so the files land at `Scenarios\mom\packlist.txt` and `Scenarios\mom\scen0000\...`.
  3. Launch `ctp2.exe` → **New Game** → **Scenario** → select **Masters of Magic** (`mom`).

---

## 0.5. UI Orientation — Where Everything Lives
![Magic Status Hub UI](docs/img/magic_status_v8.png)

- **Spellbook (`j` key or bottom-left radial Spellbook button):** Opens **MAGIC STATUS**, showing your Mana pool (`0/200`), Net Mana/turn, unlocked Rung (`1/5`), Spell Rarity, and forged Artifacts (`Rings`, `Wands`, `Scrolls`, `Potions`), plus buttons to **Summon Creature**, **Cast a Working**, open **Relics & Items**, or play **Fate Cards**.
- **Dual Maps (`v` key):** Toggles between **Arcanus** (overworld) and **Myrror / The Abyss** (`MAP_PLANES 2`).
- **City Build Queue:** Click any city (or use the **City** tab on the bottom-right shortcut pad) to open the Build Manager. Specialist units (`Paladins`, `Crystal Golem`, `Iron Golem`, `Dwarf Runesmith`) and guild buildings (`Agora`, `Power Forge`, `Mechanicians' Guild`, `Beacon of Wisdom`) appear automatically once their **NeedsCityGood** resource is mined locally or imported via caravan trade routes.
- **Great Library:** Press **F2** (or click the open-book Great Library icon in the radial menu) to inspect unit stats, spell descriptions, and `[Resource Gate: ...]` requirements.

![Spellbook Cast a Working Rarity Picker](docs/img/spellbook_casting_v8.png)

---

## 1. The Spellbook (`j` key or Spellbook Button)
Press **`j`** (or click the Spellbook button on the HUD) to open **MAGIC STATUS**:
- **Mana Pool:** Stores up to **`200` Mana** (`base + population + foci/buildings - summon upkeep`).
- **Summon Creature:** Spend mana to summon creatures from your sphere's unlocked **Rung (`1–5`)**. Higher rungs unlock stronger creatures as you research your sphere's magic advances.
- **Cast a Working:** Cast global/city/unit enchantments unlocked by your magic advances.
- **Relics & Items (`Artifacts` / `Items`):** Manage **Artifacts** (discovered **Lamps** + 5 Wonder-forged combinatorial **Highlander Rings** via the Ring Codex, with `+1/+2/+3` stats, multi-Age decay, 10 Venn-diagram overlaps, and 5-Ring Limited Wish / Dark Queen Shatter) and city-crafted **Items** (`6` universal **Potions**, `25` Sphere **Scrolls**, `15` Sphere **Wands**).
- **Major Arcana Tarot Deck (`5`-Card Hand):** Open **Fate Cards** from the **`j`** Spellbook (`2` pages: Slots `1–3` and `4–5` + **Inspect**) to hold up to **`5` illustrated Tarot cards** (`The Star`, `The Moon`, `The Hierophant`, `The Emperor`, `The Empress`, `The Magician`, `The Hermit`, `The Chariot`, `Justice`, `Wheel of Fortune`). Draw cards from Dungeons, Baddie Towers, Fame Milestones (`10/20/30`), and Age Transitions; held cards also trigger automatic **Astrology Reactions** on matching World Omens!
- **Dark Queen Overlord Threat Deck & 3-Choice Dungeon Encounters:** As **Abyss Pressure** crosses `15, 30, 45...`, the Dark Queen plays illustrated Overlord cards (*Wandering Monster*, *Shadow Ambush*, *Mana Drain*)—counterable by **The Hierophant** ward. Entering an Underdark Dungeon pops a **3-Choice Encounter Card** (*Breach & Fight*, *Search for Treasure* with `Expedition Torches`, or *Scout & Bypass*), and clearing Dungeons or Baddie Towers drains `-10` Overlord Threat.

---

## 2. Hero Rings — The Five-Ring Limit ("Five Fingers of the Conduit")
- **Wonder-Forged Highlander Artifact Rings (`5` total):** Rather than city-built charges, each of the **5 unique Sphere Artifact Rings** is forged when its iconic sphere Wonder is completed. Inspect forged Rings in the **Ring Codex** under **`'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings`**.
- **Combinatorial Power & Cascades:** Each Ring rolls a budgeted tuple (`+1/+2/+3` Stat Archetype + Sphere Prefix + non-duplicating Mythic Suffix). Holding multiple Rings triggers **10 two-color Venn-diagram overlap cascades**, **Triad Resonance** (`>= 3` Rings: decay immunity + `+10` Mana/turn), and **5-Ring Limited Wish / Dark Queen Shatter**.
- **Highlander Conquest:** Defeating an enemy stack that carries a Ring transfers that Ring to the victor — allowing you to stack rival spheres' buffs onto your own Heroes.
- **Why Heroes Are Capped at 5 Rings:**
  > *A mortal hand bears five fingers, and an arcane ring must sit directly on skin and bone to channel its enchantment. A hero can stack up to **five** rings—one per finger on the casting hand—after which a sixth ring finds no seat and its rival aura shatters against the five already bound.*

---

## 3. Tar Pits (`SWAMP`) & Pitch Resource Gating
- **Tar Pits (`TERRAIN_SWAMP`):** Dark bubbling tar and pitch pools replace generic swamps on Arcanus.
- **Pitch (`Tar Pits` & Border Seepage):** Desert is rare (`3%`), and **Pitch** (`TERRAIN_SWAMP_GOOD_ONE`) spawns along **Grassland/Desert/Swamp borders** via elemental adjacency rather than across open deserts. A city must have **Tar Pits (`TERRAIN_SWAMP`) within a 2-tile radius** OR be collecting **Pitch** (`TERRAIN_SWAMP_GOOD_ONE`) to outfit:
  - **Expedition Torches** (`UNIT_POTION_TORCH`) — consumed on dungeon entry (`+50%` delve Gold, `+15` Mana, `50%` encounter bypass) or Baddie Tower approach (`15` HP opening damage to guards, `+25%` loot), and grants `+1` Attack on Dead/Abyss terrain during **28 Days of Night**.
  - **Infernal Devices** (`UNIT_INFERNAL_DEVICE`, Chaos)
- **Fame, Combined-Arms Morale & Fate Shields:** Clearing Dungeons (`+2` Fame), Baddie Towers (`+3` Fame), and capturing cities builds **Fame**—unlocking `+50` Gold, `+15` Mana, and a free Fate Card at `10/20/30` Fame plus `+1/+1` combat mastery at `20+` Fame. Stacks with `3+` distinct unit types gain `+1` Combined-Arms Morale Attack, while **Star of Fortune** / **Good Moon** Fate Cards shield against Bank Runs and clear Night cycles.
- **Elemental Adjacency Resource System:** Non-Abyss strategic goods are enriched (`RICHNESS 68`) and seeded by adjacent terrain influence—**Mana Crystals** on Hills bordering Mountains & Forests, **Mithril** on Brown Hills bordering Mountains, **Wizard's Leaf** in Forests bordering Grassland, and **Nightshade** in Swamps bordering Dead/Abyssal terrain.

---

## 4. Tactical Magic Items
- **6 Universal Potions (`'j'` -> `Relics & Items` -> `Items` -> `Potions`):** Color-coded consumables crafted with upfront Mana costs: **`Healing`**, **`Iron Skin`**, **`Mana Surge`**, **`Acid`**, **`Speed`**, and **`Strength`** (capped at `5`).
- **15 Sphere Wands (`3`/Sphere):** Hold up to `n` charges of a ranged combat spell, usable by wizards and spellcasting heroes; recharging in a city adds charges to the existing wand (capped at `2`).
- **25 Sphere Scrolls (`5`/Sphere):** Single-use combat spell vessels that vanish after firing unless saved by a Ring effect (capped at `5`).

---

## 5. Dual Planes (`v` key) & The Abyss
- Press **`v`** to toggle between **Arcanus** (overworld) and **Myrror / The Abyss** (`MAP_PLANES 2`).
- **Planar Portals** link both planes; crossing consumes remaining movement for the turn.
- **Baddie Towers & Abyss Stages:** Clearing guarded Baddie Towers yields Gold and Mana rewards. As the Abyss progresses through Stages `1 -> 3`, Portal Wardens and the **Dark Queen** awaken.

---

## 6. Asymmetrical Wizard Spheres
- **Life, Nature, Sorcery, Chaos:** Each has access to its primary sphere plus compatible secondary schools (`3` schools total, `18` sphere advances).
- **Death:** Locked to **Death + Chaos** (`2` schools, `12` advances) with a **Death Pact**:
  - **Transylvanian Pact:** While the pact is active, superstitious nomadic Barbarian armies (without Werewolves) have a **25% chance to stand down at each eligible attack or battle check**. If both checks occur independently during the same attack, the combined chance is approximately **44%**. City capture remains possible. Slaying a Barbarian harvests **`+15` Mana** (*Sacrificial Tribute*, subject to the Mana cap) but triggers **"Bad Juju"**, breaking the pact for **`25` turns** (**permanently after `3` sacrifices**). The **Dark Queen** remains non-hostile.
  - Temporary **Vampire** (`6` turns) and **Death Knight** (`5` turns) summons defect to Barbarians when their pact expires.
  - Undead units regenerate in cities/territory and earn Veteran promotions.

---

## 7. Strategic Forging, Trade Gating & Resource Cycles
> *"Steel wins a skirmish, but Mithril and Adamantium decide which wizard's banner still flies when the Age turns."*

- **Caravan Trade & Resource Gating (`NeedsCityGood`):** Elite units and advanced guild halls require strategic goods either mined locally or imported via caravan trade routes:
  - **Mithril (`Brown Hills`):** Unlocks **Paladins**, **Crystal Golems**, and the **Power Forge** (`IMPROVE_XPOWER_PLANT`), granting **+2 Defense** to your armies and **Veteran** forging on creation.
  - **Adamantium (`Mountains`):** Unlocks **Iron Golems**, **Dwarf Runesmiths**, **Dark Dwarf Runesmiths**, and the **Mechanicians' Guild**, granting **+2 Attack, +1 Defense**, and **Veteran** forging.
  - **Iron Ore (`Brown Mountains`):** Grants **+1 Attack** across your armies.
  - **Mana Crystal (`Hills`):** Unlocks the **Beacon of Wisdom** (`+Mana`).
  - **Wizard's Leaf (`Forest`):** Grants **+2 HP** passive regeneration per turn to wounded mortal units.
  - **Nightshade (`Swamp`):** Grants **+2 Attack** to **Death** and **Chaos** forces.
  - **Alchemical Pitch (`Desert` / `Tundra` / `Tar Pits`):** Grants **+2 Ranged Attack** to siege and ranged units, and unlocks **Expedition Torches** and **Infernal Devices**.
- **Mine Exhaustion & Vein Discovery (`Age 2+`):** Worked mines carry a small per-turn chance to **exhaust** a depleted vein—or **uncover** a brand-new strategic deposit beneath the stone.

---

## 8. The Agora, Fiat Debt & Bank Runs
> *"When coin gives way to parchment promises, workshops roar—until the crowd demands their gold back."*

- **The Agora (`Merchant's Guild`):** Requires **Gold** in your empire and either **Mines within 2 tiles** or local Gold collection.
- **Fiat Currency & Debt Stimulus:** Once you research **Economics** (`ADVANCE_ECOGNOMICS`) with Gold and an Agora, your empire enters a renaissance credit boom (**+25 Gold/turn** per Agora)—carrying a **3% per-turn risk** of a **Tulip Crash / Bank Run** (`-60 Gold`).

---

## 9. "28 Days of Night" & Dead-Land Survival
> *"In the Third Age, the Abyssal sun begins to gutter. By the Fifth, night is eternal—and only caravans of soil, coal, and lumber keep the rim alive."*

- **Abyssal Day/Night Cycle:**
  - **Ages 1–2:** Endless Day.
  - **Age 3:** Alternates every **6 rounds** between Day and Night.
  - **Age 4:** Night lengthens to **8 rounds** out of every 12.
  - **Age 5+:** **Eternal Night** falls over the Abyss.
- **Night Combat Modifiers:** On Dead/Abyss terrain during Night, **Barbarians, Death, and Chaos** gain **+2 Attack / +2 Ranged Attack / +2 Defense**, while **Life, Nature, and Sorcery** suffer **-1 Attack** unless carrying **Alchemical Pitch / Expedition Torches**.
- **Dead-Land Survival (`Soil`, `Coal`, `Lumber`):** Cities settled on Dead/Abyss terrain that collect or import **Soil** (`Tundra`), **Coal** (`Arctic Mountain`), or **Lumber** (`Forest`) receive **+15 Gold/turn** in dead-land agricultural subsidies.
- **Three-Wizard Major Wish (Vesuvius / Domain of Dread):** Once **3+ living wizards** reach **Rung 2+** in **Age 3+**, a rare **Major Wish** cataclysm can erupt—tearing open a **Domain of Dread** (`Dead` terrain) near the borders.

---

## 10. What to Expect in a Full Campaign
1. **Age 1 (Founding & Scouting):** Settle near strategic hills/forests, build Mines, and secure **Iron** or **Wizard's Leaf** early.
2. **Age 2 (Portals & Caravans):** The **Abyssal Obelisk** awakens in the most isolated unexplored region; connect **Mithril / Adamantium / Gold** via trade routes before forging elite units or building an **Agora**.
3. **Age 3–4 (Nightfalls & Cataclysms):** **28 Days of Night** cycles begin; bring **Pitch / Torches** before marching into the Abyss, and watch for **Major Wish** eruptions and **Bank Runs** once Economics is unlocked.
4. **Age 5+ (Eternal Night):** Total war across both planes—sustain Abyssal outposts with **Soil, Coal, and Lumber** caravans while contesting the **Dark Queen** and rival High Wizards.

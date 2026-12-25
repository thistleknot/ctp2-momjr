# Highlander Rings: Combinatorial Wonder-Forged Artifact Rings, Age/Mana Power Decay & Venn-Diagram Cascades

**Status:** CURRENT (2026-12-25). Governing specification for the 5 unique Highlander Rings in `Scenarios/mom`, superseding the old per-Age city-built `UNIT_RING_MIGHT` charge model in `items-and-vessels.md`.
**Classification:** **Artifact Vessels** (`:Vessel:`, `:Borne:` — sibling to the Lamp under `'j'` -> `Relics & Items` -> `Artifacts`, never city-buildable, never abandoned, contestable by conquest).
**Namespace:** `RG-REQ-nn` (requirements), `BR-RG-nn` (business rules), `SUC-RG-nn` (system use cases).

---

## Requirements

| ID | Requirement | Source |
|---|---|---|
| RG-REQ-01 | Exactly **5 unique Artifact Rings** (`1` per Sphere: Life, Nature, Sorcery, Death, Chaos) SHALL be forgeable per campaign via 5 iconic Sphere Wonders (`CreateWonder`). `UNIT_RING_MIGHT` SHALL NOT be city-buildable (`mod_CanCityBuildUnit` returns `0`). | Operator 2026-12-25 |
| RG-REQ-02 | Each Ring's initial `ForgePower` (`1..3`) SHALL scale with the forging player's Age (`GetPlayerAge`) and live Mana store (`MomMagicCur`), rewarding late-Age forging and Mana-banking with stronger baseline `+1/+2/+3` power while allowing early-Wonder rushes for early tempo. | Operator 2026-12-25 |
| RG-REQ-03 | Early-forged Rings SHALL decay in effective stat power across subsequent Ages (`EffectivePower = max(1, ForgePower - max(0, WorldAge - ForgeAge) / 2)`), down to a minimum floor of `1`, unless stabilized by Triad Resonance (`>= 3` Rings). | Operator 2026-12-25 |
| RG-REQ-04 | Rings SHALL NOT burn charges (`10 HP`) or drain `10` Mana per battle; they act as **eternal Artifact Vessels** (`<= +3` hard stat cap per stat) carrying a budgeted combinatorial affix tuple `(StatArchetypeId [+1/+2/+3], SpherePrefixId, MythicSuffixId)` sampled uniquely per game without Mythic duplication. | Operator 2026-12-25 |
| RG-REQ-05 | Holding multiple Rings of distinct Spheres SHALL trigger **Venn-Diagram Color Overlap Cascades** (`MomRingVennMask[p]` bitmask): `10` distinct 2-Color Pair synergies, `3+` Ring Triad Resonance (Decay Immunity + `+10` Mana/turn), and `5`-Ring Highlander Convergence. | Operator 2026-12-25 |
| RG-REQ-06 | Uniting all **5 Rings** (`MomRingVennCount[p] == 5`) SHALL transform the empire's Ring-bearer into a living **Mana Stone** (`+25` Mana/turn + `'j'` **Limited Wish**) and unlock the **Dark Queen Shatter Endgame** victory path in `mom_abyss_queen.slc`. | Operator 2026-12-25 |
| RG-REQ-07 | As **Artifacts**, Rings SHALL be accessed via `'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings` (`MomMsgRingCodex`), allowing players to inspect each forged Ring's rolled Stat (`+1/+2/+3`), Sphere Prefix, Mythic Suffix, Effective Power, and owner, plus trigger `Limited Wish` or `Shatter Dark Queen`. | Operator 2026-12-25 |
| RG-REQ-08 | All Ring state arrays (`MomRingWonderForged[5]`, `MomRingForgeAge[5]`, `MomRingForgeMana[5]`, `MomRingForgePower[5]`, `MomRingEffPower[5]`, `MomRingStatId[5]`, `MomRingPrefixId[5]`, `MomRingSuffixId[5]`, `MomRingVennMask[8]`, `MomRingVennCount[8]`, `MomRingPhoenixCD[8]`, `MomRingWishCD[8]`, `MomRingFateCD[8]`, `MomRingBuffHeroType[16]`, `MomRingBuffOwner[16]`) SHALL be declared in `mom_turns.slc` ahead of `mom_artifacts.slc`, `mom_items.slc`, `mom_events.slc`, `mom_abyss_stage.slc`, `mom_abyss_dungeons.slc`, and `mom_abyss_queen.slc` (Gate 29). | Gate 29 / `scenario.slc` |

---

## Business Rules

| ID | Rule |
|---|---|
| BR-RG-01 | **Wonder-to-Sphere Ring Binding (Asymmetric Timing):**<br>• Sorcery (`3`): `WONDER_MYSTIC_XS_TOWER` (`2160` shields, early Age 1–2 rush)<br>• Nature (`2`): `WONDER_GAIAS_SHRINE` (`3240` shields, Age 3)<br>• Death (`4`): `WONDER_WALL_OF_BONE` (`4500` shields, Age 4)<br>• Chaos (`5`): `WONDER_FORGE_OF_CHAOS` (`7900` shields, Age 5+)<br>• Life (`1`): `WONDER_CELESTIAL_BEACON` (`7900` shields, Age 5+) |
| BR-RG-02 | **Age & Mana Forge Power Formula (`+1 / +2 / +3`):** `ForgePower = 1`; if `ForgeAge >= 3 || ForgeMana >= 110` add `+1`; if `ForgeAge >= 5 || ForgeMana >= 175` add `+1` (clamped `1..3`, never `> 3`). |
| BR-RG-03 | **Multi-Age Power Decay:** `ageLag = max(0, WorldAge - ForgeAge)`. If owner holds `< 3` Rings, `EffectivePower = max(1, ForgePower - (ageLag / 2))`. If owner holds `>= 3` Rings (Triad Resonance), decay is suspended and `EffectivePower = ForgePower`. |
| BR-RG-04 | **Budgeted Combinatorial Latent Space (`5 × 15 × 7 = 525` distinct Artifact archetypes; `+1/+2/+3` stats live inside Slot 1):**<br>• **Slot 1 — Stat Archetype (`1..5`, scales with `EffPower` = `+1/+2/+3`, hard cap `<= +3` per stat):**<br>&nbsp;&nbsp;`1 = Might` (`+EffPower` Atk: `+1/+2/+3`),<br>&nbsp;&nbsp;`2 = Aegis` (`+EffPower` Def: `+1/+2/+3`),<br>&nbsp;&nbsp;`3 = Valor` (`+EffPower` Atk & `+EffPower` Def: `+1/+1`, `+2/+2`, `+3/+3`),<br>&nbsp;&nbsp;`4 = Stride` (`+100` Move while borne + `+1` Atk at tier 1–2 / `+2` Atk at tier 3),<br>&nbsp;&nbsp;`5 = Vitality` (`+(EffPower*4)` MaxHP: `+4/+8/+12` HP + `+1` Def at tier 2 / `+2` Def at tier 3).<br>• **Slot 2 — Sphere Elemental Prefix (`1..3` per Sphere):**<br>&nbsp;&nbsp;Life (`1=Sanctuary` Emergency Heal Save `+5` HP `<=25%` HP, `2=Smite` `+2` Atk vs Death/Chaos/Abyssal, `3=Mending` `+5` HP stack regen post-battle);<br>&nbsp;&nbsp;Nature (`1=Wildstride` `+100` Move, `2=Thorns` `8` counter-dmg on combat, `3=Fertile Aura` `+15` Gold/t while borne);<br>&nbsp;&nbsp;Sorcery (`1=Spellweave` Scroll Save 1/combat, `2=Astral Conduit` `+4` Mana/t, `3=First-Strike Arc` `10` opening pierce dmg);<br>&nbsp;&nbsp;Death (`1=Lifesteal` `+8` HP on combat, `2=Dread Aura` `8` opening dread dmg, `3=Necrotic Wake` `35%` Skeleton on victory);<br>&nbsp;&nbsp;Chaos (`1=Cinder Splash` `10` AoE dmg to up to 2 enemies, `2=Siege Breaker` `+3` Atk vs cities, `3=Plunder` `+25` Gold on victory).<br>• **Slot 3 — Unique Mythic Rule-Bender Suffix (`1..7`, sampled without replacement across all 5 Rings):**<br>&nbsp;&nbsp;`1 = of the Phoenix` (revives fallen Ring-bearer Hero at capital at 50% HP, 1/10t),<br>&nbsp;&nbsp;`2 = of the Arcanist` (`+6` Mana/t arcane rebate),<br>&nbsp;&nbsp;`3 = of the Delver` (permanent free Expedition Torch bonus in Underdark Dungeons + extra `-5` Abyss Pressure on clear),<br>&nbsp;&nbsp;`4 = of Fate` (`+1` extra Major Arcana Tarot draw on Age advance + blocks 1 Dark Queen Overlord Threat card per 15t),<br>&nbsp;&nbsp;`5 = of the Sovereign` (`+1` Fame per victory + `+5` Regard diplomacy aura/t),<br>&nbsp;&nbsp;`6 = of the Forge` (newly trained combat units in the Ring-bearer's city start Veteran),<br>&nbsp;&nbsp;`7 = of the Slayer` (`+25` true damage to Abyssal Guardians, Wardens, Baddie Tower bosses, and the Dark Queen). |
| BR-RG-05 | **10 Two-Color Venn Overlaps (Bitmask bits `0..4` = Life/Nature/Sorcery/Death/Chaos, symmetric on attack & defense):**<br>`Life+Nature` (`+8` HP/t Hero regen), `Life+Sorcery` (`2/combat` Scroll Save), `Life+Death` (`+10` HP Lifesteal on combat), `Life+Chaos` (`+2/+2` Atk/Def floor), `Nature+Sorcery` (`+100` MP & `+6` Mana/t), `Nature+Death` (`40%` Skeleton on victory), `Nature+Chaos` (`+15` opening splash), `Sorcery+Death` (`+10` Mana siphon on combat), `Sorcery+Chaos` (`+18` pierce opening arc), `Death+Chaos` (`+3` Atk floor & `+40` Gold / `+1` Fame on victory). |
| BR-RG-06 | **5-Ring Highlander Convergence (`mask == 31`):** Grants `+25` Mana/turn Living Mana Stone, unlocks `'j'` -> `Artifacts` -> `Highlander Rings` -> **Limited Wish** (once per 5 turns: fills Mana pool to max + heals all player Heroes `+15` HP + grants `+250` Gold), and unlocks **Shatter Dark Queen** (instant `100` lethal strike on `MomDarkQueenUnit` or triggers Abyss Victory in `mom_abyss_queen.slc`). |

---

## Entity Model (SLIC State)

- `MomRingWonderForged[5]`: `0` (unforged) / `1` (forged) indexed by `slot = sphere - 1` (`0..4`).
- `MomRingForgeAge[5]`, `MomRingForgeMana[5]`, `MomRingForgePower[5]`, `MomRingEffPower[5]`: forge snapshot and live decayed/stabilized tier (`1..3`).
- `MomRingStatId[5]` (`1..5`), `MomRingPrefixId[5]` (`1..3`), `MomRingSuffixId[5]` (`1..7`): unique combinatorial affix roll per Ring.
- `MomRingMythicUsed[7]`: guarantees no two forged Rings share the same Mythic Suffix in a single game.
- `MomRingVennMask[8]`, `MomRingVennCount[8]`: per-player Sphere bitmask (`0..31`) and count (`0..5`) recomputed on `BeginTurn` and immediately on `BattleAftermath` conquest.
- `MomRingPhoenixCD[8]`, `MomRingWishCD[8]`, `MomRingFateCD[8]`: per-player cooldowns for Phoenix revive, 5-Ring Limited Wish, and Fate Overlord ward.
- `MomRingBuffHeroType[16]`, `MomRingBuffOwner[16]`: snapshots the Ring-bearer Hero type/owner in `StartCombat` so `of the Phoenix` revives safely in `BattleAftermath` without a `KillUnit` handler.

---

## System Use Cases

### SUC-RG-01 — Forge a Unique Sphere Artifact Ring on Wonder Completion
- **Actor:** Any alive wizard player (`1..7`).
- **Trigger:** `HandleEvent(CreateWonder) 'MomRingWonderForge' post`.
- **Preconditions:** Completed wonder matches one of the 5 Ring Wonders (`BR-RG-01`) and `MomRingWonderForged[slot] == 0`.
- **Main Flow:**
  1. System maps Wonder -> Sphere slot `0..4`, reads `ForgeAge = GetPlayerAge(p)` and `ForgeMana = MomMagicCur[p]`, and computes `ForgePower` (`1..3`, `BR-RG-02`).
  2. System rolls `StatId` (`1..5`), `PrefixId` (`1..3`), and an unused `MythicSuffixId` (`1..7`, marking `MomRingMythicUsed`).
  3. System spawns `UNIT_RING_MIGHT` at the Wonder's city (registering it in `MomRingOriginUnit[slot]`, `MomRingOriginSphere[slot]`, `MomRingOriginTier[slot]`), updates Venn masks immediately, and notifies human players via `MomMsgRingForged`.
- **Postcondition:** `MomRingWonderForged[slot] == 1`; Ring exists on the map as a portable, eternal, lootable Hero Artifact Vessel.

### SUC-RG-02 — Recompute Multi-Age Decay, Passive Prefixes/Mythics & Venn Bitmask on BeginTurn
- **Actor:** Turn scheduler (`BeginTurn`).
- **Trigger:** `MomItemChargeClamp` (`BeginTurn`).
- **Main Flow:**
  1. System computes `WorldAge` (highest age among alive players) and scans live `MomRingOriginUnit[0..4]` to compute each player's `MomRingVennMask[p]` and `MomRingVennCount[p]`.
  2. For each forged Ring `k`, if owner has `MomRingVennCount[owner] >= 3` (Triad Resonance), `MomRingEffPower[k] = MomRingForgePower[k]`; otherwise `MomRingEffPower[k] = max(1, MomRingForgePower[k] - max(0, WorldAge - MomRingForgeAge[k]) / 2)`.
  3. System grants Triad (`+10` Mana/t) or 5-Ring Living Mana Stone (`+25` Mana/t) income, applies passive Sphere Prefixes (`Fertile Aura` `+15` Gold/t, `Astral Conduit` `+4` Mana/t), Mythic Suffixes (`Arcanist` `+6` Mana/t, `Sovereign` `+5` Regard), `Life+Nature` regen (`+8` HP/t), `Nature+Sorcery` (`+6` Mana/t & `+100` MP), and decrements cooldowns (`Phoenix`, `Wish`, `Fate`).

### SUC-RG-03 — Trigger Eternal `+1/+2/+3` Stats, Prefixes, Mythics & 2-Color Venn Overlaps in Combat
- **Actor:** Attacking or defending Hero carrying 1+ Rings.
- **Trigger:** `HandleEvent(StartCombat) 'MomItemCombatEngage' pre`, `HandleEvent(RunCombat) 'MomItemCombatHeal' post`, and `HandleEvent(BattleAftermath) 'MomRingCombatClear' post`.
- **Main Flow:**
  1. System applies each carried Ring's `EffectivePower` (`+1/+2/+3`, hard-capped `<= +3`) Stat Archetype (`Might`, `Aegis`, `Valor`, `Stride`, `Vitality`), Sphere Prefix effect (Life `Sanctuary`/`Smite`/`Mending`, Nature `Wildstride`/`Thorns`, Sorcery `Spellweave`/`First-Strike Arc`, Death `Lifesteal`/`Dread Aura`/`Necrotic Wake`, Chaos `Cinder Splash`/`Siege Breaker`/`Plunder`), and Mythic Suffix (`Phoenix`, `Sovereign`, `Slayer`).
  2. System evaluates `MomRingVennMask[owner]` symmetrically for both attacker and defender across all 10 2-Color Venn pairs (`BR-RG-05`).
  3. Ring HP is **never** decremented and no Mana is burned per combat.

### SUC-RG-04 — Transfer Artifact Ring Ownership & Recompute Venn Synergies on Conquest
- **Actor:** Victorious army conquering a Ring-bearing stack.
- **Trigger:** `MomItemBattleSnapshot` + `BattleAftermath`.
- **Main Flow:**
  1. Captured `UNIT_RING_MIGHT` transfers to victor (destroying any surviving defender copy to prevent duplication) while preserving its exact `slot` (`ForgeAge`, `ForgePower`, `StatId`, `PrefixId`, `SuffixId`).
  2. `BattleAftermath` immediately recomputes `MomRingVennMask` and `MomRingVennCount` so newly unlocked Venn pairs, Triad Resonance, or 5-Ring Convergence take effect right away.

### SUC-RG-05 — 5-Ring Highlander Convergence: Limited Wish & Dark Queen Shatter
- **Actor:** Wizard holding all 5 Rings (`MomRingVennCount[p] == 5`).
- **Trigger:** `'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings` -> `5-Ring Limited Wish` or `Shatter Dark Queen` (or `MomAbyssQueenTick`).
- **Main Flow:**
  1. `Limited Wish` (5-turn cooldown): refills `MomMagicCur[p] = MomMagicMax[p]`, heals all player Heroes `+15` HP, grants `+250` Gold.
  2. `Shatter Dark Queen` / Endgame: if `MomDarkQueenUnit.valid`, deals `100` lethal damage to the Dark Queen; if all 5 Rings are held by a non-Death wizard in Stage `>= 2`, triggers the Highlander Abyss Victory (`MomMsgRingEndgame`, `GameOver(p, 1)`).

### SUC-RG-06 — Inspect Forged Artifact Rings & Venn Resonance in the Artifacts -> Ring Codex
- **Actor:** Human player.
- **Trigger:** `'j'` -> `Relics & Items` -> `Artifacts` -> `Highlander Rings`.
- **Main Flow:** Opens `MomMsgRingCodex` displaying total forged Rings (`{MomRingForgedDisp}/5`), player-held Rings (`{MomRingHeldDisp}/5`), active Venn Pair count (`{MomRingVennDisp}`), and average Effective Power (`{MomRingEffPowDisp}`), plus `Inspect Forged Rings` (cycling through each forged Ring's Sphere, Forge Age, Effective Power `+1..+3`, Stat, Prefix, owner, and static per-Mythic Suffix description `MomRingView_1..7`), `5-Ring Limited Wish`, and `Shatter Dark Queen`.

# Stellar Fantasy 4X Rubric (System & Thematic Quality)

This rubric defines the bar for a top-tier fantasy 4X campaign (`Scenarios/mom` on CTP2 Dual-Maps) across 6 core dimensions, with ranked quality examples from **Tier S (Stellar)** down to **Tier C (Subpar)**.

---

## 1. Heroes & Asymmetric Champions
| Tier | Standard | Example |
|---|---|---|
| **S (Stellar)** | Named, school-aligned champions (`CantBuild`, mana-summoned) with distinct roles, item slots, and persistent bonuses across save/load. | Five school champions (`Roland the Paladin`, `Marcus the Ranger`, `Zaldron the Sage`, `Ravashack the Necromancer`, `Bahgtru the Orc Warrior`) + 35 MoM heroes, all `CantBuild`, summoned via magic and carrying persistent Rings/Potions/Scrolls. |
| **A (Strong)** | Heroes are distinct from city-built troops and gated by tech/school, with basic item usage. | Heroes excluded from city queues and dungeon loot tables, with manual item activation. |
| **B (Passable)** | Heroes exist as rare strong units, but share generic recruit pools or lose buffs on reload. | City-buildable hero units or unpersisted stat buffs. |
| **C (Subpar)** | Heroes are just renamed regular units spammed in build queues. | Unlimited hero training in every city. |

## 2. Villains, Foils & Faction Motives
| Tier | Standard | Example |
|---|---|---|
| **S (Stellar)** | Distinct ideological and monstrous foils: Order/Life defenders (`Paladins`/`Valkyries`) holding the breach, calculating `Liches` + `Death Knights`, independent `Vampires`, hostile `Werewolves` who hate Vampires, and an earned `Dark Queen` endgame boss. | Four province wardens (2 Lich, 2 Vampire) + Chaos-curse `Werewolves` + `Dark Queen` summoned only on the 4th confirmed warden death, contrasted against Life portal defenders. |
| **A (Strong)** | Clear boss progression and distinct monster archetypes per stage. | Minotaurs guarding the gate, Skeletons/Drow/Werewolves escalating by stage, Lich/Vampire wardens gating the Queen. |
| **B (Passable)** | Generic barbarian spawns with no narrative or mechanical contrast. | Identical monster stacks spawning from Turn 1 with no boss trigger. |
| **C (Subpar)** | No villains or endgame climax beyond standard civ elimination. | Vanilla 4X conquest with fantasy unit skins. |

## 3. World Texture, Discovery & Plane Dynamics
| Tier | Standard | Example |
|---|---|---|
| **S (Stellar)** | Two contrasting planes (Surface vs. food-scarce, mineral-rich Abyss) connected by a hidden, unbuildable, dismantle-proof **Abyssal Obelisk** stargate that materializes in Age 2 in the most unexplored region furthest from civilization, plus combat-gated Mage Knight dungeons. | `FindPlanePortalSite` + `PlacePlanePortal` spawns the Obelisk in Age 2 far from all explored/visible tiles; `CutImprovements` preserves it; dungeons spawn guardians and pay out only after combat victory. |
| **A (Strong)** | Dual-plane map with a single central portal and dungeon sites. | Portal on both planes at a fixed coordinate, protected from player construction. |
| **B (Passable)** | Portal present from Turn 1 next to player capitals or removable by city razing. | `PlacedAtStart` obelisks beside every starting settler. |
| **C (Subpar)** | Single-plane map or broken/missing plane crossing. | Disconnected second plane or instant Turn-1 portal rush. |

## 4. Magic, Items & Economy Tension
| Tier | Standard | Example |
|---|---|---|
| **S (Stellar)** | Age-paced manifold of options: a Turn-1 staple (`Expedition Torches`) plus 7 items unlocked across Ages 1–7, mana upkeep that forces real choices, and timed curses/blessings with clean expiry (`ModifyCityFood` reset, 1 lifetime permanent blessing). | 8 craftable items gated from `nil` to `MT`, mana upkeep disbanding excess summons, Famine expiring cleanly after 3 turns. |
| **A (Strong)** | Tech-gated items and school-gated spells with clear mana costs. | Items gated by advances, spells gated by sphere lore/mage/wizard. |
| **B (Passable)** | All items unlocked on Turn 1, crowding the build queue with 0-turn noise. | Turn-1 build manager flooded with 8 endgame scrolls/wands. |
| **C (Subpar)** | No mana tension or permanent uncleaned penalties. | Infinite free summons or permanent food bugs. |

## 5. Pacing & Escalating Threats
| Tier | Standard | Example |
|---|---|---|
| **S (Stellar)** | Clear 5-stage arc: **Age 1** peaceful expansion (no Obelisk) → **Age 2** Obelisk stargate appears in the unexplored wilds (ominous discovery, no waves yet) → **Age 3+** bounded monster waves emerge from the Obelisk on a cooldown/cap → **Late** 4 Wardens → **Climax** Dark Queen. | `GetPlayerAge` drives exact Age 1/2/3+ transitions; 3-round wave cooldown with 24-unit cap prevents Turn-2 wipeouts. |
| **A (Strong)** | Age-gated escalation with bounded spawns. | Stage-scaled waves after discovery. |
| **B (Passable)** | Proxy advance checks that fire Age 3 waves on Age 2 techs or flood every turn. | `ADVANCE_FEUDALISM` triggering Age 3 waves Turn 15, or 12 units/turn. |
| **C (Subpar)** | Turn-1 defeat or Turn-100 stasis. | Uncapped barbarian spam ending games on Turn 2. |

## 6. Clarity, Agency & Integrity
| Tier | Standard | Example |
|---|---|---|
| **S (Stellar)** | Accurate age-matched alerts (no false wave warnings in Age 2, no leaked coordinates), dedicated tooltips (*Abyssal Obelisk*), zero SLIC runtime errors, and verified headless load + deterministic gates. | `scen_str.txt` & `tips_str.txt` match Age 2/3 behavior; `validate_scenario.py`, `test_mom_slic.py`, `exe_has.py`, and debug headless load pass with zero SLIC errors. |
| **A (Strong)** | Clean strings and passing static lints. | All string IDs resolve; validator passes. |
| **B (Passable)** | Placeholder Gaia tooltips or stale discovery text. | "Gaia Obelisks can be placed on any land-based tile" on a non-buildable Abyss gate. |
| **C (Subpar)** | SLIC error popups on turn 1 (`not found in string databse`, syntax/type errors). | Broken SLIC scripts crashing or halting turn progression. |

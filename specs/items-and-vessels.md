---
description: 'Craftable items and discovered vessels (Lamps, Potions, Rings, Wands, Scrolls): domain partitioning, non-healing HP as charges, CantBeAttacked stack deployment, and vertical J-menu access.'
---

***definitions***

- :Vessel: is a unit representing a magic item or artifact (per [[earned-powers-and-counterplay]], because CTP2 has no inventory).
- :ChargeHP: is using `MaxHP` (`10` HP per charge) as a persistent, visible charge counter that never heals.
- :Consumable: is a 1-use :Vessel: (`MaxHP 10`) destroyed on activation (`KillUnit`).
- :MultiCharge: is a multi-use :Vessel: (`MaxHP 30` = 3 charges) that loses `10` HP per use and is destroyed when HP reaches `0`.
- :Lamp: is a discovered wildcard-wish :Vessel: (`UNIT_LAMP`). Never city-buildable; grants `3` minor wishes chosen at use time, then expires.
- :Scroll: is a city-built :Consumable: :Vessel: (`MaxHP 10`, `1` charge, global cap `3` units) storing a single researched spell (*Lightning*, *Fireball*), usable by any unit in combat before vanishing, and lootable on conquest.
- :Wand: is a city-built :MultiCharge: offensive :Vessel: (`MaxHP 30`, up to `3` charges, global cap `2` units), usable only by Wizards and Spellcasting Heroes (`MomIsSpellcaster`), and lootable on conquest.
- :Potion: is a city-built :Consumable: tactical healing :Vessel: (`MaxHP 10`, global cap `5` units), usable by any unit in combat (`RunCombat` below 50% HP), and lootable on conquest.
- :Ring: is a Highlander :MultiCharge: :Vessel: (`UNIT_RING_MIGHT`, `MaxHP 30`, up to `3` charges, `1` buildable per civ, originating-sphere tracked), usable only by Heroes (`MomIsHero`); Rings stack (`+3/+3` per Ring at `10` mana + `1` charge per combat) and transfer to the victor on conquest.

***requirements***

**Magic SHALL be partitioned across four distinct lanes:**

| Lane | Source | Choice Timing | Uses | Portable |
|---|---|---|---|---|
| **Cast Spells** (`J` menu) | Live mana pool + sphere | At cast time | Unlimited (mana-gated) | Global |
| **Lamps** | Rare Goody Hut / freed Efreet (`CantBuild`) | At wish time (`Riches`, `Power`, `Servant`) | 3 wishes (`MaxHP 30`), expires | Anchored (`MaxMovePoints 0`) |
| **Scrolls** | City-built (Shields + Mana), global cap `3` | Researched spell at build time (*Lightning*, *Fireball*) | Up to 3 charges (`MaxHP 30`, +1/build), expires at 0 | Borne (`CantBeAttacked`) |
| **Wands** | City-built (Shields + Mana), global cap `2` | Researched spell (*Fireballs*) | Up to 3 charges (`MaxHP 30`, +1/build), expires at 0 | Borne (`CantBeAttacked`) |
| **Potions** | City-built (Shields + Mana), global cap `5` | Fixed at craft time (*Healing*, *Poison*, *Greek Fire*, *Torch*) | 1 use (`MaxHP 10`), expires on trigger | Borne (`CantBeAttacked`) |
| **Rings** | City-built (Shields + Mana), global cap `1` | Fixed type (*Ring of Might*) | Up to 3 charges (`MaxHP 30`, +1/build), `10` mana + `1` charge/combat, expires at 0 | Borne (`CantBeAttacked`) |

**`UNIT_LAMP` SHALL NOT be city-buildable.**
- `Units.txt`: `CantBuild` set, `EnableAdvance` omitted.
- Acquisition: rare Goody Hut discovery (`~5%` on `CAUSE_NEW_ARMY_GOODY_HUT` when player does not hold a Lamp) or freed when a bound `UNIT_EFREET` dies/disbands.
- Expiration: `MaxHP 30` (`10` HP per wish). Spending a wish deals `10` HP damage; spending the 3rd wish destroys `UNIT_LAMP` (`KillUnit`). `MomArtifactScan` clamps `UNIT_LAMP` HP to `MomLampWishes[p] * 10` on `BeginTurn` so city/tile healing never restores spent wishes.

- **Scrolls & Wands (`UNIT_SCROLL_FIREBALL`, `UNIT_SCROLL_LIGHTNING`, `UNIT_WAND_FIREBALLS`, `MaxHP 30`):** Stored-charge combat vessels (10 HP per charge, max 3 charges). First build in a city starts at `1` charge (`10` HP); rebuilding the same unit in a city already holding one adds `+1` charge (`+10` HP, capped at `30` HP) to the existing unit instead of creating a duplicate (only one vessel of each type per city). In combat (`StartCombat`), each fires automatically against the enemy stack, loses `1` charge (`-10` HP), and expires (`KillUnit`) when its last charge (`<= 10` HP) is spent.
- **Potions (`MaxHP 10`):** Reactive combat "one-hit wonders" (`UNIT_POTION_HEALING` triggers in `RunCombat` only if an ally drops below 50% HP; `UNIT_POTION_POISON` and `UNIT_POTION_GREEK_FIRE` trigger in `StartCombat` and consume `KillUnit`; `UNIT_POTION_TORCH` is passive).
- **Rings (`UNIT_RING_MIGHT`, `MaxHP 30`, global cap `1`):** Charged via city rebuilds (`1` charge = `10` HP per build, max `3` charges). In combat (`StartCombat`), spends `10` mana + `1` charge (`10` HP) once per battle to grant `+3/+3` (`mod_UnitAttack` / `mod_UnitDefense`) to its stacked allies for that battle, expiring (`KillUnit`) when its last charge is spent.
- **Global Per-Player Item Caps (`mod_CanCityBuildUnit` + `MomItemBuildCharge`):** Scrolls `<= 3`, Wands `<= 2`, Rings `<= 1`, Potions `<= 5` (Scrolls/Wands/Rings allow building a recharge when the city holds a damaged same-type vessel).
- All craftable items (`Potions`, `Rings`, `Wands`, `Scrolls`) carry `CantBeAttacked`, `Civilian`, `CantCaptureCity`, `NoZoc`, and `Borne` movement (`MaxMovePoints 400`).
- The `J` menu (`MagicMenu` -> `MomMsgItems`) remains available for status/manual inspection without consuming `UNIT_RING_MIGHT`.

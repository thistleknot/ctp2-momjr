---
description: 'Craftable items and discovered vessels (Lamps, Potions, Rings, Wands, Scrolls): domain partitioning, non-healing HP as charges, CantBeAttacked stack deployment, and vertical J-menu access.'
---

***definitions***

- :Vessel: is a unit representing a magic item or artifact (per [[earned-powers-and-counterplay]], because CTP2 has no inventory).
- :ChargeHP: is using `MaxHP` (`10` HP per charge) as a persistent, visible charge counter that never heals.
- :Consumable: is a 1-use :Vessel: (`MaxHP 10`) destroyed on activation (`KillUnit`).
- :MultiCharge: is a multi-use :Vessel: (`MaxHP 30` = 3 charges) that loses `10` HP per use and is destroyed when HP reaches `0`.
- :Lamp: is a discovered wildcard-wish :Vessel: (`UNIT_LAMP`). Never city-buildable; grants `3` minor wishes chosen at use time, then expires.
- :Scroll: is a city-built :Consumable: storing a fixed spell chosen at construction time (e.g. *Lightning*, *Fireball*), castable later at zero live mana cost (especially in the Abyss).
- :Wand: is a city-built :MultiCharge: offensive :Vessel: (e.g. *Wand of Fireballs*, `3` charges), aimed via the targeting cursor (`PR #472`).
- :Potion: is a city-built :Consumable: tactical/stack buff (*Healing*, *Poison*, *Greek Fire*, *Torches*).
- :Ring: is a city-built persistent :Vessel: granting stack/unit stat bonuses (`PR #470` stat modifiers; the SLIC builtin the shipped `mom_items.slc` calls is `ModifyUnitStat`, present in the installed exe. `AddStatModifier` is not in the exe. PR #470 modifiers are not saved, so a ring's bonus must be re-applied after a load).

***requirements***

**Magic SHALL be partitioned across four distinct lanes:**

| Lane | Source | Choice Timing | Uses | Portable |
|---|---|---|---|---|
| **Cast Spells** (`J` menu) | Live mana pool + sphere | At cast time | Unlimited (mana-gated) | Global |
| **Lamps** | Rare Goody Hut / freed Efreet (`CantBuild`) | At wish time (`Riches`, `Power`, `Servant`) | 3 wishes (`MaxHP 30`), expires | Anchored (`MaxMovePoints 0`) |
| **Scrolls** | City-built (Shields + Mana) | Fixed at craft time (*Lightning*, *Fireball*) | 1 use (`MaxHP 10`) | Borne (`CantBeAttacked`) |
| **Wands** | City-built (Shields + Mana) | Fixed type (*Fireballs*), aimed at use | 3 charges (`MaxHP 30`) | Borne (`CantBeAttacked`) |
| **Potions & Rings** | City-built (Shields + Mana) | Fixed at craft time | Potion: 1 use; Ring: passive | Borne (`CantBeAttacked`) |

**`UNIT_LAMP` SHALL NOT be city-buildable.**
- `Units.txt`: `CantBuild` set, `EnableAdvance` omitted.
- Acquisition: rare Goody Hut discovery (`~5%` on `CAUSE_NEW_ARMY_GOODY_HUT` when player does not hold a Lamp) or freed when a bound `UNIT_EFREET` dies/disbands.
- Expiration: `MaxHP 30` (`10` HP per wish). Spending a wish deals `10` HP damage; spending the 3rd wish destroys `UNIT_LAMP` (`KillUnit`). `MomArtifactScan` clamps `UNIT_LAMP` HP to `MomLampWishes[p] * 10` on `BeginTurn` so city/tile healing never restores spent wishes.

- **Scrolls & Potions (Reactive Combat "One-Hit Wonders", `MaxHP 10`):** Auto-trigger in combat when stacked with an army *only when needed*, then consume (`KillUnit`), instead of requiring manual out-of-combat `J`-menu activation:
  - `UNIT_POTION_HEALING`: triggers in combat (`RunCombat` / `BattleAftermath`) only if an ally in the stack drops below 50% HP (`GetUnitHP(u) * 2 < GetUnitMaxHP(u)`), healing the stack (`HealUnit`) and consuming the potion; if the army wins cleanly above 50% HP, the potion stays unspent.
  - `UNIT_POTION_POISON`, `UNIT_POTION_GREEK_FIRE`, `UNIT_SCROLL_FIREBALL`, `UNIT_SCROLL_LIGHTNING`: auto-trigger on combat engagement (`StartCombat`) against an enemy stack at the battle location, apply their burst damage/debuff, and burn up in one battle (`KillUnit`).
  - `UNIT_POTION_TORCH` (Expedition Torches): passive scout/vision item (not consumed in combat).
- **Wands (`UNIT_WAND_FIREBALLS`, `MaxHP 30`):** Keep the 3-charge identity (`-10` HP per battle via `DamageUnit(u, 10)` and `MomItemChargeClamp` until `<= 10` HP -> `KillUnit`) firing automatically in combat (`StartCombat`) so Wands feel distinct from 1-shot Scrolls.
- **Rings (`UNIT_RING_MIGHT`) as Persistent Equipment:** Keep `UNIT_RING_MIGHT` alive in the stack as a carried buff/aura granting `+3/+3` (`ModifyUnitStat` `0` and `1`) to the stack holding it turn-over-turn (re-applied on `BeginTurn` / load without consuming the Ring; if the stack is wiped out, the Ring is lost).
- All craftable items (`Potions`, `Rings`, `Wands`, `Scrolls`) carry `CantBeAttacked`, `Civilian`, `CantCaptureCity`, `NoZoc`, and `Borne` movement (`MaxMovePoints 400`).
- The `J` menu (`MagicMenu` -> `MomMsgItems`) remains available for status/manual inspection without consuming `UNIT_RING_MIGHT`.

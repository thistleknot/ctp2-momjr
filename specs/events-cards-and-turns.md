# Events, Fate Cards (Astrology), Tiered Healing & Enchantment Diplomacy

Harvested from `H:\mom-matching-decomp` (`EVENTS.C`, `TURNECON.C`, `LEVELUP.C`) and adapted to `Scenarios\mom` SLIC.

## 1. World Random Events (`mom_events.slc`)
- **Grace & Cooldown:** No world event fires before round `5` (`GetCurrentRound() >= 5`), with a minimum `4`-round cooldown (`MomEventLastRound`).
- **Probability:** `(round - MomEventLastRound)` in `64` per round (checked on player `1`'s `BeginTurn` once per round).
- **Event Pool (12 MoM-derived events):**
  1. `Good Moon`: `+30` mana to all active wizards.
  2. `Bad Moon`: `-25` mana to all active wizards (floored at `0`).
  3. `Red Conjunction`: `+40` mana to Chaos, `+20` to others.
  4. `Green Conjunction`: `+40` mana to Nature, `+20` to others.
  5. `Blue Conjunction`: `+40` mana to Sorcery, `+20` to others.
  6. `Mana Short`: Drains `35` mana from all active wizards.
  7. `Meteor`: Strikes a random non-Ward wizard's outdoor units (`-10` HP) and `-40` gold.
  8. `Earthquake`: Damages random wizard's garrison (`-8` HP) and `-50` gold.
  9. `Plague`: Damages non-Death/non-undead units of a random wizard (`-8` HP).
  10. `Pirates`: Steals `50` gold from a wizard with `>= 100` gold.
  11. `The Gift`: Grants `+120` gold & `+25` mana to the weakest active wizard.
  12. `Population Boom`: Grants `+80` gold & heals cities' garrisons (`+15` HP) for a random wizard.
  13. `New Mine` / `Depletion`: `+90` gold vs `-45` gold on a random wizard.
  14. `Disjunction`: Clears active `MomEnchantStack` world workings and `MomNatureAwarenessActive`.

## 2. Simulated Fate / Astrology Card Deck (`mom_events.slc`)
- **Deck & Shuffling:** Each civ (`1..5`) has a 10-card Fate/Astrology deck (`MomCardSeenMask[p]` prevents duplicate draws until all 10 are drawn, then reshuffles).
- **Draw Cadence:**
  - Turn `1`: Draw `2` starting cards.
  - Each new Age (`GetPlayerAge(p) > MomCardLastAge[p]`): Draw `1` card (up to hand cap `4`) and reset `MomCardPlayedAge[p] = 0` (`1` manual card play per Age).
- **Card Effects & Astrology Reactions (reacts automatically to matching World Events!):**
  - `1` **Star of Fortune**: Play for `+120` gold. *Astrology Reaction:* Blocks *Pirates* or *Depletion* and grants `+150` gold.
  - `2` **Good Moon**: Play for `+40` mana. *Astrology Reaction:* Converts *Bad Moon* into `+30` mana, or doubles *Good Moon* to `+80` mana.
  - `3` **Astral Ward**: Play for `+25` mana & `+50` global regard. *Astrology Reaction:* Shields against *Meteor* or *Earthquake* (`0` damage + `+25` mana).
  - `4` **Chaos Conjunction**: Play for `+45` mana. *Astrology Reaction:* Doubles *Red Conjunction* to `+90` mana.
  - `5` **Nature Conjunction**: Play for `+45` mana & `+25` HP heal to all living units. *Astrology Reaction:* Doubles *Green Conjunction* to `+90` mana & full heal.
  - `6` **Sorcery Conjunction**: Play for `+45` mana & `+25` mana cap. *Astrology Reaction:* Doubles *Blue Conjunction* to `+90` mana.
  - `7` **Population Boom**: Play for `+75` gold & `+15` HP heal to all living units. *Astrology Reaction:* Immunizes against *Plague* and grants `+50` gold.
  - `8` **New Vein**: Play for `+100` gold & `+20` mana. *Astrology Reaction:* Negates *Depletion* and yields `+120` gold.
  - `9` **Diplomatic Envoy**: Play for `+150` global regard (`ChangeGlobalRegard`). *Astrology Reaction:* Converts *Pirates* into a `+75` gold trade windfall.
  - `10` **Disjunction**: Play to drain `30` mana from rivals and clear hostile workings. *Astrology Reaction:* Converts *Mana Short* into a `+50` mana siphon.
- **UI Access (`MagicMenu`):**
  - `MagicMenu` stays within CTP2's 5-button `alertbox` limit: `Close`, `Summon Creature`, `Cast a Working`, `Relics & Items` (`MomRelicsHub` -> `Artifacts` / `Items`), `Fate Cards` (`MomFateCardsMenu` -> `Close` + `Play Slot 1..4`).

## 3. Tiered Healing, Healers & Armsmaster Passive XP (`mom_turns.slc`)
- **Tiered Healing (`Heal_All_Units` parity):** Skips Death civ (`MomPlayerIsDeath(p)`), undead units, and item units:
  - Field: `max(1, maxHP / 20)`
  - Friendly city: `max(1, maxHP / 10)`
  - Friendly city with `IMPROVE_TEMPLE`, `IMPROVE_CATHEDRAL`, or `IMPROVE_PRIMAL_SOURCE`: `max(1, maxHP / 6)`
  - Stacked with a `Healer` (`UNIT_PRIEST`, `UNIT_DRUID`, `UNIT_PALADINS`, `UNIT_ARCHANGEL`, `UNIT_HERO_SERENA_THE_HEALER`, `UNIT_HERO_ELANA_THE_PRIESTESS`, `UNIT_HERO_GREYFAIRER_THE_DRUID`, `UNIT_HERO_ROLAND_THE_PALADIN`): `max(1, maxHP / 5)`
  - `Herb Mastery` (`MomEnchantStack[59] > 0`): full heal (`maxHP`)
- **Passive XP / Veteran Promotion:** Non-undead, non-item units have a `5%`/turn chance (`25%`/turn if stacked with an Armsmaster hero: `UNIT_HERO_ROLAND_THE_PALADIN`, `UNIT_HERO_TORIN_THE_CHOSEN`, `UNIT_HERO_WARRAX_THE_CHAOS_WARRIOR`, `UNIT_HERO_FANG_THE_DRACONIAN`, `UNIT_HERO_MORTU_THE_BLACK_KNIGHT`, `UNIT_HERO_SIR_HAROLD_THE_KNIGHT`) to gain `SetVeteran(u)`.

## 4. Enchantment Diplomacy & Volcanoes (`mom_turns.slc`)
- **Enchantment Diplomacy (`Apply_Enchantment_Turn_Effects` parity):** Wizards with active global workings (`MomNatureAwarenessActive[p] > 0` or `MomEnchantStack` active while `MomSphereRung[p] >= 2`) incur `-2` global regard/turn (`ChangeGlobalRegard`) for `1` turn.
- **Volcanoes Cooling (`Volcanoes_To_Mountains` parity):** Tracked volcano tiles (`MomVolcanoLoc` / `TERRAIN_WATER_VOLCANO`) have a `2%`/turn chance to cool into `TERRAIN_MOUNTAIN` via `ChangeTerrain`.

## 5. Mithril & Adamantium Weapon Grades (`GAME_MECHANICS.txt` §1, `mom_events.slc`)
- On `CreateUnit` (post) for living, non-item, non-undead units built in a valid friendly city (`GetCityByLocation`):
  - **Adamantium (`TERRAIN_MOUNTAIN_GOOD_THREE`, `TERRAIN_BROWN_MOUNTAIN_GOOD_THREE`):** Grants `SetVeteran(u)` + `+1` Attack (`ModifyUnitStat(u, 0, 1)`) and `+1` Defense (`ModifyUnitStat(u, 1, 1)`).
  - **Mithril (`TERRAIN_HILL_GOOD_THREE`, `TERRAIN_MOUNTAIN_GOOD_TWO`, `TERRAIN_BROWN_MOUNTAIN_GOOD_TWO`, `TERRAIN_BROWN_HILL_GOOD_ONE`) or Alchemists' Guild (`IMPROVE_XPOWER_PLANT`):** Grants `SetVeteran(u)`.

## 6. City Capture Plunder & Fame (`GAME_MECHANICS.txt` §2, `mom_events.slc`)
- On `CaptureCity` (post) when `player[0]` (`1..5`) captures a valid city `city[0]`:
  - **Plunder Gold:** `max(20, city[0].population * (5 + Random(10)))` awarded via `AddGold(p, plunder)`.
  - **Fame (`MomFame[p]`):** `MomFame[p] += max(1, city[0].population - 2)` (`MomFame[p]` also boosts `CityPlunder` / Fame display).

## 7. Noble & Sage Hero Passive Perks (`GAME_MECHANICS.txt` §3, `mom_turns.slc`)
- Inside `MomTieredHealingAndXPTick` (`BeginTurn` post), while scanning `player[0]`'s units:
  - **Noble Heroes** (`UNIT_HERO_AUREUS_THE_GOLDEN_ONE`, `UNIT_HERO_VALANA_THE_BARD`, `UNIT_HERO_SIR_HAROLD_THE_KNIGHT`): `+10` gold/turn each (`AddGold(p, 10)`).
  - **Sage Heroes** (`UNIT_HERO_ZALDRON_THE_SAGE`, `UNIT_HERO_AERIE_THE_ILLUSIONIST`, `UNIT_HERO_MYSTIC_X_THE_UNKNOWN`): `+6` mana/turn each (capped at `MomMagicMax[p]`).

# Playbook — Full 78-Card Tarot "Cards of Fate" (`v9.2.0+`)

**Status:** Implemented (`v9.2.0` global pre-seated `MomTarotOrder[78]` deck in `Scenarios\mom\scen0000\default\gamedata\mom_events.slc`, reconciled with `docs\cut_scenes.md` Section 2).

## Current Live Architecture (`v9.2.0`)

- **Global pre-seated deck (`MomMasterSeed` in `mom_func.slc`, shuffled once via subTag `7`):**
  - `int_t MomTarotOrder[78];` (`0..14`: private Majors `(p-1)*3+n`, `15..21`: 7 Public Abyss Decrees `15+(age-1)`, `22..76`: private Minors `22+(p-1)*11+n`, `77`: final Age-7 Minor)
  - `int_t MomTarotReversed[78];` (indexed by `cardId - 1`; Decrees `20% + 10%*(Age-1)` = `20%..80%`, private `15% + 5%*(Age-1)` = `15%..45%`, `+20%` during Abyss Night)
  - `int_t MomTarotDealt[8];` (`0..14` per seat; interleaved Majors at draws `0, 10, 13`: Age 1 `1M+4m=5`, Age 2 `3m`, Age 3 `2m`, Age 4 `1M`, Age 5 `1m`, Age 6 `1m`, Age 7 `1M`; `GetPlayerAge(p)` is 1-based per `slicfunc.cpp:8833`, clamped to `<= 7`)
  - `int_t MomDecreeAge;`, `int_t MomDecreeActive;`, `int_t MomDecreeCardId;`, `int_t MomDecreeRev;`, `int_t MomTarotFinalMinor;`, `int_t MomAbyssOmenCount;`
  - `int_t MomCardHand[40];` (`8` players x `5` slots; full-hand overflow burns permanently to `MomAbyssOmenCount`)
- **Retired legacy state:** `MomCardUsed[624]`, `MomCardDiscardLeft[8]`, `MomCardDiscardDisp`, `MomCardPlayedAge[8]`, and the opening discard-2 trap.
- **Extra draw redirects:**
  - Dungeons (`mom_abyss_dungeons.slc`) & Towers (`mom_baddie_towers.slc`) call `MomCleanseReversedCard(p)` instead of drawing extra cards.
  - Fame milestones (`10/20/30`) & Fate Ring (`MomRingSuffixId == 4`) pull player `p`'s own next scheduled seat card early.
- **Night override fix:** `int_t MomAbyssNightSuppress;` (`mom_turns.slc`, honored in `mom_abyss_stage.slc`) makes "Clears Night" (`>0`) and forced Night (`<0`) persist instead of being overwritten on the next turn.
- **Pentacles cap & Reversed bargains:** Upright Pentacles = `10*rank` (`<= 100g < The Star 120g`); Reversed Pentacles = `11*rank` (`<= 110g`) + `+3` Abyss Pressure. Reversed Minors always grant a stronger benefit paired with a real cost (clamped gold debit, HP graze floor `1`, regard loss, or Abyss Pressure).
- **Court roles:** Ace cleanses 1 Reversed card + rank `5`; Page peeks next Decree + rank `5`; Knight plays as rank `10`; Queen pays rank `3`/turn for `5` turns; King blocks 1 matching hostile World Event while held (or plays as rank `10`).
- **Menu UI & Inspect:** `MomFateCardsMenu` & `MomFateCardsMenu2` (both `5/5` arms, `ID_BUTTON_CLOSE` first); `Inspect` routes `1..10 -> MomCardView_1..10`, `11..22 -> MomCardView_Major`, `23..78 -> MomCardView_Minor` with polarity/suit/rank.
- **AI pacing:** Plays at most 1 meaningful card every `5` rounds starting round `8` (rank-aware, preserves held Kings unless hand is full `5/5`).
- **Existing art:** `15` illustrated `MOM_TAROT_*.tga` (`48x60` RGB555).

## Art Strategy (Minimize GPU Cost)

- Reuse existing `15` `MOM_TAROT_*.tga` for Major Arcana first.
- For the `7` remaining Major Arcana: generate `7` custom `48×60` RGB555 cards in Klein-9B.
- For the `56` Minor Arcana: ship **4 suit-emblem templates** (Wands, Cups, Swords, Pentacles) + crisp rank numerals first (`~4` Klein generations), then expand to full bespoke card illustrations in a later art wave.

## Verification Gate (When Implemented)

- `tools\ctpedit.py sync-check` (all `MomCard*` arrays declared in `mom_func.slc` or top of `mom_events.slc`; alertbox arms `<= 5`, `_CLOSE` first)
- `build_mod_zip.py`
- Fresh `5t` `Logging-SDL` smoke checking opening `5 -> 3` draft + `0` SLIC errors

## Upright vs. Reversed Readings (Shadow Twist — `v9.2.0+`)

Every Tarot card carries **both** an **Upright** (positive/harmonic) and **Reversed** (negative/Ravenloft shadow) reading:

- **State (zero negative-index risk):** `int_t MomCardReversed[40];` paired 1:1 with `MomCardHand[40]` (`0 = Upright`, `1 = Reversed`).
- **Draw odds & Abyss synergy:** `~20%` Reversed normally; skews to **`40–50%` Reversed** when `MomAbyssNightActive == 1` or under Dark Pact escalation.
- **Cleansing counterplay:** Playing `The Hierophant`, `Temperance`, or `Judgement` (or a Life ritual) flips 1 Reversed card in hand back to Upright.
- **Suit effects when Reversed (`rank = 1..14`):**
  - **Wands (Reversed):** tempo surge with minor self-backlash (unit graze or `+1` Abyss Pressure).
  - **Cups (Reversed):** regard friction or dampened heal.
  - **Swords (Reversed):** mana surge at small gold/ward cost.
  - **Pentacles (Reversed):** immediate gold windfall with slight inflation / bank-run risk (`v9.2.0` Monetary Policy synergy).
- **Zero extra GPU art cost:** display Reversed cards by flipping the existing `48×60` RGB555 card 180° vertically.

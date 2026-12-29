# Playbook — Full 78-Card Tarot "Cards of Fate" (`v9.2.0+`)

**Status:** Design playbook (builds directly on the existing 10-card `MomCard*` system in `Scenarios\mom\scen0000\default\gamedata\mom_events.slc`).

## Current Live Baseline (`v9.1.0`)

- `int_t MomCardHand[40];` (`8` players × `5` hand slots)
- `int_t MomCardUsed[80];` (`8` players × `10` cards)
- `int_t MomCardLastAge[8];`, `int_t MomCardPlayedAge[8];`
- Menu UI: `MomFateCardsMenu` & `MomFateCardsMenu2` (both `5/5` arms)
- Existing draw hooks: `MomDrawCardForPlayer(p)` in `mom_abyss_dungeons.slc` and `mom_baddie_towers.slc`
- Existing art: `15` illustrated `MOM_TAROT_*.tga` (`48×60` RGB555)

## Target Design — 78-Card Deck, Draw `N` Keep `N - 2`, Anytime Play, +1 Redraw/Age

### 1. Card ID & Suit Architecture (Compact, Data-Driven)

Keep Minor Arcana compact by **4 parameterized suit handlers** (`rank = 1..14`: Ace–10 + Page/Knight/Queen/King) instead of 56 hardcoded branches:

| ID Range | Group | Count | MoM Domain & Effect Scaling |
|---|---|---|---|
| `1..22` | **Major Arcana** | `22` | Unique big-swing effects (Fate Shield, Plane Swap, Hero Summon, Blight Purge, Great Upheaval, etc.) |
| `23..36` | **Wands** (`rank 1..14`) | `14` | Chaos / Action: combat burst, spell/fire damage, short-term tempo (`scale = rank`) |
| `37..50` | **Cups** (`rank 1..14`) | `14` | Life / Nature / Morale: heal, food/pop boost, diplomatic regard, blessing duration |
| `51..64` | **Swords** (`rank 1..14`) | `14` | Sorcery / Intel / Death: mana refill, research nudge, Shade/curse counter, map reveal |
| `65..78` | **Pentacles** (`rank 1..14`) | `14` | Economy / Trade / Build: gold payout, PW burst, inflation/bank-run shield (`v9.2.0` synergy) |

### 2. Data Model (All `int_t` — New-Game Only)

- `int_t MomCardUsed[624];` (`8 × 78` per-player deck tracking, or shared `MomTarotDeck[78]` if players pull from one physical deck)
- `int_t MomCardHand[40];` (keeps existing `8 × 5` hand slots)
- `int_t MomCardDiscardLeft[8];` (`2` at opening draw; decremented as player returns/discards `2` cards back to the deck)
- `int_t MomCardRedrawAge[8];` (last Age the player claimed their `1` per-Age redraw)
- `int_t MomCardDrawsAvail[8];` (pending draws from opening deal, Age redraws, or dungeons/towers)

### 3. Flow Rules

1. **Opening Draft (`Draw N, Keep N - 2`):** Deal `N = 5` cards at game start (`MomCardDiscardLeft[p] = 2`). Player must return/discard `2` cards to the deck via `alertbox 'MomTarotDiscard'` (keeps `3` cards in hand, leaving `2` open slots for future Age/dungeon draws).
2. **Play Anytime:** Remove the `MomCardPlayedAge` once-per-Age play restriction so any card in hand can be played at any turn through the SLIC Fate Cards menu.
3. **Redraw `1` Card Per Age:** When `curAge > MomCardRedrawAge[p]`, grant `+1` redraw (`MomCardDrawsAvail[p] + 1`). Player draws into an open hand slot (or swaps out 1 existing card if hand is full at `5/5`).
4. **AI Heuristic:** Keep Major Arcana + high-rank (`>= 10`) Minor Arcana; discard lowest 2 rank Minor Arcana during opening draft; play utility cards (`Pentacles`/`Cups`) immediately when below gold/HP thresholds and `Wands`/`Swords` during war.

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

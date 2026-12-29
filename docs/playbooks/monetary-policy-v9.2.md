# Playbook — Monetary Policy, Inflation & Debasement (`v9.2.0`)

**Status:** Deferred from `v9.1.0` → scheduled for **`v9.2.0`** (Economy/UI drop).
**Source:** Oracle Consult `a678f4b1` (2026-12-28) against `Scenarios\mom\scen0000\default\gamedata\mom_turns.slc:220-233` and `civctp2-test-agg` `SlicEngine.cpp` / `slicfunc.cpp` / `slicfuncai.cpp`.

## Current Live Baseline (`v9.0.0`–`v9.1.0`)

- **Trigger:** `agoraCount > 0 && MomPlayerHasGold[p] == 1 && HasAdvance(p, AdvanceDB(ADVANCE_ECOGNOMICS))`
- **Payout:** `AddGold(p, agoraCount * 25)` every turn
- **Risk:** `3%` chance per turn of Bank Run (`-60 Gold` + `MomMsgBankRun`, blocked once by `MomPlayerHasBankShield[p] == 1`).
- **`v9.1.0` safety fix (optional, save-compatible):** clamp `AddGold(p, -60)` with `PlayerGold(p)` to prevent `Gold.cpp:180` negative-debit asserts.

## Data Model (All `int_t` — Declare in `mom_func.slc`)

Declare before earliest `#include` consumer (`scenario.slc`, Gate 29). Never use `unit_t` arrays.

- `int_t MomMonetaryPolicy[8];` — `0 = Gold Standard`, `1 = Fiat (Stable)`, `2 = Debase Coinage`
- `int_t MomInflation[8];` — clamped `0..100` (yield haircut = `MomInflation[p] / 2`, max `-50%`)
- `int_t MomDebaseCount[8];` — cumulative debasement turns
- `int_t MomPolicySwitchCD[8];` — toggle cooldown rounds (`0..10`) to prevent turn-tick scumming
- Display scalars for `{scalar}` alertbox interpolation: `MomMonPolDisp`, `MomInflationDisp`, `MomDebaseDisp`, `MomMonYieldDisp`, `MomBankRiskDisp`

## Policy Table (`agoraCount > 0`, `ADVANCE_ECOGNOMICS`)

| Policy | Gross Agora Yield | Trade Multiplier *(pending `GetTradeFrom` verify)* | Inflation Drift (`0..100`) | Bank-Run Risk / Clamped Penalty |
|---|---|---|---|---|
| **0: Gold Standard** | `15 * A` (requires `MomPlayerHasGold[p] == 1`) | `+3 * tradeBonus` (cap `<= 24 g/t`) | `-4/t` (`-5/t` w/ Gold) | `0%` (Fate shield preserved) |
| **1: Fiat (Stable)** | `25 * A * (100 - inf/2) / 100` | `+2 * tradeBonus` (cap `<= 16 g/t`; reduced when `inf >= 40`) | `+1/t` if `A >= 3`, else `-1/t` | `3–7%`; `min(gold, 40 + 10 * A)` |
| **2: Debase Coinage** | `40 * A * (100 - inf/2) / 100` | `0` (or `-10%` when `inf >= 50`) | `+6/t` (`MomDebaseCount++`) | `6–16%`; `min(gold, 60 + 20 * A + 2 * debase)` (Fate shield also freezes inflation drift that turn) |

- **AI heuristic (`BeginTurn`, depth 0):**
  - Default `1` (`Fiat (Stable)`) when `agoraCount > 0 && MomInflation[p] < 60`.
  - Switch to `2` (`Debase Coinage`) **only** when `AtWarWith` any civ `1..5` AND `PlayerGold(p) < 150 && MomInflation[p] < 45`.
  - Revert to `0`/`1` when `MomInflation[p] >= 60–65` or `PlayerGold(p) > 400–600`.
- **Extra friction (SLIC-safe):** Avoid `ModifyCityFood` (stomps single-writer dead-land food mod) and defer `mod_CityHappiness` until `Happy.cpp` is profiled.

## Verified SLIC Constraints (`civctp2-test-agg`)

- **Do NOT use `RoundGold` or `RoundPercentReduction`:** both read `args->GetInt(1, ...)` instead of arg `0`, and `RoundPercentReduction` uses integer division (`pc_int / 100`). Fix submitted as a separate upstream Draft PR (`fix/slic-round-builtins`).
- **Menu ceiling:** `MagicMenu`, `MomFateCardsMenu`, and `MomFateCardsMenu2` are all at `5/5` arms (`MAX_ALERT_ARMS = 5`, first button must end in `_CLOSE`). Add a dedicated hotkey in `keypress.cpp` or reorganize a hub before wiring `alertbox 'MomMonetaryMenu'`.
- **No route-level getters:** `TradeRoutes(p)` returns total count only (no domestic/foreign split, no per-route getter). Use `GetTradeFrom(p, f)` summed over living `f != p` only after confirming its units.
- **Save compatibility:** New `int_t` globals + new alertbox segment require a **new game** (`v9.0.0` saves lack the symbols).

## Pre-Work Checklist Before Coding `v9.2.0`

1. Verify `Diplomat::GetTradeFrom` (`diplomat.cpp`): confirm per-turn vs. cumulative gold.
2. Verify `RunForeignTradeRouteTriggers` call cadence (route creation vs. per-turn).
3. Verify `Happy.cpp` `mod_CityHappiness` call site (if unrest penalty is desired).
4. Verify `ProposalDB` index for `PROPOSAL_TREATY_TRADE_PACT` (never hardcode enum int).
5. Pick UI entry point (dedicated hotkey in `keypress.cpp` vs. sub-menu refactor).

## File Touch List & Verification Gate

- `Scenarios\mom\scen0000\default\gamedata\mom_func.slc` (declarations)
- `Scenarios\mom\scen0000\default\gamedata\mom_turns.slc` (policy tick + AI heuristic + clamped debits)
- `Scenarios\mom\scen0000\default\gamedata\mom_events.slc` or `mom_economy.slc` (`alertbox 'MomMonetaryMenu'`)
- `Scenarios\mom\scen0000\english\gamedata\scen_str.txt` (single-line `KEY\t"value"` strings)
- Run `tools\ctpedit.py sync-check`, `tools\ctpedit.py excel-sync`, `build_mod_zip.py`, and a fresh `3×800×5` balance check across all 5 spheres.

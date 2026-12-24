# CTP2 SLIC Engineering & Modding Guide (`Scenarios\mom`)

Derived from `H:\Games\civctp2-test-agg\ctp2_code\gs\slic\`, `H:\Program Files(x86)\Activision\Call To Power 2\.tmp\donor_slic_dossier.md` (LotR, Cradle, Ages of Man), and `H:\Program Files(x86)\Activision\Call To Power 2\.tmp\astra_slic_holistic_plan.md` (2026-12-20).

---

## 1. Hard Engine Rules & Gotchas

1. **ASCII-only lexer:** All `.slc` files MUST be pure ASCII (no UTF-8 em-dashes, smart quotes, etc., even in comments). Validate every edit with:
   - `C:\Users\user\py310\Scripts\python.exe tools\test_mom_slic.py`
   - `C:\Users\user\py310\Scripts\python.exe tools\validate_scenario.py`
2. **Same-version saves embed SLIC bytecode:** `CivApp::InitializeGame` skips `SlicEngine::Reload()` when `g_saveFileVersion == gamefile_CurrentVersion()` (`CTP0072`). After editing `.slc`, run `/reloadslic` in chat (`'`, then `Esc`) before testing an existing save.
3. **`mod_UnitAttack` / `mod_UnitDefense` / `mod_UnitRangedAttack` are read-only queries:**
   - The engine calls them during **combat previews** as well as combat (`UnitData.cpp:3413` applies flat modifiers before `mod_UnitAttack`).
   - **Never** mutate state, debit mana, increment wins/XP, roll unseeded RNG, or recursively query calculated stats inside `mod_Unit*`.
   - Always check `suppliedBase > 0` before adding bonuses (never give ranged attack to a non-ranged unit).
4. **`GetPlayerAge(p)` and `GetCurrentRound()`:** Always use engine builtins rather than guessing ages from individual advances or keying global world ticks on `player[0] == 1`.

---

## 2. Proven Donor Patterns (When Overcoming CTP2 Binary Limits)

| Problem | Donor Pattern | Exact SLIC Pattern |
|---|---|---|
| **Spawned AI raiders wander instead of attacking** | `AOM_Rebellion.slc` (`L137–176`) | Split spawn from orders: spawn on world/human tick and queue `(army, targetLoc)` -> on raider AI's own `BeginTurn`: `Clearorders` -> `GroupOrder` -> `MovePathOrder` -> issue `Battle` only once adjacent/in position. |
| **AI groups `0`-move guardians/towers into mobile stacks** | `CRASLH_immobileunits.slc` (`L28–121`) | `pre` handlers on `MoveToOrder`, `MoveOrder`, `MovePathOrder`, `MoveIntoTransport`, `Battle`: if army contains an anchored guardian, block departure or split mobile units cleanly (guard against recursive ungrouping). |
| **False Warden/Queen kills on failed spawn** | `mom_abyss_queen.slc` fix | Explicit state machine: `UNSPAWNED -> SPAWN_REQUESTED -> CONFIRMED_ALIVE -> CONFIRMED_DEFEATED -> RESOLVED`. Never infer death from missing unit; attribute Queen defeat from actual battle/killer, never `g.player`. |
| **Hero promotion without losing HP/items/orders** | `LOTRSL_wonderunits.slc` (`VeteranEffect`) + `LOTRSL_elite.slc` | Track `MomHeroWins[slot]` via `VictoryMoveOrder` (deduped per battle) and call `ToggleVeteran(hero, 1)` rather than `KillUnit` + `CreateUnit`. Separate permanent veteran status from temporary champion aura. |
| **Deterministic combat/artifact/supply buffs** | `LOTRSL_trainfunct.slc` | Share one pure calculation helper across `mod_UnitAttack`, `mod_UnitDefense`, `mod_UnitRangedAttack`, capped (e.g. `min(2, supply + equipment + enchantment + leadership)`). |
| **Place map improvements on unowned/neutral tiles** | `LOTRSL_Goods.slc` (`L31–625`), `cattle.slc`, `natwonders.slc` | Two-phase: `GrantAdvance` temp tech + spawn Barbarian `UNIT_BOMBER` -> `CreateImprovement` -> `FinishImprovements` -> `CutImprovements` temp border + `RemoveAdvance` + `DisbandUnit`. |
| **Custom victory & HUD progress** | `LOTRSL_culture.slc` (`L88–602`) | Gate `WONDER_*` via `mod_CanCityBuildWonder`, resolve victory on `CreateWonder`, and expose progress via HUD `Trigger` (`MagicButton` / `HappinessBar`). |
| **Resource-to-economy/mitigation synergy** | `AOM_disasters.slc` (`L704–1525`) | Scan `HasGood(loc)` on owned `TILEIMP_OUTPOST` / cities to grant mana, gold, plague/curse resistance, or metal/pitch combat buffs without changing static `goods.txt` yields. |

---

## 3. `Scenarios\mom` SLIC Module Ontology

Entry point: `Scenarios\mom\SCEN0000\default\gamedata\scenario.slc` (26 active includes, loaded in order):
- **Core & Economy:** `mom_func.slc`, `mom_turns.slc`, `mom_city_effects.slc`, `mom_summon.slc` (generated), `mom_msg.slc`, `mom_magic.slc`
- **Spells & AI:** `mom_spellbook_cast.slc`, `mom_spellbook_{life,nature,sorcery,death,chaos}.slc`, `mom_spells.slc`, `mom_ai_magic.slc`
- **Artifacts & Items:** `mom_artifacts.slc`, `mom_items.slc`
- **Abyss & Towers:** `mom_abyss_stage.slc`, `mom_abyss_portal.slc`, `mom_abyss_wardens.slc`, `mom_abyss_dungeons.slc`, `mom_abyss_queen.slc`, `mom_abyss_curses.slc`, `mom_abyss_balance.slc`, `mom_abyss_heroes.slc`, `mom_baddie_towers.slc`
- **Gating (MUST stay last):** `mom_gating.slc` (`mod_CanPlayerHaveAdvance`, `mod_CanCityBuildUnit`, `mod_CanCityBuildBuilding`, `mod_CanCityBuildWonder`)

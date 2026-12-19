# Abyss & Heroes System Use Case Coverage Matrix

Generated: 2026-12-19 (per operator no-headless order: deterministic checks only; runtime behavior is **NOT TESTED**).

| Use Case | Requirement(s) | Implementing File(s) & Symbol(s) | Deterministic Check | Runtime |
|---|---|---|---|---|
| `SUC-ABY-01` Portal Stage & Pressure | `AB-REQ-02`, `AB-REQ-03`, `BR-ABY-02` | `mom_abyss_stage.slc` (`MomAbyssComputePlayerStage` using `AGE_THREE..SEVEN` advances, `MomAbyssStageTick` with `IsPlayerAlive(4) && IsPlayerAlive(5)`) | `validate_scenario.py` A8 passes; `audit_abyss_slic.py` passes all `Text`/`Button`/`Message` refs; `exe_has.py` 0 missing | NOT TESTED |
| `SUC-ABY-02` Portal Crossing | `AB-REQ-02`, `AB-REQ-07` | `tileimp.txt` (`TILEIMP_PLANE_PORTAL`), `mom_abyss_portal.slc` | `validate_scenario.py` passes; `TileImp` prefix `25 -> 25` | NOT TESTED |
| `SUC-ABY-03` Portal Guardian | `AB-REQ-03`, `D10` | `mom_abyss_portal.slc` (`MomAbyssPortalTick`, `MomAbyssGuardianKill` via `CreateUnitFull(0, ...)`) | `exe_has.py` confirms `CreateUnitFull` present; `validate_scenario.py` passes | NOT TESTED |
| `SUC-ABY-04` Seal & Unseal | `D11` | `mom_abyss_portal.slc` (`MomAbyssTrySeal`, `MomAbyssTryUnseal`, `MomAbyssSealBreakOnCapture`) | `exe_has.py` 0 missing engine builtins | NOT TESTED |
| `SUC-ABY-05` Abyss Terrain & Death Balance | `AB-REQ-05`, `AB-REQ-07`, `BR-ABY-09` | `mom_abyss_balance.slc` (`MomAbyssBalanceTick`, `MomDeathAbyssDelta = 0`) | `exe_has.py` 0 missing engine builtins | NOT TESTED |
| `SUC-ABY-06` Dungeon Sites & Payouts | `AB-REQ-04`, `BR-ABY-07` | `mom_abyss_dungeons.slc` (`MomAbyssDungeonInit`, `MomAbyssDungeonEntry`), `Advance.txt` (`GoodyHutExcluded`) | `mom_audit.py` passes `GoodyHutExcluded` (59/59 hidden/base advances); `exe_has.py` passes | NOT TESTED |
| `SUC-ABY-07` Warden Sites & Raiders | `AB-REQ-03`, `AB-REQ-06`, `D3` | `mom_abyss_wardens.slc` (`MomAbyssWardenTick`, 4 sites: 2 Lich + 2 Vampire) | `exe_has.py` 0 missing engine builtins; `CreateUnitFull` used (no `CreateUnit(0, ...)`) | NOT TESTED |
| `SUC-ABY-08` Life Anti-Undead Carve-Out | `D25`, `B9-7` | `mom_abyss_balance.slc` (`MomAbyssCheckLifeCarveOut`, `MomMsgLifeCarveOut`) | `validate_scenario.py` string-ref gate passes; combat-level skip deferred to Wave 9 | NOT TESTED |
| `SUC-ABY-09` Tribe & Race Partition | `AB-REQ-05`, `D6`, `D7`, `D9`, `D14` | `units.csv` (War Troll/Mammoth -> Chaos, 3 Dark Dwarves, Werewolf, Dark Queen), `mom_gating.slc` | `validate_scenario.py` A9 faction gating passes; `Units` prefix `91 -> 133` | NOT TESTED |
| `SUC-ABY-10` / `SUC-HERO-03` Carried Items | `BR-ABY-05`, `HR-REQ-04` | `mom_items.slc` (`MomRingMightStacks`, `MomItemChargeClamp` `BeginTurn` re-apply) | `exe_has.py` confirms `ModifyUnitStat` & `DamageUnit` present | NOT TESTED |
| `SUC-ABY-11` Timed Effects Save/Reload | `AB-REQ-09`, `D16` | `mom_abyss_curses.slc` (`MomStatCurseActive[]`, `MomAbyssCurseTick`) | Static engine check confirms SLIC arrays serialized (`SlicEngine.cpp:380-405`) | NOT TESTED |
| `SUC-ABY-12` Spell Research Limits | `BR-ABY-06..08` | `specs/abyss-use-cases.md` (draft/design) | `mom_audit.py` advance cost & age gates pass | NOT TESTED |
| `SUC-ABY-13` Dark Waves & Dark Queen | `AB-REQ-13`, `D8`, `D19` | `mom_abyss_wardens.slc` (stage 1 waves), `mom_abyss_queen.slc` (`MomAbyssWardenAndQueenKill`, `GameOver`) | `exe_has.py` confirms `GameOver` & `CreateUnitFull` present; `UNIT_DARK_QUEEN` appended | NOT TESTED |
| `SUC-ABY-14` Curses & Blessings | `AB-REQ-09`, `D15..D17`, `D24` | `mom_abyss_curses.slc` (`MomAbyssBlessUnit`, `MomAbyssCurseNoVet`, `MomAbyssCurseTransform`, `MomAbyssBlockVeteran`) | `exe_has.py` confirms `SetVeteran`, `UnsetVeteran`, `KillUnit` present; Famine food write deferred to Wave 9 | NOT TESTED |
| `SUC-ABY-15..17` Portal Defenders & Breach | `S-DESIGN-1..3` | `specs/abyss-use-cases.md` (draft design) | Drafted in spec; implementation open | NOT TESTED |
| `SUC-HERO-01..04` Heroes | `HR-REQ-01..04`, `D20..D22` | `units.csv` (+35 heroes), `mod_policy.json` (44 `heroes`), `mom_gating.slc`, `mom_abyss_heroes.slc` | `ctpedit.py mom-build` QA passed 132 rows; `validate_scenario.py` 0 FAIL; `mom.zip` 720 files | NOT TESTED |

## Deferred to Wave 9 (Binary / Engine)
- **B9-1 / D5:** Real Famine city food output write (`slicfunc.cpp:3026-3050` are getters only).
- **B9-2 / S3-2:** Missing 11 engine builtins (`GetUnitHP`, `GetUnitMaxHP`, `GetUnitOffense`, `GetUnitDefense`, `IsUnitElite`, `GetUnitHPMaxMod`, `CityHasUserFlag`, `SetCityUserFlag`, `ClearCityUserFlag`, `SetGlobalRadar`, `AddStatModifier`) and `Forester` unit field.
- **B9-7 / D25:** Combat-level skip for Life anti-undead spells on the Abyss plane.

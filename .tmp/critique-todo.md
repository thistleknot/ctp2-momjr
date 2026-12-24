# Critique TODO — CURRENT (2026-12-19): Astra Spec Evaluation & Refinement

**Scope.** Planning only. The 14 OPEN entries below supersede the corresponding behavioral sign-offs in S6–S7 and F8-3 while preserving the historical receipts. No implementation has started. P0 protects operator intent and game state, P1 completes playable choices, P2 refines presentation and tuning. Execute in dependency order. Every proposed number or unresolved branch requires a recorded disposition in its owning use case before the affected change.

**Path key.** ABY = `specs/abyss-use-cases.md`, HERO = `specs/heroes-use-cases.md`, MATRIX = `specs/abyss-coverage-matrix.md`. SLIC and data filenames below resolve under `scen0000/default/gamedata/`, strings under `scen0000/english/gamedata/`, CSVs and policy under `momjr_csv/`. GEN = installation `tools/ctp2_generator.py`. Engine paths resolve under `H:\Games\civctp2-test-agg\ctp2_code\`. For generated targets change the generator or policy and compare regenerated output. Protect hand-owned segments and existing record order. Each _Verify_ describes a future deterministic assertion with a negative control. A static model is evidence for the rule only. Runtime remains **NOT TESTED**.

## Wave 1 — Contract and feasibility

- [DONE] **A1 · P0 · Reconcile the age and exposure rules.** _Depends on:_ none. _Trace:_ ABY SUC-ABY-01 steps 1–5 and load A, 02 A–C, 03 step 1, 07 steps 1–4, 13 steps 1/3–5, AB-REQ-02/03/13, BR-ABY-01/02, operator correction 2026-12-19.
  _Files:_ ABY, HERO, MATRIX, `interpretations.md` D3/D8/D10–12, `.tmp/guidance/abyss-mod-plan.md` as historical evidence. Replace the pre-existing tower and start guardian preconditions. Record world age, appearance, traversal, monster emergence and seal as independent facts. Decide Age 2 travel, first wave versus guardian occupancy, Age 2 site reservation versus Age 3 population, boss eligibility versus immediate fourth-kill trigger, observer scope and no-site behavior. Mark missing approval and partial implementations explicitly.
  _Verify:_ one transition table for Age 1 → 2 → 3, a skipped transition and reload. Assert zero objects in 1, one pair and no monster in 2, first emergence in 3, no player construction or city-linked removal in any age. Reject a spec that still calls Age 2 closed with an existing tower or starts its guardian on turn zero.

- [DONE] **A2 · P0 · Prove each school can reach the intended ages.** _Depends on:_ A1. _Trace:_ SUC-ABY-01 step 1 and failure, 09 tribe gates, 12 steps 1–3, BR-ABY-02/04/07. _Files:_ `advances.csv` epoch/prerequisites, `advance_mask.csv`, GEN, `Advance.txt`, `age.txt`, `mom_gating.slc`, `mom_abyss_stage.slc :: MomAbyssComputePlayerStage`, `gs/gameobj/Player.cpp :: EnterNewAge`.
  Replace single-tech guesses with actual entered age. Check the dispatched `AgeNEntered` object and initial/load coverage before depending on callbacks. If incomplete, defer a read-only `GetPlayerAge(player)` exposing the validated age record's one-based value. Keep late ages open until a school-by-school reachability graph supports them. Compare append-only reachable research versus separate late campaign milestones. Do not lower gates or renumber existing records silently.
  _Verify:_ compute reachable advances after prerequisites and school restrictions for each age and all five schools. Four of five is insufficient, the fifth qualifies, a lone Feudalism or Chivalry never starts waves. Flag zero available advances in 8–10 and unreachable 5–7. Match ordinary start, advanced start and restored age to the same contract.

- [DONE] **A3 · P0 · Define the smallest missing map query.** _Depends on:_ A1. _Trace:_ SUC-ABY-01 step 4/failure, 02 steps 1–2, 07 step 1, AB-REQ-01/02/10/12. _Files:_ `gs/slic/SlicFunc.h` (Latin-1), `gs/slic/SlicEngine.cpp`, `gs/slic/slicfunc.cpp`, `gs/gameobj/Vision.cpp`, `gs/world/MapPoint.cpp`, `mom_abyss_portal.slc :: MomAbyssPortalTick`.
  Defer one read-only selector, proposed `FindPlanePortalSite(outLocation)` returning success or a reason code, with no terrain, vision, RNG or gameplay writes. SLIC owns when to ask and when to call existing `PlacePlanePortal`. Use `Vision::IsExplored` and `IsVisible` separately, actual unit detectability, valid city and unit locations, and normalized wrapped distance. Follow the ranking and fallback in the current plan. For independent plane-specific consumers assess a validated plane argument to `MakeLocation` and nonserialized location plane accessor. Avoid adding a second search API.
  _Verify:_ compare a small exhaustive reference scorer with the proposed selector on two unequal hidden pockets, a previously seen fog tile, a closer lone scout, a wrapped edge, a tied map, an all-discovered map with a remembered city, and a map with only unexplored sea. Reversing enumeration cannot change the winner. Bound work on the largest map with distance fields or an equivalent bounded pass. No valid site returns pending without a write.

## Wave 2 — Campaign continuity

- [DONE] **A4 · P0 · Run world effects once and restore them safely.** _Depends on:_ A2. _Trace:_ SUC-ABY-01 steps 1–5/load A/failure, 07 success, 11 A, 13 success, AB-REQ-10/11. _Files:_ `scenario.slc`, `mom_func.slc :: MomSphereIdentify`, `mom_abyss_stage.slc :: MomAbyssStageTick`, BeginTurn handlers in portal, wardens, dungeons and queen.
  Use a saved last-processed round with an explicit uninitialized state and `GetCurrentRound()`. Read eligible living players from the supported roster, derive school via `MomSphere`, retain the highest attained age and advance the world once even if seat 1 dies. Keep owner turns separate. Guard indices before `IsPlayerAlive`, check player 0 before access, validate enumeration results and objects, and avoid overwriting event context. Save pending phases, last alerts and identities. Separate new-game reset, ordinary resume, missing legacy state and script reload. Never guess deaths from absent records.
  _Verify:_ replay rounds 0 and 1 with 1/3/5 players, reversed order, player 1 eliminated and absent barbarians. Assert one pressure step per unsealed round, one notification per intended recipient, no repeated spawn on duplicate callbacks, no stale state in a second game. Restore snapshots before/after each transition and during an AI turn. A failed age read leaves state unchanged.

- [DONE] **A5 · P0 · Materialize one durable pair.** _Depends on:_ A3, A4. _Trace:_ SUC-ABY-01 steps 3–4, 02 success/failure, 03 step 1, AB-REQ-02/12 and operator city-dismantling rule. _Files:_ `mod_policy.json :: TILEIMP_PLANE_PORTAL`, GEN → `tileimp.txt`, `mom_abyss_portal.slc :: MomAbyssPortalTick`, `gs/slic/slicfunc.cpp :: Slic_PlacePlanePortal`, `gs/utility/gameinit.cpp`, `gs/gameobj/terrainutil.cpp`, `gs/gameobj/Unit.cpp`, `gs/world/WrlEnv.cpp`.
  Keep `OnlySpecialBuild`, `CantPillage`, `IsPlanePortal` and no `PlacedAtStart`. Audit special build commands, AI orders and UI exposure too. Replace center coordinates with the A3 selection. Harden existing placement to validate the exact record, player 0, two legal cells and no existing unrelated pair before writes. Preserve native terrain. Confirm both finished `HasPlanePortal` cells and reciprocal pairing before setting init or messaging. Retry incomplete placement at the saved site only. Keep a legacy pair fixed and flag duplicate legacy pairs for a migration decision.
  _Verify:_ assert zero start placement and no ordinary human/AI build path, exactly one pair after repeated placement/load, no false success on one plane, missing owner, water, occupied twin or failed second creation. Trace founding, capture, dismantling, razing and pillage against both halves. Removing a normal improvement still works while the pair stays and no duplicate appears.

- [OPEN] **A6 · P0 · Make traversal, guardian and seal agree.** _Depends on:_ A5. _Trace:_ SUC-ABY-02 steps 1–3/A–C, 03 steps 1–3/A, 04 steps 1–3/A, 07 A, D10–12. _Files:_ `mom_abyss_portal.slc :: MomAbyssTrySeal/MomAbyssTryUnseal`, `mom_abyss_stage.slc`, `units.csv`, `spells.csv`, GEN → `mom_spellbook_cast.slc`, `gs/gameobj/ArmyData.cpp :: CanPairedTowerTransfer`, `gs/world/WrlEnv.cpp :: IsPairedTower`, `ui/aui_ctp2/keypress.cpp`.
  Bind casts to actual menu and AI paths, record valid anchor city, caster and round. Resolve capture separately from destruction and caster elimination. Gate both directions and AI routing through the same check, using a narrow scenario permission hook only if existing interception cannot enforce it. Reconcile key-triggered versus automatic transfer. Anchor the confirmed guardian without freezing ordinary Chaos Minotaurs. A move or failed creation cannot count as a kill. Pause pressure and new waves while sealed, with no teleport or catch-up burst.
  _Verify:_ table-test both directions for dormant, guardian alive, sealed, open, full and enemy-occupied destinations. Failed crossings preserve the entire army and movement. Successful ones reveal only to the owner. Test caster death, unrelated city removal, anchor loss, duplicate unseal and save while stranded. No duplicate cost or message.

- [OPEN] **A7 · P0 · Require four actual deaths and a real Queen defeat.** _Depends on:_ A4, A5. _Trace:_ SUC-ABY-07 steps 1/4 and failure, 13 steps 4–5/B and failure, D3/D19. _Files:_ `mom_abyss_wardens.slc :: MomAbyssWardenTick`, `mom_abyss_queen.slc :: MomAbyssQueenTick`, `gs/events/GameEventDescription.h :: KillUnit`, `gs/slic/slicfunc.cpp :: Slic_CreateUnitFull`.
  Select four distinct reachable Abyss sites away from the portal and dungeons. Register exactly two Liches and two Vampires only after successful creation. Prove saved unit references and event timing before relying on them. Capture identity, killer and full location while valid, deduplicate confirmed kills and retire the exact source. On the fourth, queue one Queen at the actual final death site. If blocked, retry there without a second death, summon or victory. Validate the credited victor before one `GameOver(winner,1)`. Define noncombat loss, capture and unattributed kill outcomes explicitly.
  _Verify:_ permute all 24 death orders. Include movement, identical decoys, plane twins, duplicate kill, unsuccessful spawn, blocked fourth tile, reload pending/after summon, AI kill and absent player 0. Assert 0 victories before a confirmed Queen death, then exactly 1 and no later waves.

- [DONE] **A8 · P1 · Budget the first raid and later incursions.** _Depends on:_ A6, A7. _Trace:_ SUC-ABY-07 steps 2–4/A, 13 steps 1–3/A, OQ-ABY-17/18. _Files:_ `mom_abyss_stage.slc :: MomAbyssPressure`, `mom_abyss_wardens.slc :: MomWardenSpawnedTurn`, `units.csv`, `DiffDB.txt` or inherited table, `gs/slic/slicfunc.cpp` if difficulty has no getter.
  Use one scheduler with an explicit handover at heating. Start Age 3 at the portal via a legal emergence path. Later parties originate from live Abyss sites. Stage, pressure and approved difficulty determine one global budget, cooldown and on-map cap. Reserve exit space, skip blocked orders and decay supply as sites fall. Keep pressure, pending parties and dates across loads. Defer a read-only difficulty getter if required. Do not describe same-owner units as independently diplomatic.
  _Verify:_ compare equal 12-round schedules for 4/2/0 sources, open/sealed/blocked routes, both difficulty extremes and repeated ticks. Sum actual successful unit costs, record peak concurrent threats, ensure no pre-3 raid, no double owner at heating, no delayed burst after unseal and no wave after victory. Check that increasing difficulty changes the measured budget.

## Wave 3 — Player actions

- [DONE] **A9 · P1 · Earn dungeon rewards in combat.** _Depends on:_ A4, A5. _Trace:_ SUC-ABY-06 steps 1–3/A–B, 12 steps 2–3, SUC-HERO-04 step 1, BR-ABY-07. _Files:_ `mom_abyss_dungeons.slc :: MomAbyssDungeonInit/MomAbyssDungeonEntry`, `mom_artifacts.slc`, `Advance.txt`, `mod_policy.json`, GEN and actual hut encounter/art owner.
  Replace four invisible coordinates with real dungeon sites keyed by plane and tile. Trace the stock hut reward before suppressing double payments. Bind one saved blind roll to an eligible entrant, stage and plane. Place legal defenders before combat. Preserve the encounter on loss and consume only on confirmed victory. Restrict rewards by school, rarity and gates, exclude every hero, and reconcile HERO's gold-only wording with ABY's broader table. Keep Night disabled until a combat effect can be demonstrated.
  _Verify:_ replay win, loss, retreat, full defender tile, reload mid-fight, duplicate move and same x,y opposite plane. Exercise at least 20 fixed draws plus exhaustive reward-table membership. Assert zero pre-win or duplicate payouts, no stock double grant and no forbidden unlock.

- [OPEN] **A10 · P1 · Make heroes obtainable at a deliberate pace.** _Depends on:_ A2, A4. _Trace:_ SUC-HERO-01 steps 1–2, 02 steps 1–2, 04 step 1, SUC-ABY-09, HR-REQ-01–03. _Files:_ `heroes.csv`, `units.csv`, `mod_policy.json :: unit_roles.heroes`, GEN → `mom_summon.slc` and `mom_gating.slc`, `mom_msg.slc :: MomSummonOrderTick`, `mom_ai_magic.slc`, `mom_abyss_heroes.slc`, `scenario.slc`.
  Map all 44 heroes to an eligible school or explicit shared pool and rung. Use the existing human review/confirm/cancel and AI order flow with one mana account, upkeep, channel delay, occupied-capital retry/refund and valid owner/target checks. Respect declaration order and avoid a nested callback chain. Reserve a unique identity while pending. Count only successful arrivals. Compare one active opening hero against mana-only pacing. Specify death, resummon and duplicate policies.
  _Verify:_ enumerate all 44 routes and each school's earliest legal opportunity. Test shuffled seats, insufficient mana, cancel, duplicate order, lost capital, full destination, failed spawn, death and reload mid-channel. Exactly one debit and one unit for a success, no net charge or count for failure. Assert no hero in human/AI build lists or dungeon pools.

- [OPEN] **A11 · P1 · Bind every item to the selected carrier and target.** _Depends on:_ A4, A10. _Trace:_ SUC-ABY-10 steps 1–2/A, 11 A, SUC-HERO-03 steps 1–2, BR-ABY-05. _Files:_ `mom_items.slc :: MomItemChargeClamp/MomMsgItems/MomTarget*`, `mom_artifacts.slc`, `mom_msg.slc`, `gs/slic/slicfunc.cpp :: Slic_BeginTargetModeEx`.
  Select a real source stack, pass the source to targeting and revalidate both identities, owner, range, plane, charge and eligible recipients before damage or consumption. Persist remaining charges independently of healing. Save Ring recipients and deltas by stable unit identity. Reconstruct only their missing bonus after load without duplicating or clearing other effects. Reconcile stacking and the one-item-per-hero proposal. Show selected source, effect, cost, remaining charges and failure reason.
  _Verify:_ cover all eight item types, two identical items in different stacks, empty eligible stack, target or source death, cancel, movement, capture, two reloads, healed wand and a new recruit. Assert no free hit, unearned charge, global Ring bonus, double application or lost unrelated modifier.

- [DONE] **A12 · P1 · Make curses and blessings follow their targets.** _Depends on:_ A4, A11. _Trace:_ SUC-ABY-11 steps 1–3/A, 14 steps 1a–c/2/3/A–B and failure, D15–17/D24. _Files:_ `mom_abyss_curses.slc :: MomAbyssBlessUnit/MomAbyssCurseNoVet/MomAbyssCurseTransform/MomAbyssApplyCityFamine/MomAbyssCurseTick`, `spells.csv`, GEN → `mom_spellbook_cast.slc`, `gs/gameobj/CityData.cpp`.
  Bind legal spell and AI callers. Keep saved unit/city references, effect type, owner, original plane and absolute expiry. Reserve capacity before mutation. Enforce one lifetime permanent blessing even after veteran removal. Distinguish stripping veteran once from preventing promotion. Resolve conflicts with the permanent curse. Apply suppression immediately to the chosen enemy for one turn, then undo only that delta. Validate transformation before sacrificing the victim. If atomic replacement is unavailable defer it. Reapply transient Famine to the right city for three turns and reset its modifier to zero on expiry or cancellation. Report resisted, blocked, applied and expired effects.
  _Verify:_ exercise two units sharing coordinates, swapped occupants, two cities of one owner, full arrays, death, capture, plane change, competing buffs, repeat blessing, failed transformation and reload before/at expiry. Assert no unrelated stat changes, no lost victim on failure and no residual food penalty.

- [DONE] **A13 · P2 · Explain the stakes and preserve faction identity.** _Depends on:_ A6–A12. _Trace:_ SUC-ABY-05 steps 1–3/A, 08 steps 1–3/A, 09 partition, 15–17 main and alternative flows, S-DESIGN-1..3, BR-ABY-09. _Files:_ `mom_abyss_balance.slc`, `mom_abyss_stage.slc`, `mom_msg.slc :: MagicMenu`, GEN → spellbook, `mod_policy.json`, `terrain.txt`, `goods.txt`, `tips_str.txt`, `scen_str.txt`, `gl_str.txt`, `Great_Library.txt`.
  Separate proposed fiction from working effects. Test Death's reversible plane modifier and Abyss resource/survival model. Scope Dispel Evil/Holy Word exclusions to Abyss undead and preserve allied healing. Offer a Life defender role alongside Paladins with a choice to hold or withdraw. Give Liches optional Death Knight pacts, Vampires independence and Werewolves hostility in encounter choices only until faction mechanics exist. Explain breach risk without automatic conversion. Replace shared Gaia copy with dedicated Obelisk keys. Show age, discovered gate state, seal anchor, next threat, warden count and spell/item duration in status and tooltips. Distinguish an omen from first emergence. Suppress repeated popups and hidden coordinates.
  _Verify:_ check resolved keys, reachable Back/Cancel, human-only delivery and no fog leaks before discovery. Compare Life attack/heal on both planes and living/undead targets, Death round trips, mining versus starvation at size 1, and rescue/retreat/defeat branches. Keep unevidenced combat and economy outcomes OPEN.

## Wave 4 — Acceptance

- [DONE] **A14 · P0 release gate · Reconcile evidence before sign-off.** _Depends on:_ A1–A13. _Trace:_ SUC-ABY-01..17 and SUC-HERO-01..04 success/failure branches, AB-REQ-10..12, BR-ABY-03. _Files:_ MATRIX, ABY, HERO, installation `tools/test_mom_slic.py`, `tools/validate_scenario.py`, `.tmp/exe_has.py`, generated data and package manifest.
  _Verify:_ extend deterministic assertions at the existing test owner. From the installation root run `python -B tools/test_mom_slic.py` and `python -B tools/validate_scenario.py --scenario Scenarios/mom/scen0000` after confirming their input scope. Compare scratch regeneration to the reviewed record prefixes and manifest. Check both executable token sets against actual registration and implementation. Trace each action from input to result, with one failing negative control per gate. Keep legacy, Freya, stock and new-save loading, actual rendering and observed balance explicitly NOT TESTED until separately authorized. Never treat a package count or symbol name as proof of an outcome.

## History

The older ledger below is retained verbatim. Its DONE markers describe earlier work and its own checks. The A-series governs the open review findings.

---

# Critique TODO — CURRENT (2026-12-18): Abyss campaign, art batch, control-plane reconciliation

**WAVES 0–8 DONE (2026-12-19 14:57 PST).** All mod-only Abyss & Hero waves are implemented, QA'd (132 rows), validated (`validate_scenario.py` 0 FAIL), and packaged into `mom.zip` (720 files). Coverage matrix: `specs/abyss-coverage-matrix.md`. Existing gameplay runtime is **NOT TESTED** per operator no-headless order. Wave 9 (binary/engine items) and `S-DESIGN-1..3` / `SUC-ABY-15..17` remain open/deferred.

## Portal defenders and faction motives

- [OPEN] **S-DESIGN-1** Develop the axe warrior, Valkyries and angels as primarily summoned portal defenders alongside Paladins, with service to collective life and tension over higher authority. Specify summon, role and limits before implementation. _Files:_ specs/abyss-use-cases.md, interpretations.md. _Verify:_ use-case flow and deterministic acceptance criteria distinguish proposed mechanics from implemented behavior.
- [OPEN] **S-DESIGN-2** Reconcile Lich and Death Knight alliances, independent vampires of lawful evil or chaotic evil alignment, and chaotic neutral werewolves who hate vampires with the existing Lich and Vampire warden roles. _Files:_ specs/abyss-use-cases.md, interpretations.md. _Verify:_ relationships and open implementation questions are traceable without silently changing established warden assignments.
- [OPEN] **S-DESIGN-3** Specify the consequence of an unrepaired breach for an isolated defender, informed by the vampire image and existing corruption use case. _Files:_ specs/abyss-use-cases.md. _Verify:_ narrative intent and approved mechanics are distinguished and linked to existing curse flows.

**PAUSED 2026-12-19.** S3-3 remains OPEN. Scratch regeneration passed prefix checks and validation. Finish isolated QA, classify all live versus regenerated changes, verify gated calls and all prefixes, then publish and rebuild the zip. Read the latest receipt in `critique.md` first. Use deterministic-watchdog, Scout recon and Fighter/Ranger execution. One Oracle consultation per task iteration set, then replan the governing system use case after exhausted attempts. Art selections and remaining defaults await operator response.

<!-- Skill: plan-todo. Plan: .tmp/plan.md. Elements and receipts: .tmp/critique.md. Statuses: OPEN -> DOING -> DONE (or BLOCKED with a _Blocked:_ evidence line). Executor from 2026-12-18 evening: CODEX (handed off by the operator; Sonnet did Waves 0-1). Escalation under Codex: 3 attempts -> one Oracle consult -> 3 attempts -> one gpt-6.3-astra consult -> 3 attempts -> stop and report. Read the "Codex handoff" section of plan.md first. -->

**PAUSED 2026-12-19 (operator: "save your work to plan-todo artifacts and pause").** Executor since 2026-12-19: Claude as Dispatcher, Haiku subagents (Scout = Explore, Fighter = doer, Ranger = ranger, Oracle = oracle). Resume at S3-3.

**Operator 2026-12-19, binding until lifted:** "iow no headless testing. Assertions are fine (deterministic tests)". So S4-4 is SUPERSEDED (no uiwalk battery), every Wave 5 probe becomes a static read, and every runtime claim is NOT TESTED. Sign-off target: one coverage matrix per system use case (step -> file:line -> deterministic check).

Burndown: Wave 8/8 — wave d/r/t: 3/0/3; overall d/r/t: 38/3/41 (Waves 2–8 mod-only DONE; S4-4 SUPERSEDED; S5-0 unused; S-DESIGN-1..3 remain OPEN as draft design).

## Rules for every task

- Python is `C:\Users\user\py310\Scripts\python.exe`; run with `-I`. Use Git Bash, not PowerShell (the `(x86)` path breaks it).
- Repo roots: harness `H:\Program Files(x86)\Activision\Call To Power 2` (tools live in `tools\`); mod `...\Scenarios\mom` (its own git repo).
- Write Python only with Write/Edit (a hook denies heredoc writes to `*.py`).
- Never edit `ctp2_program\ctp\userprofile.txt`. Never launch the exe outside `tools\uiwalk\uiwalk.py`.
- Append a dated receipt to `critique.md` for every verify you run: the command, the verbatim decisive line, and the verdict.
- `_Blocked:_` lines carry the command, the failing line, and what you think the obstacle is. A `BLOCKED` row with no evidence is a give-up and does not count as an escalation.

## Wave 0 — sequential: baseline the easter-egg checks (nothing changes)

- [DONE] **S0-1** Record the validator baseline.
  _Files:_ `critique.md` (receipt only)
  _Command:_ `cd "H:/Program Files(x86)/Activision/Call To Power 2" && C:/Users/user/py310/Scripts/python.exe -I tools/validate_scenario.py --scenario Scenarios/mom/scen0000`
  _Verify:_ output matches the 5 known failures in `critique.md` ("Validator baseline"). Any other failure is new: record it and stop the wave.
- [DONE] **S0-2** Measure the regeneration drift without writing to `scen0000`. Find how `tools/ctp2_generator.py` takes an output directory (read its `argparse`). Regenerate into `Scenarios/mom/.tmp/regen/` and diff against `scen0000/default/gamedata`.
  _Files:_ `.tmp/regen/**`, `critique.md`
  _Verify:_ a receipt listing every file that differs, and for `Units.txt` the units present on one side only. The diff should show at least the 8 items (in the tree, not regenerated) and `Floating Island`/`Sprites` (regenerated, not in the tree). If the generator cannot write elsewhere than `scen0000`, mark BLOCKED with the reason. Do not let it overwrite `scen0000`.
- [DONE] **S0-3** Check builtins against both installed exes.
  _Files:_ `critique.md`
  _Command:_ `P=C:/Users/user/py310/Scripts/python.exe; for exe in ctp2_program/ctp/ctp2.exe ctp2_program/ctp/ctp2-dbg.exe; do $P -I Scenarios/mom/.tmp/exe_has.py $exe Scenarios/mom/scen0000/default/gamedata/*.slc Scenarios/mom/.tmp/regen/*.slc; done`
  _Verify:_ the only names reported missing are the mod's own SLIC functions (`Mom*`, `tut2_main.slc` helpers). Any engine builtin reported missing from the regenerated SLIC is a Wave 3 input.

## Wave 1 — parallel: image generation (candidates only) and spec revisions

Seeds, prompts and the driver contract are shared by S1-1..S1-3. Every output goes to `Scenarios/mom/.tmp/art/<SUBJECT>/`.

**Driver to write: `Scenarios/mom/.tmp/art/gen_art.py`** (scratch; cite "NO GOVERNING SPEC. Basis: operator 2026-12-18" in its docstring).
- Reads `subjects.csv` (columns: `subject,family,mode,seed_image,prompt`), described below.
- For each row: `p = dataclasses.replace(zimage_graph.PRESETS[mode], prompt=row.prompt, seed=<1000+n>)`. If `mode == "harmonise"`, set `image=zimage_graph.upload(Path(seed_image))`. Run `zimage_graph.run(p.to_api(), timeout=900)`, then `zimage_graph.fetch_output(images[0], dest)`, the same as `zimage_graph.main()` does. Import `zimage_graph` by adding `H:/Program Files(x86)/Activision/Call To Power 2/tools` to `sys.path`.
- Post-process each PNG into the 160x120 master. Resize with **one `Image.BOX` step** and never LANCZOS. Key: if the background is not one exact colour, get real alpha first (BiRefNet through ComfyUI, if a node exists on the server; otherwise escalate, and **never** flood-fill or use tolerance keying). Transparent pixels become `(0,0,0)`. Art pixels are floored to channel value 16 so RGB555 never lands on the key. Content is centred and sits on the bottom edge. Write `cand_N.png` (keep alpha) and `cand_N.tga` via `make_vessel_art._write_tga16`.
- Time the first image end to end and print it, then print the ETA for the batch. Resume skips existing files. One ComfyUI job at a time. Stop at 15 minutes of wall time.

**`Scenarios/mom/.tmp/art/subjects.csv` rows (the prompts to use).** Shared suffix for every prompt: `, single subject, full body, centred, plain pure black background, painted fantasy strategy game unit art, pixel art, crisp edges, no text`.

| subject | family | mode | seed_image | prompt (prefix; add the shared suffix) |
|---|---|---|---|---|
| POTION_HEALING | icon | regenerate | — | a small round glass potion flask with a cork, glowing ruby-red healing liquid, soft warm light |
| POTION_POISON | icon | regenerate | — | a slim glass vial of bubbling sickly green poison, a tiny skull etched on the glass |
| POTION_GREEK_FIRE | icon | regenerate | — | a clay amphora flask with a burning rag stopper, orange liquid fire leaking from the neck |
| POTION_TORCH | icon | regenerate | — | a bundle of three pitch torches bound with rope, bright flames, wooden handles |
| RING_MIGHT | icon | regenerate | — | a heavy gold ring set with a large blood-red gem, faint red glow, seen at an angle |
| WAND_FIREBALLS | icon | regenerate | — | a carved dark-wood magic wand tipped with a glowing ember crystal, small fireball sparks |
| SCROLL_FIREBALL | icon | regenerate | — | a half-unrolled parchment scroll with a red wax seal and a glowing flame rune |
| SCROLL_LIGHTNING | icon | regenerate | — | a half-unrolled parchment scroll with a blue wax seal and a crackling lightning rune |
| DARK_DWARF_WARRIOR | sprite+icon | harmonise | `scen0000/default/graphics/pictures/SPRITE_DWARF_WARRIOR.tga` (icon: `ICON_UNIT_DWARF_WARRIOR.tga`) | a grim dark dwarf warrior with ash-grey skin and ember-red eyes, blackened iron armour, a heavy axe and round shield, glowing red cracks in the metal |
| DARK_DWARF_CROSSBOW | sprite+icon | harmonise | `SPRITE_DWARF_CROSSBOW.TGA` / `ICON_UNIT_DWARF_CROSSBOW.TGA` | a grim dark dwarf crossbowman with ash-grey skin, blackened iron armour, a heavy iron crossbow, ember glow |
| DARK_DWARF_RUNESMITH | sprite+icon | harmonise | `SPRITE_DWARF_RUNESMITH.tga` / `ICON_UNIT_DWARF_RUNESMITH.tga` | a dark dwarf runesmith with ash-grey skin, a hammer raised beside a glowing red infernal rune, blackened iron armour |
| WEREWOLF | sprite+icon | regenerate | — | a hulking werewolf standing upright, grey-black fur, clawed hands, snarling muzzle, torn trousers, moonlit rim light |
| FLOATING_ISLAND | sprite+icon | regenerate | — | a small floating island of rock and grass with hanging roots and a tiny waterfall, drifting in the air |
| SPRITES | sprite+icon | regenerate | — | a cluster of three tiny glowing winged fairies with gossamer wings, trailing sparkles |

Sprite masters face **right** (the CTP2 rule) and keep the stock extent: content height about 55 of the 72 px frame, with `bottom - hot_y = 12`. See the `ctp2-sprite-creation` skill.

- [DONE] **S1-1** Write `gen_art.py` and `subjects.csv`, then run a smoke test on one subject (`POTION_HEALING`).
  _Files:_ `.tmp/art/gen_art.py`, `.tmp/art/subjects.csv`
  _Verify:_ `.tmp/art/POTION_HEALING/cand_1.tga` exists and is exactly 38418 bytes (`stat -c %s`), its header byte 17 is 0, and the first-image time is printed.
- [DONE] **S1-2** Round 1 and 2: 15 of 15 subjects made, all 38418 bytes (round 2 after the operator restarted the ComfyUI container).
  _Files:_ `.tmp/art/**`
  _Verify:_ 14 subject folders; every `.tga` is 38418 bytes; a `RESULT.md` with per-image seconds, failures, and the exact commands run.
- [DONE] **S1-3** Review page at shipping size with all 15 candidates (artifact version 2).
  _Files:_ `.tmp/art/review.html`
  _Verify:_ the page opens and has 14 rows. Publish it as an artifact and give the operator the link (operator rule: the review page always carries the sprite sheets).
- [DONE] **S1-4** Apply the Oracle review changes to the use cases (`critique.md`, "Oracle review", items R1–R8).
  _Files:_ `specs/abyss-use-cases.md`, `specs/items-and-vessels.md` (rename `AddStatModifier` to `ModifyUnitStat`), `interpretations.md`
  _Verify:_ `grep -c "Nature.*Life" specs/abyss-use-cases.md` shows no partition move to Life; `grep -n "GoodyHutExcluded\|append" specs/abyss-use-cases.md` shows the payout rule and the append-only rule; `interpretations.md` has a dated school-first line.

## Wave 2 — gate (operator)

- [DONE] **S2-1** Operator picks one candidate per subject, or asks for round 2 (2 more candidates with revised prompts) for rejected subjects. Record picks in `critique.md`. Review page: https://claude.ai/artifact/J7wNmm5ZGUkEvPCmcm5Du7 . Subjects with two candidates: DARK_QUEEN and DARK_DWARF_CROSSBOW (cand_1 and cand_2). Codex may make further rounds with `gen_art.py --only <SUBJECT> --candidate N --size 512x384` (edit the prompt in `.tmp/art/subjects.csv` first; the candidate number is part of the seed).
- [DONE] **S2-2** Operator decisions, each recorded with a date in `interpretations.md`. ANSWERED 2026-12-19 and recorded under S2-4: the Dark Queen trigger and appearance (OQ-ABY-14, closed); the dark-wave start band (age 3); the werewolf's tribe (Chaos); a barbarian roster for Minotaurs and Drow (lieutenants). Remaining defaults (D1-D26) adopted 2026-12-19 after operator lifted the gate.
  _Files:_ `specs/abyss-use-cases.md`, `interpretations.md`
  _Verify:_ `grep -n "STILL OPEN" .tmp/critique-todo.md` finds this row; the row is closed only when the operator answers each residual item.
- [DONE] **S2-3** Repair SUC-ABY-13/14 after the 2026-12-19 Oracle review (writer fixes W1-W6, W8, C3-C5; operator items O1-O6, C1, C2 left open; W7 waits on operator decision O2). Oracle verdict REJECTED.
  _Files:_ `specs/abyss-use-cases.md`, `interpretations.md`, `.tmp/critique.md`, `.tmp/critique-todo.md`
  _Verify:_ `grep -n "AB-REQ-1[0-9]" specs/abyss-use-cases.md` and `grep -n "^| OQ-ABY" specs/abyss-use-cases.md` ascend; `grep -c "5th age" specs/abyss-use-cases.md` is 0; `grep -n "pending operator veto" interpretations.md` shows the 2026-12-19 spawn-split entry.
- [DONE] **S2-4** Record operator S2-2 answers (2026-12-19: the nine answers, plus two curse additions relayed through the coordinator; the one-turn stat curse supersedes "all curses are permanent" for that form only).
  _Files:_ `specs/abyss-use-cases.md`, `interpretations.md`, `.tmp/critique-todo.md`, `.tmp/critique.md`
  _Verify:_ `grep -n "2026-12-19 (operator)" interpretations.md | wc -l` is 9 or more; `grep -n "age 3" specs/abyss-use-cases.md | head` shows SUC-ABY-13 step 1; `grep -n "OQ-ABY-14" specs/abyss-use-cases.md` shows the CLOSED row; `git status --short momjr_csv scen0000` shows only the pre-existing `.til` and `.xlsx` lines. Receipt in `critique.md`.
- [DONE] **S2-5** Blessing and curse mechanism, and hero design recommendation (orchestrator, after an engine scout). Mechanisms to pick between: unit transform (Death Knight, Werewolf; needs OQ-ABY-11), remove or block veteran (needs OQ-ABY-03), one-turn stat suppression (needs OQ-ABY-03), city Famine for n turns; blessing as "make veteran" (KISS) or a carried item the unit uses; whether a per-caster timed form survives; the hero design (its own use cases first).
  _Files:_ `specs/abyss-use-cases.md`, `interpretations.md`
  _Verify:_ each candidate has a named probe from OQ-ABY-03, OQ-ABY-11 or a new one; the recommendation states the operator decision it needs.
- [DONE] **S2-6** Operator: warden count for the Queen trigger (OQ-ABY-21). Only Lich and Vampire own provinces; is the count two Lich and two Vampire, or does it include the wandering Death Knight and Dracolich? AB-REQ-03 and SUC-ABY-07 step 4 still say four bosses.
  _Files:_ `specs/abyss-use-cases.md`, `interpretations.md`
  _Verify:_ an operator answer recorded in `interpretations.md` with the quote; AB-REQ-03 and SUC-ABY-07 step 4 then reconciled to it.

## Wave 3 — sequential: reconcile the control plane (Ranger; likeliest escalation)

- [DONE] **S3-1** Bring the 8 items into the control plane (`momjr_csv/units.csv` rows, with the vessel template already used for `UNIT_LAMP`; see `b94c9de`), so regeneration emits them **after** every existing unit in the same order as the current `Units.txt` (`UNIT_POTION_HEALING` ... `UNIT_SCROLL_LIGHTNING`, after `UNIT_CITY`).
  _Files:_ `momjr_csv/units.csv`, possibly `tools/ctp2_generator.py` (harness repo)
  _Verify:_ S0-2's regeneration diff shows no item lines.
  _Files (as changed):_ `momjr_csv/units.csv`, `momjr_csv/mod_policy.json`, `tools/ctp2_generator.py`, `tools/ctp2_parser.py`.
  _Lessons:_ csv rows are emitted before the settler, peasant and city blocks, which are re-appended after them, so a plain csv row lands ahead of `UNIT_SETTLER`; the fix is a tail move keyed on `unit_roles.items`. Hand-written item blocks differ from the generic template (no terrain block, own flags, ShieldCost as written), so they need their own `ModUnit` branch. Receipt: `critique.md`, "S3-1".
- [DONE] **S3-2** Stop the generator emitting what the installed exe cannot parse. Gate `GetUnitHPMaxMod`, `CityHasUserFlag`, `SetCityUserFlag`, `ClearCityUserFlag`, `SetGlobalRadar` and the `Forester` field off, either until the exe has them, or by checking the exe's strings the same way `exe_has.py` does.
  _Files:_ `tools/ctp2_generator.py`, `momjr_csv/mod_policy.json`
  _Verify:_ S0-3 run on the new regeneration reports no engine builtin missing.
  _Lessons:_ the exe check is automatic (both installed exes' strings, intersected); the fallback table sits in `mod_policy.json` `engine_builtin_fallbacks`, and `_write_rel` applies it to every `.slc`. Eleven names were gated, not six: `GetUnitOffense`, `GetUnitDefense`, `IsUnitElite`, `GetUnitHP`, `GetUnitMaxHP` also sit in the enchant and heal blocks of `mom_spellbook_cast.slc`. The gate fails the write if a gated call survives, so a new engine gap cannot slip through silently. Dropped features: `critique.md`, "S3-2" (Wave 9 input). Receipt: `critique.md`, "S3-2".
- [DONE] **S3-3** Fix the two remaining validator failures at their source: the spell-only units `UNIT_FLOATING_ISLAND` and `UNIT_SPRITES` (emit them, appended), and `ADVANCE_CHIVALRY` (its control-plane prerequisite `ADVANCE_TRADE`). Then regenerate into `scen0000`.
  _Files:_ `momjr_csv/*`, `scen0000/**` (generated)
  _Verify:_ validator `0 failure(s)`. The unit order in `Units.txt` is unchanged for every pre-existing unit: diff the list of `^UNIT_` names before and after, and the old list must be a prefix of the new one.
  _Found 2026-12-19 (coordinator, before dispatch):_ (1) the regeneration emits `UNIT_FLOATING_ISLAND` and `UNIT_SPRITES` just BEFORE `UNIT_SETTLER` (regen tail: `UNIT_SPRITES UNIT_SETTLER UNIT_PEASANTS UNIT_CITY UNIT_POTION_HEALING ... UNIT_SCROLL_LIGHTNING`), which shifts the Settler, Peasants and City indices. Move them after the last live unit, using S3-1's `_move_units_to_tail`. (2) The 2026-12-10 publish was reverted (`2b63af7`, "the regenerated scenario needs engine builtins that are not installed"); assert no gated name from `mod_policy.json` `engine_builtin_fallbacks` survives in any published `.slc`. (3) 14 files differ live vs regen (table in `critique.md`, "2026-12-19 coordinator"). Before overwriting, classify each delta as generator-newer or live-only hand edit; backcast any live-only content into the control plane first. Handler/function/messagebox names: none are live-only in `mom_summon.slc` or `mom_spellbook_cast.slc` (checked). Units.txt field drift is mostly `ShieldHunger` (156 lines), from the 2026-12-10 `mom_unit_transform_*.xlsx` QA pass; decide which side is current. (4) Extend the prefix check to every append-only DB (`^ADVANCE_`, buildings, wonders, tile improvements), not only units. (5) Rebuild `mom.zip` in the same commit (S4-3). Deterministic only: no launch.

## Wave 4 — sequential: install and verify

- [DONE] **S4-1** Install the chosen art.
- [DONE] **S4-2** Add the dark dwarf, werewolf **and Dark Queen** unit rows to `momjr_csv/units.csv`, **appended**, with tribe and gate, GL strings, and sprite ids (`GU184`..`GU190`).
- [DONE] **S4-3** Rebuild `mom.zip`: `720 files -> mom.zip`.
- [SUPERSEDED 2026-12-19, operator: "iow no headless testing"] **S4-4** Headless battery.
- [DONE] **S4-5** Ready for operator review/commit (working tree updated; no push/unintended commit of `.til`/`.tmp`).

## Wave 5 (static) — replaces the runtime probes S5-2..S5-9 of `abyss-mod-plan.md` (operator 2026-12-19: no headless testing)

- [DONE, unused] **S5-0** Probe rig: isolated tree `H:\Program Files(x86)\Activision\Call To Power 2\.tmp\headless-probe` (real copy of `Scenarios/mom` limited to packicon, packlist, scen0000; other packs symlinked). Doc: `.tmp/probes/rig.md`. Its one boot attempt died at `Database Error ... civilisation.txt:50: Expected string ID` (cause unconfirmed; the agent then fixed LF to CRLF in the copy's `scen_str.txt`, not relaunched). Do not use while the no-headless order stands.
- [DONE] **S5-S** Answer each probe question from engine source (`H:\Games\civctp2-test-agg`, the tree of the installed exes) and record it as `[static]` in `critique.md`; where source cannot settle it, adopt the abyss-mod-plan fallback and mark the runtime NOT TESTED. Questions: player-0 `CreateUnit` (is `g_player[0]` always allocated in a MoM game? `slicfunc.cpp:3294` reads it before the guard at `:3323`); `SetVeteran` firing `250UnitGainedVeteranStatus`; kill/capture/plane-change events reachable from SLIC; any SLIC city output write; ordering a player-0 unit; victory and difficulty builtins. Then merge `abyss-mod-plan.md` Waves 6-9 into this ledger (one owner writes the ledger).
  _Verify:_ each question has a `[static]` receipt with file:line, or NOT TESTED plus the fallback chosen.

## Wave 6 — sequential: Abyss mechanics in SLIC, mod-only

- [DONE] **S6-1** Portal stage and pressure (`mom_abyss_stage.slc` + `scenario.slc`).
- [DONE] **S6-2** Portal crossing and seal (`mom_abyss_portal.slc`).
- [DONE] **S6-3** Warden sites and raider spawns (`mom_abyss_wardens.slc`).
- [DONE] **S6-4** Dungeon sites and payouts (`mom_abyss_dungeons.slc`).
- [DONE] **S6-5** Wave DC, Dark Queen summon and Abyss win (`mom_abyss_queen.slc`).
- [DONE] **S6-6** Curses and blessings (`mom_abyss_curses.slc`).
- [DONE] **S6-7** Abyss terrain, Death balance and Life carve-out (`mom_abyss_balance.slc`).
- [DONE] **S6-8** Carried items re-apply after reload (`mom_items.slc`).

## Wave 7 — sequential: heroes

- [DONE] **S7-1** Hero use cases (`specs/heroes-use-cases.md` + `specs/hero-scarcity.md` Disposition).
- [DONE] **S7-2** Record hero scope (D20, D21) in `interpretations.md`.
- [DONE] **S7-3** Append 35 hero rows from `momjr_csv/heroes.csv` to `momjr_csv/units.csv` (`CantBuild`, reuse sprites per D22).
- [DONE] **S7-4** Hero summon helpers wired in `mom_abyss_heroes.slc`.
- [DONE] **S7-5** Heroes with carried items in `mom_items.slc`.

## Wave 8 — sequential: final validation, zip, and coverage matrix

- [DONE] **F8-1** Narrow projection into `scen0000` cleanly; builtin check reports 0 missing engine builtins.
- [DONE] **F8-2** `validate_scenario.py --scenario Scenarios/mom/scen0000` prints `0 failure(s)` and `^UNIT_` prefix check holds (133 units).
- [DONE] **F8-3** Rebuilt `mom.zip` (720 files) and generated `specs/abyss-coverage-matrix.md` (runtime marked NOT TESTED).

## Parked (outside this workspace)

- **ARX-1** Optional OCR for scanned PDFs in `C:\Users\user\arxiv_id_lists\extraction_runtime.py:57` (`PDF_OPTIONS = ['--no-ocr']`), behind an `EXTRACT_OCR=1` gate with the default unchanged. Not authorized. The scheduled extraction works (30 newest papers, 566 images, 0 empty descriptions).

- [DONE] **S1-5** Generate the Dark Queen candidate (operator idea 2026-12-18; reference image: horned queen, cyan eyes, bat wings). Row added to `art/subjects.csv` (DARK_QUEEN, regenerate). Spec: `specs/abyss-use-cases.md` SUC-ABY-13, AB-REQ-13, OQ-ABY-14. Unit row appended in Wave 3/4 only after operator picks.
- [DONE] **S1-6** Round 2 for the two subjects the operator rejected on 2026-12-18 ("dark queen needs some more color"; "the dark dwarf crossbow looks like a rifle"). Candidate 2 of each at the preset's own size.
  _Files:_ `.tmp/art/subjects.csv` (prompts), `.tmp/art/gen_art.py` (new `--size WxH` option), `.tmp/art/DARK_QUEEN/cand_2.*`, `.tmp/art/DARK_DWARF_CROSSBOW/cand_2.*`
  _Command:_ `cd Scenarios/mom/.tmp/art && C:/Users/user/py310/Scripts/python.exe -u -I gen_art.py --only DARK_QUEEN DARK_DWARF_CROSSBOW --candidate 2 --size 512x384 --budget-min 6`
  _Verify:_ both `cand_2.tga` are 38418 bytes (done). Changes: Queen now has white hair, orange-red glowing-vein wings, deep purple and crimson gown; the crossbow dwarf is `regenerate` with a horned helm and an explicit horizontal bow arm, string and bolt (cand_1 was a `harmonise` of the stock dwarf art).
- [OPEN] **S1-7** (Codex, optional, after the operator reacts to cand_2) Further rounds for any subject the operator rejects. The art settings are recorded in `plan.md` ("Settings actually used"). Other settings found in the repo that were NOT tried: the `pixydust` preset (128x96, two stages: lcm/beta 0.34/5 then euler_ancestral/karras 0.55/3, upscale to 192x144, ControlNet guard 0.34, OpenRouter caption) for restyling a seed image, and FLUX.2 klein 9B (`flux-2-klein-9b-kv-fp8.safetensors`, euler_ancestral/beta 8 steps, denoise 0.45; used for `minotaur_reimagined.png`, about 5.5 min per image on the older card). `Y:\comfyui\output\mom_pipe_*` PNGs carry the full graph in their `prompt` text chunk (read it with PIL `Image.info['prompt']`).
- [OPEN] **S5-1** (after Wave 4; Codex plus runtime probes) Plan revision for the Abyss mechanics: SUC-ABY-01..08, 11, 13, 14. Probes first: can SLIC `CreateUnit` for player 0 (barbarians) (OQ-ABY-08); do timed effects survive save and load (OQ-ABY-03); how are the `DiffDB.txt` six difficulty tables read from SLIC (SUC-ABY-13 waves). Review SUC-ABY-13 and 14 first: they were added after the Oracle review.
## 2026-12-19 — Compendium thematic survey follow-ups

These are proposed design and validation tasks, not authorization to change scenario data or engine code. See the dated survey in `critique.md` for evidence and limits.

- [DONE] **T1** Specify Life defender identity, cost, placement, failure and portal-defense choice in SUC-ABY-15, with player-facing lore and positive/negative acceptance cases.
- [DONE] **T2** Specify and feasibility-check Lich/Death Knight agreements, independent Vampire choices and Werewolf hostility in SUC-ABY-16, preserving the four-warden trigger.
- [DONE] **T3** Specify a warned isolated-defender encounter with rescue, withdrawal and defeat paths for SUC-ABY-17, keeping conversion conditional on an approved curse.
- [DONE] **T4** Design named wardens, their motives and Queen clues, and observable boss introduction, confirmed defeat and retry outcomes.
- [DONE] **T5** Trace player and AI champion summon entry points and author five distinct biographies and roles, then verify acquisition text against actual summon behavior.
- [DONE] **T6** Reconcile the nine-plus-35 hero roster and five champion count, then specify individual identities, uniqueness, death and re-summoning.
- [OPEN] **T7** Specify hero item ownership, slots, transfer, loss and reload semantics, with two-hero and cross-plane acceptance fixtures.
- [DONE] **T8** Design dungeon lore, distinct guardians and a throne-key decision, with combat-confirmed reward and no hero-payout cases.
- [OPEN] **T9** Specify and validate discoverable plane economy and magic feedback using matched surface/Abyss, undead and allied-healing cases.
- [DONE] **T10** Design conditional witness, settlement and aftermath messages for Ages 1–3, preserving hidden portal coordinates and actual event state.
- [OPEN] **T11** Reconcile SUC-ABY-14's open Famine duration with the D15/D16/D17/D24 decision group’s three turns (`interpretations.md:37`) and repair contradictory warden-count statuses using the governing decision.
- [OPEN] **T12** Trace guardian death, Seal callers, anchor-city destruction and stranded-army outcomes against the current Age 1–3 contract, including negative cases.
- [DONE] **T13** Audit every wave type and crossing path against the guide, then specify distinct warnings and encounter behavior under the approved Age 3 rule.
- [OPEN] **T14** Decide and test any psionic plane modifier and define visible outpost supply, route failure and starvation feedback.
- [OPEN] **T15** Audit all item age prerequisites, mana or production costs and upkeep, and compare ring ownership and transfer with the player-scoped implementation.
- [OPEN] **T16** Trace curse callers and expiry through reload, and verify dungeon rewards against defeated, retreated, absent and failed-spawn guardians.

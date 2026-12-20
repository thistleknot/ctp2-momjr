# Critique — evidence receipts (Abyss campaign)

## 2026-12-19 14:57 PST — Waves 4, 6, 7, 8 DONE (mod-only complete; runtime NOT TESTED)

- **Wave 4 (`S4-1..S4-3`):**
  - Installed 8 item `ICON_UNIT_*.tga` (`cand_1.tga`) and 7 unit `ICON_UNIT_*` + `SPRITE_*` pairs (`cand_2.tga` for `DARK_QUEEN` and `DARK_DWARF_CROSSBOW`, `cand_1.tga` for the other 5).
  - Fixed `MAKESPR_PY` in `tools/build_sprites.py` (`Path(__file__).resolve().parent / "makespr.py"`). Built 20/20 sprites with 0 errors (`GU184.SPR`..`GU190.SPR` appended to `newsprite.txt`; `GU109.SPR` and `GU110.SPR` headers repaired).
  - Updated `momjr_csv/units.csv`: `War Troll` & `War Mammoth` -> `chaos` (D9), `Floating Island` & `Sprites` rewired to dedicated icons/sprites, 8 items wired to `ICON_UNIT_*`, and 5 Wave 4 units appended (`Dark Dwarf Warrior`, `Dark Dwarf Crossbow`, `Dark Dwarf Runesmith`, `Werewolf`, `Dark Queen`). `Death Knight` and `Drow` marked `CantBuild` via `nonbuildable_rogues`.
- **Wave 6 (`S6-1..S6-8`):**
  - Created `mom_abyss_stage.slc`, `mom_abyss_portal.slc`, `mom_abyss_wardens.slc`, `mom_abyss_dungeons.slc`, `mom_abyss_queen.slc`, `mom_abyss_curses.slc`, `mom_abyss_balance.slc` (using `CreateUnitFull` for all player-0 spawns, `GameOver(player, 1)` for victory, saved SLIC arrays for timed curses/blessings).
  - Updated `mom_items.slc` (`MomRingMightStacks` re-apply on `BeginTurn`), `scenario.slc` includes, and `scen_str.txt` (`ID_MOM_MSG_*` before the generated marker).
- **Wave 7 (`S7-1..S7-5`):**
  - Created `specs/heroes-use-cases.md` (`SUC-HERO-01..04`); updated `specs/hero-scarcity.md` Disposition to `Superseded by specs/heroes-use-cases.md, D20`.
  - Appended 35 MoM heroes from `heroes.csv` (excluding 12 D21 non-hero rows) to `units.csv` & `mod_policy.json` (`unit_roles.heroes` now 44 total, all `CantBuild`, reusing existing unit sprites per D22); added `mom_abyss_heroes.slc`.
- **Wave 8 (`F8-1..F8-3`):**
  - `ctpedit.py mom-build` (`CTP2_MOD=mom CTP2_MOM_NARROW_PROJECTION=1`): `MoM ShieldHunger QA passed for 132 source rows; published 5 changed output(s)` (`Units.txt` now 133 `UNIT_` blocks, append-only prefix preserved).
  - `validate_scenario.py --scenario Scenarios/mom/scen0000`: `all scenario gates pass` (0 failures).
  - `exe_has.py` on `mom_abyss_*.slc` vs `ctp2.exe`: 0 missing engine builtins (only the 9 `MomAbyss*`/`MomSummon*` SLIC functions).
  - `build_mod_zip.py`: `720 files -> H:\Program Files(x86)\Activision\Call To Power 2\Scenarios\mom\mom.zip (6117261 bytes)`.
  - Coverage matrix written to `specs/abyss-coverage-matrix.md`. Wave 9 (binary/engine items) deferred per operator instruction.

## 2026-12-19 14:14 PST — Wave 2 gate lifted + S5-S static engine receipts

- **Operator directive:** Gate lifted ("don't gate on me, just go with what you think works... work from the requirement/specs I've provided until done"; no-headless order remains in force).
- **Wave 2 (`S2-1`, `S2-2`, `S2-5`, `S2-6`) closed:**
  - `S2-1` Art picks: `cand_2` for `DARK_QUEEN` and `DARK_DWARF_CROSSBOW`; `cand_1` for all other 13 subjects (`POTION_HEALING`, `POTION_POISON`, `POTION_GREEK_FIRE`, `POTION_TORCH`, `RING_MIGHT`, `WAND_FIREBALLS`, `SCROLL_FIREBALL`, `SCROLL_LIGHTNING`, `DARK_DWARF_WARRIOR`, `DARK_DWARF_RUNESMITH`, `WEREWOLF`, `FLOATING_ISLAND`, `SPRITES`).
  - `S2-2`, `S2-5`, `S2-6`: D1–D26 defaults recorded in `interpretations.md`; `AB-REQ-03` and `SUC-ABY-07` step 4 updated to 4 warden sites (2 Lich + 2 Vampire).
- **Wave 5 (`S5-S`) `[static]` engine source receipts (`H:\Games\civctp2-test-agg\ctp2_code`):**
  - `CreateUnit` vs `CreateUnitFull`: `slicfunc.cpp:3294` dereferences `g_player[owner]->GetGovernmentType()` before its null check at `:3323`; `slicfunc.cpp:8284` (`Slic_CreateUnitFull`) null-checks `if(!g_player[owner] || !g_theWorld || !g_theWorld->GetCell(pos)) return SFN_ERROR_OK;` first. **Decision:** use `CreateUnitFull` for all player-0 spawns.
  - `SetVeteran` / `UnsetVeteran`: `slicfunc.cpp:7302-7353`, `UnitData.cpp:5778-5785` fires `250UnitGainedVeteranStatus`.
  - `ModifyUnitStat` & save/load: `slicfunc.cpp:7982`, PR #470 modifiers are transient; SLIC globals/arrays/timers are saved (`SlicEngine.cpp:380-405, 430-443`). **Decision:** D16 array + `BeginTurn` re-apply.
  - Movement/teleport/kill/capture hooks: `GameEventDescription.h:124` (`CaptureCity`), `:131` (`MoveUnits`), `:136` (`KillUnit`), `:226` (`Teleport`). No dedicated `GoodyHut` SLIC event; dungeon entry checked on `MoveUnits` at tracked dungeon coordinates.
  - City output write: `slicfunc.cpp:3026-3050` are getters only -> real Famine deferred to Wave 9 (D5).
  - Diplomacy & orders: `slicfuncai.cpp:1045-1066` (`Slic_ChangeDiplomaticState`), `slicfunc.cpp:2115-2168` (`Slic_AddOrder` -> `EnterMovePath` / `AddOrders`).
  - Victory: `slicfunc.cpp:4244-4265` (`Slic_GameOver(player, 1)` calls `g_player[player]->GameOver(GAME_OVER_WON_SCENARIO, -1)`).
  - Runtime: **NOT TESTED** across all items per no-headless order.

## 2026-12-19 14:04 PST — S3-3 narrow projection integrated, QA'd, published, and zipped: DONE

- **Control-plane fix:** `momjr_csv/units.csv` row 85 (`Sprites`) updated from `with Forester; retains the source Flying and forest-guidance roles` to `with flight; its source forest-guidance ability is unavailable`.
- **Pipeline integration:** `tools/moo_qa_pipeline.py` now includes `_extract_brace_block`, `_upsert_brace_blocks`, and `project_s3_3_narrow(generated, target)` wired into `build_mom()` under `CTP2_MOM_NARROW_PROJECTION=1` (with `CTP2_MOM_NO_PUBLISH=1` for staged dry-runs).
- **Idempotence & prefix checks (staged):**
  - `IDEMPOTENCE_DIFFS: []` (running `project_s3_3_narrow` twice produces identical bytes across the entire tree).
  - `PREFIX Units: 91 -> 93 prefix_ok=True` (`UNIT_FLOATING_ISLAND`, `UNIT_SPRITES` appended after `UNIT_SCROLL_LIGHTNING`).
  - `PREFIX Advances: 144 -> 144 prefix_ok=True`, `Buildings: 21 -> 21 prefix_ok=True`, `Wonders: 23 -> 23 prefix_ok=True`, `TileImp: 25 -> 25 prefix_ok=True`.
  - `GATED_SLC_HITS: []`, `FORESTER_UNITS_HITS: 0`, `SPRITES_DESC_OK: True`.
- **Staged QA & publish:** `CTP2_MOD=mom CTP2_MOM_NARROW_PROJECTION=1 python -I tools/ctpedit.py mom-build` exited 0:
  - `MoM ShieldHunger QA passed for 92 source rows; published 6 changed output(s) to H:\Program Files(x86)\Activision\Call To Power 2\Scenarios\mom\scen0000.`
  - Published files: `default/gamedata/Advance.txt`, `default/gamedata/mom_gating.slc`, `default/gamedata/uniticon.txt`, `default/gamedata/Units.txt`, `english/gamedata/gl_str.txt`, `english/gamedata/Great_Library.txt`.
  - `mom_audit.py`: staged failures (6) matched the live baseline (6) (`[gl-completeness]` 8 items missing GL sections, `[cross-refs]` `ICON_TILEIMP_PROCESSING_TOWER` 3 refs, `[spr-files]` `GU109.SPR`/`GU110.SPR` header).
- **Live scenario validation & zip:**
  - `python -I tools/validate_scenario.py --scenario Scenarios/mom/scen0000` -> `all scenario gates pass (newsprite grammar, ident charset, reserved tokens, string-ref integrity, string grammar, alertbox arms, gl_str grammar, faction gating)` (0 failures, down from 5).
  - `python -I tools/build_mod_zip.py --repo Scenarios/mom --out Scenarios/mom/mom.zip` -> `690 files -> H:\Program Files(x86)\Activision\Call To Power 2\Scenarios\mom\mom.zip (5952933 bytes)`.
- **14-file live-vs-regen drift disposition:**

| File | Live vs Regen delta | Disposition | Reason |
|---|---|---|---|
| `default/gamedata/Units.txt` | +290/-172 (2 spell units + 156 `ShieldHunger`/stat diffs) | **Narrowly projected** | Appended `UNIT_FLOATING_ISLAND` & `UNIT_SPRITES` at tail; preserved existing 91 units' live stats/ShieldHunger. |
| `default/gamedata/Advance.txt` | +2/-1 (`ADVANCE_CHIVALRY` Cost + `Prerequisites ADVANCE_TRADE`) | **Narrowly projected** | Added `Prerequisites ADVANCE_TRADE` to `ADVANCE_CHIVALRY`; preserved live `Cost 2300`. |
| `default/gamedata/uniticon.txt` | +138/-0 (`ICON_UNIT_FLOATING_ISLAND`, `ICON_UNIT_SPRITES`, etc.) | **Narrowly projected** | Appended `ICON_UNIT_FLOATING_ISLAND` & `ICON_UNIT_SPRITES`; preserved existing icons. |
| `default/gamedata/mom_gating.slc` | +9/-5 (nonbuildable + sphere blocks + comments) | **Narrowly projected** | Added `UNIT_FLOATING_ISLAND` & `UNIT_SPRITES` to the `UNIT_LAMP` nonbuildable check (`return 0;` before sphere checks). |
| `default/gamedata/mom_summon.slc` | +952/-1955 | **Preserved live** | Full regen drops live summon review & confirmation flow (`specs/magic-ui-architecture.md:110`). |
| `default/gamedata/mom_spellbook_cast.slc` | +2906/-404 | **Preserved live** | Coupled to summon review & confirmation flow; full parity deferred. |
| `default/gamedata/mom_spellbook_chaos.slc` | +243/-36 | **Preserved live** | Coupled to summon review & confirmation flow; full parity deferred. |
| `default/gamedata/mom_spellbook_death.slc` | +227/-36 | **Preserved live** | Coupled to summon review & confirmation flow; full parity deferred. |
| `default/gamedata/mom_spellbook_life.slc` | +230/-47 | **Preserved live** | Coupled to summon review & confirmation flow; full parity deferred. |
| `default/gamedata/mom_spellbook_nature.slc` | +295/-48 | **Preserved live** | Coupled to summon review & confirmation flow; full parity deferred. |
| `default/gamedata/mom_spellbook_sorcery.slc` | +191/-40 | **Preserved live** | Coupled to summon review & confirmation flow; full parity deferred. |
| `default/gamedata/mom_magic.slc` | +1/-1 (em-dash vs hyphen in comment) | **Preserved live** | Comment-only punctuation diff. |
| `default/gamedata/concept.txt` | +137/-1 (GL concept entries) | **Preserved live** | Unrelated to S3-3; deferred to full generator parity. |
| `default/gamedata/tileimp.txt` | +1/-3 (portal comment & trailing newline) | **Preserved live** | Comment/whitespace-only diff; preserves portal comment. |

- **Runtime:** NOT TESTED (per operator no-headless order).

## 2026-12-19 13:17 PST — S3-3 paused checkpoint

- Scratch CTPEd QA `qa-resume2.log` exited 0 with 92 source rows checked and zero mismatches. Scenario validator passed; two audit failure categories matched the scratch baseline: unresolved uniticon text references and incorrect GU109/GU110 sprite headers. QA was run before the latest regeneration and does not validate the projected candidate.
- The full generator regressed live `mom_gating.slc` owner bounds and dwarf terrain handling from commits 6522bc8, 7e5b345, 4de1ad8 and 298a2e4. These were backcast into parent `tools/ctp2_generator.py`; scratch regeneration and Python compilation passed, and the regenerated gating diff retained the new spell-only restrictions. These edits coexist with earlier uncommitted generator changes.
- Full generation also removed the live summon review and confirmation flow required by `specs/magic-ui-architecture.md:110`, replacing it with immediate commitment. The single S3-3 Oracle consultation recommended a narrow projection, preserving existing unit fields and summon, cast and sphere menu scripts. Full generator parity remains an independent prerequisite for wholesale regeneration.
- Scratch `.tmp/partial-candidate/project.py` copied from live and projected Floating Island and Sprites, their icons and localizations, the Chivalry Trade prerequisite, and spell-only nonbuildable rules into `.tmp/partial-candidate/scen0000`. Its Sprites description notes unavailable forest guidance. The helper is not integrated into the normal generator or pipeline and refuses a second run on the same tree. Integrate a repeatable, idempotent normal path before publishing.
- Deterministic scenario validation returned `all scenario gates pass`. Record prefixes held for Units 91 to 93, advances 144 to 144, buildings 21 to 21 (`IMPROVE_`), wonders 23 to 23 and tile improvements 25 to 25. Summon, cast, and five sphere menu scripts matched live hashes. The priest confirmation, pending choice and mana guard were present. A scratch search found no gated builtin or Forester identifier in scenario SLIC and Units.txt. These checks do not establish runtime behavior.
- Resume: reconcile the projection with the existing generator or pipeline, update source Sprites description, rerun QA on the final candidate, verify idempotence, complete all 14 drift dispositions and text/cross-reference checks, rebuild and inspect `mom.zip`, then publish only after acceptance. Live scenario was not published. Existing dirty mod files and user tile changes remain in place. No game, headless probe, binary or userprofile change was made in this resumed iteration.
- Operator constraints remain: no game launch, headless testing or binary changes; deterministic assertions allowed; use Scout recon and Fighter/Ranger execution with deterministic-watchdog for long work. One Oracle consultation per task iteration set; replan the governing system use case when revised attempts are exhausted. SUC-ABY-15..17 are draft design, with implementations open.

## 2026-12-19 — portal defenders and faction direction

The operator connected the axe warrior and winged images to Valkyries summoned primarily for portal defense with Paladins, and the vampire image to the unrepaired breach. The operator described collective welfare and service to higher authority, Lich and Death Knight power agreements, independent vampires as lawful evil or chaotic evil, and werewolves as chaotic neutral and hostile to vampires. Source: current conversation and docs/references/abyss.md. Existing Lich and Vampire warden roles remain in force. Summoning, diplomacy and hostility require design and evidence. S-DESIGN-1 through 3 track the work.

## 2026-12-19 — paused S3-3 checkpoint

- Scratch generation `Scenarios/mom/.tmp/regen/pass4-S3-3.log` completed. Prior executor reported prefix checks passed for units 91 to 93, advances 144, buildings 21, wonders 23 and tile improvements 25, and scratch scenario validator passed. Re-run or locate raw receipts before acceptance.
- Parent harness `tools/ctp2_generator.py` carries the tail ordering change. `tools/moo_qa_pipeline.py` now includes items in zero-ShieldHunger roles and R19. Both contain existing work and must be preserved. Scratch generator outputs are inputs to CTPEd QA, not final ShieldHunger values.
- An isolated `mom-build` was started against `.tmp/regen/scen0000` and a copied `.tmp/regen/qa-csv`. It was stopped on the operator pause before QA completed. Log `.tmp/regen/qa-S3-3.log`; staging `.qa-staging/b9400ceba05c4772b89209229ddf71ee`. The tracked live scenario status remains unchanged. No runtime launch or live publication occurred. Resume by checking no process remains, then finish isolated QA and classify the 14 live differences before publishing. Automatic cross-session watchdog notification has not been verified.
- S5 static partial evidence from Scout, aggregate `H:/Games/civctp2-test-agg/ctp2_code`: `gs/events/GameEventDescription.h:124,136` defines CaptureCity and KillUnit; `gs/slic/slicfunc.cpp:3506` exposes KillUnit, and `:1524` sets capture priority rather than direct ownership. `UnitData.cpp:5778-5785` triggers veteran SLIC message and `slicfunc.cpp:7302-7314` exposes SetVeteran. City functions `slicfunc.cpp:3026-3050` are getters; no output setter was found, so actual Famine is deferred. `SlicEngine.cpp:3068-3072` exposes DifficultyDB, while its usable field syntax and runtime remain unverified. `slicfunc.cpp:1978-1985` exits to shell, and no victory declaration or plane-change event was identified. The proposed victory fallback is a message and won flag. All runtime claims are NOT TESTED; remaining S5 questions stay open.
- Art approval and remaining design defaults await the operator. No art was installed. Escalation: Scout recon, Fighter/Ranger execution, deterministic-watchdog for long work, one Oracle consult per task iteration set, and governing system-use-case replan after exhausted attempts.

<!-- Skill: plan-todo. Append-only; newest at the bottom. Plan: .tmp/plan.md. -->

## 2026-12-18 — the Abyss is the existing second plane

- [observed] Operator: "Abyss IS meant to be the 2nd plane (which already works ... do not introduce a 3rd means, keep it at the existing 2)".
- Effect: there is no third-plane design. The governing disposition in `specs/abyss-use-cases.md` replaces the "defer the Abyss" lines in `specs/dual-maps.md`.
- Disposition: CLOSED. Recorded in `interpretations.md`.

## 2026-12-18 — Astra partition received

- [observed] `.tmp/astra/run.log`: `model: gpt-6.3-astra`, exit 0. `.tmp/astra/unit-partition.md`: 26 + 5 + 53 = 84 units.
- [observed] Pass 2 proposed Alorra, Centaurs, Elven Archers and Centaur Bowman moving Nature to Life, and Drow moving Chaos to Life.
- [observed] Operator: "drow to death", then "actually drow to chaos"; "minotaurs to chaos". Dwarves stay neutral.
- Effect: Drow and Minotaurs stay in Chaos. Astra's Drow-to-Life move is rejected.
- Disposition: CLOSED for Drow and Minotaurs.

## 2026-12-18 — school-first frame

- [observed] Operator: "masters of magic doesn't really have races ... we have schools of magic"; "we gate by what advances civs can build and those advances unlock races (but we would need to prevent civs from getting some advances from towers)".
- Effect: tribes are schools of magic, and race is a separate axis gated by advances. The four elf and centaur moves to Life in SUC-ABY-09 mix the two axes. **Rejected candidate:** "move races into the matching school". Kill condition: the operator's statement that MoM organises by school, not race.
- Disposition: OPEN as ABY-T1 (revert the moves) and ABY-T2 (exclude race and tribe gates from hut payouts).

## 2026-12-18 — spell learning rules from the Prima guide

- [observed] OCR of guide pages 181–185 (`.tmp/mompdf/primas-pdf169-190-ocr.md`) and `.tmp/mompdf/spellbook.md`: spells must be researched; rarity limits depend on the number of books; Spell of Mastery costs 60,000.
- [unknown] The exact "two books / three books" sentence: OCR read it as "tuobooksof". It has not been checked against the printed page.
- [unknown] Whether research actually runs in the game.
- Disposition: OPEN, carried as SUC-ABY-12 (draft) and BR-ABY-06..08.

## 2026-12-18 — scheduled arXiv extraction checked (outside this workspace)

- [observed] `vet_descriptions.py` over the 30 newest `papers/post_processed/*.csv`: `TOTAL newest 30 papers: images=566 empty=0`; description length min 61, median 644 characters.
- [observed] Direct Qwen3-VL-4B probe on a scanned page: `cold 18.8 s | status 500 | chars 0`, then `warm 71.5 s | status 200 | chars 2843`.
- [observed] `extraction_runtime.py:57` `PDF_OPTIONS = ['--no-ocr']`.
- Effect: the scheduled pipeline describes images in arXiv papers, which works. Scanned books fail because OCR is off and page-sized VLM calls take close to the 120 s timeout. The cause of the cold HTTP 500 is unknown; its body was not read.
- Disposition: PARKED as ARX-1, not authorized.

## 2026-12-18 — new art subjects and the unpaired icon audit

- [observed] Operator: "we should definitely have werewolves"; "if you want to create dark dwarves, now would be a good time"; "generate any images for our wands, scrolls, rings, potions and any other elements added in recent commits that we didn't pair with icons"; ComfyUI at `192.168.3.17`.
- [observed] `curl http://192.168.3.17:8188/system_stats` returned `comfyui_version: 0.33.2`.
- [observed] `git log -p` since 2026-12-01: 8 items with `DefaultIcon ICON_UNIT_LAMP`; `ICON_UNIT_FLOATING_ISLAND` points to `ICON_UNIT_AIRSHIP.tga`; `ICON_UNIT_SPRITES` points to `ICON_UNIT_AIR_ELEMENTAL.tga`.
- [observed] Incumbent tools: `tools/zimage_graph.py` (`COMFY_HOST = "http://192.168.3.17:8188"`, preset `regenerate`), `tools/make_vessel_art.py` (TGA format contract: 160x120, 16bpp, 38418 bytes).
- [observed] Codex art run: `ERROR: You've hit your usage limit ... try again at 7:39 PM.` `CODEX_EXIT=1`. Nothing was written to `.tmp/art/` except `run.log`.
- Effect: dark dwarves (Chaos) and the werewolf (tribe undecided) were added to SUC-ABY-09 as art-only rows. No unit rows were added to `units.csv`.
- Disposition: superseded by the receipts below. The art moved to Sonnet (todo S1-1..S1-3); Codex is no longer needed.

## 2026-12-18 — CORRECTION: Floating Island and Sprites are not in the tree

- [observed] `grep -c "UNIT_FLOATING_ISLAND\|UNIT_SPRITES"` gives `Units.txt:0` and `uniticon.txt:0`.
- [observed] The earlier audit read them from `git log -p`, which included the regeneration commit `2d3f88b`. That commit was later undone by `2b63af7`.
- Effect: the earlier statement that "Floating Island borrows the Airship icon" described a reverted commit, not the live tree. Both units need a unit row and art (S3-3, S1-2).
- Disposition: CLOSED, corrected.

## 2026-12-18 — Validator baseline (live tree)

- [observed] `python -I tools/validate_scenario.py --scenario Scenarios/mom/scen0000`:
```
FAIL Units.txt: spell-only unit UNIT_FLOATING_ISLAND declared in policy but not emitted
FAIL Units.txt: spell-only unit UNIT_SPRITES declared in policy but not emitted
FAIL Units.txt: noncombat spell-only unit UNIT_FLOATING_ISLAND declared in policy but not emitted
FAIL Units.txt: noncombat spell-only unit UNIT_FLOATING_ISLAND declared in policy but not emitted
FAIL Advance.txt: ADVANCE_CHIVALRY lost its control-plane prerequisite ADVANCE_TRADE
5 failure(s).
```
- [observed] `Advance.txt:1069` gives `Prerequisites ADVANCE_FEUDALISM` only; `momjr_csv/advances.csv` row `Chivalry,,Feu,Tra`.
- Effect: these 5 failures existed before this campaign. Wave 0 compares against this list, and Wave 3 fixes them.

## 2026-12-18 — Installed exe builtin check (OQ-ABY-12, string presence only)

- [observed] `exe_has.py` on `ctp2.exe` and `ctp2-dbg.exe` (both 2026-12-16), with known-present controls `CreateUnit`, `AddGold` and `KillUnit` reading `present`:
```
present: CreateUnit AddGold KillUnit ModifyUnitStat DamageUnit HealUnit BeginTargetModeEx VerticalButtons UniformButtonWidth GetUnitByIndex CreateCity SetVeteran CantBeAttacked
ABSENT : GetUnitHPMaxMod CityHasUserFlag SetGlobalRadar Forester AddStatModifier NoHeal
```
- [observed] Across all `scen0000/default/gamedata/*.slc`: `TOTAL missing names: 39`. Every one is a function the mod defines itself (`Mom*`, `tut2_main.slc` helpers). No engine builtin the mod calls is missing.
- Limit: a name present in the exe shows the builtin is registered. It does not show what it does for player 0, or that its effect survives a save. OQ-ABY-08 (`CreateCity` for player 0) and OQ-ABY-03 (saving) remain runtime probes.

## 2026-12-18 — Elements to process (art batch; prompts and commands in critique-todo.md Wave 1)

| # | Element | In tree now | Needs | Seed / base art |
|---|---|---|---|---|
| 1 | `UNIT_POTION_HEALING` | yes, `DefaultIcon ICON_UNIT_LAMP` | icon | none (text-to-image) |
| 2 | `UNIT_POTION_POISON` | yes, lamp icon | icon | none |
| 3 | `UNIT_POTION_GREEK_FIRE` | yes, lamp icon | icon | none |
| 4 | `UNIT_POTION_TORCH` | yes, lamp icon | icon | none |
| 5 | `UNIT_RING_MIGHT` | yes, lamp icon | icon | none |
| 6 | `UNIT_WAND_FIREBALLS` | yes, lamp icon | icon | none |
| 7 | `UNIT_SCROLL_FIREBALL` | yes, lamp icon | icon | none |
| 8 | `UNIT_SCROLL_LIGHTNING` | yes, lamp icon | icon | none |
| 9 | Dark Dwarf Warrior | no unit row | sprite master + icon + unit row | `SPRITE_DWARF_WARRIOR.tga`, `ICON_UNIT_DWARF_WARRIOR.tga` |
| 10 | Dark Dwarf Crossbow | no unit row | sprite + icon + row | `SPRITE_DWARF_CROSSBOW`, `ICON_UNIT_DWARF_CROSSBOW` |
| 11 | Dark Dwarf Runesmith | no unit row | sprite + icon + row | `SPRITE_DWARF_RUNESMITH`, `ICON_UNIT_DWARF_RUNESMITH` |
| 12 | Werewolf | no unit row | sprite + icon + row | none (text-to-image) |
| 13 | `UNIT_FLOATING_ISLAND` | declared in policy, not emitted | sprite + icon + row (S3-3) | none |
| 14 | `UNIT_SPRITES` | declared in policy, not emitted | sprite + icon + row (S3-3) | none |

Items keep `SPRITE_LAMP` on the map unless the operator decides otherwise (S2-2). Style reference: `momjr_csv/style_anchors.json`. Preferred: TEMPLAR, FREYA, DWARF_RUNESMITH, TROLL, WARBEARS, WAR_MAMMOTH, STORM_GIANT (painted look). Judge candidates at 96x72, never zoomed.

## 2026-12-18 — Easter-egg classes from the commit history (231 mod commits since 2026-07-15)

Commits per dimension: `Units.txt` 24, `uniticon.txt` 14, `newsprite.txt` 7, `*.slc` 59, `english/gamedata` 44, `graphics` 37, `tools/uiwalk` 47, `validate_scenario.py` 17 (harness), `mom.zip` 63, `momjr_csv` 7.

Each class below shipped at least once and was found only by launching the game or by the operator. Each has a check Sonnet must run.

| Class | Where it bit | What the player saw | Check to run |
|---|---|---|---|
| Generator emits a token the exe cannot parse | `e0aaa08` (`Forester`) | load abort `Units.txt:310: } is not a member of MovementType` | S0-3 / S3-2 builtin and field check against the installed exe |
| Generator emits a SLIC builtin the exe lacks | `2b63af7` | `No function named GetUnitHPMaxMod` at `mom_spellbook_cast.slc:619` | same |
| Hand edit to a generated file | `49b7322` (items in `Units.txt` only) | none yet: the next regeneration silently deletes the items | S0-2 regeneration diff; S3-1 |
| Control plane and tree drift after a restore | `2b63af7` | validator 5 FAIL; spell units missing | S0-1 baseline |
| String value with a real newline or a stray quote | `c6456dc` (14 strings) | `scen_str.txt line 132: Error` at load | validator `check_string_grammar` |
| SLIC write to a property that does not exist | `c6456dc` (gold) | syntax error reported 2 lines below the real line | read the line above any SLIC compile error |
| Owner read on a unit owned by -1 | `c6456dc` (KillUnit handler) | `-1 is not a valid player index` | test the unit type before reading `.owner` |
| Generator default template fills unset fields | `b94c9de` (Lamp could pillage) | an item with Attack 10, CanPillage, martial law | `check_vessel_units`; use the vessel template for every item |
| Alertbox arm ceiling (5) and Close-first order | `204ed1b` | a box with no Close button that cannot be dismissed | `check_alertbox_arms`. **Open:** the `j` menu now uses `VerticalButtons`; check whether that gate still models it |
| Case-sensitive glob drops `.TGA` art from commits | `43a0bee` (19 portraits) | missing art on a fresh checkout | `git status` after install; compare the zip listing |
| Missing or truncated TGA | `98f3893` | missing art in game; the engine's warnings go to a console that never attaches | validator gate 12 `check_tga_assets`; `runs/engine_stdout.log` |
| Unit, advance or building record inserted mid-file | standing rule (saves store DB indices) | an old save loads the wrong units or advances | the `^UNIT_` prefix check (S3-3); load `QUICKSAVE-Freya` (S4-4) |
| Sprite id renumbered | `newsprite.txt` ids are baked into filenames | wrong sprite on the map | append ids only (next 184); both `GU%.2d` and `GU%.3d` names |
| SLIC bytecode cached in a save | same-version saves replay old SLIC | a fixed script still errors on an old save | test from a new game, or `/reloadslic` then re-save |
| `mom.zip` stale | not rebuilt after `49b7322`, `c395225` | players get the old mod | S4-3 in the same commit |
| Message interpolation | `{Arr[Idx]}` drops the message; button labels never interpolate | a silent missing message, or a literal `{x}` on a button | use plain `{scalar}` in bodies only |

## 2026-12-18 — Oracle review of the use cases (Opus; replaces the Astra review step)

**Verdict: APPROVED WITH CHANGES.** SUC-ABY-09, -10 and -12 can proceed after the changes below. SUC-ABY-01..08 and -11 stay gated by the runtime probes and the Wave 2 decisions. The design is sound; the gaps are sequencing and save-safety, not concept.

- **R1 (SUC-ABY-09, school-first).** Revert the four Nature-to-Life moves. Tribes are schools of magic; race is a separate, advance-gated axis. [observed] `momjr_csv/race_units_wiki.csv` already has a `race` column (`ident,name,race,...`), so the race axis exists in data and does not need inventing. Kill condition for the rejected candidate "move races into the matching school": the operator's "masters of magic doesn't really have races ... we have schools of magic".
- **R2 (BR-ABY-07).** Hut and dungeon payouts must exclude race and tribe gate advances. Name the mechanism: `GoodyHutExcluded` in `Advance.txt`. Add an OQ row that tests it: enter 20 huts and confirm no gate advance is granted.
- **R3 (new requirement, append-only).** Every new unit, advance or building (dark dwarves, werewolf, guardian, wardens, items) is appended after every existing record, and `QUICKSAVE-Freya` must load afterwards. The draft has no save-safety requirement.
- **R4 (new requirement, regeneration first).** Mod changes go through the control plane and regeneration, and regeneration must not emit any builtin or field missing from the installed exe. Without this, every SUC implementation repeats `2b63af7`.
- **R5 (OQ-ABY-10, answered).** No Turn Undead exists in `spells.csv`, `units.csv` or the SLIC. Life has `SPELL_DISPEL_EVIL` and `SPELL_HOLY_WORD`. SUC-ABY-08 binds the "blessed powers fail on undead in the Abyss" rule to those two spells and to healing (`SPELL_HEALING`, `SPELL_MASS_HEALING`). Disposition: CLOSED.
- **R6 (OQ-ABY-12, partly answered; OQ-ABY-08 now feasible).** `CreateCity`, `SetVeteran`, `ModifyUnitStat`, `DamageUnit` and `HealUnit` exist in the installed exe, so wardens as cities and timed veteran buffs are no longer blocked by a missing verb. They remain runtime probes: player 0 behaviour, and save survival.
- **R7 (SUC-ABY-11, save survival).** Stat modifiers from engine PR #470 are not saved. A timed buff must keep its timer in a SLIC array (SLIC globals are saved) and re-apply on `BeginTurn` after a load. Otherwise a reload silently ends every buff.
- **R8 (items spec name drift).** `specs/items-and-vessels.md` names `AddStatModifier` (absent from the exe). The shipped `mom_items.slc` calls `ModifyUnitStat` (present). Fix the spec to match.
- Not changed: the portal staging by age bands, the single tower pair (OQ-ABY-02), and the domain rule's shape are consistent with the engine facts in `specs/dual-maps.md`.
- Disposition: R1–R4, R7 and R8 OPEN as todo S1-4. R5 CLOSED. R6 recorded.

## 2026-12-18 — Unclaimed working-tree changes found (not from this campaign)

- [observed] `git status` in the mod repo: ` M scen0000/default/graphics/tiles/abyss555.til`, ` M scen0000/default/graphics/tiles/abyss565.til` (2,868,798 to 2,781,302 bytes).
- [unknown] Who changed them, and why. This campaign did not touch them.
- Disposition: OPEN. Sonnet must not commit them in S4-5 without asking the operator.

## 2026-12-18 — Wave 0 receipts (Sonnet)

### S0-1 validator baseline: DONE
- Command: `python -I tools/validate_scenario.py --scenario Scenarios/mom/scen0000`
- Decisive line: `5 failure(s).` The 5 lines match "Validator baseline" above exactly; no new failure.
- Verdict: PASS (baseline recorded, nothing changed).

### S0-2 regeneration drift: DONE (scratch run, live tree untouched)
- Method: `scen0000` copied to `.tmp/regen/scen0000`; generator run with `CTP2_GENERATOR_SCENARIO_DIR=<that copy>`, `CTP2_MOM_QA_STAGE=1`, `CTP2_SKIP_WORKBOOK_EXPORT=1`. `ctpedit mom-build` was NOT used: it runs Excel QA and publishes the live Units.txt.
- Decisive lines: `EXIT=0`; `LIVE_TREE_STATUS_UNCHANGED` (git status hash identical before and after).
- Caveat: the QA flag skips the CTPEd ShieldHunger transform, so `ShieldHunger` differences in the diff are expected noise, not drift.
- 19 files differ (Units, uniticon, Advance, concept, tileimp, 8 SLIC files, 4 string files, UnitBuildLists, Great_Library, gl_str).
- **Unit order, live vs regenerated:**
```
LIVE : ... UNIT_MINOTAUR_CROSSBOW UNIT_SETTLER UNIT_PEASANTS UNIT_CITY UNIT_POTION_HEALING ... UNIT_SCROLL_LIGHTNING
REGEN: ... UNIT_MINOTAUR_CROSSBOW UNIT_FLOATING_ISLAND UNIT_SPRITES UNIT_SETTLER UNIT_PEASANTS UNIT_CITY
```
- Finding 1: the 8 items are dropped by regeneration (confirms they are hand-added).
- **Finding 2 (save-safety):** regeneration puts Floating Island and Sprites BEFORE `UNIT_SETTLER`, which shifts the indices of Settler, Peasants and City by 2. Wave 3 must append them after the last existing unit, or the old save breaks. This is the append-only rule in action.
- Verdict: PASS (drift measured). S3-1 and S3-3 inputs recorded.

### S0-3 builtins in the regenerated SLIC: DONE
- Command: `exe_has.py <exe> .tmp/regen/scen0000/default/gamedata/*.slc` against `ctp2.exe` and `ctp2-dbg.exe` (identical result).
- Decisive lines (engine builtins, not mod-defined `Mom*`):
```
NOT IN EXE: CityHasUserFlag, ClearCityUserFlag, SetCityUserFlag, SetGlobalRadar,
            GetUnitHPMaxMod, GetUnitHP, GetUnitMaxHP, GetUnitDefense, GetUnitOffense, IsUnitElite
(all used in mom_spellbook_cast.slc)
```
- `Forester` count in regenerated Units.txt: 0 (already dropped via units.csv).
- Finding: 10 engine builtins in one file, `mom_spellbook_cast.slc`. S3-2 gates exactly this file's output.
- Verdict: PASS (the Wave 3 input is exact).

## 2026-12-18 — Wave 1 receipts (Sonnet)

### S1-1 driver and smoke test: DONE
- Files: `.tmp/art/gen_art.py`, `.tmp/art/subjects.csv`, later `.tmp/art/build_review.py`.
- Three defects fixed on the way, each from a real server error:
  1. `HTTP 400 missing_node_type: Node 'FastUnsharpSharpen' not found` -> the preset's `sharpen` set to 0 (the final BOX downsample hardens edges instead).
  2. `RuntimeError: Error in image processing: 'mask_blur'` (BiRefNetRMBG) -> every optional input must be sent explicitly over the API; defaults now supplied.
  3. `FileNotFoundError ... _seeds\_mask.png` -> directory created where the mask is written.
- Decisive line: `[POTION_HEALING] ok 37s`; `stat -c %s cand_1.tga` -> `38418`; header bytes 12..17 = `160 0 120 0 16 0` (160x120, 16bpp, descriptor 0).
- Verdict: PASS.

### S1-2 round 1: 9 of 14 made, 5 BLOCKED by a server fault
- Command: `python -I gen_art.py --budget-min 15` (log `.tmp/art/round1.log`), 38 s per image.
- Made (all 38418 bytes): POTION_HEALING, POTION_POISON, POTION_GREEK_FIRE, POTION_TORCH, RING_MIGHT, WAND_FIREBALLS, SCROLL_FIREBALL, SCROLL_LIGHTNING, DARK_DWARF_WARRIOR.
- Failed: DARK_DWARF_CROSSBOW (`BiRefNet produced no mask image`), then DARK_DWARF_RUNESMITH, WEREWOLF, FLOATING_ISLAND, SPRITES (`HTTP Error 400`).
- Discriminating evidence (the 400 is the server's, not the graph's; the same regenerate graph was accepted 8 times earlier in this batch):
```
loader_vae: exception_during_inner_validation
  [Errno 5] Input/output error: '/default-comfyui-bundle/ComfyUI/models/vae'
GET /object_info/VAELoader  -> 500 Internal Server Error  "Server got itself in trouble"
GET /object_info/UNETLoader -> 500 Internal Server Error  (same, 3 probes over 40 s, 18:14:08, :28, :48)
```
- Rival reading: our graph broke. Rejected: the graph is unchanged, and the failure is a filesystem read error on the server's model folder.
- Cause of the fault: [unknown]. The ComfyUI host (192.168.3.17) lost read access to its models directory mid-batch (likely a storage mount). It cannot be fixed from this machine.
- Verdict: BLOCKED (external). Resume point: after the server lists `GET /object_info/VAELoader` with HTTP 200, run `python -I gen_art.py` again; it skips the 9 existing subjects and needs about 3.2 min for the other 5.

### S1-3 review page: PARTIAL, DONE for the 9 candidates
- `.tmp/art/review.html` (520,187 bytes, 28 embedded images): a contact sheet and a 96x72 / 4x / "replaces" row per candidate. The 5 missing subjects show `NO CANDIDATE`.
- Artifact link (private to the operator): https://claude.ai/artifact/J7wNmm5ZGUkEvPCmcm5Du7
- Quality note (own reading, not the operator's): the dark dwarf warrior reads as a tall armoured knight with thin weapons, not a stout dwarf. The scrolls, potions and ring read clearly at 4x; judge them at 96x72.

### S1-4 spec revisions: DONE
- `specs/abyss-use-cases.md`: the four Nature-to-Life rows replaced by one "Nature (unchanged)" row; AB-REQ-11 (append-only) and AB-REQ-12 (regeneration first) added; BR-ABY-07 names `GoodyHutExcluded`; SUC-ABY-08 bound to Dispel Evil and Holy Word; SUC-ABY-11 stores timers in SLIC arrays; OQ-ABY-10 closed, OQ-ABY-12 partly answered, OQ-ABY-13 added.
- `specs/items-and-vessels.md`: the `AddStatModifier` line now names `ModifyUnitStat`.
- `interpretations.md`: three dated lines appended (school-first, dark dwarves Chaos / werewolf wanted, append-only).
- Verify: `grep -c "| Nature | Life |" specs/abyss-use-cases.md` -> `0`; `grep -n GoodyHutExcluded` hits BR-ABY-07; AB-REQ-11 and AB-REQ-12 present.
- Verdict: PASS.

## 2026-12-18 — Wave 1 closed (Sonnet)

### S1-2 round 2: DONE, 6 of 6 made (15 of 15 subjects)
- Cause of the earlier block, and the fix: the operator ran `./start.sh` on the host (`pve-m7330`), which removed and recreated the `comfyui` container so the `/mnt/external/models` bind mount was fresh. `docker start` of the old container kept a stale mount (my inference; the operator's restart cleared it).
- Probe after the restart: `VAELoader HTTP 200`, `UNETLoader HTTP 200` (18:40:17).
- Command: `python -u -I gen_art.py --budget-min 15` (log `.tmp/art/round2.log`).
- Decisive line: `6 generated, 0 failed, 48s per image` then `ROUND2_EXIT=0`.
- Sizes: DARK_DWARF_CROSSBOW, DARK_DWARF_RUNESMITH, WEREWOLF, FLOATING_ISLAND, SPRITES, DARK_QUEEN cand_1.tga all `38418 bytes`.
- The first image after the restart took 89 s (cold model load); the rest took 37–41 s.
- Verdict: PASS.

### S1-3 review page: DONE, 15 subjects, all with 96x72 and 4x views
- `.tmp/art/review.html` (858,969 bytes). Artifact (private): https://claude.ai/artifact/J7wNmm5ZGUkEvPCmcm5Du7 (version 2).
- Own reading (not the operator's pick): werewolf and Dark Queen read clearly at 160x120. The Dark Queen is wings and a long dark gown, not the cyan-eyed horned face in the reference; the dark dwarf warrior still reads as a knight.

### S1-5 Dark Queen candidate: DONE (cand_1 made).

### Wave 1 status: 5 of 5 tasks DONE. Next is the Wave 2 operator gate. Nothing installed, no scen0000 or momjr_csv change, nothing committed.

## 2026-12-18 — Operator review of round 1, art settings, and the Codex handoff

### Operator review of the candidates
- Dark Queen: "needs some more color". Dark dwarf crossbow: "looks like a rifle." Operator asked what model, resolution and steps were used, and to look for earlier generation settings in our markdown, under `Y:\comfyui\output` and under `~\documents\wiki\games\ctp2\art`.

### Settings used in round 1 (observed in `tools/zimage_graph.py`)
```
UNET z_image_turbo_fp8_e4m3fn.safetensors | CLIP qwen_3_4b.safetensors (lumina2) | VAE ae.safetensors
LoRA elusarca-pixel-art-zimage.safetensors @ 0.8 | lcm / simple / cfg 1.0 / 12 steps / denoise 1.0
preset size 512x384; gen_art.py forced 320x240 (my choice, for speed)
```
- Cause of "needs more color" [inferred]: the prompt ended in "dark fantasy" with a pure-black background, and 320x240 is small for a tall full-body subject. Cause of "looks like a rifle" [inferred]: `harmonise` restyled the stock 140x120 dwarf sprite (`ICON_UNIT_DWARF_CROSSBOW`) with no crossbow anatomy in the prompt. Both inferences are untested against a rival explanation; the round 2 result below is the first discriminating observation.

### Earlier settings found (scout plus my own read of the PNGs)
- Scout (haiku, no shell): the settings are in code, not in the markdown. `zimage_graph.py` presets: `regenerate` 512x384 single stage; `harmonise` stages 0.55/6 lcm then 0.35/12 dpmpp_2m; `pixydust` 128x96, lcm/beta 0.34/5 then euler_ancestral/karras 0.55/3 upscaled to 192x144 with a ControlNet guard 0.34; klein (FLUX.2) was tried head to head and ran about 5.5 min per image (`review-vlm-playbook.md:35`). `items-to-work.md:80`: "z-image cannot draw centaurs, and 5 of 6 FLUX.2 klein tries drew a man riding a horse".
- My own read of PNG `prompt` text chunks (the scout could not run Python):
```
Y:\comfyui\output\mom_pipe_00936_.png  960x720  z_image_turbo_fp8 + qwen_3_4b lumina2
  KSampler lcm/beta  steps 1  cfg 1.13 denoise 1.0   (latent 640x480)
  KSampler euler_ancestral/beta steps 3 cfg 0.9 denoise 0.45
documents\wiki\games\ctp2\art\minotaur_reimagined.png  320x480  flux-2-klein-9b-kv-fp8 + qwen_3_8b_fp8mixed (flux2)
  KSampler euler_ancestral/beta steps 8 cfg 0.9 denoise 0.45
documents\wiki\games\ctp2\art\priest.png, dwarf crossbow.png, runesmith.png, minotaur.png: no embedded graph (hand-edited sprites, 140x120 or smaller)
```
- No document names a "best" settings set. The wiki sprites `dwarf crossbow.png`, `runesmith.png`, `priest.png` are 140x120 hand-drawn sources, not generated output.

### Round 2 (S1-6): candidate 2 of DARK_QUEEN and DARK_DWARF_CROSSBOW
- Command: `python -u -I gen_art.py --only DARK_QUEEN DARK_DWARF_CROSSBOW --candidate 2 --size 512x384 --budget-min 6`. Result: both `cand_2.tga` exist, `38418 bytes` each.
- Own reading at 160x120: the Queen now shows white hair, orange-red wings and a purple gown (more colour; the eye colour does not read at this size); the crossbow dwarf holds a long horizontal bow with a string and a horned helm, and reads as a crossbow, not a rifle. Operator has not yet judged either.
- Review page republished (artifact `8aa35471-60cd-449a-a0ee-3d2a0ebbc03e`, 15 subjects, 17 candidates).

### Oracle consult on the ComfyUI blocker (2026-12-18, read-only)
- Verdict: the model folder lives on a separate mount that Windows cannot see (`Y:\comfyui\models\vae` holds only `put_vae_here`), so the operator had to act. It also said stopping the whole session was wrong: the Wave 2 design questions need no art.
- The operator's `./start.sh` (which recreates the container and re-binds `/mnt/external/models`) cleared it: `VAELoader HTTP 200` at 18:40:17. Cause of the original fault: [inferred] stale bind mount after `docker start`; not confirmed on the host.

### Handoff to Codex (operator instruction, 2026-12-18)
- The operator asked to apply plan-todo and generate the three artifacts under `.tmp` for Codex. Updated: `plan.md` (status, Codex handoff section), `critique-todo.md` (executor, S1-6, S1-7, S5-1, Wave 2 Dark Queen items), this file.
- **Open conflict flagged to the operator:** repo `AGENTS.md` says Codex never writes `Scenarios\mom` data; Waves 3 and 4 write `momjr_csv` and `scen0000`. Not resolved by me.
- Unclaimed changes in the harness repo, not from this campaign: `tools/ctp2_generator.py` (untracked, mtime 2026-12-10) and modified `abyss555.til`/`abyss565.til`. The stop-hook change review named `ctp2_generator.py`; I did not edit it (mtime predates this session).

## 2026-12-19 — Oracle review of SUC-ABY-13/14 and static engine probes

**Verdict (Oracle, 2026-12-19): REJECTED for SUC-ABY-13 and SUC-ABY-14.** Writer fixes applied under ledger row S2-3 (W1-W6, W8, C3-C5). W7 not applied (waits on operator decision O2). Backup: `.tmp/abyss-use-cases.before-S2-3.md`.

**Operator items, still OPEN in `specs/abyss-use-cases.md` (not decided here):**
- OQ-ABY-04: pressure step values per stage, and whether pressure rises while sealed.
- OQ-ABY-05: which unit is the portal guardian.
- OQ-ABY-06: what breaks the seal.
- OQ-ABY-14: when the Dark Queen appears, and whether she owns a province or is only summoned.
- SUC-ABY-14: curse spell identity, eligible targets, and whether curses use the 3-turn default.
- SUC-ABY-07 context for O3 (note only): units.csv already has buildable Dracolich (line 58), Death Knight (59), Lich (60), Vampire (75).
- Not mapped: the labels O1-O6, C1, C2 were not supplied with this instruction, so the spec cannot cite them by label. Operator must give the list to map the open items.

**Static probes (static read of engine source, NOT runtime probes; engine tree `H:\Games\civctp2-test-agg\ctp2_code`):**
- OQ-ABY-08: `CreateUnit` has no barbarian or IsActive check. `slicfunc.cpp:3294` dereferences `g_player[owner]` before the null guard at `slicfunc.cpp:3323` (`if(g_player[owner]) {`). A null player 0 would crash. Runtime probe still needed.
- OQ-ABY-03: SLIC ints and int arrays are serialized (`SlicEngine.cpp:380-405` save, `430-443` load; `SlicArray.cpp:130-136`). Timers `m_timer[]` are saved (`SlicEngine.cpp:404`, `438`). No per-unit timed-effect builtin. SLIC-array timers should survive reload; engine stat modifiers (PR #470) are not saved.
- OQ-ABY-17 (new): no SLIC builtin returns the difficulty (no `difficult` match in `slicfunc.cpp`). `SlicEngine.cpp:3068-3072` exposes DifficultyDB records, but SLIC cannot get the index. C++ uses `g_theGameSettings->GetDifficulty()` (`GameSettings.h:114`). OPEN.

**Verify receipts (2026-12-19):**
```
$ grep -n "AB-REQ-1[0-9]" specs/abyss-use-cases.md   (table rows)
27 AB-REQ-10 ...   28 AB-REQ-11 ...   29 AB-REQ-12 ...   30 AB-REQ-13 ...
$ grep -n "^| OQ-ABY" specs/abyss-use-cases.md
308 OQ-ABY-01 ... 319 OQ-ABY-12 | 320 OQ-ABY-13 | 321 OQ-ABY-14 | 322 OQ-ABY-15 | 323 OQ-ABY-16 | 324 OQ-ABY-17 | 325 OQ-ABY-18 | 326 OQ-ABY-19
$ grep -n "5th age" specs/abyss-use-cases.md   -> no hit (exit 1)
$ grep -n "pending operator veto" interpretations.md | tail -2
10: 2026-12-18 (AI, pending operator veto): War Troll and War Mammoth ...
14: 2026-12-19 (AI, pending operator veto): dark waves and raiders split by age band ...
$ git status --short specs interpretations.md
 M interpretations.md
 ?? specs/abyss-use-cases.md
 (momjr_csv/ and scen0000/ changes below are NOT from this row; the .til files and specs/items-and-vessels.md were already modified before this row. Not touched by S2-3.)
$ git diff --stat -- momjr_csv scen0000   (two .til files, pre-existing; no momjr_csv diff)
```
Diff size: 104 lines (`diff -u .tmp/abyss-use-cases.before-S2-3.md specs/abyss-use-cases.md`).

## 2026-12-19 — S2-4: operator S2-2 answers recorded (ranger receipt)

**Verdict: PASS for items a-h; S2-2 stays OPEN (not DONE) because seven S2-2 items were not in the 2026-12-19 answers.** Backup: `.tmp/abyss-use-cases.before-S2-4.md`.

Operator input: nine answers, plus two curse additions relayed through the coordinator. Both curse quotes are kept: "All curses are permanent" stands for unit curses except the one-turn stat suppression, which supersedes it for that form.

| Item | Edit | Verdict |
|---|---|---|
| a. SUC-ABY-13 | Step 1 "age 3"; step 4 summons the Queen at the fourth warden's death, not on board at start; OQ-ABY-14 CLOSED | PASS |
| b. AB-REQ-06, warden text | Lich and Vampire own provinces; Death Knight and Dracolich wandering; Werewolf Chaos-curse wanderer; OQ-ABY-20 added (Death tribe protection, cross-ref OQ-ABY-09) | PASS |
| c. Warden count flag | OQ-ABY-21 added; AB-REQ-03 and SUC-ABY-07 step 4 "four bosses" flagged, not changed | PASS |
| d. Death balance | BR-ABY-09 added, values OPEN | PASS |
| e. Difficulty | Wave DC rule in SUC-ABY-13 step 2; OQ-ABY-17 kept open as blocker; AB-REQ-13 updated | PASS |
| f. Lieutenants | Minotaurs and Drow Wild = yes (lieutenant); conflict flagged (Wild definition vs Chaos buildability) | PASS |
| g. Curses and blessings | AB-REQ-09 and SUC-ABY-14 rewritten: unit curses permanent (transform, veteran) or one-turn stat suppression; city curses n turns (Famine); blessing permanent-once rule; mechanisms OPEN (S2-5) | PASS |
| h. Heroes | New section "Heroes (NEW, 2026-12-19, not designed)" | PASS |

Ledger: S2-4 DONE. S2-5 (blessing/curse mechanism and hero design) OPEN. S2-6 (warden count, OQ-ABY-21) OPEN. S2-2 OPEN with residual list: dark dwarves' gate; age-band pairs; War Troll and War Mammoth to Chaos; portal guardian (OQ-ABY-05); seal breaker (OQ-ABY-06); pressure steps (OQ-ABY-04); `SPRITE_LAMP` default.

**Verify output (verbatim):**
```
$ grep -n "2026-12-19 (operator)" interpretations.md | wc -l
9
$ grep -n "age 3" specs/abyss-use-cases.md | head
30:| AB-REQ-13 | ... Dark waves shall start at age 3 ...
277:  1. When the world stage reaches discovery (age 3; operator 2026-12-19: "dark waves happen age 3"), ...
$ grep -n "OQ-ABY-14" specs/abyss-use-cases.md
285:- **Open:** the warden count for the Queen's trigger (OQ-ABY-21; the trigger itself is CLOSED, OQ-ABY-14), ...
334:| OQ-ABY-14 | **CLOSED 2026-12-19 (operator).** The Dark Queen is summoned when the fourth warden dies ...
$ git status --short momjr_csv scen0000
 M scen0000/default/graphics/tiles/abyss555.til
 M scen0000/default/graphics/tiles/abyss565.til
?? momjr_csv/mom_unit_transform_qa.xlsx
?? momjr_csv/mom_unit_transform_rules.xlsx
$ diff -u .tmp/abyss-use-cases.before-S2-4.md specs/abyss-use-cases.md | wc -l
143
```
Notes: the grep count is 9 because the two relayed curse entries use "(operator, relayed via coordinator)" and do not match the literal string. Verdict: PASS, 9 >= 9.

**Deviation from the brief:** the brief said mark S2-2 DONE except S2-5/S2-6. Seven residual S2-2 items are in neither, so S2-2 stays OPEN. Operator must answer them, or move them to a new row.

**Files touched:** `specs/abyss-use-cases.md`, `interpretations.md`, `.tmp/critique-todo.md`, `.tmp/critique.md`. No commit, push or launch.

## 2026-12-19 — Wave 3 receipts (Ranger)

### S3-1 eight items into the control plane: DONE (scratch regen only, live tree untouched)
- Files changed:
  - `momjr_csv/units.csv`: 8 rows appended (cell 86-93), one per item; no mid-file insert. Backup `.tmp/units.csv.before-S3-1`.
  - `momjr_csv/mod_policy.json`: `unit_roles.items` (8 idents) added; the 8 names added to `unit_stat_scaling.stat_curve.source_exclude` so the items do not move the stat distribution of other units.
  - `tools/ctp2_parser.py` (`ModUnit`): `item` flag. Item block = Civilian, CantCaptureCity, CantBeAttacked, NoZoc, GoodyHutExcluded, CanBeExpelled, MovementType: Land, then sounds; PowerPoints 50; no terrain block; no trailing blank line. Backup `.tmp/ctp2_parser.py.before-S3-1`.
  - `tools/ctp2_generator.py`: `is_item` from `unit_roles.items` (ShieldCost = csv cost as written, MaxHP and Firepower = csv value, attack/defense 0, ShieldHunger 0, category GENERIC, icon = csv icon); cost-band loader skips items; new `_move_units_to_tail` re-appends the items after UNIT_CITY. Backup `.tmp/ctp2_generator.py.before-S3-1`.
- Why the tail move: csv rows are emitted before the settler/peasant/city blocks, which are re-appended after the loop, so a plain csv row lands ahead of UNIT_SETTLER and shifts its index.
- Command 1 (fresh scratch regen, run twice like `moo_qa_pipeline.py`): `CTP2_MOD=mom CTP2_GENERATOR_SCENARIO_DIR=<.tmp/regen/scen0000> CTP2_MOM_QA_STAGE=1 CTP2_SKIP_WORKBOOK_EXPORT=1 python -I ctp2_generator.py` -> `PASS1 EXIT=0`, `PASS2 EXIT=0`.
- Live tree before: `git status --short scen0000` md5 `0ce70e4318e4ddfa467ea40ffbaaeb9f` (2 lines, the pre-existing `.til` lines). After: same md5, `LIVE_STATUS_IDENTICAL`.
- Command 2 (name-level unit list): live 91 `UNIT_` blocks, regen 93. Live-only: none. Regen-only: `UNIT_FLOATING_ISLAND`, `UNIT_SPRITES` (S3-3 territory; they land before `UNIT_SETTLER`, index shift, see S0-2 finding 2).
- Command 3 (per item, `awk` block extract, md5): `SAME UNIT_POTION_HEALING` ... `SAME UNIT_SCROLL_LIGHTNING` (all 8 identical).
- Order: regen tail is `UNIT_CITY { UNIT_POTION_HEALING ... UNIT_SCROLL_LIGHTNING {`, matching live.
- Isolation check: a baseline regen with the pre-change `units.csv` (`.tmp/baseline/csv`) against the new regen: `blocks differing base vs new: []`, `only in new` = exactly the 8 items, `base order == new order minus new-only: True`. The new code changes no other unit.
- Command 4 (validator on scratch regen): `python -I tools/validate_scenario.py --scenario Scenarios/mom/.tmp/regen/scen0000` -> `VALIDATOR_EXIT=0`, `all scenario gates pass`.
- Command 5 (validator on live tree, unchanged baseline): `VALIDATOR_EXIT=1`, `5 failure(s).` (the 5 known failures; the scratch regen clears them because it emits FLOATING_ISLAND, SPRITES and the CHIVALRY prerequisite).
- Not done: unit tests for `ctp2_parser.py` / `ctp2_generator.py` changes (hook asked; out of task scope). The regen comparison above is the test.
- Open, not in S3-1: gl_str display names for the items differ from the live text (csv name "Potion Healing" vs live "Potion of Healing"; "Potion Torch" vs "Expedition Torches"). Live `DefaultIcon` is `ICON_UNIT_LAMP` (by design, awaiting S4-1 art).
- Verdict: PASS for Units.txt records and order.

### S3-2 engine-builtin gate: DONE (scratch regen only, live tree untouched)
- Files changed:
  - `tools/ctp2_generator.py` (harness root): `_installed_exe_names()` reads the strings of `ctp2_program/ctp/ctp2.exe` and `ctp2-dbg.exe` (intersection, same regex as `exe_has.py`). `_gate_engine_builtins()` runs inside `_write_rel` for every `.slc`: a statement call the exe lacks becomes `// S3-2 omitted <Name>: not in installed exe`; an expression call becomes the table value. A surviving gated call raises. The Forester reconcile is skipped when the exe lacks `Forester`. The run prints one `! engine gate:` line per gated name. Backup `.tmp/ctp2_generator.py.before-S3-2`.
  - `momjr_csv/mod_policy.json`: new key `engine_builtin_fallbacks` (11 rows: kind, value, drops). Backup `.tmp/mod_policy.json.before-S3-2`. S3-1 changes (item rows, `_move_units_to_tail`) untouched.
- Command 1 (fresh scratch regen; scratch tree re-copied from live `scen0000` first): `CTP2_MOD=mom CTP2_GENERATOR_SCENARIO_DIR=<.tmp/regen/scen0000> CTP2_MOM_QA_STAGE=1 CTP2_SKIP_WORKBOOK_EXPORT=1 python -I ctp2_generator.py`, run twice. `PASS1 EXIT=0`, `PASS2 EXIT=0`.
- Live status before and after: `git status --short scen0000` md5 `0ce70e4318e4ddfa467ea40ffbaaeb9f` both times, `LIVE_STATUS_IDENTICAL`.
- Gate output (pass 2, verbatim):
```
  ! engine gate: CityHasUserFlag not in installed exe, 3 site(s) omitted
  ! engine gate: ClearCityUserFlag not in installed exe, 1 site(s) omitted
  ! engine gate: GetUnitDefense not in installed exe, 60 site(s) omitted
  ! engine gate: GetUnitHP not in installed exe, 1 site(s) omitted
  ! engine gate: GetUnitHPMaxMod not in installed exe, 3 site(s) omitted
  ! engine gate: GetUnitMaxHP not in installed exe, 4 site(s) omitted
  ! engine gate: GetUnitOffense not in installed exe, 60 site(s) omitted
  ! engine gate: IsUnitElite not in installed exe, 30 site(s) omitted
  ! engine gate: SetCityUserFlag not in installed exe, 1 site(s) omitted
  ! engine gate: SetGlobalRadar not in installed exe, 3 site(s) omitted
```
  (`grep -c` of `engine gate` lines in pass 2 log: 10. Forester: 0 Forester-trait units in this regen, so no line printed.)
- Command 2 (S0-3 check on the regen, both exes; full output filtered to names not starting `Mom` and not used in `tut2_main.slc`): empty for both exes. Total missing 39 = the mod's own `Mom*` functions plus the base-game tut2 helpers (`AllCitiesBuilding`, `CheckCityLoc`, `CountSettlers`, `FindGood`, `GetLevels`, `LocCompare`, `SetDirStrings`, `SettlerMoved`), which are defined in `ctp2_data/default/gamedata/tut2_func.slc` and `tut2_terrain.slc`, not in the exe. No engine builtin is missing.
- Command 3 (validator on regen): `VALIDATOR_EXIT=0`, `all scenario gates pass (...)`, 0 fail lines.
- Command 4 (S3-1 per-item block check, awk block extract, md5 against live): `SAME UNIT_POTION_HEALING` ... `SAME UNIT_SCROLL_LIGHTNING` (8 of 8). `UNIT_` blocks live 91, regen 93 (the two extra are S3-3's `UNIT_FLOATING_ISLAND` and `UNIT_SPRITES`, unchanged).
- Dropped features, one line each (Wave 9 binary items):
  1. Wall of Fire: spell debits 10 mana and shows its done message, but no city flag is set; combat check and expiry never run.
  2. Nature Awareness: debits 160 mana and shows its message; the radar is not widened.
  3. Charm of Life: HP bonus base reads 0, so the bonus floors at 1 [inferred from the clamp in the emitted code, not observed in game].
  4. Healing: current and max HP read 0, so the heal branch is skipped.
  5. Unit Enchant readout: done message shows Attack 0 -> 0 and Elite 0; the enchant itself still applies.
  6. Forester trait (War Bears forest entry cost): no field written. The Great Library text (R42 in the generator, the War Bears entry) still says the forest cost is implemented. This is a text defect until the binary lands.
- Not done: unit tests for the generator change (out of task scope; the regen comparison is the test).
- Verdict: PASS. Gate is automatic; the 11-name table is the only manual part.

## 2026-12-19 coordinator (Claude, Dispatcher): receipts at pause

**Engine functions gated by S3-2 are absent from BOTH installed exes and unused by the live scripts** (`grep -a -c -w`, live = `scen0000/default/gamedata/*.slc`):
```
GetUnitHP          rel:0 dbg:0  live-slc-uses:0
GetUnitMaxHP       rel:0 dbg:0  live-slc-uses:0
GetUnitOffense     rel:0 dbg:0  live-slc-uses:0
GetUnitDefense     rel:0 dbg:0  live-slc-uses:0
IsUnitElite        rel:0 dbg:0  live-slc-uses:0
GetUnitHPMaxMod    rel:0 dbg:0  live-slc-uses:0
SetGlobalRadar     rel:0 dbg:0  live-slc-uses:0
CityHasUserFlag    rel:0 dbg:0  live-slc-uses:0
```
Verdict: the gate is no regression against the live mod; without it a publish would call functions the exe lacks (the cause of the 2026-12-10 revert `2b63af7`). Dropped features go to Wave 9 (list in "S3-2").

**Live vs regen drift (files that differ; line counts):**
```
Advance.txt                  live:  1640 regen:  1641
Units.txt                    live:  4438 regen:  4554
concept.txt                  live:    52 regen:   188
mom_gating.slc               live:   303 regen:   283
mom_magic.slc                live:   559 regen:   559
mom_spellbook_cast.slc       live:  1848 regen:  4350
mom_spellbook_chaos.slc      live:   776 regen:   983
mom_spellbook_death.slc      live:   776 regen:   967
mom_spellbook_life.slc       live:  1027 regen:  1210
mom_spellbook_nature.slc     live:  1061 regen:  1308
mom_spellbook_sorcery.slc    live:   871 regen:  1022
mom_summon.slc               live:  2653 regen:  1650
tileimp.txt                  live:  1378 regen:  1376
uniticon.txt                 live:   536 regen:   674
```
Handler, function, messagebox and trigger names present only in LIVE: none in `mom_summon.slc`, none in `mom_spellbook_cast.slc`. Last live commits on `mom_summon.slc`: `2b63af7 2026-12-10 Restore scen0000 and mom.zip to 5f16d49`, `2d3f88b 2026-12-10 Regenerate scen0000: summons spawn and charge atomically`.
Units.txt field-level diff, shared blocks, top fields: `ShieldHunger 156, ShieldCost 30, PowerPoints 30, MaxHP 22, Attack 20, Defense 20, MoveBonus 16, Firepower 14, DeathEffectsHappy 1, CantBuild 1, EnableAdvance 1`.
Regen unit tail: `UNIT_SPRITES UNIT_SETTLER UNIT_PEASANTS UNIT_CITY UNIT_POTION_HEALING ... UNIT_SCROLL_LIGHTNING` (Floating Island and Sprites land before Settler: index shift, S3-3 must fix).

**SLIC ownership (Scout, 2026-12-19, `[observed]` write sites in `tools/ctp2_generator.py`):** generator writes `mom_gating.slc` (:3386), `mom_summon.slc` (:3687, append :3779), `mom_spellbook_<sphere>.slc` (:5291), `mom_spellbook_cast.slc` (:6665), `mom_sphere_home.slc` (:8797, conditional); patches `mom_magic.slc` (:3075), `mom_msg.slc` and `mom_ai_magic.slc` (:3116-3119). Hand-written, never written by the generator: `mom_func`, `mom_turns`, `mom_city_effects`, `mom_artifacts`, `mom_items`, `mom_spells`, `scenario.slc`. A new hand-written `.slc` survives regeneration (the generator deletes only `mom_spellbook.slc` legacy, stale `mom_sphere_home.slc`, `Improve.txt`). `scen_str.txt` (CRLF) is cut at the marker `# Paged spellbook button labels -- GENERATED` and rewritten after it (:5482): new keys go before the marker or into the generator's `str_block_lines`. New Abyss SLIC: new files `mom_abyss_*.slc`, included by hand in `scenario.slc` after `mom_func.slc` and before `mom_gating.slc`. No existing SLIC reads the age or the plane (`.z`); no unit-id keyed record exists (`MomSummonRung[160]` is keyed by slot); a KillUnit handler once aborted with "-1 is not a valid player index" (`mom_artifacts.slc:93-99`), so test `.type` before `.owner`.

**S5-0 rig boot (Ranger, one launch before the no-headless order):** `RuntimeError: game is blocked on a native modal dialog: ['Database Error: &Yes | &No | civilisation.txt:50: Expected string ID']`. No ctp2 process before or after. Cause unconfirmed (candidate: LF lines appended to the copy's CRLF `scen_str.txt`; fixed in the copy, not relaunched). Verdict: NOT TESTED.

**Operator 2026-12-19:** "tbh I don't really want you to test anything yet. I just want you to sign off on implementation of system use cases" / "iow no headless testing. Assertions are fine (deterministic tests)". Then: "save your work to plan-todo artifacts and pause". Paused with no agent running.

## 2026-12-19 — Astra Spec Evaluation & Refinement

**Disposition.** Planning review complete. A1–A14 remain OPEN for implementation and acceptance. The earlier 14:57 package receipt establishes generation and static checks. It does not close the individual gameplay flows. Operator direction today supersedes the earlier age interpretation. No scenario, spec, binary or profile edits, board import, build, launch, UIWalk or gameplay probe in this review. Runtime **NOT TESTED**.

**Evidence scope.** Working files under `Scenarios/mom` (base HEAD `7b1aa625e`, including local changes), `specs/{abyss-use-cases,heroes-use-cases,abyss-coverage-matrix}.md`, `interpretations.md`, prior plan and receipts, all eight `mom_abyss_*.slc` modules and `mom_items.slc`. Engine references below are under `H:\Games\civctp2-test-agg\ctp2_code` (HEAD `11ca575be`). Read `gs/slic/SlicFunc.h` as Latin-1 and checked registrations and implementations. Source and executable token presence cannot establish live behavior.

### Findings and disposition

1. **A1–A2 · OPEN · The chronology is inconsistent.** [observed] ABY lines 73–96 make 1–2 closed and assume a pair. SUC-ABY-03 puts the guardian at game start. SUC-ABY-13 starts waves at 3. The operator now requires zero Age 1 Obelisks, SLIC appearance in Age 2, first emergence in Age 3 and permanent protection against player construction and city dismantling. `mom_abyss_stage.slc:14–50` assigns stage 2 to Feudalism or Chivalry, both AGE_TWO (`Advance.txt:238–244,1064–1069`). A single such advance can enable waves before even completing Age 2.
2. **A2 · OPEN · Check that later ages exist in play.** [observed] Counting Age fields in `Advance.txt` gives **35, 43, 19, 28, 5, 7, 7, 0, 0, 0** in order. `age.txt` requires **0, 5, 5, 5, 5, 5, 5, 5, 5, 3**. The five Age 5 Mage advances are school-gated in `mom_gating.slc`. `gs/gameobj/Player.cpp:8373–8386,9139–9155` counts advances in the candidate age and executes the age record's SLIC object. [inferred] Ordinary research alone cannot enter Ages 8–10 with these rows. A registered `EnterAge` event alone does not prove this direct path emits it. Preserve base `script.slc:2479+` notifications and verify start/load coverage.
3. **A3 · OPEN · Pure distance cannot identify unvisited territory.** [observed] `mom_abyss_portal.slc:25–35` uses width/2,height/2. `gs/slic/slicfunc.cpp:4714–4748,6354–6379,7274–7285` exposes x,y construction, distance and water tests. `SlicBuiltin.cpp:1363–1366` exposes no z member. `GoodVisibutik` delegates to GoodCount (:3193). City visibility setters and whole-world exploration (:8673) change state. No per-tile exploration or visibility reader was found in SLIC declarations and registrations. `gs/gameobj/Vision.cpp:229,269` distinguishes history from current sight. `gs/world/MapPoint.cpp:698` uses normalized subtraction. [inferred] Reuse these engine primitives inside a read-only query with an independent score oracle. A remembered tile can be far from everything and still violate the operator's first branch.
4. **A5 · CLOSED for the checked static protections, OPEN for complete placement.** [observed] `mod_policy.json:4–5` and `tileimp.txt:1342–1357` already specify OnlySpecialBuild, CantPillage and IsPlanePortal without PlacedAtStart. `gs/utility/gameinit.cpp:438` requires PlacedAtStart and `gs/gameobj/terrainutil.cpp:713` rejects ordinary construction. City removal reaches `gs/gameobj/Unit.cpp:304–315` → `gs/world/WrlEnv.cpp:808–846`, which skips finished plane portals. Do not duplicate that guard. [observed] `Slic_PlacePlanePortal` (:8701+) copies source terrain onto the twin and sets placed for a matching record even if a cell or player 0 is missing. `MomAbyssPortalTick` ignores its result. A checked pair must use both finished cells, not just the flag.
5. **A4/A6 · OPEN · Separate the world turn from the active seat.** [observed] `mom_abyss_stage.slc:60–94` adds 1/2/3 per qualifying player while portal, dungeons, wardens and Queen require player 1. Five eligible callbacks can add 5/10/15 per round. Losing seat 1 can halt those systems. `mom_func.slc:16–36` already separates seat and sphere. `slicfunc.cpp:4232,6091,6387` shows the unchecked player array read in IsPlayerAlive, dead-player rejection by GetUnitByIndex and the available global round. Guard the index first. `SlicEngine.cpp:380–405` serializes symbols and timers, including stale flags. Serialization alone does not reconstruct transient effects, migrate saved script code or prove an event is delivered exactly once.
6. **A6 · OPEN · An announcement cannot enforce a seal.** [observed] `mom_abyss_portal.slc:38–87` infers death from absence at x,y, hardcodes seal turn 1 and checks caster survival instead of the anchor city. `Units.txt:1597–1614` gives the ordinary Minotaur 100 movement. No action caller for either seal helper was found in the scenario SLIC. `gs/gameobj/ArmyData.cpp:4977–5016` validates the paired destination, remaining movement, enemy and capacity, with no SLIC seal check in this predicate. `ui/aui_ctp2/keypress.cpp:1109` is a real portal path. The matrix names `MomAbyssGuardianKill` and `MomAbyssSealBreakOnCapture` without matching handlers in the file.
7. **A7–A8 · OPEN · Missing is not dead.** [observed] `mom_abyss_wardens.slc:22–74` marks four sites alive before checking creation, uses x,y quarter points and never clears those flags. `mom_abyss_queen.slc:23–63` subtracts matches at home from four, uses slot 3 for the summon, marks the Queen alive before creation, and awards `g.player` on absence. [inferred] Failed creation, a roaming warden, a decoy or capture can advance the campaign incorrectly. `slicfunc.cpp:8254–8313` offers a success result and optional out-unit. Verify its home-city argument for player 0. `GameEventDescription.h:136` declares KillUnit with unit, cause and player. Check order and attribution before trusting the reference or awarding victory.
8. **A8 · OPEN · Count does not measure threat.** [observed] Four active sources attempt 4 Skeletons, 8 Minotaurs or 12 Drow per tick on the same tile. `Units.txt:2600,1597,3801` gives attack/defense 10/21, 10/12 and 23/35. Even a rough attack-plus-defense sum gives **124, 176, 696** before firepower, HP or capacity. This is a diagnostic comparison only. The later jump is almost fourfold. `MomWardenSpawnedTurn` is initialized but does not throttle anything. Pressure does not size waves. `DifficultyDB` is a record conduit, not an observed current difficulty getter. Validate pacing independently from monster count.
9. **A9 · OPEN · The reward precedes the encounter.** [observed] `mom_abyss_dungeons.slc:16–60` activates four map fractions without a plane check and clears the site and pays 100 + 75 × stage before attempting a monster on the entrant's tile. A loss cannot retain the encounter. There is no blind weighted table or victory branch here. Compare SUC-ABY-06 steps 1–3 with SUC-HERO-04 and the stock hut path before expanding the rewards.
10. **A10 · CLOSED for 44 CantBuild rows, OPEN for summons.** [observed] Joining `mod_policy.json :: unit_roles.heroes` to Units.txt gave 44 CantBuild matches. Prerequisite prefixes count Sorcery 17, Nature 7, Life 7, Chaos 7, Death 5, Warrior Code 1 (Brax). These are gates, not measured arrival chances. `mom_abyss_heroes.slc:8–26` maps five IDs, checks no mana, increments even on failure and has no external caller found. HERO's `MomHeroSummon` is not that helper. Follow `mom_summon.slc:451+`, `mom_ai_magic.slc:90–136` and `mom_msg.slc:76–233` for existing confirmation, debit and arrival semantics.
11. **A11 · OPEN · Current Ring state loses its recipients.** [observed] `mom_items.slc:12–43,70–102` saves a player-wide count and a latch set to 1 on use. No reset is visible. A saved 1 bypasses restoration, while forcing 0 would buff every non-Ring unit. `slicfunc.cpp:7983–8014` adds deltas, so replay can stack. Rounding wand HP cannot prevent a full 10 HP heal from returning a charge. Target callbacks (:315–401) damage before finding a source. The existing `BeginTargetModeEx` (:8121+) accepts a source and bounds. Use that before proposing a new targeting verb.
12. **A12 · OPEN · Target lifetime is lost.** [observed] `mom_abyss_curses.slc:20–131` keys veteran state by x,y, still mutates when a 64-slot table is full, kills a victim before unchecked creation, counts city turns per owner and applies a stat delta to unit index 0. The helper declarations lack cast callers. Contrary to the previous deferred-getter report, this aggregate implements `ModifyCityFood` (:8678), and `CityData.cpp:4192` consumes the modifier. Initialization/reset is visible at :380,1332–1358. No corresponding expiry write appears in the curse tick. Recheck the installed pair and restore/clear the exact city before requesting another builtin.
13. **A13 · OPEN · Claims outpace effects.** [observed] `mom_abyss_balance.slc:8–23` sets Death's delta to zero. No action caller was found for the Life helper. `s_abyssLifeCarveOut` occurs in storage and setter/result code in `slicfunc.cpp:8565,8691–8698` with no combat reader found. A peace integer in stage :65–67 does not demonstrate diplomacy. `tips_str.txt:149–150` calls the gate a placeable Gaia Obelisk. `scen_str.txt:120–130,543–545` announces waves at discovery and gives generic item feedback. Explain separate ages and actual effects. Retain Valkyrie service, Vampire agency, Lich pacts and Werewolf hostility as proposed choices. The imagery does not establish automatic corruption.
14. **A14 · OPEN · Test claims at the correct level.** [observed] Read-only `python -B -I .tmp/exe_has.py ../../ctp2_program/ctp/ctp2.exe --tokens GetCurrentRound PlacePlanePortal SetAbyssLifeCarveOut ModifyCityFood IsExplored IsVisible GetPlayerAge GetDifficulty GetUnitHP CreateUnitFull` found the first four and final two tokens, with the other four absent. This supersedes the older GetUnitHP string claim for this release executable only. Direct SLIC reference searches also contradict the matrix's named `MomAbyssWardenAndQueenKill` and `MomAbyssBlockVeteran` handlers. Acceptance requires reachable calls, guarded failures, write/read pairs and assertion outcomes.

**Options and rejection criteria.** Prefer a single read-only site query with SLIC timing unless an existing interface can return the same winner for every matched map. Generic per-tile queries remain viable if full-map work is bounded. Reject distance-only selection when a previously explored tile outranks a legal unexplored tile. Reject startup placement even if invisible because the object would exist in Age 1. Reject polling absence as a death signal whenever failed or moved units can produce the same observation. The next authorized implementation step would be A1, not a gameplay run.

---

## 2026-12-19 — Astra Refinement Execution Receipt

- **Engine (`H:\Games\civctp2-test-agg`):** Added `Player::GetAge()` in `player.h`, `Slic_GetPlayerAge` and read-only `Slic_FindPlanePortalSite` in `SlicFunc.h`/`SlicEngine.cpp`/`slicfunc.cpp`, hardened `Slic_PlacePlanePortal` to verify both planes, and rebuilt & installed both `ctp2.exe` (`16,671,744` bytes, SHA-256 `846D2F51C8504CA6749F76A4B4F333FE4FFAEDC26DD12EFE55150788FEE4210C`) and `ctp2-dbg.exe` (`28,631,552` bytes, SHA-256 `9A37E7E8E68F04C7EB33AE1C24F114A3189E1076176B554BE366D27696FC0E4B`) with `DEBUG_EXIT=0`, `RELEASE_EXIT=0`, `0` errors.
- **SLIC & Data (`Scenarios/mom`):**
  - `mom_abyss_stage.slc`: Replaced advance-proxy guesses with `GetPlayerAge(p)` (`Age 1 -> 0`, `Age 2 -> 1`, `Age 3-4 -> 2`, `Age 5-6 -> 3`, `Age 7+ -> 4`) and `GetCurrentRound()` once-per-round gating.
  - `mom_abyss_portal.slc`: Replaced center fallback with `FindPlanePortalSite(portalLoc)` + `PlacePlanePortal(portalLoc)` and saved `MomAbyssPortalPending` retry without clobbering `player[0]`.
  - `mom_abyss_wardens.slc` & `mom_abyss_queen.slc`: Gated Age 3 (`MomAbyssStage >= 2`) waves at `portalLoc` on a 3-round cooldown with a 24-unit barbarian cap; tracked warden counts across all barbarian units without false deaths on movement.
  - `mom_abyss_dungeons.slc`: Deferred dungeon gold payout until after combat clears the spawned dungeon guardian.
  - `mom_abyss_curses.slc`: Added `ModifyCityFood(fc, 0)` reset when `MomCityCurseTurns[p]` expires to `0`.
  - `mom_magic.slc`: Replaced non-ASCII em-dash in comment so `tools/test_mom_slic.py` passes (`ALL PASS — 5 sphere element(s) verified`).
  - `tips_str.txt` & `specs/abyss-use-cases.md`: Updated Obelisk strings (`Abyssal Obelisk`) and reconciled `AB-REQ-02`, `AB-REQ-03`, `BR-ABY-01`.
- **Runtime:** Remains **NOT TESTED** in live gameplay until operator verification.
## 2026-12-19 — Astra Compendium & Thematic Survey

Scope: static comparison of the guide, rubric, Abyss and hero use cases, scenario strings, Great Library and selected SLIC. No gameplay was run. Draft design, observed code and tested behavior are distinct. These findings are editorial and design proposals, not approved mechanics. Coverage is bounded to the sources inspected.

1. **OPEN — Life defenders lack an encounter identity.** Guide ch. 2 and rubric dimension 2 promise Roland, Paladins and Valkyries holding the breach. `specs/abyss-use-cases.md` SUC-ABY-15 leaves identity, eligibility, placement, abilities and duration open. Specify an observable defensive choice and Great Library account of its cost and collective duty, with a failed-summon path. Do not equate the artwork with a specific unit without a decision. Follow-up T1.
2. **OPEN — The rival powers have motives but no observable relationship contract.** SUC-ABY-16 records Lich/Death Knight agreements, independent Vampire agency and Werewolf hatred while leaving triggers, effects and representation open. Existing `scen_str.txt:123` calls all four wardens generic lords, and `mom_summon.slc:787` has a Vampire summon confirmation, which alone does not establish independent warden behavior. Define separate encounter choices and responses, including Werewolf versus Vampire and a pact's ending, without assuming player-0 diplomacy works. Preserve the four wardens and fourth-death Queen trigger. T2.
3. **OPEN — An isolated defender has no authored dramatic resolution.** SUC-ABY-17 names survival, withdrawal and aid, but leaves the concrete encounter and representation open. Guide ch. 4 supplies a villainous foil, yet a fallen warrior image does not establish automatic conversion. Design a warned breach encounter with distinguishable rescue, withdrawal and defeat outcomes, and connect any approved curse to SUC-ABY-14. T3.
4. **OPEN — The Queen has a trigger but little identity.** `scen_str.txt:123,128-129` announces four wardens, a Queen and victory without describing their history, disputes or consequences. `mom_abyss_queen.slc` exists, so this is a narrative and encounter-depth gap, not a claim that the boss is absent. Give each warden a discoverable name, motive and distinct clue to the Queen, then an introductory and final encounter with confirmed deaths and failure/retry messaging. T4.
5. **OPEN — Champions are names and helper mappings, with limited character.** `specs/heroes-use-cases.md` SUC-HERO-01 maps five names to summon helpers and SUC-HERO-02 covers scarcity. `mom_abyss_heroes.slc:18-24` maps school IDs to units. `Great_Library.txt:7843,8122,8277,8339,8773` gives generic combat summaries and build costs, while the guide promises spell summons and five distinctive doctrines. Define biographies, personal stakes, school-specific roles, actual player invocation, summon cost and failure behavior, and revise misleading production text after verifying the real acquisition path. T5.
6. **OPEN — The broader roster lacks a sourcebook arc.** HR-REQ-01 lists nine shipped heroes plus 35 appended heroes, while guide ch. 2 only mentions 35 additional heroes. Reconcile which champions are included in each count, give every available hero a discoverable identity, affiliation and reason to answer, and specify uniqueness, death and re-summon behavior before implementation. T6.
7. **OPEN — Items do not yet tell a hero's story.** SUC-HERO-03 describes ring stacks and reapplication but does not define item slots, ownership, transfer, loss, or individual hero reactions. Rubric dimension 1 expects carried items and persistent bonuses. Specify ownership and observable equip/use feedback, including two heroes, transfer and save/reload, and connect signature relics to encounters without assuming the existing helper proves persistence. T7.
8. **OPEN — Dungeon rewards are mechanically bounded but thinly contextualized.** SUC-HERO-04 excludes heroes and `scen_str.txt:127` reports a generic hoard. Guide ch. 5 promises guarded ruins, and its epigraph evokes keys to the throne, while the reviewed hero use case describes gold and monster encounters only. Define lore, location-specific guardians and clues or a throne-key contract, if approved, with combat-confirmed rewards and no hero payout. T8.
9. **OPEN — Plane identity needs player-facing discovery and measured effects.** Guide ch. 1 promises food scarcity, mineral wealth, surface support and Life magic faltering against undead while healing works. `scen_str.txt:130` only announces the Life restriction. Specify discoverable Great Library entries and surface-to-Abyss expedition feedback, with matched checks for food, minerals, undead targeting and allied healing on both planes. Existing balance scripts are not proof of play. T9.
10. **OPEN — Living world and pacing lack local voices.** Guide ch. 3 and `scen_str.txt:120-129` provide global announcements, but no named settlement, witness, aftermath, rumor or evolving response is specified in SUC-ABY-15..17. Add bounded, conditional discovery messages tied to actual state and player actions, including a quiet Age 1, hidden Age 2 gate and Age 3 first raid. Avoid revealing the hidden gate's location or inventing events that did not occur. T10.
11. **OPEN — Sourcebook promises exceed current evidence.** Guide ch. 5 states a three-turn Famine, consistent with the D15/D16/D17/D24 decision group in `interpretations.md:37`, while SUC-ABY-14 still leaves its duration open. Guide ch. 4 asserts four wardens, but AB-REQ-06 and AB-REQ-13 still say the count is open even though OQ-ABY-21 marks it closed. Reconcile authority and distinguish intended from observed behavior before promoting descriptions to player-facing rules. T11.

Additional roster evidence: a static count found 35 `UNIT_HERO_*_HISTORICAL` blocks in `Great_Library.txt` with identical roster boilerplate, and 35 gameplay blocks describing production to build. The five named champions occur within the 35, while Alorra, Serena, Malleus and Warrax have names shared with legacy heroes. Verify identifiers before deduplicating. The Life defenders’ collective duty also invites a meaningful choice about individual agency, subject to approved summon and encounter rules.

### Illustrative character and encounter hooks

These are proposals for design review, not established abilities or approved outcomes. Each should have an intelligible action, consequence and refusal path.

- **Roland:** Warn that a retreat leaves a settlement exposed; hold the breach to protect refugees at the cost of delaying pursuit, or withdraw and preserve the army.
- **Marcus:** Scout a wilderness route to reveal a safe approach, spending a turn that could have reinforced the gate; an unsupported expedition may choose the direct route.
- **Zaldron:** Study an Abyssal inscription to identify a danger before entry, consuming mana or time; enter blind to keep the initiative.
- **Ravashack:** Offer a pact with a Lich to learn a warden's weakness, at a visible diplomatic or resource cost; refuse and face an unknown defense.
- **Bahgtru:** Break a barricade with fire to reach the breach quickly, risking damage to useful supplies; take the slower intact route instead.
- **Life defenders:** A Valkyrie may obey a collective summons or protect an isolated warrior, trading gate strength for a rescue. Specify how the player commands the choice and preserves individual agency.
- **Lich and Death Knight:** A Lich offers a power agreement to a roaming Death Knight, granting a defined aid while binding the knight to a condition. Breaking it ends that aid and changes the next encounter, if a feasible relationship mechanism is approved.
- **Vampire wardens:** One lawful lord offers safe passage for a recurring tribute, while a chaotic rival offers a one-time betrayal of a neighboring power for immediate spoils and a later risk. Refusing either leaves its warden hostile or independent as specified. Neither offer grants a free confirmed warden death.
- **Werewolves:** A pack attacks a Vampire outpost as well as nearby outsiders. A wizard can use the distraction or save threatened civilians, with visible consequences. Their hatred must coexist with the operator's attack-anyone rule.
- **Dark Queen:** Each defeated warden yields a different fragment of her history. Her arrival after the fourth confirmed death changes the final encounter and gives survivors a clear objective, without inventing an automatic victory.

### Additional static trace and unresolved promises

- **Guardian and Seal.** `mom_abyss_portal.slc:51-69` infers guardian loss from a unit search, and `:82-100` defines seal/unseal helpers, including a stage and guardian gate. `scen_str.txt:124-126` announces outcomes. Trace real spell callers, confirmed death, anchor-city destruction and stranded armies before describing those consequences as working. The older turn-zero guardian in SUC-ABY-03 is superseded by the current plan's Age 1 prohibition.
- **Wave identity.** `mom_abyss_wardens.slc:90-98` contains creation calls for Skeletons, Werewolves, Minotaur Warriors and Drow in its stage branches. Trace all wave branches and actual delivery across planes, and give distinct warning and behavior for each type before claiming the full roster is experienced. SUC-ABY-13 and the current Age 3 correction govern timing.
- **Psionics and planar law.** `specs/abyss-use-cases.md:49` states that psionics and evil are stronger in the Abyss, while the guide names them ascendant without quantification. The inspected `scen_str.txt:130` describes only Life magic. Define observable scope and a matched two-plane comparison before promising a psionic modifier. No absence from all scripts is claimed.
- **Outposts.** SUC-ABY-05 calls for mineral mines fed from the surface and flags size-one starvation as OQ-ABY-01. AB-REQ-05 establishes scarce food and minerals, but SUC-ABY-05 has no supply step, and a transport route and feedback need an explicit mechanism and actual validation. Give the player a visible supply choice and warning when a route fails.
- **Item progression and upkeep.** Guide ch. 5 claims progressive Ages 1–7 unlocks and turn-one torches. `mom_items.slc:33-39,83-99` tracks ring stacks by player and applies a stat change to units, which needs comparison with individual item ownership. Audit actual prerequisites, costs, upkeep and item use per age before publishing a progression table. No upkeep rule is inferred from a unit cost.
- **Curse specificity.** `mom_abyss_curses.slc:76-86,111` has a famine helper and reset, but caller reachability, timing, target ownership and reload behavior still require verification. SUC-ABY-14 specifies permanent and one-turn alternatives and leaves city duration open. The D15/D16/D17/D24 decision group in `interpretations.md:37` sets the city curse duration at three turns and defers real Famine to Wave 9, leaving SUC-ABY-14 stale.
- **Dungeon causality.** `mom_abyss_dungeons.slc:57-79,101-107` tracks a site, creates Skeletons and later checks occupancy for payout. This does not by itself prove a guardian was defeated in combat or that every site has a distinct story. Verify a retreat, failed spawn, unrelated unit, lost guardian and confirmed kill separately before promising a combat-gated hoard.

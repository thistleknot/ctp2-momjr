# Abyss mod plan: mod-only first, binary last

<!-- Oracle Consult, 2026-12-19. Governing intent: specs/abyss-use-cases.md (SUC-ABY-01..14, AB-REQ-01..13, BR-ABY-01..09, OQ-ABY-01..21). Operator objective (2026-12-19, verbatim): "continue until the mom mod is fully updated with all these mods, defer any binary changes (hopefully we have none, but if we do, defer those features until the end, because I want to separate mod specific changes from binary)". Ledger: .tmp/critique-todo.md. This file extends the ledger after Wave 4. -->

**Status: PLAN. Nothing here has started.** Every decision in section 1 is `AI, pending operator veto` unless it says `OPERATOR`.

**Evidence tags.** `[observed]` = read from a file or the installed exe this session. `[static]` = read from engine source, not run. `[inferred]` = derived. Every OQ marked `[static]` needs a runtime probe before it closes.

---

## 0. Rules for every wave

- Order: Waves 0-4 (existing ledger) -> Wave 5 probes and gate -> Waves 6-8 mod-only -> Wave 9 binary, last, separate commits.
- No task in Waves 5-8 changes an engine file. The one harness-repo file a mod wave may touch is `tools/ctp2_generator.py` (S3-2, already in the ledger).
- Probes write only under `.tmp/probes/`. A probe scenario is scratch: never shipped, never in `mom.zip`.
- Each task passes, before its wave closes: validator `0 failure(s)` (S0-1 command), the `^UNIT_` prefix check (old list is a prefix of new list), and the `QUICKSAVE-Freya` load (S4-4 battery).
- Records are append-only. A unit, advance, building or spell row is never inserted or reordered (AB-REQ-11). A change to an existing row is a field change only (for example `CantBuild`, a prerequisite), never a removal or a move.
- `scen0000` generated files come from the generator. SLIC files are hand-written: `[observed]` `mom_spellbook_cast.slc` was hand-edited (interpretations.md, 2026-12-10). Whether `scenario.slc` includes are generator-owned is `[unknown]`; S6-1 checks it first.
- Each wave commits once, with `mom.zip` in the same commit if `scen0000` changed (`tools/build_mod_zip.py`). No push unless the operator asks.
- Owner rule: Fighter = one file; Ranger = more than one file, or any schema, generator or SLIC-hook change.

---

## 1. Decisions table

| # | Item | Chosen value | One-line reason | Status |
|---|---|---|---|---|
| D1 | Art pick, DARK_QUEEN and DARK_DWARF_CROSSBOW | cand_2 | cand_2 was made because cand_1 was rejected for those two; its own read at 160x120 shows colour and a crossbow (critique.md, S1-6) | pending veto |
| D2 | Art pick, every other subject | cand_1 | no rejection recorded | pending veto |
| D3 | Warden count (OQ-ABY-21) | 4 warden sites: 2 Lich + 2 Vampire, one per tower site | Only Lich and Vampire own provinces (AB-REQ-06, OPERATOR 2026-12-19); "4th warden dies" needs four; wanderers are raiders and are not counted, so killing one cannot summon the Queen early. AB-REQ-03 and SUC-ABY-07 step 4 change "four bosses" to "four warden sites". | pending veto. S5-9 (2026-12-19): the map is generated at game start (no savegame.c2g or map file in scen0000), so no fixed tower sites exist. Warden sites are therefore PLACED BY SLIC on the Abyss plane at discovery (S6-3 owns placement: 4 land tiles, spread apart); the count is a design value, not a map fact. |
| D4 | Owner of a curse-made Death Knight or Werewolf | the barbarian player (rogue wanderer, attacks anyone) if probe S5-2 shows CreateUnit for player 0 is safe; otherwise the CASTER's player. Never the victim. | The curse is KillUnit + CreateUnitFull, which can create for any player, so the lack of ownership transfer does not force the victim's side. A victim-owned Werewolf would be a gift, not a curse, and contradicts the operator ("Werewolves ... attacks anyone"; "drow and death knight are rogue units"). Orchestrator correction 2026-12-19 of the Oracle's first draft. | pending veto |
| D5 | Famine (city food write, binary) | Mod substitute now; real Famine in Wave 9 | Only read builtins exist for city food (`CityFoodDelta`, `CityStarvationTurns`) `[observed]`. City curses ship only after S5-6 finds a working lever; if none, they wait for Wave 9. | pending veto |
| D6 | Death Knight buildable | **NOT buildable** (rogue maverick, operator 2026-12-19). Field change: `CantBuild` on the existing row (`units.csv` line 59). | Operator: "drow and death knight are rogue units, mavericks". Supersedes hero-scarcity.md "stays buildable" and SUC-ABY-09. It is a wandering monster and a Death-curse result. | AI application, pending veto |
| D7 | Dark dwarves gate | Chaos tribe, advance-gated like the neutral dwarves; not Wild | SUC-ABY-09: Chaos per OPERATOR 2026-12-18; mining edge needs a player-owned dwarf (AB-REQ-05) | pending veto |
| D8 | Age bands | 1-2 closed, 3-4 discovery, 5-6 heating, 7-8 overrun, 9-10 bosses. Dark waves from age 3. | Interpretation 2026-12-18; age 3 is OPERATOR 2026-12-19. `age.txt` untouched. | age 3 OPERATOR; bands pending veto |
| D9 | War Troll, War Mammoth | Nature -> Chaos | Same Troll race is Chaos (interpretations.md, 2026-12-18) | pending veto |
| D10 | Portal guardian (OQ-ABY-05) | One player-0 fortified unit of an existing type (Minotaur Warrior), 0 movement, on the surface portal tile | No new row. Killing it is SUC-ABY-03. | pending veto |
| D11 | Seal breaker (OQ-ABY-06) | Unseal spell, or destruction of the city that cast the seal | SUC-ABY-04 step 3 already says this | pending veto |
| D12 | Pressure steps (OQ-ABY-04) | discovery +0, heating +1/turn, overrun +2/turn, bosses +3/turn; no rise while sealed | Placeholders for a balance run; not tuned | pending balance run |
| D13 | Item map sprites | Keep `SPRITE_LAMP` | S2-2 default; no item sprite art requested | pending veto |
| D14 | Minotaurs and Drow | **Minotaurs:** Chaos-buildable and barbarian lieutenants (one type, two owners). **Drow:** in NO tribe's build list; barbarian lieutenant with a Chaos affinity. Field change: `CantBuild` on the Drow row, not a move. | Operator 2026-12-18 and 2026-12-19 ("Yes, these would make perfect lieutenants"); operator 2026-12-19 ("drow and death knight are rogue units, mavericks"). This supersedes the earlier "drow is chaos" tribe line for buildability; the Chaos affinity remains the tribe-level label. | Minotaurs pending veto; Drow AI application of the maverick message, pending veto |
| D15 | Permanent unit blessing | Make the unit veteran (`SetVeteran`), plus one SLIC flag "already blessed" | Operator 2026-12-19 calls veteran "KISS" | pending probe S5-4 |
| D16 | One-turn stat curse | Delta in a SLIC array; `ModifyUnitStat` on BeginTurn; removed at turn end | Engine modifiers are not saved (PR #470); SLIC arrays are `[static]` saved | pending probe S5-3 |
| D17 | Permanent "cannot become veteran" curse | SLIC handler on trigger `250UnitGainedVeteranStatus` calls `UnsetVeteran`; flag in an array | Mod-only workaround; avoids an engine flag | pending probe S5-4 |
| D18 | Chaos and Death alignment | **Chaos and Death start at peace with each other.** Abyss dark forces (wardens, wandering Death Knight and Dracolich, dark waves, Drow and Minotaur lieutenants) spare both tribes where the engine allows. Werewolves attack anyone (operator 2026-12-19). | Operator 2026-12-19: "but chaos and death are bedfellows". Mechanism unknown: `ChangeDiplomaticState` exists in SLIC; barbarian hostility path unknown. | AI application, pending veto; probe S5-7 |
| D19 | Dark Queen defeat | If no victory builtin (S5-8): message plus Abyss-won flag; no game-end call until Wave 9 | Keeps the victory path mod-only | pending probe S5-8 |
| D20 | Hero scope | KEEP the 9 shipped heroes and ADD the MoM heroes from `momjr_csv/heroes.csv` (35 hero rows) as appended units, summon-only, `CantBuild`, through the existing hero mechanism (`_HERO_UNITS` in `tools/ctp2_generator.py:9088` and `mod_policy.json` `unit_roles.heroes`). | Operator: "we need to add heros". CORRECTION 2026-12-19 (orchestrator): 9 heroes ALREADY ship (`UNIT_ARIEL, SERENA, FREYA, ALORRA, JAFAR, RJAK, MALLEUS, TAURON, WARRAX` each found once in Units.txt `[observed]`); the earlier "0 heroes ship" grepped the wrong names (`HERO_`, `Aerie`). hero-scarcity.md is extended, not superseded. The generator does not read heroes.csv today; S7-3 adds that reader or appends rows to units.csv. Also: `mod_policy.json` lists `UNIT_DEATH_KNIGHT` under `champions`; D6 (CantBuild) must update that role too. | pending veto |
| D21 | Non-hero rows in heroes.csv | Excluded: 12 rows (Basilisk, Call the Void, Category:Hero Abilities, Category:Heroes, Experience Level, Hero, Hero Abilities, Hero Strategy, Heroism, List of Heroes, Recall Hero, Summon Hero) | Spells, categories or wiki pages `[observed]` | AI, not vetoed |
| D22 | Hero art | Reuse existing unit sprites until an art pick round | No hero art exists | pending operator |
| D23 | Death balance numbers (BR-ABY-09) | No numbers until a balance run; placeholder change = 0 | Operator gave the direction, not numbers | pending balance run |
| D24 | City curse duration n | 3 turns | Matches SUC-ABY-11 default | pending veto |
| D25 | Life carve-out (SUC-ABY-08) | Message only until a hook exists; the real skip is binary (B9-7) | The combat code reads the effect; SLIC cannot skip it `[static]` | pending probe S6-7 |
| D26 | Wardens and raiders vs Chaos and Death | Spared where the engine allows; werewolves excepted | Follows D18. The probe decides whether "spared" is achievable (S5-7). | pending probe S5-7 |

---

## 2. Existing waves (reference, not rewritten)

- Wave 3 (S3-1..S3-3) and Wave 4 (S4-1..S4-5) stay as in `critique-todo.md`.
- **Amendment to S4-2 (this file).** S4-2 adds these rows, appended to `momjr_csv/units.csv`, each with a GL string and a sprite id appended to `newsprite.txt`:
  - 3 dark dwarves (DARK_DWARF_WARRIOR, DARK_DWARF_CROSSBOW, DARK_DWARF_RUNESMITH), tribe Chaos, gate per D7.
  - WEREWOLF, tribe Chaos, not buildable by cities (curse result, a wanderer per AB-REQ-06); its build flag is a decision in S5-1. Default: `CantBuild`.
  - DARK_QUEEN, `CantBuild`, not on the board at start (SUC-ABY-13 step 4).
  - **Field changes, not new rows:** `CantBuild` on the existing Death Knight row (`units.csv` line 59, D6) and on the existing Drow row (D14). Both are field edits in place; no removal, no reorder.
  - Warden rows: none new. Lich (line 60) and Vampire (line 75), Dracolich (line 58) are existing rows.
  - Heroes are NOT in S4-2. They are Wave 7.
  - Verify: validator 0 FAIL; `^UNIT_` prefix check holds; `build_sprites` reports the new sprites built.

---

## 3. Wave 5: probes and decision gate (sequential)

Wave 5 is the existing S5-1, which becomes the gate and the probe list. Probes use the installed debug exe through `tools/uiwalk/uiwalk.py` (`UIWALK_LAUNCHER=1`, `--use-debug-exe`). Check `Launch mode : debug-preferred` and the `Executable` line before trusting a result. Check no `ctp2*.exe` runs before and after each run.

- [OPEN] **S5-1** Gate: operator veto of section 1 recorded in `interpretations.md`, one dated line per D-row the operator changes. Silence on a row is not a veto. Includes the WEREWOLF build flag default (`CantBuild`).
  _Owner:_ Ranger. _Files:_ `interpretations.md`.
  _Verify:_ `grep -c "2026-12-19 (operator)" interpretations.md` is at least 9; `grep -n "pending veto" interpretations.md` lists only rows the operator has not answered.

- [OPEN] **S5-2** Probe OQ-ABY-08: can `CreateUnit` make a player-0 unit?
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p08_create_player0.slc` (new), `.tmp/probes/p08_receipt.md`.
  _Method:_ a probe SLIC calls `CreateUnit(0, UNIT_MINOTAUR_WARRIOR, loc, 100)` on a test map and reads back the owner.
  _Verify:_ `runs/engine_stdout.log` shows either the owner `0` at `loc`, or the run dies at `slicfunc.cpp:3294`. A run with no owner line and no crash is NOT TESTED.

- [OPEN] **S5-3** Probe OQ-ABY-03: do SLIC arrays hold a stat change across save and reload, and does `ModifyUnitStat` reach combat?
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p03_stat_reload.slc` (new), `.tmp/probes/p03_receipt.md`.
  _Method:_ apply `ModifyUnitStat(u, 0, +2)`; store +2 in a SLIC array; save; reload; re-read the array; read the unit's attack before reload and after reload with no re-apply.
  _Verify:_ receipt gives three values: the array after reload, the attack before reload, and the attack after reload with no re-apply. If the third is the base value, D16 holds (re-apply required). Falsifier: the third equals the second, so no re-apply is needed.

- [OPEN] **S5-4** Probe OQ-ABY-11 and D17: `KillUnit` then `CreateUnit` on the same tile; does `SetVeteran` fire `250UnitGainedVeteranStatus` so a handler can call `UnsetVeteran`?
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p04_transform_veteran.slc` (new), `.tmp/probes/p04_receipt.md`.
  _Verify:_ the trigger line appears on `SetVeteran`, and the unit reads not-veteran after the handler; the new unit stands on the same tile after `KillUnit`.

- [OPEN] **S5-5** Probe OQ-ABY-19 and OQ-ABY-07: kill, capture, plane-change hooks; a hut entry hook.
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p05_hooks.slc` (new), `.tmp/probes/p05_receipt.md`.
  _Verify:_ each event logs its own line: kill, capture, plane change, hut entry. An event with no line is NOT TESTED, not a no.

- [OPEN] **S5-6** Probe, new (OQ-ABY-22): is there any SLIC verb that writes city output (food, shields, gold), so a city curse has a mod-only lever? Read `exe_has.py` output for city-writing names; test the best one.
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p06_city_lever.slc` (new), `.tmp/probes/p06_receipt.md`.
  _Verify:_ the city's shield or food value changes between two turns, with the verb's name in the log. No verb: D5 is binary-only.

- [OPEN] **S5-7** Probe OQ-ABY-18, OQ-ABY-20 and D18/D26: can a player-0 unit be ordered to the portal tile each turn; does a wandering Death Knight attack a Death-tribe city; does `ChangeDiplomaticState` for the barbarian player with Chaos or Death keep those tribes at peace?
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p07_move_attack_peace.slc` (new), `.tmp/probes/p07_receipt.md`.
  _Verify:_ the unit's tile on the next turn equals the ordered tile; an attack line names the Death city on turn N, or none across N turns (N stated before the run); the diplomatic state read back after the call is the requested state. The read-back line is the discriminator; a call with no read-back is NOT TESTED.

- [OPEN] **S5-8** Probe OQ-ABY-16(b), OQ-ABY-17 and OQ-ABY-02: a SLIC victory builtin; SLIC difficulty read (static says no builtin, no `difficult` match in `slicfunc.cpp`); `IsPairedTower` with one pair.
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p08b_victory_difficulty.slc` (new), `.tmp/probes/p08b_receipt.md`.
  _Method:_ run the same SLIC at two difficulty settings and compare the returned value. Search the exe for victory-type names with `exe_has.py`.
  _Verify:_ same value at both difficulties confirms OQ-ABY-17 (D19 applies if no victory builtin). Different values: record the builtin.

- [OPEN] **S5-9** Probe OQ-ABY-21: how many tower sites on `scen0000`'s map can hold a warden?
  _Owner:_ Fighter. _Files:_ `.tmp/probes/p09_tower_sites.md` (receipt).
  _Method:_ count tower or dungeon site records in the map data, read-only.
  _Verify:_ receipt gives a number. At least 4 keeps D3. Fewer than 4 reopens D3.

- [OPEN] **S5-10** Receipt reconciliation. Close each OQ-ABY row the probes answered (CLOSED with its receipt path); mark the rest OPEN; sort each mechanism into mod-only or binary (Wave 9).
  _Owner:_ Ranger. _Files:_ `specs/abyss-use-cases.md`, `.tmp/critique.md`.
  _Verify:_ `grep -c "^| OQ-ABY" specs/abyss-use-cases.md` is 21 or more; each closed row cites a receipt path.

---

## 4. Wave 6: Abyss mechanics in SLIC, mod-only (sequential)

Each task waits for its probe. A task whose probe came back negative takes its binary placeholder from section 7 and does not wait.

- [OPEN] **S6-1** Portal stage and pressure (SUC-ABY-01; BR-ABY-02; D8, D12). Read each player's age; set the world stage to the highest; raise pressure by the stage step; store stage and counter in SLIC globals (saved).
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_stage.slc` (new); `scenario.slc` include only if the generator does not own it.
  _Depends on:_ S5-10. _Verify:_ a 2-turn test on a new game: the stage message fires once per stage change; reload restores the counter; validator 0 FAIL.

- [OPEN] **S6-2** Portal crossing and seal (SUC-ABY-02, SUC-ABY-04; D11). Crossing moves the whole army to the paired tile when the stage is not closed, the guardian is dead, and the seal is off. The seal is a SLIC flag with caster and turn.
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_portal.slc` (new).
  _Depends on:_ S5-8 (paired tower). _Verify:_ an army crosses with the seal off and stays with it on (two runs); the seal flag survives reload.

- [OPEN] **S6-3** Warden sites and raider spawns (SUC-ABY-07 steps 1-4; SUC-ABY-13 step 3 from discovery to heating; D3, D26). SUC-ABY-13 owns spawns from discovery until heating; SUC-ABY-07 from heating on (interpretations.md, 2026-12-19).
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_wardens.slc` (new).
  _Depends on:_ S5-2 (player-0 create), S5-7 (player-0 move and peace), S5-9 (site count). If S5-2 crashes: spawn for an AI player and reopen the Wild design (R1).
  _Verify:_ wave count per stage matches the table; no warden site spawns twice in one turn (grep the log for duplicate site ids).

- [OPEN] **S6-4** Dungeon sites and payouts (SUC-ABY-06; BR-ABY-07; AB-REQ-04). Entry draws one encounter from the plane's tier table (weighted by stage), resolves by normal combat, and grants the payout from the reward table. A gate advance is never granted.
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_dungeons.slc` (new); `momjr_csv/advances.csv` (`GoodyHutExcluded` flag column only).
  _Depends on:_ S5-5 (hut hook). _Verify:_ 20 dungeon entries on a test map; no `GoodyHutExcluded` advance appears in the grants (OQ-ABY-13 receipt).

- [OPEN] **S6-5** Wave DC, Dark Queen summon and Abyss win (SUC-ABY-13 steps 2, 4, 5; D19). Wave DC = sum over units of stats x count. If S5-8 finds no difficulty read, DC scales by world stage only (B9-3). The Queen is summoned for player 0 at the fourth warden's death site (OQ-ABY-15). Her death sets the Abyss-won flag.
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_queen.slc` (new).
  _Depends on:_ S5-2, S5-5 (kill hook), S5-8. _Verify:_ the fourth warden kill logs the summon line at the same tile; the Queen is absent before the fourth kill; her death sets the flag.

- [OPEN] **S6-6** Curses and blessings (SUC-ABY-14; SUC-ABY-11 timed effects; AB-REQ-09; D15-D17, D24). Each curse or blessing is a record in SLIC arrays with an expiry turn.
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_curses.slc` (new); `scen0000/default/gamedata/mom_spellbook_cast.slc` (cast entries only).
  _Depends on:_ S5-3, S5-4, S5-6. _Verify:_ a mid-effect save reloads and the effect is re-applied (S5-3 falsifier); the one-turn stat is gone on its expiry turn, with no residue in the arrays.

- [OPEN] **S6-7** Abyss terrain, Death balance and Life carve-out (AB-REQ-05, AB-REQ-07, SUC-ABY-05, SUC-ABY-08, BR-ABY-09; D23, D25). Death units get the Abyss-plane stat change; Life anti-undead spells (`SPELL_DISPEL_EVIL`, `SPELL_HOLY_WORD`) show a message on the Abyss plane and do not apply.
  _Owner:_ Ranger. _Files:_ `scen0000/default/gamedata/mom_abyss_balance.slc` (new).
  _Depends on:_ S5-3 (re-apply on plane change), S6-1. _Verify:_ a Death unit's stat differs between planes after a plane change; the carve-out message appears on the Abyss plane only. The real combat skip is B9-7 if no hook exists.

- [OPEN] **S6-8** Carried items re-apply after reload (BR-ABY-05; items-and-vessels.md). Ring bonuses and the Lamp state live in SLIC arrays and re-apply on BeginTurn.
  _Owner:_ Fighter. _Files:_ `scen0000/default/gamedata/mom_items.slc`.
  _Depends on:_ S5-3. _Verify:_ equip a Ring, save, reload: the bonus shows on the first turn after reload (receipt with three values as in S5-3).

---

## 5. Wave 7: heroes (sequential)

Design first. No hero row is written before S7-1 is approved (use cases before data).

- [OPEN] **S7-1** Hero use cases (Oracle Consult, then Ranger writes). Covers summon through existing spellbook summon spells, CantBuild, the ladder gate in `hero-scarcity.md`, carried items (SUC-ABY-10), and the rule that a hero is never a payout (BR-ABY-07).
  _Owner:_ Oracle (Consult), then Ranger. _Files:_ `specs/heroes-use-cases.md` (new); `specs/hero-scarcity.md` (Disposition line only: "Superseded by specs/heroes-use-cases.md, D20").
  _Verify:_ `grep -n "Superseded" specs/hero-scarcity.md` matches; the new spec lists its own OQ rows.

- [OPEN] **S7-2** Record the hero scope veto (D20, D21) in `interpretations.md` with the quote.
  _Owner:_ Ranger. _Files:_ `interpretations.md`. _Verify:_ the dated line exists (`grep -n "heroes" interpretations.md`).

- [OPEN] **S7-3** Append 35 hero rows to `momjr_csv/units.csv` (from `heroes.csv`, `CantBuild`, summon prerequisite per the ladder table). Reuse existing unit sprites (D22).
  _Owner:_ Ranger. _Files:_ `momjr_csv/units.csv`; `momjr_csv/heroes.csv` (read-only source); `newsprite.txt` only if a new sprite id is needed.
  _Verify:_ validator 0 FAIL; `^UNIT_` prefix check holds; `CantBuild` count in `Units.txt` rises by 35.

- [OPEN] **S7-4** Hero summon spells: wire each hero's spellbook summon to its unit row.
  _Owner:_ Ranger. _Files:_ `momjr_csv/spells.csv`, `scen0000/default/gamedata/mom_spellbook_cast.slc`.
  _Verify:_ a summon of one hero per school produces a unit of that type (one log line per hero).

- [OPEN] **S7-5** Heroes with carried items (SUC-ABY-10): one item per hero; the bonus re-applies on BeginTurn (S6-8 pattern).
  _Owner:_ Fighter. _Files:_ `scen0000/default/gamedata/mom_items.slc`. _Depends on:_ S6-8.
  _Verify:_ hero plus Ring, save, reload: the bonus stays (receipt).

- [OPEN] **S7-6** Hero battery: validator, `^UNIT_` prefix, a hero summon in a new game, Freya save load.
  _Owner:_ Fighter. _Verify:_ receipts, verbatim lines.

---

## 6. Wave 8: final mod wave (sequential)

- [OPEN] **F8-1** Regenerate from the control plane into `scen0000`; diff against the pre-wave tree. The diff holds only intended changes.
  _Owner:_ Ranger. _Verify:_ the diff lists only Wave 6-7 files; the S0-3 builtin check reports no missing engine builtin.

- [OPEN] **F8-2** Validator 0 FAIL; `^UNIT_` prefix check; no SLIC warning in the log.
  _Owner:_ Fighter. _Verify:_ `validate_scenario.py --scenario Scenarios/mom/scen0000` prints `0 failure(s)`.

- [OPEN] **F8-3** Rebuild `mom.zip` (`tools/build_mod_zip.py`, usage read first).
  _Owner:_ Fighter. _Verify:_ zip timestamp newer than every changed `scen0000` file; new TGAs listed in the zip.

- [OPEN] **F8-4** Headless battery (S4-4) in full, plus Abyss steps: stage message at age 3; portal refuses crossing at ages 1-2.
  _Owner:_ Ranger (reads logs). _Verify:_ PASS lines for `mom_new_game.json`, `mom_ingame_load_freya.json`, `magic_j_e2e.json`; screenshots of Freya and the `j` menu; `runs/engine_stdout.log` shows no SLIC or DB error.

- [OPEN] **F8-5** Commit per wave in the mod repo with `mom.zip`. Reconcile Abyss spec rows to probe receipts. No push.
  _Owner:_ Fighter. _Verify:_ `git status` clean apart from scratch; `git show --stat HEAD` lists `mom.zip`.

---

## 7. Wave 9: binary changes (LAST, separate, each its own commit)

Starts only when Waves 5-8 are DONE and the operator asks for binary work. Each item exists only because its mod-only path failed or does not exist. Each needs an engine spec change first (Article IX), then the engine change, then removal of the mod placeholder.

| # | Feature | Needed because | Minimal engine change | Mod placeholder until then | Save-compat |
|---|---|---|---|---|---|
| B9-1 | Persisted unit stat modifiers | Only if S5-3 says re-apply is not enough | Serialize the four modifier fields in `UnitData` | D16 array re-apply | New serialized member: save version. Claim the next free number after the current top; confirm the table first. |
| B9-2 | Famine (city food write) | Only if S5-6 finds no lever | SLIC verb to set city food for n turns | D5 substitute | Transient: no version. Stored: version. |
| B9-3 | Difficulty read | Only if S5-8 confirms no read | Expose `g_theGameSettings->GetDifficulty()` as a SLIC int (`GameSettings.h:114`, `[static]`) | Wave DC by stage only (S6-5) | None (read-only) |
| B9-4 | NoHeal unit flag | items-and-vessels Phase 2 | Flag in `unit.cdb` and `UnitData.cpp` | ChargeHP via `MaxHP` (existing) | If a member is added: append, then version. Low value; may drop. |
| B9-5 | Victory call | Only if S5-8 finds none | Expose a victory SLIC call | Abyss-won flag and message (D19) | None |
| B9-6 | Player-0 null guard in `CreateUnit` | Only if S5-2 crashes | Move the `g_player[owner]` deref at `slicfunc.cpp:3294` below the null guard at `:3323` | Spawn for an AI player | None |
| B9-7 | Life anti-undead skip | Only if S6-7 finds no hook | Check undead target and plane in the combat path | Message only (D25) | None |
| B9-8 | Never-veteran flag | Only if S5-4 shows the 250 handler does not stop veteran | Engine flag blocking veteran | D17 handler | Saved bit: version |

**Save-compat rules for every Wave 9 item** (repo `AGENTS.md`, "Save-game compatibility"):
- Classify each new member as runtime-only or persistent. Runtime-only goes outside the `StoreChunk`/`LoadChunk` range, initialised in every constructor, including the load constructor.
- Persistent: one save version in five places (`k_GAME_MAGIC_VALUE`, `s_magicValue`, `k_NUM_MAGIC_VALUES`, `k_SAVE_VERSION_*`, `Serialize()`); write always, read only at or above the version, else default.
- A derived SLIC property uses `AddAccessor`, never `AddMember`. Enums and tables append only.
- Verify: load `QUICKSAVE-Freya` and one stock save on the new build; save, reload, compare.
- Version numbers: the repo rules list 68-71 claimed and the test saves use 72. Confirm the table before choosing a number.

---

## 8. Risks (top 5), each with its discriminating check

| # | Risk | Discriminator | If it fires |
|---|---|---|---|
| R1 | `CreateUnit` for player 0 crashes (OQ-ABY-08; `slicfunc.cpp:3294` derefs before the null guard at `:3323`) | S5-2 log: owner `0` line vs crash at `:3294` | Barbarian spawns move to an AI player; the Wild design changes; B9-6 opens |
| R2 | A mid-effect save reloads without its stat (OQ-ABY-03c) | S5-3 third value equals base | Re-apply on BeginTurn for every stat curse and ring (D16); B9-1 is scoped |
| R3 | Difficulty cannot be read (OQ-ABY-17) | S5-8 same value at two difficulties | Wave DC by stage only; difficulty term waits for B9-3 |
| R4 | A new or changed row shifts saved indices | `^UNIT_` prefix check fails, or `QUICKSAVE-Freya` fails to load | Revert the wave; re-append. Never fix by reordering. |
| R5 | Peace between Chaos and Death does not hold (D18, D26): the barbarian player is hostile to all by default | S5-7 read-back of the diplomatic state, and any attack line on a Death or Chaos city | Dark forces hit both tribes; the balance rule (BR-ABY-09) and D26 are reopened. Mod-only fallback: none known. |

Also open, not in the top 5: scope and art for 35 heroes (D20, D22; S7-2 answer); whether `scenario.slc` includes are generator-owned (S6-1); whether wardens can be cities (`CreateCity` exists in the exe but has no SLIC use in `scen0000`, `[observed]`).

---

## 9. Blockers

- **Executor authority.** `Scenarios/mom/AGENTS.md` and the repo `AGENTS.md` say Codex does not write `scen0000` or `momjr_csv` without a task-level grant (`plan.md`, Blockers). The operator's 2026-12-19 objective is the authorisation for Waves 5-8. Record that grant in `interpretations.md` before Wave 5 starts.
- **Wave 2 residue.** S2-2 stays OPEN until the seven residual items in `critique.md` (S2-4 receipt) are answered. Waves 6-7 depend on D8, D10-D12.

---

## 10. Task count

| Wave | Tasks | Owner mix |
|---|---|---|
| 3 (existing) | 3 | Ranger |
| 4 (existing, S4-2 amended) | 5 | Fighter and Ranger |
| 5 (probes and gate) | 10 | Fighter x8, Ranger x2 |
| 6 (Abyss SLIC) | 8 | Ranger x6, Fighter x2 |
| 7 (heroes) | 6 | Ranger x3, Fighter x2, Oracle x1 |
| 8 (final mod) | 5 | Fighter x3, Ranger x2 |
| 9 (binary, gated) | 8 features | each its own spec and commit |

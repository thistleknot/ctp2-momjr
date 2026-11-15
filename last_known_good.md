# Last known good (MoM)

## Candidate (2026-11-15): spellbook numeric-flow build, awaiting manual acceptance

- Installed executable: `ctp2_program\ctp\ctp2-dbg.exe`, SHA-256 `0E16588EB015DDA7E16366B2CE275255D7E74D7FE2316F33ADBAC7ECA0C3D5A0`; source and installed hashes match. Previous executable backup: `.tmp\clean-build\ctp2-dbg.exe.before-spellbook-j-route-20261115.exe`.
- Candidate changes: `J` opens the sphere-specific spellbook hub; numeric response keys invoke the same completed-click path; spell and summon flows expose detail before separate confirm/cancel; summon order keeps the existing dynamic channel countdown.
- Static/spec checks passed, but this candidate is **not** gameplay-verified. Operator acceptance is pending at 800x600. No UIWalk was run. Do not promote this candidate to last-known-good until the operator confirms the flow.

## Lessons from the numeric SLIC flow

- A key reaching a menu is not enough: it must invoke the same response callback as a completed mouse click so navigation continues to the next declared page.
- Model and test the entire decision sequence: landing page, selection, detail and cost, separate cancel/confirm, then command result. A first keypress must not commit or merely close the dialog.
- Preserve existing navigation when changing an entry point; routing `J` directly to the spellbook required a More route to keep Magic Status, summons, and Very Rare spells reachable.
- Build and static checks do not prove the visible flow; use the agreed 800x600 acceptance profile and record the operator result before calling it verified.

## Last runtime-verified (2026-11-12): working build, verified in-game turn 1

- Verified by the operator playing it: New Game with the `mom` pack, then in-game turn 1 with mom civs present (Tribes of Life, etc.). Screenshot from the game, not the harness. Turn 10 and the harness walk are NOT verified.
- Engine: branch `pr476-with-mom-fixes` in `H:\Games\civctp2-issue471`, commit `69993ef27`, debug exe `ctp2-dbg.exe` 27866624 bytes, SHA-256 `bcd97900c0d6d995…`. Backup copy: `.tmp\clean-build\install-before-leaderfix\ctp2-dbg.exe`.
- Stack, bottom to top:
  1. `origin/master` (`cb13a8df2`), already containing PRs #467 and #468.
  2. PRs #469, #470, #472, #473 merged in order 470, 472, 469, 473, giving `34ef51fa3`.
  3. PR #476 merged, giving `9f8cd1fd0`.
  4. `3830405ed` Cap player count to civilisation records (LKG port).
  5. `325f49765` tolerate scenarios without Gaia endgame records (fork `5affea6`, the #471 Gaia crash fix).
  6. `69993ef27` Rebuild tribe list from loaded civ DB; leader name from selected civ.
- NOT in this state: `7eb97ad50` / `34193b2fe` (default empire and leader name). It greyed Peasants and crashed at EndTurn, so it was rolled back.
- Known open: in-game leader name and default empire still not Tribes of Life / Ariel; turn 10 untested; AI map geometry asserts appear on some runs.
- Data: `Scenarios\mom\scen0000` = `ff802b7`, unchanged.
- Runtime DLLs: the 32-bit set (SDL2, SDL2_mixer, tiff, zlib1, jpeg62, zlibwapi, anet2) plus the VS2022 debug set (`anet2d`, `tiffd`, `zlibwapid`, `MSVCP140D`, `VCRUNTIME140D`, `ucrtbased`). Do not use the old VC6 `anet2d.dll` (imports `MSVCRTD.dll`).
- Game settings: the game rewrites `userprofile.txt` on exit (fullscreen, empire count). Windowed 1280x1024 is the intended setting.

## Previous last known good (2026-11-07), engine 1d47fc2a1

Verified 2026-11-07 by loading to in-game turn 1 (4000BC, Peasants selected) in the headless harness.

## Data

- Commit: `ff802b7` (2026-10-25). Its `scen0000` is identical to `87f5937` (2026-10-24), which also loads.
- Next commit `d65a4ce` (2026-10-29) does NOT load: loading stalls at about 75–80%.
- Culprit (isolated): `scen0000/default/gamedata/mom_spellbook_cast.slc` from `d65a4ce`, +805/-38 lines. Standalone test on the good data reproduces the stall (frame hash `732ea15…`).
- Cleared by isolation: `mom_magic.slc`, `Advance.txt`, `Units.txt`, `uniticon.txt`, and the other five spellbook `.slc` files (each tested on the good data).

## Engine

- Commit: `1d47fc2a1` (2026-10-29), source build, 0 errors, 74 warnings (15:53 build).
- Required: copy the 16 runtime DLLs from `ctp2_program\ctp` into the build's `ctp2_code\ctp` before any launch
  (D3D8.dll, D3D9.dll, D3DImm.dll, DDraw.dll, anet2d.dll, liblzma.dll, mss16.dll, mss32.dll, msvcp140.dll, msvcp140d.dll,
  tiffd.dll, ucrtbased.dll, vcruntime140.dll, vcruntime140_1.dll, vcruntime140d.dll, zlibwapid.dll).
- Without them the build freezes on the main menu even with 0 errors.

## Evidence

- Run `20261107-065845-lkg-1d47fc2a1-pass1`: turn 1 with the DLLs present.
- Run `20261107-075254-mom_87f5937`: turn 1 on the two-week data.
- Run `20261107-104243-mom_bisA`: turn 1 with `d65a4ce` unit/advance/icon data on top of the good data.

## Rules for this repo

- Start any change from the last known good data. Test each change set alone before combining it with others.
- The first re-import set is the fae movement changes (`move_bonus=100` on the 13-unit roster, and `CargoData { MaxCargo 8 }` on Floating Island). Apply them through the generator, never by hand-editing `scen0000`.

# AGENTS.md — MoM mod data repo

Read `last_known_good.md` before any change. It records the last data commit and engine build that load to in-game turn 1,
and the commit that does not load. Start new work from the last known good data, not from the working tree.

- Generated files under `scen0000\` come from `tools\ctp2_generator.py` in the harness repo, never hand edits.
- Test each change set alone before combining it with others.
- The engine build needs the runtime DLL set listed in `last_known_good.md` before any launch.

## ComfyUI art output (operator, 2026-12-18)

- The ComfyUI host (`192.168.3.17:8188`) writes its images to `Y:\comfyui\output`. Read finished art from that folder when the HTTP `/view` or `/history` route fails, for example when the server returns HTTP 500 on `/object_info`.
- `Y:\comfyui\output` holds other projects' runs. Read only files whose names or folders match this campaign. Never delete or move anything there.
- This only helps for images the server already wrote. It cannot start a generation: new art still needs the server's model folders readable (the 2026-12-18 fault was `[Errno 5] Input/output error` on `models/vae`).
- Candidate art for this mod is built under `.tmp\art\` by `gen_art.py` and reviewed from `.tmp\art\review.html`. Nothing is installed until the operator picks.

## Lessons learned (2026-12-19)

- **`install_crafted_art.py --file` takes bare `IDENT=PATH`:** passing `ICON_UNIT_X=...` or `SPRITE_X=...` double-prefixes the output filename (`ICON_UNIT_ICON_UNIT_X.tga`, `SPRITE_SPRITE_X.tga`). For items that keep `SPRITE_LAMP` on the map, copy `ICON_UNIT_<ITEM>.tga` directly so `build_sprites.py` does not compile unused map sprites.
- **`tools/build_sprites.py`:** `MAKESPR_PY` must resolve relative to `Path(__file__).resolve().parent / "makespr.py"`, not `REPO_ROOT / "makespr.py"`.
- **Player-0 SLIC spawns:** `CreateUnit` (`slicfunc.cpp:3294`) dereferences `g_player[owner]->GetGovernmentType()` before its null guard (`:3323`). Always use `CreateUnitFull` (`slicfunc.cpp:8284`) for player-0 / Abyss spawns.
- **Narrow projection (`ctpedit.py mom-build`):** `CTP2_MOM_NARROW_PROJECTION=1` in `tools/moo_qa_pipeline.py` runs full generator + CTPEd ShieldHunger QA in staging and idempotently projects only the new units, icons, `Advance.txt` prereqs, GL strings/sections, and `mom_gating.slc` rules onto live `scen0000`, preserving the live summon confirmation flow.
- **SLIC & Spec Gates:** Run both `C:\Users\user\py310\Scripts\python.exe tools\test_mom_slic.py` (enforces ASCII-only `.slc`) and `tools\validate_scenario.py --scenario Scenarios\mom\scen0000` before packaging `mom.zip`.
- **World & Pacing Design:** Keep craftable items age-gated in `momjr_csv/units.csv` (`Expedition Torches` as `nil` Turn-1 staple, remaining 7 across Ages 1–7); keep `TILEIMP_PLANE_PORTAL` `OnlySpecialBuild` + `CantPillage` (no `PlacedAtStart` or `Class:Structure1`) so Age 2 placement uses `FindPlanePortalSite` + `PlacePlanePortal`. See `docs/players-guide-to-arcanus-and-the-abyss.md` and `specs/fantasy-4x-rubric.md`.

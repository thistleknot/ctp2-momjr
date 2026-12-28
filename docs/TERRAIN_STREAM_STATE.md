# Terrain Streaming Review — Session Handoff State (2026-12-28)

## CURRENT SNAPSHOT (2026-12-28 — ALL LAND BIOMES FINAL & `clones=0`)
- **Live `.til` pair (`gtset555.til` → `gtset565.til`):** `406` base tiles, `3,321,874` B byte-exact, `221` transitions, `31` rivers, `167` improvements, **`sync-check` PASS**, backup under `.tmp\clean-build\pre-final-bake-20261228\`.
- **Every land biome meets `[5, 8, 13]` with `clones=0`:** `PLAINS 13/13` (mud rim fixed across `30` strips), `TUNDRA 9/9` (rim harmonized), `GLACIER 5/5` (`snow_drifts`, `blue_seracs`, `ice_floes`, `pressure_ridges`, `ash_serac_pool`), `GRASSLAND 14/14`, `DESERT 5/5` (oasis archived), `SWAMP 12/12` (`t=680` tarpit), `JUNGLE 9/9`, `MOUNTAIN 15/15` (`851/852` culled), `HILL 13/13`, `BROWN_HILL 5/5` (`1803/1804` culled; `BHN_12_arroyo_knolls` + `BHN_13_hogback_ridge` baked), `BROWN_MOUNTAIN 6/6` (`1905, 1907–1913` culled; cuesta/ochre domes/Zion intact), `FOREST 13/13`.
- **Engine Trio Installed & SHA-256 Verified (v1.9 `wldgen.cpp` + A* `m_reopen_count` fix + Wang-tile matcher + GL alpha sort):**
  - `ctp2.exe` (`Final-SDL`): `8DE78EABDBF2B5E0EFC9746C5F1803C9DE07E2DF759345C3B910061CABCAA61D`
  - `ctp2-dbg.exe` (`Debug-SDL`): `79F1C8DE49E928367847AC31842B7ADB93EF367819E830A4F772257BE9C365A5`
  - `ctp2-log.exe` (`Logging-SDL`, hardlinked across all 5 `.tmp\sim-trees\*`): `47C1872A3EB1727CC65C149FD5E4B6224116D6899852E3365E6E4ABBE91278C4`
- **4 parallel `harness-ranger` features LANDED (`sync-check` exit `0`):** Heroes + 1× Recall Scroll (`mom_heroes.slc` + `mom_items.slc` + `mom_spellbook_cast.slc`), 4 sibling `0..100` Telos catalysts + 8 Tolkien-style inactive City Gods (`mom_catalysts.slc` + `mom_city_gods.slc`), `T25` scenario-local `custommap.ldl` overrides (`default\` & `english\`), and `SenseNova-Decision-4B` driver wiring (`run_sim.py --p1-backend {idle,jev,sensenova}` + `SENSENOVA_SETUP.md`).
- **Stage 2 smoke verified (`task-6861`, `200t`, `--civ life --p1-backend jev`):** `SLIC_ERRORS=0`, `CRASHED=False`, **`m_reopen_count=0×`**, `1.7s/turn`, `MomHardCityCapCapture` live (`8` Death / `13` others / P0 uncapped).

## Earlier Session Detail (Superseded by Snapshot Above)
- **Active Klein job (`task-6075`):** `gen_fresh_grass_plains.py` — **checkpointed per image** (`SKIP exists` on restart!).
  - `GRASSLAND` (`FG01..FG15`): **14/13 LOCKED** (`FG01, FG02, FG03, FG04, FG05, FG06, FG07, FG08, FG10, FG11, FG13, FG14, FG15` + bonus **`PW13_sage_wild_oats`**); **`FG09_dewy_sedge` & `FG12_spring_patchwork` archived untouched** in `scratch\fresh_gp_candidates\`.
  - `PLAINS` (`btype=1`, **`13/13` COMPLETE & LOCKED**): **`PW01–PW08` + `PW09_tall_spelt_waves`, `PW10_summer_hayfield`, `PW12_cloud_wheat_shadow`, `PW14_bright_flax_steppe`, `PW15_meadow_wheat_edge`**. (`PW11_pale_millet_flat` archived untouched; `PW13` moved to `GRASSLAND`.)
  - **If interrupted on exit, resume safely with:**
    `C:\Users\user\py310\Scripts\python.exe "C:\Users\user\.gemini\antigravity-cli\brain\eaaa3d4f-db5a-4b96-8892-715066497593\scratch\gen_fresh_grass_plains.py"`

## Locked User Decisions (Do NOT Re-litigate)
- **`AGENTS.md` rule added:** Every terrain prompt on Klein (`192.168.3.17:8188`) MUST use a **real flat 2:1 CTP2 isometric diamond** in node `4` and a **locked MoM in-style reference with `[style of image 2]`** in node `5`; visually inspect image #1 before letting any batch run.
- **Fibonacci tiering (`[5, 8, 13]`):** `H:\Program Files(x86)\Activision\Call To Power 2\Scenarios\mom\docs\biome_tier_ratios.xlsx` (`NORMDIST`/`STDEVP`, 3 live tabs).
- **`JUNGLE` (`btype=7`, `8/8` COMPLETE & LOCKED):** Keep `t=7, 701, 702`, moved `FOREST t=2201, 2202, 2302`, **`FJ6_river_mangrove`**, **`J_04_deep_rainforest`**. Rejected `FJ1–FJ5`, `J_01–J_03`.
- **`FOREST` (`btype=22`, `13/13` COMPLETE & LOCKED):** Keep `t=22, 23, 2203, 2204, 2205, 2301, 2303`, **`FF2_silver_beech`, `FF3_cedar_ridge`, `FF4_autumn_maples`, `FF5_birch_creek`, `FF6_cypress_oaks`, `F_02_spruce_hollow`**. Rejected `FF1_giant_redwoods`, `F_01`, `F_03`, `F_04`.
- **`SWAMP` (`btype=6`, `12/12` COMPLETE & LOCKED):** Rule: **every swamp shows visible water**. Locked **`t=680` tarpit** + **`ST6_01_tarpit_restyle` & `ST6_02_marsh_restyle` (both accepted for stock `t=6` layout!)** + `682, 651, 652, 681, 683` + replaced hill-shaped `t=602`→**`S_01_flat_tarpit`** and `t=603`→**`S_02_marsh_channels`**. (Rejected dry `S_03`, faint `S_05`.)
- **`GLACIER` (`btype=3`, `5/5` COMPLETE & LOCKED):** **`GL_01_snow_drifts`, `GL_02_blue_crevasse`, `GL_03_packed_firn`, `GL_05_powder_sheet`, `GLD_03_ice_floes`** (best flat 2:1 + Wang deltas `19.3–48.0`). Archived untouched: `GL_04`, `GLD_01`, `GLD_02`, `GLD_04`.
- **`DESERT` (`btype=5`, `5/5` COMPLETE & REVISED LOCK):** **`DI_01_saguaro_cacti` (#1), `DI_02_sahara_dune` (#2), `DI_04_oasis_pool` (#4), `DI_06_parallel_ripples` (#5), `DN_01_nevada_joshua` (#8)**. Archived untouched: `DI_03`, `DI_05`, `DI_07`, `DN_02`, `DN_03`, `DN_04`.
- **`BROWN_HILL` (`btype=18`):** Match `HILL` (`btype=9`) full-tile rolling ridges in warm brown (`--group BH`).
- **`MOUNTAIN` (`btype=8`, `17/17` COMPLETE & LOCKED):** Replaced 4 hidden `mad=0.0` clones (`806, 810, 811, 812`) with **`M_01_granite_spine`, `M_02_alpine_twin`, `M_06_pine_massif`, `M_07_waterfall_peak`** (clipped `M_04`, `M_05` skipped; `M_03` archived). Zero sandy skirts, zero brown desert valleys.
- **Playbook (`docs\playbooks\*`):** Shelved / dropped.

## Completed & Verified Assets
- **Abyss + Arcanus underwater clones (`1905ff1e`):** DONE, `sync-check` PASS, `WATER_BEACH` & all land biomes preserved byte-identical (`24/25` biomes in `gtset555.til` now `clones=0`; only `WATER_SHALLOW` `7/11` has 5 clones left).
  - QA sheet: `H:\Program Files(x86)\Activision\Call To Power 2\Scenarios\mom\docs\img\sheets\abyss_ocean_redcircled_qa.png`
  - 13-col live overview: `C:\Users\user\.gemini\antigravity-cli\brain\eaaa3d4f-db5a-4b96-8892-715066497593\scratch\biome_sheets\ALL_BIOMES_OVERVIEW.png`
- **Engine trio rebuilt, installed & SHA-256 verified (`task-5903`):** includes C++14 Wang-tile edge matcher (`4de0f605`), Spec v1.8 `wldgen.cpp`, `greatlibrary.cpp` alphabetical search sort, **zero diffusion**.
  - `ctp2.exe`: `2FC15AC4A297A55282C05F2EBD6CC84D87A94B27EF67CACCBDC407FFB5B9FEA6`
  - `ctp2-dbg.exe`: `E1F677D8CF916337770AE1884E926595BAD5C5CDAFA2ADD1B73F51072C54EBB8`
  - `ctp2-log.exe`: `C790F1C2BF12ACFD3C2F1525D9125DACAA7CD11343FEB9AB18771A3529D21335` (hardlinked across all 5 sim trees)
- **Stage 2 sim review (`34fada07`):** `FIX_FIRST` (do NOT run Stage 3 yet — `0/11` passed T250, `p1_def=11`, `civ_life_r2` hit `40×` `m_reopen_count < maxReopens` assert).

## Remaining Shortest-First Streaming Queue
Script: `C:\Users\user\.gemini\antigravity-cli\brain\eaaa3d4f-db5a-4b96-8892-715066497593\scratch\gen_remaining_land_queue.py`
Run one group at a time (each emits `PICKER_<GROUP>.png` in `~2.5–5 min`):
1. `--group J` (4 imgs, ~2.5 min)
2. `--group F` (4 imgs, ~2.5 min)
3. `--group S` (5 imgs, ~3.1 min)
4. `--group GL` (5 imgs, ~3.1 min)
5. `--group M` (7 imgs, ~4.4 min)
6. `--group T` (7 imgs, ~4.4 min)
7. `--group D` (8 imgs, ~5.0 min)
8. `--group BH` (8 imgs, ~5.0 min)
9. `--group WS` (8 imgs, ~5.0 min)

*(All flat 2:1 diamonds & live style anchors already extracted in `scratch\mmr_pool\`.)*

- **`TUNDRA` (`btype=2`, `9/8` COMPLETE & LOCKED):** Existing `4` + **`T_01_frost_lichen`, `T_02_permafrost_moss`, `T_04_snow_flecks`, `T_06_windy_heather`, `T_07_glacier_edge`** (harmonize outer rim band during `.til` bake so `T_07` delta `132–176` drops cleanly below `60`).
- **`HILL` (`btype=9`, `13/13` COMPLETE & LOCKED):** Existing `10` clean + **`H_01_twin_meadow_ridge`, `H_04_winding_valley`, `H_06_stepped_foothill`** (`H_02`, `H_03`, `H_05` archived untouched).
- **`WATER_SHALLOW` (`btype=10`):** Locked **`WS_03_wind_chop`, `WS_05_calm_lagoon`, `WS_06_drift_current`** (`3/5` clones replaced; `WS_01_clear_ripples` & `WS_08_tidal_flat` suggested to clear the last `2` clones).

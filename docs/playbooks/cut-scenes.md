# Playbook — Phased Cut-Scenes Production (`~20 min / 5s clip`)

**Status:** Active production playbook (2026-12-29). Technical spec, `480×288` (5:3) format rules, audio guidelines, and SLIC/C++ `PlayMovie` contract live in [`../cut_scenes.md`](../cut_scenes.md).

**Budget Baseline:** Local MiniMax H3 on `p5200` (`16 GB` VRAM) takes **`~20 min` per `5s` (`124f @ 24fps`) `480×288` clip**. Ship **RGB555 stills first** (`~20–30s` each on Klein-9B) for every slot so zero scenes block gameplay, then produce video phases independently as overnight GPU drops.

---

## Phased Rollout Ladder

| Phase | Scope | Clips | Est. GPU Time | Engine Requirement |
|---|---|---:|---:|---|
| **Phase 0 — Proof** *(done)* | `MOM_RUNE_OF_RULERSHIP.avi` + `7` Age RGB555 stills | `1` *(+ 7 stills)* | `0 min` *(video)* | Data-only (`uniticon.txt:438`) |
| **Phase 1 — Ages** | `1` cut scene per Age (Opening + Ages 2–7; Tarot deck thinning & Night rising) | `7` | `~2.3 hrs` | Small C++ `PlayMovie(p, file, textId)` |
| **Phase 2 — Wonders & Landmarks** | `5` Ring-forging Wonders (*data-only*) + Abyss Portal / Obelisk + Dark Queen Awakening | `7` | `~2.3 hrs` | Data-only for Wonders; `PlayMovie` for Portal/Queen |
| **Phase 3a — Core Heroes** | `5` sphere champions (`1` per sphere: Life, Nature, Sorcery, Death, Chaos) | `5` | `~1.7 hrs` | `PlayMovie` on Awakening / Trial-by-Fire |
| **Phase 3b — Full Hero Roster** | Remaining `10` named Heroes | `10` | `~3.3 hrs` | Same `PlayMovie` hook |
| **Phase 4 — Endings** | Campaign Victory & Defeat (*Unwritten Fates* epilogue) | `2` | `~40 min` | `PlayMovie` |

**Total (through Phase 4):** `31` new clips ≈ `~10.3 hrs` (easily split across 3–4 overnight runs).

---

## Reference-Grounding Matrix (Visual Cohesion Plan)

**Never render a cut-scene keyframe or MiniMax H3 clip from text alone.** Ground every shot via Klein `ReferenceLatent` (`[style of image 2]`, subject geometry from `image 1`) using **locked in-game MoMJR assets** already on disk so every movie matches the exact live sprites, towers, Tarot deck, and Dark Queen:

| Shot Group | Primary Subject Anchor (`image 1`) | Style / Palette Anchor (`image 2`) | Continuity Lock |
|---|---|---|---|
| **Age 1 — The First Deal** | `MOM_TAROT_BACK.tga` + `MOM_TAROT_WHEEL.tga` (PNG copy) | `docs/img/arcanus_gameplay_v8.png` | Exact Rider-Waite card backs & Aegean parchment map |
| **Age 2 — Omen of Bronze** | `ICON_MOM_TOWER_0.tga` / Mediterranean citadel | `docs/img/sheets/arcanus_tileset.png` | Coastal limestone citadel + black volcanic obelisk |
| **Age 3 — Night Falls on the Deck** | `.tmp/t20_batch/inputs/floating_island_input_512.png` | `MOM_TAROT_MOON.tga` | Exact Floating Citadel silhouette & waterfall under eclipse |
| **Age 4 — The Rift Opens** | `ICON_MOM_TOWER_2.tga` (Abyssal portal tower) | `docs/img/sheets/abyss_tileset.png` | Exact Abyss dead-earth/rift palette & basalt arch |
| **Age 5 — Whisper of Shades** | `ICON_UNIT_SHADE.tga` + `ICON_MOM_TOWER_1.tga` | `docs/img/sheets/abyss_tileset.png` | Exact ghostly Shade silhouette & obsidian cavern |
| **Age 6 — The Crimson Vigil** | `ICON_MOM_TOWER_3.tga` + `MOM_TAROT_TOWER.tga` | `MOM_TAROT_DEATH.tga` | Exact blood-moon fortress & scorched waning deck |
| **Age 7 — The Last Card** | `.tmp/t20_batch/inputs/dark_queen_input_512.png` | `MOM_TAROT_WORLD.tga` | Exact Dark Queen wings/crown behind single burning card |
| **Phase 2 — 5 Ring Wonders** | `ICON_UNIT_RING_MIGHT.tga` (ring silhouette) | Matching Sphere Wonder `ICON_WONDER_*.tga` + `docs/img/sheets/wonders.png` | Shared forged-ring DNA tinted per sphere (`Life/Nature/Sorcery/Death/Chaos`) |
| **Phase 2 — Landmarks (Portal / Queen)** | `dark_queen_input_512.png` + `ICON_MOM_TOWER_3.tga` | `docs/img/sheets/abyss_tileset.png` | Identical Dark Queen & Portal geometry across Ages 4, 7, and Endings |
| **Phase 3a/3b — Heroes (5+10)** | Unit's own locked `512×512` master (`.tmp/t20_batch/inputs*/*_512.png`) | `docs/img/sheets/units.png` / matching sphere Age keyframe | Exact face, armor, weapon, and mount from the unit portrait |
| **Phase 4 — Victory / Defeat** | `dark_queen_input_512.png` + `floating_island_input_512.png` | Age 1 (Victory dawn) / Age 7 (Defeat night) keyframes | Bookend continuity (`Age 1` dawn ↔ `Age 7` night) |

**First-batch grounding rule:** Once the 12 ungrounded draft keyframes (`.tmp/cutscenes/keyframes_12_sheet.png`) finish for silhouette/composition check, **re-render every keeper using the exact Reference-Grounding Matrix above** before dispatching any `~20 min` MiniMax H3 clip.

---

## Execution Checklist (Per Phase)

1. **Keyframe first:** Generate `480×288` (or `5:3` source) keyframe via Klein-9B / Z-Image-Turbo and visually inspect before spending 20 min on video.
2. **Bake fallback still:** Convert keyframe to uncompressed 16-bit RGB555 `.tga` (`bpp=16, desc=0x0, bit15=0`) so missing/skipped video never leaves a blank screen.
3. **Render H3 clip:** `480×288`, `124f @ 24fps`, physical foley + low drone (**no lip-synced speech**), readable key silhouette by `1.0s`.
4. **Wire & gate:**
   - **Wonders:** set `Movie "<file>.avi"` in `scen0000/default/gamedata/uniticon.txt`.
   - **Ages / Landmarks / Heroes / Endings:** trigger via `PlayMovie(p, file, textId)` **after** granting rewards so `Esc`/`Space`/click skip never drops cards/heroes.
   - Confirm `--no-movies` bypass works in headless sims (`run_sim.py`).
5. **Size check:** Check `mom.zip` size delta before committing/pushing MJPEG `.avi` clips (~`3.3 MB` each at `480×288`).

---

## Recommended Order

1. Finish unit sprites (**`SF3D` `42`-unit batch**) first.
2. **Phase 0 live test:** Verify `MOM_RUNE_OF_RULERSHIP.avi` plays, skips cleanly (`Esc`), and returns to gameplay.
3. **Phase 2 Wonders (5 Ring clips)** — zero C++ dependency, ships immediately!
4. **Phase 1 (7 Ages)** → **Phase 2 Landmarks (Portal + Queen)** → **Phase 3a (5 Sphere Heroes)** → **Phase 4 (Endings)** → **Phase 3b (Remaining 10 Heroes)**.

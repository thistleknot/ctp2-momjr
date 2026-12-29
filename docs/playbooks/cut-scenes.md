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

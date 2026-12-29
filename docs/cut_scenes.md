# Inter-Age Cut Scenes, Fate Deck & Utility Multipliers (`Scenarios/mom`)

**Status:** Design specification (`v9.2.0` → `v10.0.0`), synthesized from **Codex `gpt-6.3-astra`**, **Claude `claude-opus-5-6`**, and **Oracle** reviews (2026-12-29).

---

## 1. Narrative Purpose & Design Thesis

Each Age transition is the unifying cinematic beat linking the **78-card Rider-Waite Tarot deck**, the **Ravenloft Abyss / Night cycle**, **geological upheavals**, and the **Dark Queen's endgame**.

- **Emergent "Utility Multiplier" Thesis:** Rather than 78 isolated one-shot spells, every card carries 3 tiny orthogonal tags (**Domain** `{Wands, Cups, Swords, Pentacles}` × **Polarity** `{Upright, Reversed}` × **Tier** `{Minor 1..14, Major}`). Stacking matching signs produces emergent **Resonance Spectrum** outcomes (like *Conway's Game of Life*, *Pathfinder* feats, or *MTG* keywords):
  - **1 sign — Spark:** baseline effect (always useful).
  - **2 signs — Resonance:** keyword multiplier unlocks (e.g., *Pentacles + Gold Standard* = inflation freeze; *Wands + Night* = hellfire siege bonus).
  - **3+ signs — Convergence:** campaign-bending combo (e.g., *Death + Reversed Major + Abyss Mist* = Ravenloft city-blight drift; *Cups + Life + Bless* = white-knight crusade surge).
- **Terminology Guard (`Resonance` vs. `Civ Alignment`):** Never conflate the **Resonance Spectrum** (card/world tag matching) with **Civ Alignment** (sphere moral identity: *Life* = Good, *Nature* = Good/Neutral, *Sorcery* = Neutral, *Chaos* = Neutral/Evil, *Death* = Evil).
- **Hierocles of Alexandria Dialectic (Player Agency Inside Deterministic Fate):** The player chooses *first*; unchosen, discarded, or expired cards flow into the **Abyssal Omen Pool** (the deterministic DM's world-event deck). Your refusals shape the crises the Fates pull back against the world.
- **Classic Little White Book (LWB) Positional Framing:** Long-term spread presentation draws from A.E. Waite's LWB tradition — **Horseshoe (7-card)** across Ages 1–7 (Past / Present / Hidden / Obstacle / External / Advice / Outcome) or **Celtic Cross (10-card)** for the campaign summary/epilogue (including the *Dark Queen's* hidden endgame spread).

---

## 2. Decaying 78-Card Global Fate Deck (`MomTarotOrder[78]`)

One globally shuffled, **without-replacement** deck across **5 civs × 7 Ages** (*"The Curse of the Abyss — options run out as time does"*):

| Age | Per Civ | 5 Civs Total | Public Abyss Decree | Deck Left (End) | Reversed Odds (Decree / Private) |
|---:|---|---:|---:|---:|---|
| **1** | `1M + 4m` (`5`) | 25 | 1 | 52 | `20%` / `15%` |
| **2** | `3m` (`3`) | 15 | 1 | 36 | `30%` / `20%` |
| **3** | `2m` (`2`) | 10 | 1 | 25 | `40%` / `25%` |
| **4** | `1M` (`1`) | 5 | 1 | 19 | `50%` / `30%` |
| **5** | `1m` (`1`) | 5 | 1 | 13 | `60%` / `35%` |
| **6** | `1m` (`1`) | 5 | 1 | 7 | `70%` / `40%` |
| **7** | `1M` (`1`) | 5 | 1 | **`1*`** | `80%` / `45%` |
| **Total** | **`3M + 11m` (`14`)** | **70** | **7** | **`1*`** | `+20%` during Abyss Night |

- **Proof:** `15M + 7M = 22 Majors`, `55m + 1m = 56 Minors`, `70 + 7 + 1 = 78`.
- **No Age-1 collision or hoarding:** Cards are pre-seated per player at setup from `MomMasterSeed`. Aging first gets your scheduled card sooner, never better ones.
- **Reversed cards are bargains, not duds:** Stronger effect paired with a real price (gold, HP, inflation, or Abyss Pressure `+5..+10`).
- **Final 8 ("The Dark Queen's Hand"):** The `7` Public Abyss Decrees (1 per Age) + `*order[77]` (Age-7 final Minor: suit = target domain, rank = assault strength). Dead civs' undealt seats remain buried and are revealed in the **Unwritten Fates** epilogue.
- **Extra draw redirects:** Hand cap is `5` (overflow burns permanently to the **Abyssal Omen Pool**). Dungeons/towers **cleanse a Reversed card** instead of pulling extra cards; Fame milestones & Fate Ring pull your *own* next scheduled seat card early.

---

## 3. Trigger Contract & Engine Reality

| Question | Current CTP2 Engine Fact `[observed]` |
|---|---|
| Does SLIC have `PlayMovie`? | **No** (`SlicFunc.h` has `PlaySound` only). Age videos require one small generic engine builtin `PlayMovie(player, file, textId)`. |
| Data-only movie path? | **Yes, for Wonders** via `uniticon.txt` `Movie "..."` field (proven with `MOM_RUNE_OF_RULERSHIP.avi`). |
| Native skip/pause keys? | `Esc`, `Space`, `Q`, or click skips; `P` pauses. |
| Blocking behavior? | `aui_SDLMovie::Process()` blocks until end or skip. |

### Cadence & Two-Clock Separation
- **Personal Age clock** (`curAge > MomCardLastAge[p]` in `mom_events.slc`): drives the **opening + Age 2–7** card draw & cut scene (7 max). Always **grant cards BEFORE playback** so skipping never loses rewards. If a civ jumps multiple Ages at once, grant every missed draw and play only the newest Age scene.
- **World Night clock** (most advanced living civ in `mom_abyss_stage.slc`): drives global Night/Dark Queen notifications — Age scenes depict the *thinning deck*, never prematurely claiming *"the Dark Queen has risen"*.
- **Sequence:** `Cut scene (video or still)` → `"You drew N Cards of Fate"` → `Fate Cards hand (5-arm alertbox)`.

---

## 4. Technical Asset Specification

| Property | Spec | Rationale |
|---|---|---|
| **Resolution** | **`480×288`** (`5:3`) | Matches CTP2's **`320×192` (`5:3`)** movie slot with **zero letterboxing** (`512×288` letterboxes). |
| **Length / FPS** | `124` frames @ `24 fps` (`5.17 s`) | Matches proven MiniMax H3 P5200 run (`~840s/clip`); key image readable by `1.0 s`. |
| **Wonder video codec** | MJPEG `.avi` + PCM audio | Matches existing `MOM_RUNE_OF_RULERSHIP.avi` (~`3.3 MB`/clip at `480×288`). |
| **Age video codec** | Test H.264/AAC vs MJPEG `.avi` | FFmpeg header in engine tree enables both decoders; keep `mom.zip` lean. |
| **Mandatory fallback** | `160×120` (or `250×150`) uncompressed 16-bit RGB555 `.tga` + 2-line text | Every scene ships a still first; missing/undecodable video falls through cleanly. |
| **Audio rules** | Physical foley + low score/drone; **no lip-synced speech** | Subtitles (≤2 lines) carry narration for localization & muted play; volume follows SFX slider. |
| **Player controls** | `Full / Stills / Off` preference + *"Esc to skip"* hint on scene 1 | Replay placed on a second menu page (both 5-arm Fate menus are full). |
| **Headless / Sim bypass** | Explicit `--no-movies` launch flag | `IsHumanPlayer()` is **not** safe — `run_sim.py` drives Player 1 as a human seat. |

---

## 5. Phased Shot List

### Proof (Data-Only, Wired Today)
- `MOM_RUNE_OF_RULERSHIP.avi` wired in `uniticon.txt:438` — verify playback, `Esc` skip, and clean return to gameplay.

### MVP (`v9.2` / `v9.3` Art Pass)
- **`7` illuminated stills** (Opening + Ages 2–7, RGB555 `.tga` + 2-line caption).
- **`3` MiniMax H3 `480×288` clips:**
  1. ***The First Deal*** (Opening / Age 1): Candlelit stone table, five glowing Tarot cards fanning from darkness onto an Aegean map.
  2. ***Night Falls on the Deck*** (Age 3): Eclipse sweeping across the floating citadel as Reversed shadow cards drift upward into ash.
  3. ***The Last Card*** (Age 7): Single burning final card turning over beneath the Abyss portal as the Dark Queen's silhouette watches.

### Full `v10` Wish List
- Remaining Age clips (Ages 2, 4, 5, 6).
- `5` Ring-forging Wonder movies (data-only via `uniticon.txt`).
- Dark Queen victory & defeat ending sequences (*Unwritten Fates* epilogue revealing the buried seats & final Minor).
- Optional per-sphere opening variants (last priority).

---

## 6. Acceptance Criteria
- Every Age transition grants scheduled cards *before* scene trigger, fires once per `(player, age)`, and survives save/load without double-dealing.
- Skipping (`Esc`/`Space`/`click`) or missing a video file returns cleanly to the map with zero stuck modal or lost cards.
- Headless sim runs (`--no-movies` / `run_sim.py`) complete `3×800×5` with `0` hangs, `0` SLIC errors, and identical determinism.
- `mom.zip` stays within distribution budget (verify total size before shipping extra MJPEG clips).

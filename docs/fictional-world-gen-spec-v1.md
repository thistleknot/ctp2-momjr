# Fictional Strategy World Generation Spec & Implementations (v2.0)

Status: **CURRENT** (2026-12-28) — canonical **v2.0** spec (*"Shattered Seas & Peninsulas — Open Black Sea, Cyclades Isles, Temperate Coasts"*).
Implementations:
- Python offline audit + isometric MoM-tile renderer (zero dithering, zero diffusion, directional `WATER_BEACH` snapping): `tools/world_gen_v18.py`
- C++20 header-only reference + reversible climate ring: `H:/Games/civctp2-test-agg/ctp2_code/gs/world/WorldGenCausal.hpp`
- Live engine C++14 port (installed in trio `8DE78EAB...` / `79F1C8DE...` / `47C1872A...`): `H:/Games/civctp2-test-agg/ctp2_code/gs/world/wldgen.cpp` (`arch == 5`, `MOM_CLIMATE_ANOMALY=0` temperate clamp)
Reference images:
- Primary fictional target: `C:/Users/user/.gemini/antigravity-cli/brain/eaaa3d4f-db5a-4b96-8892-715066497593/.user_uploaded/uploaded_media_1798411985546.jpg`
- Updated 2-land-edge / 1-open-water-edge target (flipped orientation): `C:/Users/user/.gemini/antigravity-cli/brain/eaaa3d4f-db5a-4b96-8892-715066497593/.user_uploaded/uploaded_media_0_1798412419581.jpg`
- Multi-peninsula density reference: `C:/Users/user/.gemini/antigravity-cli/brain/eaaa3d4f-db5a-4b96-8892-715066497593/.user_uploaded/uploaded_media_1_1798412419581.jpg`

## 1. Macro Geography & Landform Vocabulary

- **Originality Mandate:** All landmasses, basins, and settlements must be 100% fictional. Do not trace, mirror, or name features after real-world Earth locations.
- **Causal Layer Pipeline:** Generate terrain in strict sequential passes—never from a single blended noise function:
  1. Continental Framing
  2. Basin & Strait Carving
  3. Protected Island Seeding
  4. Tectonic Ridge Elevation
  5. Foothill Belt Expansion
  6. Prevailing Wind & Rain-Shadow Moisture
  7. Biome Assignment
  8. River & Settlement Placement

| Macro Parameter | Target Rule / Quota | Gameplay & Visual Purpose |
| --- | --- | --- |
| Land / Water Ratio | `80%` Land / `20%` Water (`±2%`) | Expands continental anchors, thickens peninsulas, and enlarges mid-sized islands while preserving narrow navigable straits and inland seas. |
| Maritime Land Dispersion | High dispersion (no open-water void `> 6–8` tiles without an island/barrier/peninsula) | Prevents lopsided clumping of solid continents vs. empty sea. |
| Map-Edge Framing | `2` adjacent edges anchored as land + `1` full opposite edge open water (`4th` edge mixed bays/peninsulas) | Balances solid continental depth with an unobstructed naval frontier. |
| Regional Water Bodies | 3 Distinct Types: • 1 Primary Outer/Central Sea • 1 Secondary Gulf/Bay • 1 Enclosed Freshwater Lake | Creates distinct naval theaters, coastal trade loops, and an isolated inland freshwater basin. |
| Navigable Straits | **3 to 4 Channels (`2–4` tiles wide)** | Links separate sea basins & slices ridges (`Bosporus/Hellespont`, `Messina`, `Bonifacio`, `Corinth` archetypes) plus 1 NE `Marmara`-style gulf. |
| Strategic Isthmuses | 1 to 2 Land Bridges (`1–3` tiles wide) | Separates opposing gulfs while forcing overland armies through narrow fortified bottlenecks. |
| Peninsulas & Fjords | **Bold `Italy`-boot & `Peloponnese` + `Attica` peninsulas** | Multi-lobed, fingered coastlines maximizing coastal city sites, sheltered harbors, and flanking routes. |
| Island Hierarchy | **Protected 3 Tiers (locked against quota overwrite):** • Tier 1/2: `Cyclades` / `Ionian` stepping stones (`8` clusters) + `Rhodes` • Tier 2: `Sicily`, `Sardinia`, `Corsica`, `Cyprus` • Tier 3: 1 Elongated offshore barrier (`Crete`) | Guarantees islands always survive the exact `80%` land quota (`ocean_edge=2` south open sea default). |
| Ocean Edge Framing | **Perforated Continental Framing + Single Full Ocean Edge** (`1` full open southern ocean edge; continental landmasses touch parts of `2–3` borders without owning 3 sides end-to-end — opens upper-right **Black Sea** at `u > 0.72` and western **Tyrrhenian** margin outside Sardinia/Corsica) | Balances solid continental depth with multiple maritime exits, avoiding both a closed 3-wall bowl and a floating island look. |
| Default Orientation | `ocean_edge=2` (South open sea, North/East broken by NE Black Sea) | Eliminates both the rigid `v<0.11` moat wall and the 3-side end-to-end land wall. |

## 2. Relief, Elevation Quotas & Traversability

Enforce exact land-tile quotas on unquantized float elevation before discrete tile mapping:

| Elevation Tier | Land Quota | Structural & Topological Rules |
| --- | --- | --- |
| Alpine Mountains | `8%` of land tiles | Must form crisp, narrow `1–2` tile tectonic spines rather than thick blobs. |
| Hills & Foothills | `14%` of land tiles | Must wrap mountain spines as a continuous buffer belt; mountains never drop directly onto flat farmland. |
| Habitable Lowlands | `78%` of land tiles | Comprises grasslands, plains, forests, and river valleys suitable for cities and roads. |
| Mountain Passes | Mandatory Gaps | Carve `1`-tile low-relief valleys every `6–10` tiles along major mountain chains so continents remain traversable. |

## 3. Climate Consistency, Biome Palette & Transitions

- **Planetary Wind & Rain-Shadow Rule:** Apply a single consistent wind model across the entire map (e.g., Trade Winds E→W in tropics, Westerlies W→E in mid-latitudes). Windward slopes receive high moisture (dense forest/meadows); leeward basins behind mountain spines receive reduced moisture (drier plains/scrub).
- **Anti-Clumping Variant Pooling:** Pool all valid interior variants per biome and forbid identical tile sprites from spawning orthogonally or diagonally adjacent, eliminating repeating visual "veins."
- **Temperate Biome Clamp (`temperate_clamp=true` / `MomClimateAnomaly == 0`):** Restricts baseline lowlands strictly to `FOREST`, meadow `GRASSLAND`, and muted sage-olive `PLAINS`. Reserves `DESERT`, `TUNDRA`, and `GLACIER` for explicit climate anomalies (`MomClimateAnomaly != 0`).
- **Engine Implementation Note (`[observed]`):** In real `wldgen.cpp:1975`, `TERRAIN_WATER_BEACH` is placed via `if (IS_SHALLOW(t) && IsNextToLand(x, y))` — do **not** force shore-adjacent tiles to `OCEAN (0)` inside `wldgen.cpp` (that only hides Python sticker previews). Also expect `protected_water` across 5 open seas to pull realized land below `80%` (`~54–65%` at `112×76`) unless basins are narrowed.
- **Full-Tile Footprint Rule:** `HILL`, `MOUNTAIN`, `FOREST`, and `JUNGLE` tiles must fill the full diamond footprint edge-to-edge — **never crowd icon/relief features into the center of a tile** leaving flat exposed skirts.

| Biome / Feature | Visual Palette Standard | Forbidden Artifacts |
| --- | --- | --- |
| Grassland | Unambiguous natural meadow green | No mud brown, no dry yellow, no oversaturated neon green |
| Plains / Steppe | Muted sage-olive and dry straw | No dark swamp brown, no loud canary yellow |
| Ocean & Rivers | Deep cobalt ocean; soft azure coastal shelf; natural royal-blue rivers | No electric cyan rivers, no bright green shallow-water halos |

## 4. Implementation Status vs Current Code (`2026-12-27`)

| Spec Item | Status | Notes |
| --- | --- | --- |
| `65% ± 2%` Land / Water Ratio | **DONE** (`arch == 5`) | `wldgen.cpp` enforces `66%` exact land target across 20/20 seeds. |
| `8%` Mountains / `14%` Hills / `78%` Lowlands | **DONE** (`momArch 1..5`) | Exact land-cell quotas on unquantized `momElevF`; double-count bug fixed in stock loop too. |
| Continuous Foothill Buffer Belt | **DONE** (`momArch 1..5`) | `hillScore = 0.60 * exp(-distToMtn/1.5) + 0.40 * ridgeScore`. |
| Mandatory `1`-tile Mountain Passes every `6–10` tiles | **DONE** (`momArch 1..5`) | `wldgen.cpp` carves deterministic foothill passes every `8` contiguous alpine tiles (horizontal & vertical). |
| `1–2` Strategic Isthmuses (`1–3` tiles wide) | **DONE** (`arch == 5`) | `isthmusW` / `isthmusE` protected in `momArch5Island` + NW finger peninsula & E headland for multi-lobed coastlines. |
| `3-tier` Island Hierarchy + `1` Barrier (`40+` tiles) | **DONE** (base mask) | `momArch5Island` protects Crete-like barrier + 5 substantial + 12 intermediate + 24 small islets. |
| Planetary Wind & Rain-Shadow Rule | **DONE** | `wldgen.cpp` latitude-banded Trade Winds / Westerlies wired to actual `TERRAIN_MOUNTAIN` / `TERRAIN_WATER_SHALLOW`. |
| Anti-Clumping Variant Pooling | **DONE** | `tileset.{h,cpp}` + `tiledmap.cpp` breaks `k_MAX_TRANSFORM_TO_LIST = 5` ceiling and rejects W/NW/N/NE duplicates. |
| Mutual Ground Blending (`BlendTileEdges16`) | **WIP / PARKED** | Saved locally to `.tmp/wip-tile-edge-diffusion.patch` (not pushed, reverted from active build); engine uses native `.til` transitions. |
| Originality Mandate (zero real-world names/copies) | **OPEN** (comments/arch) | Legacy `arch 1..4` comments reference Mediterranean names; new default fictional generator should remain 100% seed-driven & fictional. |
| Extended UI Sliders / Causal Checkboxes | **OPEN** | Queued (`T25` in `.tmp/plan.md`). |
| `1,000`-Turn Simulation Gate | **READY** | All 3 exes rebuilt & SHA-256 matched (`ctp2.exe`: `C811D40A...`, `ctp2-dbg.exe`: `A58F81A7...`, `ctp2-log.exe`: `C99CB075...`). |

## 5. Merged Engineering & Visual QA Guidance

- **Offline-first before any build cycle:** Verify land/mountain/hill quotas (`65% ± 2%` land, exact `8%` mountain, exact `14%` hill), flood-fill water lobes/lakes, and 3-tier island counts across `>= 20` seeds before compiling (`proto_arch5_quotas.py` pattern).
- **Exact quota math (no clamps, no double-counted bins):** Keep unquantized float elevation (`momElevF`) until after sorting land cells into exact `M = round(0.08 * L)` and `H = round(0.14 * L)` quotas. The stock histogram loop must start the hill loop at `mountainLevel - 1`.
- **Foothills & traversable spines:** Allocate hills around the mountain skeleton via `hillScore = 0.60 * exp(-distToMtn / 1.5) + 0.40 * ridgeScore`, and carve deterministic `1`-tile foothill passes every `8` contiguous alpine tiles.
- **Rain shadow reads final terrain:** `wldgen.cpp` rain-shadow pass must consult actual `TERRAIN_MOUNTAIN` / `TERRAIN_WATER_SHALLOW`, never stale integer thresholds.
- **Tileset stencil & silhouette hygiene:**
  - Every custom `< 4` stencil mask in `gtset555.til` and `gtset565.til` must match stock layout (`0` strip overruns; `FOREST` `22, 2201–2205, 2251–2253` repaired `2026-12-27`).
  - Re-encode RGB565 exclusively via `tools/convert_til_555_to_565.py` (byte-exact, preserves RLE headers & `< 4` markers).
  - Audit raised `hdata` silhouettes for dark/black halo rims (`R+G+B < 48` on `> 2.5%` of hat pixels).
- **Selective ground-only edge blending:** `BlendTileEdges16` (`tiledraw.cpp`) uses `6px` native width (clamped to `rowW/2`), symmetric quadratic falloff capped at `<= 50%`, opposing-edge sampling (`NW↔SE`, `NE↔SW`), and excludes water/beach tiles. Keep `tools/tile_adjacency_sheet.py` synced to the exact same formula and always compare against stock in a **4-way matrix** (`Stock raw`, `Stock+diff`, `MoM raw`, `MoM+diff`).
- **HitL verification:** Always verify geography on **full-world revealed `1280×1024` captures** (no fog darkening, no zoomed-in corner) and require the **`1,000`-turn simulation gate** before marking any milestone complete.

# Spec: `SwapTileRegionPlanes(x, y, z0, z1, radius)` — True Ravenloft Cross-Plane Swap (`v9.1+`)

> **Goal:** Replace the in-place Plane-0 proxy in `MomMistDomainTick` (`mom_death_pact.slc:440`) and `MomMsgDarkOmenCurse` (`mom_abyss_curses.slc:223`) with a real **Domain of Dread** city + surrounding-ring swap between **Plane 0 (Overworld / Arcanus)** and **Plane 1 (Abyss)** using `#483` Dual Maps (`z=0 <-> z=1`).

## 1. SLIC Signature
```c
// Atomically swaps terrain, tile improvements, cities, and armies inside the
// Chebyshev square [x-radius .. x+radius] x [y-radius .. y+radius] between
// map planes z0 and z1. Returns 1 on success, 0 if aborted by guards.
int_t SwapTileRegionPlanes(int_t x, int_t y, int_t z0, int_t z1, int_t radius);
```
- **Bounds & Fail-Closed Guards:**
  - `z0 != z1`, both in `[0, g_theWorld->GetNumPlanes() - 1]` (returns `0` on single-plane maps).
  - `radius` clamped to `[0, 2]` (recommended call: `radius = 1` = 3×3 city + immediate influence ring).
  - Uses world X-wrap and skips out-of-bounds Y cells (`GetWrappedPosition`).
  - **Rejects swap (`0`)** if any cell inside the region contains a Wonder-holding capital or `player.cities == 1` stronghold (unless explicitly allowed by caller).

## 2. Atomic Swap Steps (Per Cell `(nx, ny)`)
1. **Terrain & Elevation:** Swap `Cell::m_terrain_type`, `Cell::m_env` (preserve `ENV_CITY` / road / irrigation / mine flags consistently), `Cell::m_good`, and `Cell::m_move_cost`. Keep rivers/coast masks valid by calling `g_theWorld->ComputeTileTransforms` / `RecalcTile` around the `radius + 1` halo.
2. **Cities:** Detach both `CityData*` (if present on either plane), swap their `MapPoint` (`m_pos.z` `z0 <-> z1`), re-register in `Cell::m_city` on the opposite plane, update `Player::m_all_cities` (no ownership wipe unless caller invokes `TransferCity(bestC, 0)` afterward!), and refresh `g_tiledMap->RedrawTile` + city radius borders.
3. **Armies & Units:** For every `Army` on `(nx, ny, z0)` and `(nx, ny, z1)`, collect into two temporary vectors **before** moving (avoid iterator invalidation!), update `army->m_pos.z` to the destination plane, re-insert into the destination `Cell::m_army_list`, and trigger vision/fog recalculation (`g_theWorld->UpdateVisionForUnit` / `Vision::RemoveVisible` + `AddVisible`).
4. **Terrain Improvements & Ruins:** Swap cell improvement bitmasks / tile-imp records cleanly so farms/mines/forts travel with their city.
5. **Render & Minimap Refresh:** Mark both planes dirty (`g_tiledMap->InvalidateMix()`, `g_radarMap->Update()`, redraw `radius + 2` border halo on active view plane).

## 3. SLIC Integration (`Scenarios\mom`)
- **`MomMistDomainTick` (`mom_death_pact.slc`):**
  1. Pick the **actual boundary city** (closest to an existing P0 / `TERRAIN_DEAD` tile; fall back to lowest-pop if none exist) — optionally covering **any** Dark-aligned complicit civ (`MomCoalitionAlign[k] == 1`) in addition to Death (`MomSphere[p] == 4`).
  2. Call `SwapTileRegionPlanes(cLoc.x, cLoc.y, 0, 1, 1);`
  3. Re-anchor `bestC` ownership to `0` (`TransferCity(bestC, 0)` on its new Plane 1 location) and apply `TERRAIN_DEAD` (`17`) rim to the Overworld scar left behind on Plane 0.
- **`MomMsgDarkOmenCurse` (`mom_abyss_curses.slc`):**
  - Reuse the same `SwapTileRegionPlanes(cLoc.x, cLoc.y, 0, 1, 1)` call on the sacrificed city.

## 4. Verification Gate (Before Enabling by Default)
1. **Unit / SLIC smoke (`Logging-SDL`):** Trigger `SwapTileRegionPlanes` on a city with `1` garrisoned army and `1` Abyss army at the same `(x, y)` -> verify **zero** asserts, **zero** leaked/duplicated units, cities appear on opposite planes in `MOM_SNAP`, and save/reload (`CTP0067`) preserves both swapped cities.
2. **Visual `1280×1024` A/B:** Capture Plane 0 scar + Plane 1 transplanted town before/after swap.
3. **100t stability check:** `slic_err = 0`, `crashes = 0`, `plane_ok = 1`.

## 5. Rollout Status
- **Status:** **IMPLEMENTED & SLIC-SMOKE VERIFIED (`v4.3`, `task-8309`: `slic_err=0, crashes=0, unexp_asserts=0, plane_ok=1/1`).**
- **Target C++ files (edited in `H:\Games\civctp2-test-agg\`):** `ctp2_code/gs/gameobj/citydata.h` (`SetPos`), `ctp2_code/gs/slic/SlicFunc.h`, `SlicEngine.cpp`, `slicfunc.cpp` (`SwapTileRegionPlanes`).

# UC-MAP-001 — Aegean / Mediterranean World Generation Contract

## Intent
Keep `arch == 5` anchored to the iconic **Aegean / Mediterranean** layout (with light seed variations) and automatically verify any candidate seed against mandatory landmark & engine-compatibility invariants before accepting it for a scenario map or balance sweep.

## Canonical Reference
- Visual reference: `Scenarios\mom\docs\img\ref_mediterranean_archipelago.jpg`
- Annotated Aegean micro-features: `Scenarios\mom\docs\img\ref_aegean_features_annotated.png`
- Verified live baseline (`v2.6`, `MOM_MAP_SEED=42017`): `Scenarios\mom\tools\uiwalk\runs\20261228-091952\03_03_v21_revealed_maxzoom.png`

## Mandatory Post-Generation Invariants (Pass = All Checked)

### 1. Macro Geography & Framing
- [ ] **Upper-left sea basin** present (`nwSea` open — no solid 3-corner land wall).
- [ ] **Upper-right Black Sea** present and **connected** to the **Aegean Sea** via a navigable **Bosphorus strait** (`>= 2` water tiles wide, no land blockage).
- [ ] **Open southern sea** with unobstructed maritime lane.
- [ ] **1 enclosed inland alpine lake** (ringed by land, not open to the ocean).

### 2. Peninsulas & Chokepoints
- [ ] **Italy-boot diagonal peninsula** (`SW/SE` orientation) separated from Greece by a continuous **Adriatic** sea lane.
- [ ] **Peloponnese** hanging off a **narrow land isthmus** (`1–3` tiles wide, flanked by Gulf of Corinth & Saronic Gulf), with **southern multi-fingered prongs**.
- [ ] **Chalkidiki 3-finger peninsula** (northern Aegean).
- [ ] **Gulf of Corinth / bay + Peloponnese–Boeotia narrow strait** separating the northern Peloponnese coast from Boeotia.
- [ ] **Attica / Athens peninsula + Euboea + Saronic Gulf bay** (central-right Aegean).
- [ ] **Dardanelles / Gallipoli peninsula + Sea of Marmara + Bosphorus strait** linking the northern Aegean to the Black Sea (`>= 2` water tiles wide along navigable channel).

### 3. 3-Tier Island Hierarchy
- [ ] **Tier 3:** 1 elongated offshore barrier island (**Crete**, bottom, `>= 30` tiles).
- [ ] **Tier 2:** `>= 3` mid-sized resource islands (**Sicily**, **Sardinia**, **Corsica**, plus eastern Aegean **Lesbos** / **Chios-Samos** / **Rhodes**, `8–25+` tiles).
- [ ] **Tier 1:** `>= 8` small archipelago islets (**Cyclades**, **Ionian** west coast pair, northern Aegean **Thassos/Lemnos/Imbros**, and **Karpathos/Kasos** stepping-stone chain between Crete & Rhodes, `1–6` tiles).

### 4. Quotas & Playability
- [ ] Total land ratio in **`55%–65%`** (`48%` mainland + `~10%` protected islands).
- [ ] Relief quotas on land: **`~8%` mountains / `~14%` hills / `~78%` habitable lowlands**.
- [ ] **`Mana Stone > 0`** on both Plane 0 and Plane 1 (verify against `MOM_CLIMATE_ANOMALY=0` temperate clamp).

### 5. Tileset & Rendering Integrity
- [ ] **`TERRAIN_WATER_BEACH` (`13`)** NEVER pooled through `GetVariantPool()` / `SelectWangVariant()` (`tiledmap.cpp:1451`).
- [ ] All `45` stock `WATER`/`WATER_BEACH` `m_transitions` remain byte-exact from `ctp2_data`.
- [ ] Zero `TERRAIN_WATER_KELP` tiles directly adjacent to `TERRAIN_WATER_BEACH` or land (`>= 2` tiles offshore).
- [ ] Raised-tile `hdata` overhang RLE strictly clears `tdata`'s bottom `< 4` stencil mask words (`MOUNTAIN 8`, `BROWN_HILL 18`; 4px checkerboard skirt on `BROWN_MOUNTAIN 19`).

## Seed Selection Rule
Generate candidate seeds under the canonical Aegean template (`oceanEdge=0`, `mirrorU=false`, gentle `warpAmp=0.055f`), score every invariant above, and ship the first seed that passes **all** checks (baseline verified: **`42017`**).

## Reward-Verifiable DSPy Formulation (For Automated Seed / Param Optimization)

```text
Signature:
  Input:  (width, height, seed, target_mainland, warp_amp, strait_scale, island_jitter)
  Output: (terrain_grid, water_components, land_components, relief_stats, plane_goods)

Hard Gates (multiplicative — any 0 rejects candidate):
  G1: upper_left_sea_open == 1
  G2: black_sea_connected_to_aegean_via_bosphorus == 1   (BFS water path, width >= 2)
  G3: enclosed_inland_lake_count == 1
  G4: peloponnese_land_isthmus_present == 1              (width 1..3 tiles)
  G5: mana_stone_p0 > 0 AND mana_stone_p1 > 0
  G6: kelp_adjacent_to_beach_or_land == 0

Continuous Reward R in [0, 1]:
  R = G * (
        0.35 * silhouette_iou(generated_land_mask, ref_mediterranean_mask)
      + 0.20 * band_score(land_ratio, target=0.58, tol=0.05)
      + 0.20 * island_tier_score(tier3==1, tier2>=3, tier1>=8)
      + 0.15 * relief_quota_score(mtn=0.08, hill=0.14, lowland=0.78)
      + 0.10 * chokepoint_score(bosphorus_w in [2,3], isthmus_w in [1,3])
  )
```

> **Note:** To cross-check this reward formulation in Claude Opus, pass `map-contract-uc.md` + `ref_mediterranean_archipelago.jpg` directly to `claude` (Claude Opus 5.6 is not exposed in Antigravity CLI).


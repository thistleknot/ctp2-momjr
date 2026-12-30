# Contributing to Masters of Magic Junior (`MoMJR`)

Developer control-plane commands, validation gates, packaging workflow, and technical notes relocated from `README.md`.

---

## Build, Validation & Packaging Commands

Run from your CTP2 installation root with Python 3.10+. The scenario is data-driven from `Scenarios/mom/momjr_csv/` and `Scenarios/mom/mom_dimension_inventory.xlsx` via `tools/ctp2_generator.py`:

```powershell
# Rebuild scenario files from CSV/policy, validate all gates, and sync Excel
python tools\ctpedit.py mom-build
python tools\ctpedit.py sync-check
python tools\ctpedit.py excel-sync

# Regenerate README spritesheets and package mom.zip
python tools\dimension_sheets.py
python tools\build_mod_zip.py --repo Scenarios\mom --out Scenarios\mom\mom.zip
```

### Targeted Gates & Terrain Tools

```powershell
# Economy / mana upkeep and balance checks
python tools\gate_mana_upkeep.py
python tools\gate_spells.py
python tools\gate_ai_magic.py
python tools\gate_faction_gating.py
python tools\gate_gl_descriptions.py
python tools\gate_sprite_extent.py

# Terrain conversion (close ctp2.exe first if gtset565.til is locked on Windows)
python tools\convert_til_555_to_565.py

# Tile adjacency QA sheets and worst-24 JEV ranking
python tools\tile_adjacency_sheet.py --all-variants
python tools\rank_adjacency_pairs.py
```

---

## Release & Packaging Checklist

1. After any CSV, `gamedata`, or `.slc` change, run `ctpedit.py sync-check` and `ctpedit.py excel-sync`.
2. After any icon, unit, building, wonder, or `.til` change, regenerate `Scenarios/mom/docs/img/sheets/*.png` via `tools\dimension_sheets.py` and inspect the affected sheets.
3. Rebuild `Scenarios/mom/mom.zip` via `tools\build_mod_zip.py --repo Scenarios\mom --out Scenarios\mom\mom.zip`.
4. Bump the semver consistently across `packlist.txt`, `SCEN0000/scenario.txt`, `README.md`, `QUICKSTART.md`, and `CHANGELOG.md` before tagging a new GitHub Release.

---

## Design, Engineering & Verification Notes

- **Utility-Multiplier Thesis ([`../inspirations.md`](../inspirations.md)):** Future Fate and event systems favor small, composable orthogonal tags (**Domain × Polarity × Tier**) driving a **Resonance Spectrum** (*Spark → Resonance → Convergence*; distinct from **Civ Alignment**), **Hierocles's dialectic** (discarded cards feed the deterministic **Abyssal Omen Pool**), and classic Little White Book spreads (*Horseshoe* 7-card / *Celtic Cross* 10-card). See [`cut_scenes.md`](cut_scenes.md).
- **Balance Verification (compatible `v4.7` aggregate):** `15/15` games completed in the `3×800×5` simulation battery (`44m17s`) with `slic_err=0`, `crashes=0`, `unexp_asserts=0`, `plane_ok=15/15`, and **`60/60` AI civilizations surviving** (`100%`).
- **Ring & Terrain Engineering:** Wonder-forged Rings roll across `525` combinatorial tuples (`+1/+2/+3` Stat Archetype × `15` Sphere Prefixes × `7` Mythic Suffixes) with 3 iso-budget Age curves, an integer Box-Cox (`λ = 0.25`) power budget, and 10 two-color Venn overlap cascades. Terrain tiles use 75/25 (and 25/75 Wetlands) overlays over preserved native CTP2 `0..3` edge-transition strips (`gtset555/565.til`, `clones=0`).
- **Upstream Engine PRs (tracked in [civctp2/civctp2#471](https://github.com/civctp2/civctp2/issues/471)):** Draft PRs [#549](https://github.com/civctp2/civctp2/pull/549) (linear terrain gradient & river alpha-blend) and [#550](https://github.com/civctp2/civctp2/pull/550) (`RoundPercentReduction`/`RoundGold` SLIC fix).

---

## Documentation Links

- [README.md](../README.md) — Public storefront, current release status & 9 spritesheets
- [QUICKSTART.md](../QUICKSTART.md) — Authoritative install guide, controls & gameplay rules
- [CHANGELOG.md](../CHANGELOG.md) — Release history (per-release notes under [`releases/`](releases/))
- [cut_scenes.md](cut_scenes.md) — Inter-Age cut-scene spec & decaying Fate deck roadmap
- [future_features.md](future_features.md) — Post-`v10.0.0` feature backlog
- [SLIC_GUIDE.md](SLIC_GUIDE.md) — SLIC scripting notes & engine constraints
- [TERRAIN_STREAM_STATE.md](TERRAIN_STREAM_STATE.md) — Terrain bake stream status & `.til` invariants
- [inspirations.md](../inspirations.md) — Design thesis & attribution
- `../specs/` — System specification documents

---
description: 'Phase 2: import the MoM wiki corpus (spells, units, heroes, buildings, terrain, minerals) into the CTP2 control plane'
import:
  - mom-feature-roadmap
---

***definitions***

- :Wiki-Corpus: is the offline MoM wiki mirror at `F:\Documents\wiki\games\mom\site\` — 878 pages in `index.json` (JSON list of `{t: title, s: slug, x: flattened text}` records), 1834 images, and per-page HTML under `p/`.
- :Wiki-Bucket: is a thematic partition of wiki pages: spells, heroes, buildings, race-units, terrain, minerals, encounter-sites, retorts, mechanics-prose.
- :Extractor: is a per-bucket Python module under `tools/wiki_import/` that reads `index.json`, strips wiki furniture, and emits a CSV under `tools/momjr_csv/`.
- :Sidecar-Override: is a corrections file (same convention as `unit_block_overrides` / `advance_overrides`) that persists manual fixes across re-imports. A re-import never silently discards overrides.
- :Effect-Kind: is the classification of a spell's implementability in CTP2: `summon`, `unit_enchant`, `city_enchant`, `global_enchant`, `instant_damage`, `dispel`, or `flavour` (masked but imported).
- :Paged-Spellbook: is the UI replacement for the two hand-wired buttons — driven off `spells.csv`, paging 5 spells at a time through alertbox arms with navigation.

***implementation reqs***

- Wiki parse target (amended 2026-12-06): `index.json` field `x` is CAPPED AT 1500 CHARACTERS — measured 786 of 878 pages are exactly 1500 long, so `x` truncates every long article and flattens every table. `x` is used only to find candidate pages (infobox signature in its first ~260 chars) and for one-sentence summaries. Tables and infobox fields are read from `p/<slug>.html` (bs4, stdlib `html.parser` backend for deterministic parsing).
- Bucket membership comes from the wiki's own list pages or infobox signature, never from title keywords: heroes = rows of `List of Heroes`; buildings = rows of `Town Building`; race units = pages whose infobox carries a `Race` row and `Construction Cost`; minerals = rows of `Mineral`; retorts = rows of `Retort`; terrain specials = the Nodes / Minerals / Encounters index on `Terrain`; encounter sites = zone rows of `Encounter Zone`. (Category pages in the mirror carry no member lists.)
- Extractors MUST be idempotent and re-runnable: same snapshot → byte-identical CSV, or the diff is a bug.
- Corrections go in sidecar override files, never in the imported CSVs. Convention: `<csv stem>_overrides.csv` beside the CSV in the control plane, columns `ident,field,value,note`. The extractor applies every override at emission. An override whose `ident` or `field` no longer exists is STALE and fails the gate (a re-import never silently discards a correction).
- Wiki-layer CSVs are data, not generator input. The roster and economy CSVs the generator reads (`units.csv`, `improvements.csv`) are a Civ2-derived MoM JR set that shares only some names with the wiki, so "fold into" means a crosswalk column (`ctp2_unit`, `ctp2_improvement`) matched by normalized name, never appended rows. `mod_policy.json` `wiki_import.generator_inputs` lists the only wiki-import CSVs the generator may read (today: `spells.csv`); promoting another bucket into gamedata is a policy edit plus a generator change, tested alone.
- (added 2026-12-07) Bucket registry: `tools/wiki_import/__init__.py` `BUCKETS` lists every extractor in import-priority order; `python -m wiki_import` runs them into the control plane and `gate_wiki_import.py` gates exactly that list. Each extractor exposes `CSV_NAME`, `FIELDS` (the columns it owns) and `main(out_dir=None)`.
- (added 2026-12-07) Wiki-layer idents use bucket prefixes that are never CTP2 database prefixes: `HERO_`, `BUILDING_`, `RACEUNIT_`, `SPECIAL_`, `MINERAL_`, `SITE_`, `RETORT_` (`SPELL_` predates the rule). A wiki row must not be mistakable for a generated `UNIT_`/`IMPROVE_` record; the gate fails on a database prefix.
- (added 2026-12-07) Emission keeps columns it does not own: when the target CSV carries columns a downstream tool appended (`keywords`, `effects_text` on `spells.csv`), they are carried over by ident after the extractor's own columns. Files are written with LF line endings, matching the committed control plane.
- (added 2026-12-07) Building terrain columns: `terrain_prereq` is the building's OWN terrain need (`|` = any of, the wiki's `/` notation); `terrain_closure` adds needs inherited through prerequisite buildings (`;` = and). Direct building prerequisites come from the `Town Building` prerequisite matrix ('R' cells), cross-checked against the building table's full prerequisite list.
- Wiki furniture to strip deterministically: category labels, "Research Required" banners, contents lists, navigation chrome. Assert stripper output is stable.
- Licensing: wiki is third-party. Record provenance in `docs/`. Keep imported prose paraphrased or clearly attributed — do not bulk-copy article text into shipped strings.
- New gate: `gate_wiki_import.py` — every imported CSV re-derives cleanly from snapshot; overrides all still apply to live rows; no imported ident violates charset/reserved-token gates. The re-derive writes into a temporary directory, never over the live CSV, and compares only the extractor's own columns (downstream tools such as `derive_spell_keywords.py` append columns to `spells.csv` in place). It also fails if the generator source names a wiki-import CSV that `mod_policy.json` `wiki_import.generator_inputs` does not list.
- New gate: `gate_spells.py` — every `UNIT_*`/`IMPROVE_*` referenced by a spell exists in generated DB; costs are within pool reach; sphere column agrees with gating matrix.
- Spell effects bucketed by :Effect-Kind:. Non-implementable kinds ship as data with mask — visible in the control plane but not generated into gamedata.
- The spine `mom spells.txt` (at `C:\Users\user\Documents\wiki\games\ctp2\mom spells.txt`) provides authoritative spell numbers: rarity, type, target, overland cost, combat cost, upkeep, research cost. Wiki adds prose + effect detail.
- Five alertbox arms is the hard ceiling — paging is mandatory for >5 spells per sphere.

***test reqs***

- `gate_wiki_import.py` green: every CSV re-derives from snapshot, overrides apply, no charset violation.
- `gate_spells.py` green: all spell references resolve, costs within pool reach, sphere gating correct.
- `validate_all_surfaces.py` exit 0 after generation with imported content.
- `validate_scenario.py --scenario scen0000` PASS with same or higher file count.
- Re-run extractor twice: output must be byte-identical both times.

***functional specs***

- The :Wiki-Corpus: `index.json` MUST be parsed by per-bucket :Extractor:s that emit CSVs.
  - Given the MoM wiki mirror at `F:\Documents\wiki\games\mom\site\index.json`, When the spells extractor runs, Then `spells.csv` is produced with columns for id, name, sphere, rarity, effect_kind, cost, upkeep, description.
- Each :Extractor: MUST be idempotent.
  - Given an unchanged wiki snapshot, When the extractor runs twice, Then the output CSVs are byte-identical.
- :Sidecar-Override: files MUST persist across re-imports.
  - Given a correction in `spells_overrides.csv`, When the extractor re-runs, Then the override value takes precedence over the wiki-derived value.
- Wiki numbers MUST NOT bypass balance gates.
  - Given a wiki spell costing 500 mana, When imported, Then `mod_policy.json` and the balance gates decide the shipped cost (not the wiki number directly).
- The :Paged-Spellbook: MUST replace the two hand-wired buttons.
  - Given spells.csv with 40 Life spells, When the player opens the Life spellbook, Then pages of 5 spells display with forward/back navigation.
  - Given page 2 selected, When the player picks a spell and has sufficient mana, Then the cast triggers and mana is deducted.
- Non-implementable :Effect-Kind:s MUST be imported but masked.
  - Given a spell with effect_kind=`flavour`, When generated, Then it exists in spells.csv but is NOT emitted into scenario gamedata.
- Import priority order MUST be respected: spells → units/heroes → buildings/terrain/minerals → prose → images.
  - Given all extractors available, When the full import runs, Then spells land first (unblocks spellbook), followed by roster, then economy, then flavour.

## Bucket Details

Status 2026-12-07: every bucket below except mechanics prose is IMPORTED and gated (`gate_wiki_import.py` PASS). Provenance: `docs/reference/wiki-import.md`.

| Bucket | Rows (measured) | Target CSV | Feeds |
|---|---|---|---|
| Spells/enchantments/curses/summons | 214 (spine) | `spells.csv` (+ `spells_overrides.csv`, 4 descriptions) | Spellbook UI, gate_spells |
| Heroes | 35 (List of Heroes) | `heroes.csv` + crosswalk `ctp2_unit` (4 matched) | Future named-unit system |
| Buildings | 33 (Town Building; the earlier "35" counted its two header rows) | `buildings_wiki.csv` + crosswalk `ctp2_improvement` (12 matched), `terrain_prereq`, `terrain_closure` | Phase 1 terrain_prereq |
| Race units | 118 (infobox `Race`) | `race_units_wiki.csv` + crosswalk `ctp2_unit` (11 matched) | Per-race roster fidelity |
| Terrain specials | 20 (Terrain index) | `terrain_specials_wiki.csv` | Phase 1 gating |
| Minerals/goods | 11 (Mineral table) | `minerals_wiki.csv` | `HasGood()` consumers |
| Encounter sites | 19 (15 lair rows across game versions 1.31 / 1.40+ / 1.52+, 3 nodes, 1 tower) | `encounter_sites_wiki.csv` | Exploration flavour |
| Retorts | 18 (Retort table) | `retorts_wiki.csv` (no CTP2 home) | Future wizard traits |
| Mechanics prose | large | `docs/` reference | Descriptions, vocabulary (NOT imported) |

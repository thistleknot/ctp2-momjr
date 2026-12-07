<!-- Spec: .kiro/specs/mom-wiki-import.spec.md (implementation reqs: licensing -- "Record provenance in docs/") · Task: Opus task "MoM Phase 2 -- Wiki Corpus Import" (2026-12-07) -->

# Wiki import — provenance and contents

The Phase 2 import reads a third-party source, the **Master of Magic Wiki**, from an
offline mirror. This page records where the data comes from, under what terms, and
what was taken.

## Source

| | |
|---|---|
| Mirror | `F:\Documents\wiki\games\mom\site\` — `index.json` (878 page records), `p/<slug>.html` (one page per title), `images/` |
| Snapshot | `index.json` dated 2026-08-06 |
| Licence | the mirrored pages carry the wiki's **CC BY-SA** notice |
| Spell numbers | not the wiki: `C:\Users\user\Documents\wiki\games\ctp2\mom spells.txt` is the authority for costs, rarity and research (the wiki adds only prose) |

`index.json` text is capped at 1500 characters per page, so tables and infobox fields are
read from the HTML page, never from that text.

## Rules that keep the import honest

- **Attribution on every row.** Each imported row carries `source`, the mirror slug of the
  page it came from.
- **No bulk prose.** `description` is at most the article's opening sentence (or, for
  retorts, the wiki's own one-line table summary). These CSVs are control-plane data; none of
  this text is written into shipped game strings.
- **Data, not gamedata.** Only the CSVs listed in `mod_policy.json` →
  `wiki_import.generator_inputs` reach the generator. Today that is `spells.csv` alone.
  The other buckets link to the game through crosswalk columns (`ctp2_unit`,
  `ctp2_improvement`) and never add rows to `units.csv` or `improvements.csv`.
- **Corrections live beside the data.** A fix goes in `<csv stem>_overrides.csv`
  (`ident,field,value,note`), never into the imported CSV. A re-import applies every
  override; one whose row or column disappeared fails the gate instead of vanishing.

## What is imported

| Bucket | CSV | Rows | Taken from |
|---|---|---|---|
| Spells | `spells.csv` | 214 | spine file + wiki opening sentence; 4 descriptions corrected in `spells_overrides.csv` |
| Heroes | `heroes.csv` | 35 | `List of Heroes` table + each hero's infobox |
| Race units | `race_units_wiki.csv` | 118 | every page whose infobox has `Race` and `Construction Cost` |
| Buildings | `buildings_wiki.csv` | 33 | `Town Building` (building table + prerequisite matrix) + each building's infobox |
| Minerals | `minerals_wiki.csv` | 11 | `Mineral` table |
| Terrain specials | `terrain_specials_wiki.csv` | 20 | the Nodes / Minerals / Encounters index on `Terrain` |
| Encounter sites | `encounter_sites_wiki.csv` | 19 | the lair, node and tower tables on `Encounter Zone` (one row per game version where the wiki splits them) |
| Retorts | `retorts_wiki.csv` | 18 | `Retort` tables (retorts + default wizards) |

### Building terrain needs (for the terrain-gating work)

`terrain_prereq` is a building's own need (`|` = any of); `terrain_closure` adds what it
inherits through its prerequisite buildings (`;` = and).

| Building | Own terrain need | Including inherited |
|---|---|---|
| Sawmill | Forest | Forest |
| Foresters' Guild | — | Forest (via Sawmill) |
| Shipwrights' Guild | Shore | Shore |
| Ship Yard, Maritime Guild, Merchants' Guild | — | Shore and Forest |
| Miners' Guild | Hill, Mountain or Volcano | same |
| Mechanicians' Guild | — | Hill, Mountain or Volcano (via Miners' Guild) |
| Farmers' Market | — | — (the wiki gives it no terrain need) |

## Re-running

From the harness `tools\` folder, with `CTP2_MOD_DIR` pointing at the mod checkout:

```
python -m wiki_import          # all buckets into momjr_csv, spells first
python gate_wiki_import.py     # re-derive twice in a temp dir, compare, check overrides and idents
python -m pytest test_wiki_import.py -q
```

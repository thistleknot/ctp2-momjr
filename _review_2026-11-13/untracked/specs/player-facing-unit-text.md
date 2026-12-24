# Player-Facing Unit Presentation Specification

Status: ACTIVE
Disposition: Review each live unit description against current unit data, spell sources, hero records, and the approved faction roster; describe roles only when the source and current stats agree.

## Current disposition (2026-11-02)

The live unit records are the review population (82 before R121; 83 after its roster entry). Descriptions may use a role from `specs/faction-roster.md` when the role is for the same live unit and does not claim an unverified mechanic. The operator's explicit fae/forest classification may support identity text. Runtime movement, spell, and combat claims remain out of player-facing descriptions until their gameplay checks pass. Historical text has the same source requirement and must not invent lore. For sound, `mod_policy.json` currently selects a sound set by domain, with explicit generator-owned overrides such as retired `UNIT_SETTLER`; the three legacy per-unit sound columns are not generator inputs and must mirror the emitted select, move, and attack identifiers. Identifier validity does not establish audible fit.

## Requirements

- The Floating Island entry shall describe its eight-unit land transport role, no-combat status, and disclose Airship art reuse until dedicated art is available.

- When a live unit has a source-backed `gl_historical` value, the generator shall emit that exact value in `<UNIT_ID>_HISTORICAL` in `Great_Library.txt`.
- When a live unit has a source-backed `description` value, the generator shall emit it as `DESCRIPTION_<UNIT_ID>` in `gl_str.txt`.
- When a unit has no source-backed historical value, the generated fallback shall not claim its art is temporary or that its sprite is a proxy.
- A historical description shall use evidence in the unit control plane, spell source text, accepted art review, approved faction-roster identity/role, operator direction, or a cited external source; it shall not invent lore.
- A functional unit description may use an approved faction-roster role or operator-defined identity when it matches the live unit source row. It shall not state an unverified runtime effect.
- Existing gameplay text remains generated from current unit statistics and documented abilities; historical prose must not duplicate or contradict those mechanics.
- Generated Great Library output remains disposable; edits belong in `momjr_csv/units.csv` and the harness.
- While `ctp2_generator.py` selects `sound_set` from `mod_policy.json`, each non-empty `sound_select1`, `sound_move`, and `sound_attack` value in `units.csv` shall mirror the corresponding identifier emitted in `Units.txt` for that unit.
- Every emitted unit sound identifier shall resolve in the active base `sounds.txt` database; a matching identifier alone shall not be reported as a semantic-fit review.

## Acceptance

1. CSV columns remain unique and each non-empty `description` or `gl_historical` value maps to exactly one live unit ID.
2. Generated `DESCRIPTION_*` and historical sections match their source values after expected string escaping.
3. Every non-empty authored description has a review receipt naming its source; rows without a supported claim retain the neutral fallback.
4. Descriptions do not state runtime movement, combat, or spell effects unless the corresponding gameplay check is closed.
5. `mom_audit.py` reports no new failures and the workbook is regenerated after the source schema changes.
6. For all live units, the three legacy CSV sound fields match `SoundSelect1`, `SoundMove`, and `SoundAttack` emitted from the active domain policy or an explicit generator override.
7. Semantic sound fit remains open until the referenced audio is auditioned; no fit verdict is inferred from an identifier or filename alone.

## Closed

- Editing `Great_Library.txt` directly is rejected because the generator owns it.
- Treating art provenance as historical lore is rejected; a verified sprite match does not establish a creature's fictional history.

## Preconditions and failure modes

- Preconditions: `units.csv` IDs are unique and resolve to generated unit blocks.
- Failure: duplicate columns/IDs, malformed CSV, or a missing generated section fails the build or acceptance audit.

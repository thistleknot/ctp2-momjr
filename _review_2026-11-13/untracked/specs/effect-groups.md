# Effect groups — batch effects across units

Spec for FR-014. Source of truth for the batch mechanism; the fae rule (`fae-natural-land-movement.md`) is the first
user of it in spirit but keeps its own `move_bonus` column.

## Definitions

- **Effect group:** a value of the `effect_group` column in `momjr_csv/units.csv`. A unit has zero or one group.
- **Group effect:** one effect applied to every unit of a group. One effect per batch.

## Requirements

1. Each unit row MAY carry an `effect_group` value. Blank means no group.
2. The generator MUST emit each group effect into the affected units' `Units.txt` blocks, so the engine reads it as data.
3. A group effect MUST NOT change any unit outside its group.
4. One suite run MUST test one effect batch. Effects in different batches MUST NOT be combined in one launch.
5. A batch's readout MUST name the group, so a failing case points at one effect.

## Scope of the first batch

Not chosen yet. The first batch is set by the operator. Candidates from the open spell list are listed in
`spell-effects-implementation.md`; none is selected here.

## Verification

- Static: the generator output for each group contains the effect on every member and on no other unit (grep check).
- Runtime: one headless suite per batch (NFR-001 duration; NFR-002 pass criterion).

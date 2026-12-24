<!-- Spec: specs/spell-system-use-cases.md Layer 3 (roll-up). Task: this session, 2026-12-10. Basis: operator instruction. Counts computed by script from the six sphere files; reasons are the Haiku agents' own claims, not re-verified by me except where marked. -->
# Spell use cases — roll-up (Draft)

**Result:** 214 records, 0 Matches, 214 Gap, 0 Open.

Zero Matches is partly the rule, not only the code. The Matches bar includes "charge mana only after the effect is confirmed", and the cast code charges mana first in every branch. Two kinds of Gap follow, and they are not the same size.

## Real defects (the player sees nothing, or the wrong thing)

| Cause | Spells | Where |
|---|---|---|
| **No cast branch.** The dispatcher chain ends with no `else`, so the cast falls through to `return 1` (`mom_spellbook_cast.slc:~1806`): no mana charged, no message, no effect. Spec line 31 says it must report unavailable. | **79** (life 9, nature 8, sorcery 14, chaos 17, death 17, arcane 14) | same file |
| **Placeholder branch.** Charges mana, shows "cast", changes nothing. Examples reported: Disenchant True (`:569-572`), Black Channels (`:902`), Cloak of Fear (`:878`), Wraith Form (`:1131`). | not counted yet | same file |
| **Generic Guardian Spirit.** Creates a Guardian Spirit as a stand-in. Spec line 30 forbids it. | 3 reported: Drain Power (`:908`), Warp Node (`:1124`), Sprites | same file |
| **Summon with no upkeep ledger.** The 8 death summons call `CreateUnit` directly, so no upkeep slot is recorded. | 8 (death) | same file |
| **No city check.** `GetCityByIndex(p, 0, ...)` used with no `CityIsValid`. | 12+ in death, all nature summons | same file |
| **Sea-only summon on land.** Nagas (Merfolk). Fixed locally in `c0fabf0`. | 1 | `mom_spellbook_cast.slc:521` |

## Convention gaps (not a gameplay bug)

- Mana is charged before the effect in every branch that charges at all.
- The charged number differs from `spells.csv overland_cost` in every sphere checked (nature 40 of 40, death 23 of 23). Whether the csv cost or the branch cost is the intended price is an **open question for the operator**.

## Traceability (operator rule: use case -> requirement -> entity)

- 213 of 214 records cite at least one requirement bullet. Only **Chaos Rift** (a flavour spell) has none: no bullet covers a castable spell with no effect.
- That count is generous. Most citations are the generic bullets (`spell-effects-implementation.md:19-20`) or the "unavailable" bullet (`:31`). Nature has 6 spell-named bullets of 40. Sorcery has 22 of 40 citing `:31` only because there is no code.
- 24 records name an entity the model lacks. Reported so far: **BUILDING** (Altar of Battle, Astral Gate, Heavenly Light, Stream of Life). Add BUILDING and GOLD to `spell-entity-model.md`.
- Misclassified `effect_kind` in the csv: 6 arcane rows and 5 instant_damage rows whose description is a dispel, road, global-transfer, motionless or return-to-town effect (agent flags). `spells.csv` needs a correction pass.

## Next work item (highest cost of leaving it)

**The 79 spells with no cast branch.** Silent nothing is the Nagas symptom at scale. Smallest fix: add one final `else` to the dispatcher that shows the unavailable message and charges nothing. That turns 79 silent casts into visible ones in one edit, with no per-spell work. `MomSpellUnavailable` is not defined in the restored scenario (0 matches), so the message must be added with it.

Then, in order: placeholder branches (charge and do nothing) become unavailable; Guardian Spirit stand-ins become unavailable; death summons go through the ledger.

## Not verified by me

- All line numbers and counts above come from the agents' files. I re-checked only the Nagas and Aura branches.
- No branch was run in the game.

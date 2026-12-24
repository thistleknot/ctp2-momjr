# Brief: unit-to-tribe partition proposal (read-only analysis, proposal only)

Governing intent (operator, 2026-12-18): partition the MoM units among the tribes more cleanly. Method, in the operator's words: "first identify clearly what unit belongs with what tribe, then figure out what units clearly DON'T belong to what tribes, then figure out the remaining delta one judgement at a time." Examples the operator gave: Life should be elves and fey, not minotaurs and dwarves; minotaurs should be some dark tribe; the Necromancer is the Death tribe and should have access to Death Knight, but Death Knight should likely be a corruption of a holy unit made by a spell, not a plain Death build.

Context: the second plane is the Abyss (the Myrror slot): magic, evil and the undead are stronger there, and clerics and paladins lose their blessed powers against undead. Bosses planned for it: Lich, Vampire, Dracolich, Death Knight. This brief covers the partition only.

## Repo
H:/Program Files(x86)/Activision/Call To Power 2/Scenarios/mom

## Read (do not edit)
- momjr_csv/units.csv (84 rows; source of truth; `sphere` is column 17; values life, nature, sorcery, death, chaos, neutral)
- momjr_csv/race_units_wiki.csv (race evidence; read it fully)
- momjr_csv/tribe_cities.csv, scen0000/default/gamedata/civilisation.txt (tribes: TRIBES_LIFE, _NATURE, _SORCERY, _DEATH, _CHAOS; BARBARIAN is player 0)
- docs/factions/*.md, specs/faction-roster.md
- scen0000/default/gamedata/mom_func.slc lines 40-80 (how sphere follows the civ)
- momjr_csv/spells.csv (summon spells that create units; a unit may be reachable by spell and not by build)

## Task
Three passes over all 84 units. Every unit appears in exactly one pass-1 list, one pass-2 list or the pass-3 list. Never place a unit by feel; each row cites the column or file that supports it.

1. BELONGS: units whose current sphere is clearly right (race and role agree with the tribe). One row each: name, sphere, evidence.
2. DOES NOT BELONG: units clearly wrong for their current sphere. One row each: name, current sphere, which tribe(s) it clearly does NOT fit, evidence. Name a proposed sphere only if the evidence settles it.
3. REMAINDER: the rest, one judgement at a time. For each: name, the 2-3 candidate spheres, the evidence for each, your pick, and what would change your pick.

Also report:
- Whether Lich, Vampire, Dracolich and Death Knight exist as units in units.csv, and with which sphere and prerequisite.
- Any unit that is only reachable by a summon spell (spells.csv) and not by a build.
- Gaps: roles the Abyss needs (warden or boss units, undead) that no unit fills. List them; do not invent stats.

## Rules
- Evidence only from the repo files above. No invented lore. If race or role is unknown for a unit, write UNKNOWN and put it in pass 3.
- Do not renumber, rename or edit any unit. Proposal only.
- State each verdict as: premise -> verdict -> the one line of evidence.
- Report counts: pass-1 + pass-2 + pass-3 must equal 84.

## Output
Write exactly one file: Scenarios/mom/.tmp/astra/unit-partition.md (create the folder). Put the counts and a 10-line summary at the top.

## Hard limits
No git commit or push. No edit to any other file. No edit to anything under scen0000, momjr_csv, docs, specs or the game folders. No deletes. No game launch.

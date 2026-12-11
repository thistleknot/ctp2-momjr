# Current interpretations

- **2026-11-15 — Dual Maps means the two source-defined MoM planes, Arcanus and Myrror; it does not add a third Abyss plane.** Basis: extracted ReMoM requirements F07-F10, UC-002/UC-003, the world entity model, and source loops over `NUM_PLANES`; no Abyss term was found in the extracted source search. An Abyss name/theme remains open for a later explicit requirement.

- 2026-12-10 (AI, operator-directed): hand-edited scen0000/default/gamedata/mom_spellbook_cast.slc Nagas branch (spell 65) to spawn Merfolk on a free water tile beside any caster city. Basis: operator said "simply create merfolk in the water near a city ... use slic"; Merfolk are Sea/ShallowWater only. Exception to "generated files come from the generator": regenerating now emits SLIC builtins the installed ctp2.exe lacks (see commit 2b63af7). Port into ctp2_generator.py before the next regeneration.

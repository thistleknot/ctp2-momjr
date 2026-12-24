# Unit-to-tribe partition proposal
Counts — pass 1 BELONGS 26 + pass 2 DOES NOT BELONG 5 + pass 3 REMAINDER 53 = 84.
1. Life receives elves and explicitly identified fey under the operator’s direction.
2. The current Nature Alorra, Centaurs, Elven Archers and Centaur Bowman conflict with that direction.
3. The current Chaos Drow also conflicts with the stated Life elf and fey direction.
4. Both Minotaur units remain provisionally Chaos, with Death a dark-tribe alternative.
5. Neutral Dwarves are shared and terrain-gated, so neutral availability alone does not make them Life units.
6. The Death faction retains an undead core and all four named Abyss bosses have unit rows.
7. Death Knight has a current buildable roster entry and a Death Knights spell record, while holy corruption remains a proposal.
8. Sprites and Floating Island are explicitly spell-only, while hero routing is less specifically evidenced.
9. Many roles or races remain unknown, so their picks are provisional.
10. Abyss wardens and boss-specific behavior have no explicit assignment in the supplied unit records.

## Scope and reading rules

This is a proposal from the supplied files and operator direction. `neutral` is shared availability, not a sixth civilization. `tribe_cities.csv`, `civilisation.txt` and `mom_func.slc` identify the five tribes, BARBARIAN player 0, and the civilization-to-sphere mapping. No build access follows from the sphere column alone. The operator’s newer Life direction supersedes older Nature and Chaos roster placements for elves and explicitly identified fey. A question about a candidate is not evidence of a unit’s eligibility. UNKNOWN marks an identity or role the cited sources do not settle. Each arrow reads premise -> verdict -> evidence or condition.

## Pass 1 — BELONGS

| Unit | Current sphere | Premise -> verdict -> evidence |
|---|---|---|
| Zombies | death | units.csv description identifies a slow Death warrior and Zombie Mastery; death.md identifies zombies as undead -> belongs in death -> units.csv description. |
| Phantom Warriors | sorcery | units.csv identifies illusion infantry; sorcery.md names illusions as a Sorcery theme -> belongs in sorcery -> units.csv. |
| Warbears | nature | units.csv historical text identifies War Bears as Nature creatures and Forester scouts; nature.md describes the creature roster -> belongs in nature -> units.csv historical text. |
| Efreet | chaos | units.csv describes an elite fire unit; chaos.md names fire as a Chaos theme and Efreet as elite fire -> belongs in chaos -> units.csv. |
| Wraith | death | units.csv identifies a Death raider; death.md identifies wraiths as undead assassins -> belongs in death -> units.csv. |
| Guardian Spirit | life | units.csv identifies a spirit called through Life magic; life.md lists its protective tank role -> belongs in life -> units.csv. |
| Salamander | chaos | units.csv describes fire melee; chaos.md names fire as a Chaos theme and Salamander as fire melee -> belongs in chaos -> units.csv. |
| Air Elemental | sorcery | spells.csv identifies the Air Elemental as a Sorcery summon and units.csv calls it a fast flyer -> belongs in sorcery -> spells.csv. |
| Undead Dragon | death | units.csv name identifies undead and its description gives Death air power; death.md calls these dragons of bone -> belongs in death -> units.csv name. |
| Skeletons | death | units.csv identifies Death infantry; death.md identifies skeletal hordes as undead -> belongs in death -> units.csv. |
| Dracolich | death | units.csv describes the Death flyer; death.md identifies the Dracolich with its bone dragons -> belongs in death -> units.csv. |
| Lich | death | units.csv describes a Death caster; death.md identifies liches among its undead -> belongs in death -> units.csv. |
| Treant | nature | units.csv description identifies a forest creature and defender; nature.md centers forests and creatures -> belongs in nature -> units.csv description. |
| Floating Island | sorcery | units.csv identifies a spell-only air transport; spells.csv identifies Floating Island as a Sorcery summon -> belongs in sorcery -> units.csv. |
| Iron Golem | neutral | A shared construct tank -> belongs in neutral -> units.csv description; neutral.md common units. |
| Catapult | neutral | A shared siege engine -> belongs in neutral -> units.csv description; neutral.md common units. |
| Steam Cannon | neutral | A shared heavy siege engine -> belongs in neutral -> units.csv description; neutral.md common units. |
| Galley | neutral | A shared naval transport -> belongs in neutral -> units.csv description; neutral.md naval units. |
| Warship | neutral | A shared naval combat ship -> belongs in neutral -> units.csv description; neutral.md naval units. |
| Airship | neutral | A shared aerial craft -> belongs in neutral -> units.csv description; neutral.md air units. |
| Caravan | neutral | A shared trade unit -> belongs in neutral -> units.csv description; neutral.md common units. |
| Dwarf Warrior | neutral | A dwarf close-combat unit on the shared terrain-gated Dwarf roster -> belongs in neutral -> units.csv description; neutral.md Dwarves. |
| Dwarf Crossbow | neutral | A dwarf ranged unit on the shared terrain-gated Dwarf roster -> belongs in neutral -> units.csv name; neutral.md Dwarves. |
| Dwarf Runesmith | neutral | A dwarf runesmith with an anti-magic role on the shared terrain-gated Dwarf roster -> belongs in neutral -> units.csv name; neutral.md Dwarves. |
| Infernal Device | chaos | A Chaos suicide siege device -> belongs in chaos -> units.csv description; chaos.md roster. |
| Lamp | neutral | A shared stationary artifact carrier granting resistance -> belongs in neutral -> units.csv description; neutral.md The Lamp. |

## Pass 2 — DOES NOT BELONG

| Unit | Current sphere | Premise -> verdict -> evidence |
|---|---|---|
| Alorra | nature | units.csv identifies Alorra as an Elven Archer + operator’s Life elf/fey rule -> does not belong to nature, proposed Life -> units.csv `description` and the operator’s stated rule. |
| Centaurs | nature | units.csv describes Centaurs as fae cavalry + operator’s Life elf/fey rule -> does not belong to nature, proposed Life -> units.csv `description` and the operator’s stated rule. |
| Elven Archers | nature | units.csv name identifies elven archers; race_units_wiki.csv Longbowmen identifies High Elves as ranged troops + operator’s Life elf/fey rule -> does not belong to nature, proposed Life -> units.csv `description` and the operator’s stated rule. |
| Drow | chaos | units.csv calls Drow pointed-ear fae and a warrior; specs/faction-roster.md confirms the pointed-ear rule + operator’s Life elf/fey rule -> does not belong to chaos, proposed Life -> units.csv `description` and the operator’s stated rule. |
| Centaur Bowman | nature | units.csv identifies a centaur archer and identifies Centaurs as fae cavalry + operator’s Life elf/fey rule -> does not belong to nature, proposed Life -> units.csv `description` and the operator’s stated rule. |

## Pass 3 — REMAINDER

Candidates are possibilities for review. Neutral denotes shared access. A parallel role or an Arcane hero pool does not prove access for a particular unit. UNKNOWN identifies missing unit-specific evidence.

| Unit | Candidate spheres | Premise -> verdict -> evidence and change condition |
|---|---|---|
| Peasants | neutral, life | race UNKNOWN; the five-kingdom founder is shared, while Life is plausible only if this record represents its elf/fey population -> retain neutral -> units.csv Peasants description; operator’s Life rule. Change if this founder is identified as elf or fey. |
| Spearmen | neutral, life | race UNKNOWN; neutral has shared spear infantry; Life is plausible for the High Elf variant if this record represents it -> retain neutral -> units.csv description; race_units_wiki.csv High Elf Spearmen. Change if this row is specified as High Elf. |
| Swordsmen | neutral, life | race UNKNOWN; neutral has shared sword infantry; Life is plausible for the High Elf variant if this record represents it -> retain neutral -> units.csv description; race_units_wiki.csv High Elf Swordsmen. Change if this row is specified as High Elf. |
| Hell Hounds | chaos, nature | race UNKNOWN; Chaos has the named fast summon with Fire Breath, while Nature has the fast War Bears creature summon -> retain Chaos -> spells.csv Hell Hounds and War Bears; chaos.md Hell Hounds. Change if the hounds are specifically assigned to Nature. |
| Warlock | sorcery, neutral | race UNKNOWN; sorcery is current in units.csv, description ‘An elite caster in the Sorcery roster.’; neutral candidate: neutral.md includes shared combat mages and ordinary shared units, but does not list this exact role -> pick retain sorcery provisionally -> explicit race identity or an exclusive role assignment would change the pick. |
| Ariel | life, neutral | race UNKNOWN; life lists Ariel as Life wizard, late defensive hero; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain life -> life.md Ariel; spells.csv Summon Hero. Change if Ariel is explicitly designated shared or a race exclusive to another tribe. |
| Jafar | sorcery, neutral | race UNKNOWN; sorcery lists Jafar as Sorcery wizard, fast scout and caster; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain sorcery -> sorcery.md Jafar; spells.csv Summon Hero. Change if Jafar is explicitly designated shared or a race exclusive to another tribe. |
| Rjak | death, neutral | race UNKNOWN; death lists Rjak as Death leader, early balanced hero; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain death -> death.md Rjak; spells.csv Summon Hero. Change if Rjak is explicitly designated shared or a race exclusive to another tribe. |
| Tauron | chaos, neutral | race UNKNOWN; chaos lists Tauron as Chaos wizard, early bruiser; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain chaos -> chaos.md Tauron; spells.csv Summon Hero. Change if Tauron is explicitly designated shared or a race exclusive to another tribe. |
| Serena | life, neutral | race UNKNOWN; life lists Serena as Life leader, early support hero; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain life -> life.md Serena; spells.csv Summon Hero. Change if Serena is explicitly designated shared or a race exclusive to another tribe. |
| Freya | nature, neutral | race UNKNOWN; nature lists Freya as Nature leader, early mobile hero; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain nature -> nature.md Freya; spells.csv Summon Hero. Change if Freya is explicitly designated shared or a race exclusive to another tribe. |
| Mage | sorcery, neutral | race UNKNOWN; sorcery is current in units.csv, description ‘A caster in the Sorcery roster.’; neutral candidate: neutral.md includes shared combat mages and ordinary shared units, but does not list this exact role -> pick retain sorcery provisionally -> explicit race identity or an exclusive role assignment would change the pick. |
| Wyvern | nature, chaos | race UNKNOWN; Nature lists Wyvern as a strong flyer, while Chaos lists Gargoyle as a durable flyer -> retain Nature -> nature.md Wyvern; chaos.md Gargoyle. Change if Wyvern is specifically assigned to Chaos. |
| Knights | neutral, life | race UNKNOWN; neutral lists shared cavalry, while Life lists Unicorn as fast cavalry -> retain neutral -> neutral.md Knights; life.md Unicorn. Change if Knights are identified as exclusively Life elf or fey cavalry. |
| Paladins | life, neutral | race UNKNOWN; Life lists Paladins as elite melee, while neutral lists Swordsmen as shared melee -> retain Life -> life.md Paladins; neutral.md Swordsmen. Change if these Paladins are defined as shared troops. |
| Unicorn | life, nature | race beyond Unicorn UNKNOWN; Life lists Unicorn as cavalry and spells.csv records its Life summon, while Nature has another creature summon in War Bears -> retain Life -> life.md Unicorn; spells.csv Unicorns and War Bears. Change if a governing assignment places Unicorn in Nature. Confirming Life fey identity would reinforce this pick. |
| Griffin | nature, life | creature identity beyond name UNKNOWN; Nature lists Griffin as fast flyer; Life lists Pegasus as flyer -> retain Nature -> nature.md Griffin; life.md Pegasus. Change if Griffin is explicitly included among Life fey. |
| Pegasus | life, nature | race beyond Pegasus UNKNOWN; Life lists Pegasus as a flyer, while Nature lists Griffin as a flyer -> retain Life -> life.md Pegasus; nature.md Griffin. Change if Pegasus is assigned to Nature. Confirming Life fey identity would reinforce this pick. |
| Hydra | chaos, nature | creature identity beyond name UNKNOWN; Chaos has the Hydra summon and ultimate; Nature has the Behemoth summon and ultimate -> retain Chaos -> spells.csv Hydra and Behemoth; chaos.md. Change if Hydra is explicitly assigned to Nature. |
| Minotaur Warrior | chaos, death | race Minotaur; Chaos lists Minotaur melee, while Death is an inferred dark-tribe alternative with no minotaur evidence -> retain Chaos -> chaos.md Minotaur; units.csv Minotaur Warrior; operator’s dark-tribe direction. Change if minotaurs are explicitly assigned to Death. |
| War Troll | nature, chaos | race Troll; nature is current in units.csv, description ‘A heavy Nature fighter from the Troll race.’; chaos candidate: units.csv assigns Troll to Chaos, providing a competing assignment for the same race -> pick retain nature provisionally -> an explicit decision whether Troll race and its War Mammoth stay together would change the pick. |
| Gargoyle | chaos, sorcery | creature identity UNKNOWN; Chaos has Gargoyles as a summon and durable flyer; Sorcery has Air Elemental as a summoned flyer -> retain Chaos -> spells.csv Gargoyles and Air Elemental; chaos.md. Change if Gargoyle is explicitly reassigned to Sorcery. |
| Cockatrice | nature, chaos | creature identity beyond name UNKNOWN; Nature has Cockatrices as a summon and flyer; Chaos has Gargoyles as summoned flyers -> retain Nature -> spells.csv Cockatrices and Gargoyles; nature.md. Change if Cockatrice is explicitly assigned to Chaos. |
| Minion | death, chaos | race UNKNOWN; death is current in units.csv, description ‘A fragile Death summon.’; chaos candidate: chaos.md names Underworld demons, but no source identifies Minion as one -> pick retain death provisionally -> the identity and creature type of the Minion would change the pick. |
| Demon | death, chaos | race Demon; death.md and units.csv list Demon as a Death flyer; chaos candidate: chaos.md explicitly names demons in its theme -> pick retain death provisionally -> an explicit ruling on Death versus Chaos demons would change the pick. |
| War Mammoth | nature, chaos | Troll-associated siege beast; nature is current in units.csv, description ‘A siege unit included through the Troll race.’; chaos candidate: units.csv assigns Troll to Chaos, providing a competing assignment for the same race -> pick retain nature provisionally -> an explicit decision whether Troll race and its War Mammoth stay together would change the pick. |
| Storm Giant | sorcery, nature | race UNKNOWN; Sorcery has Storm Giant summon and heavy unit; Nature has Stone Giant summon -> retain Sorcery -> spells.csv Storm Giant and Stone Giant; units.csv description. Change if this Storm Giant is specified as the Nature giant. |
| Storm Drake | sorcery, chaos | creature identity UNKNOWN; Sorcery lists Storm Drake as ultimate flyer; Chaos has Great Drake summon -> retain Sorcery -> units.csv Storm Drake; spells.csv Great Drake. Change if Storm Drake is explicitly identified as a Chaos drake. |
| Warrax | chaos, neutral | race UNKNOWN; chaos lists Warrax as Chaos wizard, late powerhouse; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain chaos -> chaos.md Warrax; spells.csv Summon Hero. Change if Warrax is explicitly designated shared or a race exclusive to another tribe. |
| Great Wyrm | nature, chaos | creature identity beyond name UNKNOWN; Nature has Great Wyrm summon and ultimate; Chaos has Great Drake summon -> retain Nature -> spells.csv Great Wyrm and Great Drake. Change if this Wyrm is explicitly identified with Chaos drakes. |
| Behemoth | nature, chaos | creature identity beyond name UNKNOWN; Nature has Behemoth summon and ultimate; Chaos has Hydra summon and ultimate -> retain Nature -> spells.csv Behemoth and Hydra. Change if Behemoth is explicitly assigned to Chaos. |
| Malleus | death, neutral | race UNKNOWN; death lists Malleus as Death master, late offense hero; a shared Arcane hero pool provides a neutral alternative without establishing this hero’s mapping -> retain death -> death.md Malleus; spells.csv Summon Hero. Change if Malleus is explicitly designated shared or a race exclusive to another tribe. |
| Merfolk | nature, neutral | race or identity beyond name UNKNOWN; Nature lists Merfolk as naval; neutral has shared Galley and Warship naval roles -> retain Nature -> nature.md Merfolk; neutral.md naval units. Change if Merfolk are specified as a shared naval people. |
| Archangel | life, sorcery | creature identity beyond name UNKNOWN; Life lists Archangel ultimate and Arch Angel summon; Sorcery lists Storm Drake ultimate flyer -> retain Life -> life.md Archangel; spells.csv Arch Angel; sorcery.md Storm Drake. Change if Archangel is explicitly assigned to Sorcery. |
| Settler | neutral, life | race UNKNOWN; neutral lists the shared founder; Life is a candidate if this founder is identified as elf or fey -> retain neutral -> neutral.md Settler; operator’s Life elf/fey direction. Change if the Settler record is given that identity. |
| Death Knight | death, life | race UNKNOWN; Death has its elite cavalry and Life has holy Paladins, a possible source for the operator’s proposed corruption -> retain Death ownership and propose a Death corruption spell -> units.csv Death Knight; death.md buildability; life.md Paladins; operator direction. Change ownership only if a Life-owned Death Knight is explicitly established. |
| War Mage | neutral, sorcery | race UNKNOWN; neutral is current in units.csv, description ‘A combat mage in the shared roster.’; sorcery candidate: sorcery.md centers casters and units.csv lists Mage and Warlock as Sorcery casters -> pick retain neutral provisionally -> an explicit rule making ordinary combat mages sphere-exclusive would change the pick. |
| Arch Mage | neutral, sorcery | race UNKNOWN; neutral is current in units.csv, description ‘An advanced combat mage in the shared roster.’; sorcery candidate: sorcery.md centers casters and units.csv lists Mage and Warlock as Sorcery casters -> pick retain neutral provisionally -> an explicit rule making ordinary combat mages sphere-exclusive would change the pick. |
| Priest | life, neutral | race UNKNOWN; Life lists healer Priest; race_units_wiki.csv lists Priests for several races -> retain Life -> life.md Priest; race_units_wiki.csv Priests. Change if this Priest is identified as the shared multi-race role. |
| Crusader | life, neutral | race UNKNOWN; Life lists Crusader heavy infantry; neutral lists Swordsmen as common infantry -> retain Life -> life.md Crusader; neutral.md Swordsmen. Change if Crusader is defined as ordinary shared infantry. |
| Templar | life, neutral | race UNKNOWN; Life lists Templar elite infantry; neutral lists Swordsmen as common infantry -> retain Life -> life.md Templar; neutral.md Swordsmen. Change if Templar is defined as shared infantry. |
| Druid | nature, neutral | race UNKNOWN; Nature lists Druid caster/support; neutral lists War Mage as shared caster -> retain Nature -> units.csv Druid description; neutral.md War Mage. Change if Druid is specified as a shared caster. |
| Apprentice | sorcery, neutral | race UNKNOWN; Sorcery lists early caster Apprentice; neutral lists War Mage as a shared caster -> retain Sorcery -> units.csv Apprentice description; neutral.md War Mage. Change if apprentices are declared a shared mage role. |
| Crystal Golem | sorcery, neutral | race not applicable or UNKNOWN; sorcery is current in units.csv, description ‘A durable construct in the Sorcery roster.’; neutral candidate: neutral.md lists Iron Golem as a shared construct -> pick retain sorcery provisionally -> a construct ownership rule for Crystal Golem would change the pick. |
| Djinn | sorcery, chaos | race or creature classification UNKNOWN; Sorcery has the Djinn summon, while Chaos has the elite fire unit Efreet and no stated relationship to Djinn -> retain Sorcery -> spells.csv Djinn; chaos.md Efreet; units.csv Djinn. Change if evidence explicitly connects Djinn to Chaos Efreet. |
| Vampire | death, chaos | undead identity UNKNOWN; Death identifies the Vampire as a life-draining fighter, while Chaos has an Underworld demon theme but no stated Vampire assignment, a weak alternative -> retain Death -> units.csv Vampire; death.md drain; chaos.md demon theme. Change if Vampire is explicitly assigned to Chaos. |
| Bone Golem | death, neutral | undead status UNKNOWN; death is current in units.csv, description ‘A durable construct in the Death roster.’; neutral candidate: neutral.md lists Iron Golem as a shared durable construct -> pick retain death provisionally -> explicit bone-golem identity or a construct ownership rule would change the pick. |
| Goblin | chaos, nature | race Goblin; chaos is current in units.csv, description ‘A low-cost infantry unit in the Chaos roster.’; nature candidate: specs/faction-roster.md groups Goblin and Orc with the reviewed natural-terrain roster, though that movement rule does not assign a tribe -> pick retain chaos provisionally -> an explicit racial tribe assignment independent of movement would change the pick. |
| Orc | chaos, nature | race Orc; chaos is current in units.csv, description ‘Dependable infantry in the Chaos roster.’; nature candidate: specs/faction-roster.md groups Goblin and Orc with the reviewed natural-terrain roster, though that movement rule does not assign a tribe -> pick retain chaos provisionally -> an explicit racial tribe assignment independent of movement would change the pick. |
| Ogre | chaos, nature | race Ogre; chaos is current in units.csv, description ‘A heavy hitter in the Chaos roster.’; nature candidate: nature.md includes heavy War Troll and other creatures, but supplies no Ogre assignment -> pick retain chaos provisionally -> an explicit racial tribe assignment independent of movement would change the pick. |
| Troll | chaos, nature | race Troll; chaos is current in units.csv, description ‘A heavy melee fighter in the Chaos roster.’; nature candidate: units.csv assigns War Troll to Nature and identifies it as Troll race -> pick retain chaos provisionally -> an explicit decision whether the two Troll units share a tribe would change the pick. |
| Minotaur Crossbow | chaos, death | race Minotaur; Chaos lists generic Minotaur melee, while Death is an inferred dark-tribe alternative with no minotaur evidence -> retain Chaos -> chaos.md Minotaur; units.csv Minotaur Crossbow; operator’s dark-tribe direction. Change if minotaurs are explicitly assigned to Death. |
| Sprites | nature, life | race UNKNOWN; units.csv and R132 in specs/faction-roster.md identify a Nature flying Forester summon; life candidate: operator assigns fey to Life, but units.csv and specs/faction-roster.md do not explicitly identify Sprites as fey -> pick retain nature provisionally -> explicit confirmation whether Sprites count as fey for the partition would change the pick. |

## Abyss boss inventory

| Boss | units.csv sphere | units.csv prerequisite | Evidence and limit |
|---|---|---|---|
| Lich | death | SE | units.csv describes a high-tier Death caster. |
| Vampire | death | Rob | units.csv describes a life-draining Death fighter. |
| Dracolich | death | Sth | units.csv describes an elite Death flyer. |
| Death Knight | death | Mys | units.csv describes Death elite cavalry. |

`docs/factions/death.md` explicitly says Death Knight is buildable. `spells.csv` has a Death **Death Knights** summoning spell, which describes a summoned plural source unit. This is evidence for a source spell, not proof of this mod’s exact spell-to-unit mapping or a holy corruption mechanic. The proposal retains Death ownership and recommends the operator’s holy-unit corruption spell as an open design change. A Life source unit would not itself establish Life ownership of the resulting Death Knight. `units.csv` prerequisite codes above are copied literally, without assuming they prove either build access or spell routing.

## Spell-only units and limits

- **Sprites** -> spell-only -> `units.csv` description and `specs/faction-roster.md` R12 explicitly exclude city production and AI unit build lists; `spells.csv` has the Nature Sprites summon.
- **Floating Island** -> spell-only -> `units.csv` description and `specs/faction-roster.md` R121 explicitly say spell-only; `spells.csv` has the Sorcery Floating Island summon.
- **Ariel, Serena, Freya, Alorra, Jafar, Rjak, Malleus, Tauron and Warrax** -> documented summon-only, exact individual spell mapping UNKNOWN -> `docs/factions/heroes.md` says all named heroes have CantBuild and are summoned through the spellbook; `spells.csv` Summon Hero describes a random Arcane hero pool and Summon Champion has no effect text. The listed files do not establish a specific summon spell creates each named CSV hero.
- A summon spell name matching a unit does not by itself prove runtime routing or city-build exclusion. This includes Death Knights, Skeletons, Wraiths and other matching spell entries.

## Abyss coverage gaps

- **Abyss warden** -> no explicitly assigned warden -> no unit description in units.csv identifies that role.
- **Lich, Vampire, Dracolich and Death Knight boss designation** -> unit records exist, but boss assignment and boss-specific behavior are UNKNOWN -> units.csv names the units without Abyss boss roles.
- **Holy-unit corruption into Death Knight** -> no confirmed transformation -> spells.csv Death Knights is a summoning spell, and death.md specifies a buildable unit.
- **Abyss-specific loss of cleric and paladin blessings against undead** -> no assigned unit or rule demonstrated in the listed roster evidence -> the operator supplied this plane context, while units.csv provides no plane-specific ability.
- **Undead rank-and-file coverage** -> basic undead are present -> death.md and units.csv identify Skeletons, Zombies, Wraith and undead dragons. No additional specific undead role is established as required by the supplied brief.

Evidence is limited to the named repository files and the operator’s stated intent. Unit names, indices, prerequisites and live data are unchanged.

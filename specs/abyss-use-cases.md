<!-- Spec: NO GOVERNING SPEC (this file is the spec). Basis: operator instructions 2026-12-18 (Abyss design, ages, dungeons, wardens, buffs, tribe partition) + specs/dual-maps.md. Task: none yet; the Oracle ledger will claim it. -->
# Abyss: system use cases (DRAFT; Oracle review 2026-12-18: APPROVED WITH CHANGES, changes applied below)

## Portal defenders and faction motives — operator direction, 2026-12-19

The operator associates the axe-wielding warrior and winged angel images with Valkyries. These forces are envisioned as primarily summoned to hold the line near the portal alongside Paladins. Their calling serves life collectively and raises a question about surrendering individual agency to higher authority. The vampire and fallen warrior image expresses the danger of an unrepaired breach and an isolated defender.

Liches and Death Knights can make power agreements. Vampires act independently and may be lawful evil or chaotic evil. Werewolves are chaotic neutral and hate vampires. Existing requirements retain Lich and Vampire province wardens and roaming Death Knights. An alliance does not itself alter those assignments. Diplomacy, summoning, corruption and hostility remain OPEN pending design and deterministic evidence.

### Draft flows for portal defense and faction agency

These flows capture operator direction for S-DESIGN-1 through S-DESIGN-3. They are design drafts, not evidence of implemented behavior.

**SUC-ABY-15 — Summon portal defenders**
- Actor: a player commanding Life forces.
- Trigger: the player invokes an available summon for portal defense (`MomSummonSchoolHero(p, 1, loc)` -> `UNIT_HERO_ROLAND_THE_PALADIN`, or Life sphere summons).
- Preconditions: the player is alive (`1..7`), has sufficient mana, and has a legal destination tile.
- Flow: the player summons a Life champion or Paladin/Valkyrie vanguard; the system places the unit (`CantBuild`, never city-trained) to hold the line near the Abyssal Obelisk.
- Alternative: if the player lacks mana or a legal tile, the summon fails cleanly with no unit created and no mana debited.
- Postcondition: the summoned defender holds the breach alongside allied troops; `MomHeroSummonCount[p]` increments.
- Deterministic acceptance target: `validate_scenario.py` confirms `CantBuild` on heroes; `test_mom_slic.py` verifies Life sphere hooks. Runtime remains NOT TESTED.

**SUC-ABY-16 — Represent Abyss powers and their choices**
- Actor: an Abyss power (the four named Wardens: Liches **Malakor the Pale** & **Vespera the Bone-Binder**, and Vampires **Lord Cassian** & **Countess Morana**, plus roaming **Death Knights** and **Werewolves**).
- Trigger: Age 3+ warden initialization, portal waves, or cross-faction encounters.
- Preconditions: `MomAbyssStage >= 2` and `MomAbyssPortalInit == 1`.
- Flow: Liches and Death Knights coordinate cold power pacts; Vampires act as independent lawful/chaotic-evil province lords; Werewolves roam as chaotic-neutral Chaos-curse threats (`UNIT_WEREWOLF` in Stage 3+ waves) who despise Vampires.
- Alternative: if a pact is absent or broken, each power retains its independent identity; the four province Wardens remain required for the Dark Queen trigger.
- Postcondition: four distinct Wardens (2 Lich, 2 Vampire) guard the Abyss; the fourth confirmed warden death summons `UNIT_DARK_QUEEN`.
- Deterministic acceptance target: `mom_abyss_wardens.slc` and `mom_abyss_queen.slc` preserve 2 Lich + 2 Vampire wardens and 4th-death Queen summon. Runtime remains NOT TESTED.

**SUC-ABY-17 — Face an unrepaired breach**
- Actor: an isolated surface defender.
- Trigger: the Abyssal Obelisk awakens in Age 3 (`MomAbyssStage >= 2`) while unsealed (`MomAbyssSealed == 0`).
- Preconditions: `MomAbyssPortalInit == 1` and `MomAbyssSealed == 0`.
- Flow: the system warns players of the unsealed breach (`MomMsgAbyssBreachWarn` without leaking coordinates); isolated defenders facing raiders may survive, withdraw, receive aid, or suffer an approved curse (`SUC-ABY-14`).
- Alternative: if the Obelisk is sealed (`MomAbyssSealed == 1`), no new raiders emerge and breach pressure pauses.
- Postcondition: outcomes follow resolved combat or explicit curse rules; no automatic corruption occurs from narrative art alone.
- Deterministic acceptance target: `scen_str.txt` and `mom_abyss_portal.slc` resolve `ID_MOM_MSG_ABYSS_BREACH_WARN` cleanly under `validate_scenario.py`. Runtime remains NOT TESTED.

**Status:** Draft 2026-12-18. Nothing here is implemented, reviewed or approved. Oracle review 2026-12-19 REJECTED SUC-ABY-13 and SUC-ABY-14; the writer fixes are applied (S2-3), and the operator items stay open. Operator answers of 2026-12-19 are recorded (S2-4, `interpretations.md`); the items they do not settle stay open (S2-2, S2-5, S2-6).
**Review chain (operator order):** Astra reviews these use cases, then the Oracle writes the plan-todo files, then Astra reviews those, then patch work.
**Namespace:** `SUC-ABY-nn` (system use cases), `AB-REQ-nn` (requirements), `BR-ABY-nn` (rules), `OQ-ABY-nn` (open questions).

## Governing disposition (supersedes the "defer the Abyss" lines in dual-maps.md)

The **Abyss is the existing second plane**, in the slot the source calls Myrror. There is no third plane. The plane already works in the engine (PR #483, save versions 68-71); this spec adds names, rules and content on top of it. `dual-maps.md` keeps its engine contract; only its "Abyss remains a future name/theme decision" line is closed by this spec.

Tone (operator): Stranger Things. Magic, psionics, evil and the undead are stronger there. Clerics and Paladins can heal their own side, and their blessed powers have no effect on undead on this plane. Life is hard (little food), the ground is rich (Mithril, Adamantium, relics).

## Requirements

| ID | Requirement | Source |
|---|---|---|
| AB-REQ-01 | The Abyss shall be the second plane. The game shall keep exactly two planes. | Operator 2026-12-18; dual-maps.md DM-REQ-01 |
| AB-REQ-02 | The portal between planes shall be one Abyssal Obelisk pair, one tile per plane, unbuildable by players or AI, and immune to city dismantling or pillaging. | Operator 2026-12-18; 2026-12-19 |
| AB-REQ-03 | Age 1 shall have no Obelisk on either plane. In Age 2, SLIC (`FindPlanePortalSite` + `PlacePlanePortal`) shall place the Obelisk in the most unexplored, isolated region furthest from civilization (or furthest from currently visible units/cities if the surface is fully explored). Monster emergence from the portal shall begin in Age 3 and scale until the four warden sites (2 Lich + 2 Vampire) are defeated. | Operator 2026-12-18; 2026-12-19 |
| AB-REQ-04 | Each map site now shown as a goody hut shall be shown as a Mage Knight style dungeon (the extracted MoM tower art), entered once, with a blind draw and a payout. | Operator 2026-12-18 |
| AB-REQ-05 | Abyss terrain shall give no food surplus and shall be rich in Mithril and Adamantium. A city there shall stay at its landscape-capped size. | Operator 2026-12-18 |
| AB-REQ-06 | The Abyss shall hold warden powers that own provinces: Lich and Vampire (operator 2026-12-19). They are not player-selectable. Death Knight and Dracolich are not province owners: they are wandering-monster units (barbarian type, special, distinct). Werewolf is a Chaos-curse wandering monster that attacks anyone (operator 2026-12-19). The warden count is OPEN (OQ-ABY-21). | Operator 2026-12-18; operator 2026-12-19 (answers 4 and 5) |
| AB-REQ-07 | Blessed (Life) powers shall have no effect on undead on the Abyss plane. Healing the caster's own side stays. | Operator 2026-12-18 |
| AB-REQ-08 | Units shall be assigned to tribes by the partition in SUC-ABY-09. | Operator 2026-12-18; Astra partition `.tmp/astra/unit-partition.md` |
| AB-REQ-09 | One-shot carried items (scroll, wand, ring, potion) shall give heals, ranged damage and buffs. Blessings are permanent per unit or global for n turns. A unit shall never be blessed permanently again: at most one permanent blessing, ever. Curses on units are per unit and take one of two forms: permanent (transform into a Death Knight or Werewolf, remove veteran status, or make the unit unable to become veteran), or a one-turn suppression of a nearby enemy unit's stats (operator 2026-12-19: "other unit curses might be stat buffs are reduced for a single turn"). Curses on cities are temporary for n turns. Mechanisms are OPEN (S2-5). The 2026-12-18 rule "timed buffs global or per caster only" is not restated by the 2026-12-19 answers; whether a per-caster timed form survives is OPEN (S2-5). | Operator 2026-12-18; operator 2026-12-19 (answer 7 and its two additions) |
| AB-REQ-10 | No engine save layout shall change without a save version (CTP2 save-compatibility rules in the repo AGENTS.md). | Repo AGENTS.md |
| AB-REQ-11 | Every new unit, advance or building shall be appended after all existing records, never inserted or reordered, because saves store database indices. The save `QUICKSAVE-Freya` shall load after every change. | Oracle review R3, 2026-12-18; regeneration measured moving `UNIT_SETTLER`, `UNIT_PEASANTS` and `UNIT_CITY` by 2 (`critique.md`, Wave 0) |
| AB-REQ-12 | Mod changes shall go through the control plane (`momjr_csv`) and regeneration. Regeneration shall emit no builtin or field that the installed `ctp2.exe` lacks. | Oracle review R4; commits `2b63af7`, `e0aaa08` |
| AB-REQ-13 | A new unit, the Dark Queen (final boss, not player-buildable), shall be appended to the unit list. SLIC shall summon her for the barbarian player when the fourth warden dies (operator 2026-12-19: "summoned", not on the board from the start). Dark waves shall start at age 3 and scale by the wave DC rule (SUC-ABY-13 step 2). The warden count is OPEN (OQ-ABY-21). | Operator 2026-12-18 ("after the Lich, Dracolich, Vampire ... Slic auto-summons the Dark Queen"); the wardens fall in the bosses band (ages 9-10, BR-ABY-01); operator 2026-12-19 (answers 1-3, 6) |

## Business rules

| ID | Rule | Source |
|---|---|---|
| BR-ABY-01 | World stage follows `GetPlayerAge(p)`: Age 1 = stage 0 (no portal, no spawns); Age 2 = stage 1 (Obelisk portal appears via SLIC); Ages 3-4 = stage 2 (monsters emerge from portal); Ages 5-6 = stage 3; Ages 7+ = stage 4. `age.txt` is not edited. | Operator 2026-12-19; `mom_abyss_stage.slc` |
| BR-ABY-02 | Ages are per player in CTP2. The world stage is the highest age any player has reached. | AI interpretation 2026-12-18 |
| BR-ABY-03 | Generated files under `scen0000/` come from the generator and CSVs, never hand edits. | Repo `AGENTS.md` |
| BR-ABY-04 | A unit moved to another tribe keeps its stats. Its build prerequisite must be checked, because a unit whose prerequisite sits in another tribe's tree becomes unbuildable (the Nature lore-gate defect, memory `mom-project-mom-nature-build-gate`). | Memory; units.csv `prereq` column |
| BR-ABY-05 | A timed effect expires on a stored turn number. State lives in SLIC variables (saved with the game), never in engine unit modifiers (PR #470 modifiers are not saved). | AGENTS.md audit table, #470 row |

---

## SUC-ABY-01 Stage the portal by age

- **Primary actor:** Timer (turn start).
- **Goal:** The Abyss pressure follows the world stage.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-02, AB-REQ-03. **Rules:** BR-ABY-01, BR-ABY-02.
- **Preconditions:** Two planes exist. The portal tower pair exists on both planes.
- **Main flow:**
  1. When a turn begins, the system reads each player's age and sets the world stage to the highest (BR-ABY-02).
  2. If the world stage rose since last turn, the system records the new stage and raises one message to all players.
  3. If the stage is closed (ages 1-2), the portal refuses every crossing (SUC-ABY-02 alt A).
  4. If the stage is discovery, the system opens the portal and shows the discovery message once.
  5. If the stage is heating, overrun or bosses, the system raises the pressure counter by the stage's step (step values OPEN, OQ-ABY-04).
- **Alternatives:** A. A game is loaded: the system restores the saved world stage and counter; it does not replay the stage messages.
- **Success postcondition:** World stage and pressure counter match the highest player age; one message per stage change.
- **Failure postcondition:** If the stage cannot be read, the previous stage stays and no pressure is added that turn.
- **Open:** how SLIC reads an age per player (the age.txt entries name `Age1Entered` style events: `scen0000/default/gamedata/age.txt:2-7`); OQ-ABY-04.

## SUC-ABY-02 Cross the portal (Two-Avatar Pact & Guardian Path)

- **Primary actor:** Any two distinct living Wizard civilizations (`pA != pB`, any sphere including Death), or a lone surviving civilization.
- **Goal:** Open the Abyssal Obelisk by forging a **Two-Avatar Pact** (*Raistlin–Crysania Concord*) or defeating its guardian, then move armies across planes.
- **Status:** Implementing.
- **Linked requirements:** AB-REQ-02, AB-REQ-03, AB-REQ-07. **Rules:** BR-ABY-01.
- **Preconditions:** The Abyssal Obelisk exists (`MomAbyssPortalInit == 1` in Age 2+). The seal is off.
- **Main flow (Two-Avatar Pact — A/B/C Plots):**
  1. **A-Plot (The Breach):** Two distinct living civilizations each bring a representative unit (champion, hero, or vanguard) within 2 tiles of the Obelisk.
  2. **B-Plot (The Concord):** The system forges the Two-Avatar Pact (`MomPactActive = 1`, recording `MomPactPlayerA` and `MomPactPlayerB`), marks both representatives as veterans (`SetVeteran`), opens the gate (`MomAbyssGuardianAlive = 0`), and announces `MomMsgAbyssPactOpened`.
  3. **C-Plot (Crossing):** Once open and unsealed, armies crossing the Obelisk transfer to the paired tile on the other plane and reveal the destination to the owner only.
- **Alternatives:**
  - A. **One civ waiting:** If only one civ's representative stands at the Obelisk (`pCount == 1`) and at least 2 living civs exist, the system notifies once (`MomMsgAbyssPactWaiting`) that a second civilization's representative is needed (or the player may slay the Minotaur guardian directly in combat).
  - B. **Solo-survivor fallback:** If fewer than 2 living civilizations remain on the map, a single civilization's representative can force the pact alone.
  - C. **Pact fracture / death:** If either Pact civilization is eliminated (`!IsPlayerAlive`), the pact fractures (`MomPactActive = 0`), any active Pact seal breaks (`MomAbyssSealed = 0`), and `MomMsgAbyssPactBroken` fires.
  - D. **Seal on:** Armies stay on their plane and see the seal message (SUC-ABY-04).
- **Success postcondition:** Both Pact representatives gain veteran status; portal opens cleanly without soft-locking solo or Death players.
- **Failure postcondition:** Every unit keeps its plane, tile, and movement.

## SUC-ABY-03 Defeat the portal guardian

- **Primary actor:** Human Wizard (or AI player).
- **Goal:** Open the portal by killing its guardian.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-02. **Rules:** BR-ABY-03.
- **Preconditions:** The portal tile holds the guardian, a neutral unit with 0 movement.
- **Main flow:**
  1. When the game starts, the system places the guardian on the surface portal tile.
  2. When an army attacks the guardian and it dies, the system marks the guardian dead and shows one message to all players.
  3. The guardian does not respawn.
- **Alternatives:** A. The guardian survives: it keeps its tile and heals as the engine heals neutral units.
- **Success postcondition:** Guardian dead flag set; saved with the game.
- **Failure postcondition:** Guardian alive; the portal closed to crossing.
- **Open:** which unit is the guardian (a new unit or an existing Death or neutral unit). OQ-ABY-05.

## SUC-ABY-04 Seal and unseal the portal

- **Primary actor:** Human Wizard.
- **Goal:** Stop crossings, and stop what comes through.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-03, AB-REQ-06.
- **Preconditions:** The portal is open (SUC-ABY-01 step 4 done).
- **Main flow:**
  1. When a player casts the seal spell, the system sets the seal flag and records the caster and the turn.
  2. While the flag is on, crossings in both directions fail (SUC-ABY-02 alt C) and warden raiders cannot reach the surface (SUC-ABY-07).
  3. When a player casts the unseal spell, or the sealing city is destroyed, the system clears the flag.
- **Alternatives:** A. Armies are on the other plane when the seal drops: they stay stranded; the system does not move them.
- **Success postcondition:** Seal flag and caster saved with the game.
- **Failure postcondition:** If the spell fails, the flag keeps its old value.
- **Open:** what breaks the seal (OQ-ABY-06); whether pressure keeps rising while sealed (OQ-ABY-04).

## SUC-ABY-05 Found and hold an Abyss outpost

- **Primary actor:** Human Wizard (or AI player).
- **Goal:** Hold a mine on Mithril or Adamantium, fed from the surface.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-05, AB-REQ-09.
- **Preconditions:** The portal is open. A settler or peasant stands on an Abyss tile (peasants found cities in this mod: memory `mom-peasant-settle`).
- **Main flow:**
  1. When a city is founded on the Abyss plane, the system accepts it and the city starts at size 1.
  2. Each turn the city gets no food surplus from Abyss terrain, so growth stays at the landscape cap.
  3. The city's tiles give shields and gold at the terrain rates (values OPEN).
- **Alternatives:** A. The city's food falls below zero: the engine's starvation rule applies. This must be measured (OQ-ABY-01); the outcome decides whether this use case works as written.
- **Success postcondition:** A size-1 city exists and survives a turn with its tile yields.
- **Failure postcondition:** If founding is refused, the settler keeps its tile and moves.
- **Open:** OQ-ABY-01 (pop-1 survival at food 0); dwarf mining speed bonus (mechanism OPEN).

## SUC-ABY-06 Raid a dungeon

- **Primary actor:** Human Wizard (or AI player).
- **Goal:** Enter a map site, face a blind encounter, and win a payout.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-04, AB-REQ-09.
- **Preconditions:** A dungeon site (tower art) exists on the map. An army stands next to it.
- **Main flow:**
  1. When an army enters a dungeon site, the system draws one encounter from the plane's tier table, weighted by the world stage, and creates its defenders on the site.
  2. The system shows no stats before the fight. Combat resolves by the normal engine rules.
  3. If the attackers win, the system removes the site, grants the payout rolled from the plane's reward table (gold, an advance, a unit, or a carried item), and shows one message.
- **Alternatives:**
  - A. The attackers lose: the site keeps its state and can be tried again.
  - B. "Night" rules: attackers' ranged and support effects are off for this fight. This needs a SLIC effect the combat code reads; OQ-ABY-03.
- **Success postcondition:** Site cleared; payout in the player's treasury or army.
- **Failure postcondition:** The units that died are gone; the site still stands.
- **Open:** how the hut event is hooked. `scen0000/default/gamedata/mom_artifacts.slc:189-198` already hooks `CreateUnit` for a hut unit reward, which suggests a hook point; OQ-ABY-07.

## SUC-ABY-07 Wake the Abyss (incursions and wardens)

- **Primary actor:** Timer, then the warden powers.
- **Goal:** Make the Abyss push back as the world stage rises.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-03, AB-REQ-06.
- **Preconditions:** The portal is open.
- **Main flow:**
  1. When the stage reaches discovery, the system holds the warden sites (leftover towers) as guarded and neutral.
  2. When the stage reaches heating, the system spawns raiding parties at warden sites; they march to the Abyss portal tile. This use case owns spawns from heating on; SUC-ABY-13 owns spawns from discovery until heating (interpretation 2026-12-19, pending operator veto).
  3. When the stage reaches overrun, if a raiding party reaches the portal while it is open and unsealed, the system moves it to the surface portal tile.
  4. When the stage reaches bosses, the system sets each of the four warden sites (2 Lich + 2 Vampire) as an Abyss warden site.
- **Alternatives:** A. The seal is on when a party arrives: the party waits on its tile and the system does not spawn more at that site.
- **Success postcondition:** Warden sites, raiders and bosses exist per the stage; all saved with the game.
- **Failure postcondition:** If spawning fails, the previous stage's set stays.
- **Open:** SLIC has no `CreateCity` call anywhere in `scen0000` (grep, 2026-12-18) and `CreateUnit` for player 0 is unverified. Whether wardens can be cities or must be fortified units on a tower tile is **NOT TESTED** (OQ-ABY-08). Allies: only the Death tribe can ally with a warden (mechanism OPEN, OQ-ABY-09). Context for operator item O3 (not decided here): units.csv already has buildable Dracolich (line 58), Death Knight (59), Lich (60) and Vampire (75). Operator 2026-12-19 (answers 4, 5): province wardens are Lich and Vampire; Death Knight and Dracolich are wandering monsters (AB-REQ-06); Werewolf is a Chaos-curse wandering monster that attacks anyone. Whether a wandering Death Knight or Dracolich can be kept from attacking the Death tribe is OPEN (OQ-ABY-20). Step 4's "four bosses" is unconfirmed (OQ-ABY-21).

## SUC-ABY-08 Apply the domain rule

- **Primary actor:** Combat resolution.
- **Goal:** Keep blessed powers from working on undead in the Abyss.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-07.
- **Preconditions:** A Life unit or spell with an anti-undead effect is in combat or cast against an undead target.
- **Main flow:**
  1. When such an effect is used and the target is undead, if the target tile is on the Abyss plane, the system skips the effect and shows one message.
  2. If the target tile is on the surface plane, the effect applies as normal.
  3. Healing of the caster's own side applies on both planes.
- **Alternatives:** A. The effect is passive and the combat code reads it: the system cannot skip it without an engine change; this becomes an engine task with a save-compat review (AB-REQ-10).
- **Success postcondition:** No anti-undead effect lands on an undead target on the Abyss plane.
- **Failure postcondition:** The effect applies as it does today; the gap is logged.
- **Bound to (OQ-ABY-10 answered 2026-12-18):** no Turn Undead exists in `spells.csv`, `units.csv` or the SLIC. The rule binds to the Life spells `SPELL_DISPEL_EVIL` and `SPELL_HOLY_WORD` (anti-evil), and the carve-out in step 3 covers `SPELL_HEALING` and `SPELL_MASS_HEALING`.

## SUC-ABY-09 Assign units to tribes

- **Primary actor:** Mod author (data edit through the CSV).
- **Goal:** Each unit sits in the school of magic (tribe) that fits its role. Race is a separate axis: races are shared rosters that an advance unlocks, and an advance that unlocks a race is never a hut or dungeon payout (BR-ABY-07).
- **Status:** Draft, revised by the Oracle review 2026-12-18 (school-first); partition from Astra with operator decisions below.
- **Linked requirements:** AB-REQ-08. **Rules:** BR-ABY-03, BR-ABY-04.
- **Preconditions:** `momjr_csv/units.csv` is the source of truth (84 rows; `sphere` column).
- **Main flow:**
  1. The author changes `sphere` for the units in the table below and checks each unit's `prereq` against its new tribe (BR-ABY-04).
  2. The author regenerates `Units.txt` through the generator.
  3. The audit shows 84 units, each in one tribe, and no unit whose prerequisite lies outside its tribe's tree.
- **Alternatives:** A. A prerequisite sits in another tribe: the unit is unbuildable; the author fixes the prerequisite or the sphere, not the audit.
- **Success postcondition:** Table moves applied; regenerated files audited.
- **Failure postcondition:** CSV and generated files stay at the last audited state.

| Unit | From | To | Basis |
|---|---|---|---|
| Alorra, Elven Archers, Centaurs, Centaur Bowman | Nature | **Nature (unchanged)** | **School-first, 2026-12-18.** Astra pass 2 proposed Life ("Life = elves and fey"). Withdrawn: a tribe is a school of magic, and race is a separate axis gated by advances (`momjr_csv/race_units_wiki.csv` already carries a `race` column). Moving a race into the school that sounds like it mixes the two axes. |
| Drow | Chaos | **Chaos (unchanged)** | **Operator decision 2026-12-18, final** (overrides Astra's Life; the earlier "Death" answer was withdrawn the same day) |
| Minotaur Warrior, Minotaur Crossbow | Chaos | **Chaos (unchanged)** | **Operator decision 2026-12-18** |
| War Troll, War Mammoth | Nature | Chaos (PROPOSED, operator to veto) | AI, from the operator's dark-race lens: Goblin, Orc, Ogre, Troll, Drow and Minotaurs are Chaos, and War Troll is the same Troll race that Astra flagged as split (units.csv Troll = Chaos, War Troll = Nature). War Mammoth is "included through the Troll race". |
| Dark Dwarf Warrior, Crossbow, Runesmith (NEW, art only so far) | n/a | Chaos | Operator 2026-12-18: "dark dwarves could be chaos"; Abyss-side dwarves, advance-gated like the neutral dwarves (no unit rows yet) |
| Werewolf (NEW, art only so far) | n/a | Chaos | Operator 2026-12-19 (answer 5): "chaos". Operator 2026-12-18: "we should definitely have werewolves". No unit row yet. Also a Chaos-curse wandering monster (AB-REQ-06). |
| Death Knight | Death | Death | Stays buildable; a holy-unit corruption spell is proposed, mechanism OPEN (OQ-ABY-11) |
| Dwarves | neutral | neutral | Astra: shared and terrain-gated |

**Third roster, the Wild roster (AI, from the operator's "they can always be barbarians" 2026-12-18). Operator 2026-12-19 (answer 8): Minotaurs and Drow are barbarian wave lieutenants, so they are Wild. Their tribe stays Chaos. Conflict flagged: the definition below says no tribe builds a Wild unit, but Minotaurs and Drow stay buildable in Chaos; the operator must say whether that is allowed. The Wild status of the other rows stays PENDING.** A unit no tribe builds, owned by the barbarian player (player 0) and spawned only by SLIC as a dungeon defender, warden retinue or raider. It gives SUC-ABY-06 and SUC-ABY-07 their encounter pool. Rule of thumb: a unit goes Wild when its tribe is ambiguous AND it works better as an encounter than as a build. It depends on OQ-ABY-08 (SLIC `CreateUnit` for player 0, unverified); if that probe fails the Wild units stay in their current tribe.

| Unit | Wild? | Why |
|---|---|---|
| Minotaur Warrior, Minotaur Crossbow | Yes (lieutenant) | Operator 2026-12-19: "Yes, these would make perfect lieutenants". Barbarian wave lieutenant (SUC-ABY-13 step 2). |
| Drow | Yes (lieutenant) | Operator 2026-12-19, same answer. Barbarian wave lieutenant (SUC-ABY-13 step 2). |
| Dwarf Warrior, Crossbow, Runesmith | No | The Abyss mining edge needs a player-owned dwarf (AB-REQ-05). Stay neutral. |
| Sprites | No | Spell-only summon: the caster owns the result, so it cannot be barbarian-owned. Stay Nature. |

The other 53 remainder units keep their sphere until each is judged one at a time (operator method). Astra marked many of them provisional because race or role is UNKNOWN.

## SUC-ABY-10 Use a carried item

- **Primary actor:** Human Wizard (or AI player).
- **Goal:** Get a one-shot effect from a scroll, wand, ring or potion.
- **Status:** Draft.
- **Linked requirements:** AB-REQ-09.
- **Preconditions:** The player carries an item (existing artifact system: `docs/systems/artifacts.md`, `scen0000/default/gamedata/mom_artifacts.slc`).
- **Main flow:**
  1. When the player uses an item on a target unit, the system applies the effect once: heal, ranged damage (Greek fire), or a one-time grant.
  2. The system removes the item and shows one message.
- **Alternatives:** A. The target is not legal for that item: the item stays in hand and the system shows one message.
- **Success postcondition:** Effect applied; item consumed.
- **Failure postcondition:** Item and target unchanged.
- **Open:** the exact effect verbs SLIC can run (OQ-ABY-12).

## SUC-ABY-11 Cast a timed buff (conditional)

- **Primary actor:** Human Wizard.
- **Goal:** Give a global or caster-wide +1 attack, +1 defense, +1 movement or veteran status for 3 turns.
- **Status:** Draft, blocked by OQ-ABY-03 (can SLIC set a stat the combat code reads, and can it set and clear veteran status).
- **Linked requirements:** AB-REQ-09. **Rules:** BR-ABY-05.
- **Preconditions:** The probes in OQ-ABY-03 passed.
- **Main flow:**
  1. When the player casts the spell, the system stores caster, effect and expiry turn (turn + 3) in SLIC variables.
  2. Each turn the system applies active effects.
  3. When the expiry turn comes, the system removes the effect and clears the record.
- **Alternatives:** A. A game is loaded mid-effect: the system re-applies active effects from the saved records on the next `BeginTurn`. Engine stat modifiers (PR #470) are not saved, so the timer and the effect list live in SLIC arrays, which are saved. Without this a reload silently ends every buff (Oracle review R7).
- **Success postcondition:** The effect ends on its expiry turn and leaves no residue.
- **Failure postcondition:** If an effect cannot be applied, no record is stored and the spell fails with a message.

## SUC-ABY-12 Learn a spell (draft; basis: Prima guide + spells.csv)

- **Primary actor:** Human Wizard (or AI player).
- **Goal:** Add a spell to the spellbook by research, trade or treasure, within the limits of the wizard's schools.
- **Status:** Draft. The learning sources and limits below come from the Prima guide (OCR, pdf pages 181-185, noisy) and from the data in `momjr_csv/spells.csv` (`rarity`, `research_cost` columns, about 214 spells). Whether the mod runs any of it in game is **NOT VERIFIED**.
- **Linked requirements:** AB-REQ-04, AB-REQ-09. **Rules:** BR-ABY-06, BR-ABY-07.
- **Preconditions:** The player has a tribe (school). Arcane spells are known to every wizard (guide, "Trading Spells").
- **Main flow:**
  1. When the player picks a spell to research, the system adds research points each turn until the spell's `research_cost` is met, then adds the spell to the spellbook.
  2. If the spell's rarity is above what the wizard's school allows (BR-ABY-06), the system does not offer it.
  3. When a dungeon or tower payout grants a spell, the same rarity limit applies (BR-ABY-07).
- **Alternatives:** A. Trade between players: a swap of an expensive spell for a cheaper one gives a diplomacy gain (guide; mechanism OPEN).
- **Success postcondition:** The spell is in the book and castable; the research points are spent.
- **Failure postcondition:** The book is unchanged; research progress is kept.

| ID | Rule | Source |
|---|---|---|
| BR-ABY-06 | Spell rarity limits by books in a school: the guide says common and uncommon only unless the wizard has at least two books in that colour, and very rare only with at least three. The OCR of this sentence is garbled ("tuobooksof"); verify against the printed page before building on it. | Prima guide, pdf p.183 |
| BR-ABY-07 | Treasure spells follow the same limits as traded spells. A payout shall never grant a spell, advance or race unlock outside the receiver's allowed set. Every advance that unlocks a race or a tribe-gated unit shall be marked `GoodyHutExcluded` in `Advance.txt` (the field already exists). Test: enter 20 dungeon sites and confirm no gate advance is granted (OQ-ABY-13). | Guide p.183; operator 2026-12-18 ("prevent civs from getting some advances from towers"); Oracle review R2 |
| BR-ABY-08 | The Spell of Mastery costs 60,000 research points however it is acquired. | Guide p.183; `docs/magic/spellbook.md:63` |
| BR-ABY-09 | Death tribe units are weaker on the main plane and stronger on the Abyss plane. This is the balance rule that keeps the Death tribe level with the others. Values OPEN (no numbers given). | Operator 2026-12-19 (answer 4) |

## SUC-ABY-13 Send dark waves and summon the Dark Queen (draft; operator idea 2026-12-18, after Killing Floor)

- **Primary actor:** Timer (SLIC), then the barbarian player (player 0).
- **Goal:** Escalating waves of dark creatures, sized by the wave DC rule, ending in one final boss the player must beat.
- **Status:** Draft. Reviewed against the spec 2026-12-18 (below). Not buildable until OQ-ABY-08 and the Wave 2 decisions are answered.
- **Linked requirements:** AB-REQ-03, AB-REQ-06, AB-REQ-13.
- **Preconditions:** The portal is open (SUC-ABY-01).
- **Main flow:**
  1. When the world stage reaches discovery (age 3; operator 2026-12-19: "dark waves happen age 3"), the system starts sending dark waves: Minotaurs, Drow, Vampires, Werewolves, drawn from the plane's encounter table. Minotaurs and Drow join as lieutenants with the barbarian troops (SUC-ABY-09).
  2. At each wave the system sets the wave DC by the rule: wave DC = sum over units of (unit stats) x count. Higher difficulty raises the DC by more units, stronger units, or lieutenants joining the barbarian troops (operator 2026-12-19: "Either scale up the unit counts ... or the monsters emerging are simply stronger, or an admixture"). Which way is used is OPEN. The read of the current difficulty is the blocker: no SLIC builtin returns it (OQ-ABY-17).
  3. The system creates each wave's units for the barbarian player at warden sites, and they march to the portal tile. From discovery until the stage reaches heating, this use case owns the spawns; from heating on, SUC-ABY-07 step 2 owns them (interpretation 2026-12-19, pending operator veto). When a wave stands on the portal tile, its units cross when the portal is open and unsealed (the rule in SUC-ABY-07 step 3); otherwise they wait on the portal tile (alternative A).
  4. When the fourth warden dies (operator 2026-12-19: "4th warden dies"; the warden count is OPEN, OQ-ABY-21), the system summons the Dark Queen for the barbarian player. She is not on the board before that (operator 2026-12-19: "summoned"). The summon site is the site of the fourth warden's death (how SLIC records that site: OQ-ABY-15), and the system shows one message.
  5. When the Dark Queen is defeated, the system marks the Abyss campaign won (how SLIC detects the death and makes the victory call: OQ-ABY-16).
- **Alternatives:** A. The portal is sealed or not open: waves wait on the portal tile (SUC-ABY-04). B. A warden is still alive when the stage ends: the Dark Queen waits; she is not summoned early.
- **Success postcondition:** Waves and the Queen exist per the stage and difficulty; all state is saved.
- **Failure postcondition:** If a spawn fails, the previous wave's set stays and the gap is logged.
- **Open:** the warden count for the Queen's trigger (OQ-ABY-21; the trigger itself is CLOSED, OQ-ABY-14), the wave table values (OQ-ABY-04), whether player 0 may own created units (OQ-ABY-08), the difficulty read (OQ-ABY-17, blocker for the DC rule in step 2), player-0 movement toward the portal (OQ-ABY-18), kill detection for the wardens (OQ-ABY-19), the last-warden site (OQ-ABY-15), and the Queen's death and victory call (OQ-ABY-16).

## SUC-ABY-14 Curse and blessing by tribes (draft; operator idea 2026-12-18; rules 2026-12-19)

- **Primary actor:** A dark-tribe caster (Death or Chaos wizard, AI or human) and the barbarian dark roster.
- **Goal:** A curse that weakens an enemy unit or city. Unit curses are permanent, or a one-turn suppression of stats; city curses last n turns.
- **Status:** Draft. Operator rules 2026-12-19 are recorded (answer 7 and its two additions; `interpretations.md`). Mechanisms are OPEN (S2-5); none is picked here. The veteran and stat forms are blocked by OQ-ABY-03; the transform forms by OQ-ABY-11. The Famine city curse does not need OQ-ABY-03.
- **Linked requirements:** AB-REQ-09. **Rules:** BR-ABY-05, BR-ABY-06.
- **Preconditions:** The caster belongs to a dark tribe (Death or Chaos). The curse's rarity is within the caster's book limit (BR-ABY-06).
- **Spell identity:** OPEN (operator). The curse's name, school and rarity are not given.
- **Eligible targets:** Units and cities (operator 2026-12-19). Unit curses are per unit. City curses are per city.
- **Duration:** Unit curses are permanent (operator 2026-12-19: "All curses are permanent"), except the one-turn stat suppression below (operator 2026-12-19: "other unit curses might be stat buffs are reduced for a single turn"). City curses last n turns (operator 2026-12-19; n OPEN). The 2026-12-19 answers supersede the "All curses are permanent" wording for the one-turn form.
- **Main flow:**
  1. When a dark caster curses a unit, the system stores the target unit and the curse in SLIC arrays (saved). The curse takes one of these forms (mechanism OPEN, S2-5):
     - (a) Permanent: the unit becomes a Death Knight (Death curse) or a Werewolf (Chaos curse). The transform needs OQ-ABY-11.
     - (b) Permanent: the unit loses veteran status, or can never become veteran.
     - (c) One turn: a nearby enemy unit's stats are reduced for the current turn only, so the caster's own nearby units can attack on even terms (operator's example). Timer and effect follow SUC-ABY-11.
  2. When a dark caster curses a city, the system stores the city and the expiry turn, lowers the city's food production (Famine) for n turns, and removes the effect on the expiry turn (as SUC-ABY-11).
  3. A blessing is the mirror rule (operator 2026-12-19): permanent per unit, or global for n turns. A unit shall never be blessed permanently again. Candidate mechanism, KISS: make the unit veteran, which needs no further tracking. Mechanism OPEN (S2-5); not picked here. A non-KISS alternative (a carried item that the unit uses, for example a sword giving +1 attack) is a candidate, not a decision.
- **Alternatives:** A. The target is a city: Famine, as step 2. B. The target dies, is captured, or changes plane: the system drops the curse and clears the stored target reference. For a permanent unit curse this is the only end.
- **Success postcondition:** A unit curse stays on the unit until the unit dies, or until its one-turn form expires. A city curse is gone on its expiry turn. No stored record remains after either.
- **Failure postcondition:** If the curse cannot be stored or applied, no record is kept and the spell fails with one message.
- **Open questions:** the spell identity; the mechanisms for each curse and the blessing, and whether a per-caster timed form survives (S2-5); the n for city curses (operator); OQ-ABY-03 for the veteran and stat forms; OQ-ABY-11 for the transform forms; OQ-ABY-19 for the target-loss detection used by alternative B.

## Heroes (NEW, 2026-12-19, not designed)

- **Operator request (2026-12-19, answer 9):** "we need to add heros, that's a big thing in masters of magic (especially with the magic item buffs we have)."
- **Status:** Not designed. It needs its own use cases before any rule is written. The design recommendation is S2-5.
- **Known links:** carried magic items (SUC-ABY-10, AB-REQ-09) and the blessing and curse rules (SUC-ABY-14).

---

## Open questions (each is a probe, cheapest first)

| ID | Question | Falsifier |
|---|---|---|
| OQ-ABY-01 | Does a size-1 city on food-0 terrain survive, or starve and disappear? | A city placed on a food-0 tile for 10 turns: alive means yes. |
| OQ-ABY-02 | Can the paired-tower rule be limited to one pair, from data? | World generation with one tower per plane still transfers. |
| OQ-ABY-03 | Can SLIC (a) set and clear veteran status, (b) change attack, defense or movement in a way combat reads, (c) keep either through save and reload? Static read of engine source, not a runtime probe (2026-12-19): SLIC global ints and int arrays are serialized (SlicEngine.cpp:380-405 save, 430-443 load; SlicArray.cpp:130-136), and SLIC timers `m_timer[]` are saved (SlicEngine.cpp:404 and 438). So a timer kept in SLIC arrays should survive save and reload. No per-unit timed-effect builtin exists. Engine-side stat modifiers (PR #470) are not saved. (c) for SLIC arrays is therefore unverified at runtime. | Fight with the change on and off; compare outcomes. Reload a mid-effect save and read the timer back. |
| OQ-ABY-04 | What are the pressure step values per stage, and does pressure keep rising while sealed? | Operator decision, then a balance run. |
| OQ-ABY-05 | Which unit is the portal guardian? | Operator decision. |
| OQ-ABY-06 | What breaks the seal? | Operator decision. |
| OQ-ABY-07 | Can SLIC hook a hut entry event and the hut graphic be replaced by the tower art? | A hut entered with a logging hook; the art swapped in a tileset. |
| OQ-ABY-08 | **STATIC 2026-12-19:** `CreateUnit` (`slicfunc.cpp:3294`) dereferences `g_player[owner]->GetGovernmentType()` before its null guard (`:3323`), whereas `CreateUnitFull` (`slicfunc.cpp:8284`) null-checks `if(!g_player[owner] \|\| !g_theWorld \|\| !g_theWorld->GetCell(pos)) return SFN_ERROR_OK;` first. Use `CreateUnitFull` for all player-0 spawns. Runtime behavior NOT TESTED. | `slicfunc.cpp:3294, 8284` |
| OQ-ABY-09 | Can wardens ally with the Death tribe only? | Diplomacy test between a warden player and each tribe. |
| OQ-ABY-10 | **CLOSED 2026-12-18:** no Turn Undead exists. SUC-ABY-08 binds to `SPELL_DISPEL_EVIL` and `SPELL_HOLY_WORD`. | Grep of `spells.csv`, `units.csv`, `*.slc`: no match for turn undead. |
| OQ-ABY-11 | How does a Life unit become a Death Knight by spell? | `CreateUnit` after `KillUnit` on the source unit, same tile. |
| OQ-ABY-12 | **PARTLY ANSWERED 2026-12-18** (string presence only): `ctp2.exe` and `ctp2-dbg.exe` contain `CreateCity`, `CreateUnit`, `KillUnit`, `SetVeteran`, `ModifyUnitStat`, `DamageUnit`, `HealUnit`, `BeginTargetModeEx`. They lack `GetUnitHPMaxMod`, `CityHasUserFlag`, `SetCityUserFlag`, `ClearCityUserFlag`, `SetGlobalRadar`, `GetUnitHP`, `GetUnitMaxHP`, `GetUnitDefense`, `GetUnitOffense`, `IsUnitElite`. Whether a present verb behaves as needed is still open. | Compile a test SLIC against the installed exe and run it. |
| OQ-ABY-13 | Do dungeon payouts ever grant a race or tribe gate advance once those advances are `GoodyHutExcluded`? | Enter 20 dungeon sites on a test map; list every advance granted. |
| OQ-ABY-14 | **CLOSED 2026-12-19 (operator).** The Dark Queen is summoned when the fourth warden dies ("4th warden dies"). She is not on the board from the start ("summoned"). Dark waves start at age 3 ("dark waves happen age 3"). | Closed by operator answers 1-3; the falsifier no longer applies. |
| OQ-ABY-15 | How does SLIC record the location of the last warden defeated, so SUC-ABY-13 step 4 can summon the Dark Queen there? | A kill hook logs the tile of each warden death on a test map. |
| OQ-ABY-16 | **STATIC 2026-12-19:** (a) `KillUnit` event (`GameEventDescription.h:136`) fires on unit death; (b) `GameOver(player, 1)` (`slicfunc.cpp:4244-4265`) calls `g_player[player]->GameOver(GAME_OVER_WON_SCENARIO, -1)`. Both `GameOver(player, 1)` and `MomAbyssWon` flag are wired. Runtime behavior NOT TESTED. | `slicfunc.cpp:4244-4265` |
| OQ-ABY-17 | How does SLIC read the current difficulty, so SUC-ABY-13 can size waves by it? Static read of engine source, not a runtime probe (2026-12-19): no SLIC builtin returns the current difficulty (no match for "difficult" in slicfunc.cpp). SlicEngine.cpp:3068-3072 exposes DifficultyDB records to SLIC, but SLIC cannot get the record index. C++ reads `g_theGameSettings->GetDifficulty()` (GameSettings.h:114). OPEN: needs an engine builtin or a workaround. | A SLIC script run at two difficulty settings returns the same value: no builtin exists. |
| OQ-ABY-18 | Can SLIC move player-0 (barbarian) units toward the portal tile each turn? | Order a player-0 unit to the portal tile on a test map and check its position next turn. |
| OQ-ABY-19 | Can SLIC detect a unit kill, a capture, or a plane change for a unit or city it is tracking (wardens, the Dark Queen, a stored curse target)? | A kill, capture and plane-change hook each log their event on a test map. |
| OQ-ABY-20 | Can wandering Death Knights and Dracoliches be kept from attacking the Death tribe? Operator: "Idk if there is a way to ensure tribe of death is never attacked by such units." Cross-reference OQ-ABY-09. | A wandering Death Knight placed beside a Death tribe city on a test map: does it attack, and on which turn? |
| OQ-ABY-21 | **CLOSED 2026-12-19 (D3, gate lifted):** 4 warden sites (2 Lich + 2 Vampire), placed by SLIC on the Abyss plane at discovery. Wanderers (Death Knight, Dracolich) are raiders and are not counted. | `interpretations.md` 2026-12-19 |

## Implementation trace

Not yet written. The file ontology for this repo is not located, so every step above is marked open for it. The Oracle ledger owns the trace.

## Out of scope in this draft

Forgotten Beast tables, the Citadel objective and the three-civ coalition rule (operator: after the use cases above pass in game). Class, skill and veteran-pick systems from `skirmish-rpg` are a later design.

---

## v8.4.0 Addendum — Requirements, Decisions & System Use Cases (2026-12-26)

### Requirements
- **AB-REQ-20 (Age 3–7 Stacking Escalation):** Starting in Age 3, Abyssal threats emerge on a fixed ladder (`Age 3`: Werewolf + Sirena; `Age 4`: Death Knight; `Age 5`: Vampire Lord; `Age 6`: Lich; `Age 7`: Dark Queen) and **persist/stack** with no forced despawn between ages.
- **AB-REQ-21 (Silver Counter & Guaranteed Vein):** `UNIT_WEREWOLF` takes reduced `1` damage from non-Silver attacks and `+2` bonus damage from attackers whose empire collects Silver (`TERRAIN_BROWN_HILL_GOOD_TWO`, `TERRAIN_BROWN_MOUNTAIN_GOOD_TWO`, `TERRAIN_BROWN_MOUNTAIN_GOOD_FOUR`). Age 3 guarantees at least one Silver vein spawns on an empty Brown Hill / Brown Mountain if no alive civ holds Silver.
- **AB-REQ-22 (Sentient Lord Self-Will):** Player-`0` `UNIT_DEATH_KNIGHT`, `UNIT_VAMPIRE`, and `UNIT_LICH` roll individual allegiance on spawn (`50%` honors Transylvanian Pact, `50%` independent rival); all Lords turn hostile if Death accumulates `>= 2` *Bad Juju* sacrifices. `UNIT_WEREWOLF` (cursed mortal, not undead) always attacks Death freely.
- **AB-REQ-23 (*Dark Omen* Curses & *The Dark Queen's Song*):** Eligible at `Age >= 3`. Active curses tick down on Arcanus (transforming the afflicted unit into a Barbarian `UNIT_WEREWOLF` at `0`), are **silenced** while the unit stands on `TERRAIN_DEAD` (`17`), and may be permanently broken by sacrificing the player's smallest city (`TransferCity` to Player `0`).
- **AB-REQ-24 (*The Mist* Transference & Creeping Blight):** Aligned Death civs cede `max(1, floor(cities * 0.05))` weakest city per Age (`3+`) to Player `0` via `TransferCity`, terraforming the surrounding 8 land tiles to `TERRAIN_DEAD` (`17`). Warns at `<= 3` cities, floors at `1` (where tribute replaces land). `50%` chance spawns a `UNIT_PEASANTS` refugee (`+15` Mana). Breaking the pact spawns a `UNIT_WEREWOLF` retaliation raider. Every Player-`0` court city spreads `5%` Creeping Blight per Age across adjacent non-Dead land until `MomAbyssSealed == 1`.
- **AB-REQ-25 (Asymmetric Dead-Land Sustenance):** `TERRAIN_DEAD` cities yield `+15` Gold for Death with `ADVANCE_DEATH_ADEPT` (or any civ with `MomPlayerHasDeadSupply`), and `-10` Gold upkeep for unsupplied non-Death civs.
- **AB-REQ-26 (Bounded KDE Resource Emergence):** Between-ages geological upheavals (`mom_geology.slc`) follow bounded per-age category caps with jitter (`crystalCap`: Age `1` `0..1`, Age `2` `2..4`, Age `3` `4..6`, Age `4` `2..3`, Age `5+` `1..2`), strictly on `HasGood(loc) < 0` empty Arcanus tiles.

### Key Decisions
- **D-30 (Pure SLIC, No C++ Engine Changes):** Implemented *The Mist* and *Creeping Blight* using verified existing builtins (`TransferCity`, `Terraform`, `PlantSpecificGood`, `HasGood`, `GetPlayerAge`). True upside-down Plane 0 <-> Plane 1 terrain swapping (`MakeLocationEx`) remains deferred to an optional future C++ PR.
- **D-31 (`UNIT_SIRENA` Tail-Append & Sprite Reuse):** `UNIT_SIRENA` (`CantBuild`) is tail-appended to `Units.txt` (record `175`, order preserved) with custom `160x120` 16-bit RGB555 art (`ICON_UNIT_SIRENA.tga`, `SPRITE_SIRENA.tga`) reusing `SPRITE_VAMPIRE` on the map to avoid `newsprite.txt`/`.SPR` churn.
- **D-32 (IP Cleanliness & Folklore Grounding):** Renamed *Barovia Pact* -> *Transylvanian Pact* (traditional Eastern European folklore) and documented third-party inspirations (*LotR*, *GRRM*, *Dragonlance*, *Golarion*, *Domains of Dread*, *Al-Qadim*) with trademark non-affiliation disclaimers in `README.md` and `inspirations.md`.

### System Use Cases (Summary)
- **SUC-ABY-20 (Age 3–7 Escalation):** `BeginTurn` (`mom_abyss_wardens.slc`) spawns each Age's threat once while `MomAbyssSealed == 0`, preserving prior Lords.
- **SUC-ABY-21 (Dark Omen & City-Sacrifice Cure):** `BeginTurn` (`mom_abyss_curses.slc`) ticks or silences active curses; `MomMsgDarkOmenCurse` offers `_CLOSE` (`Endure`) vs `Sacrifice City (Break Curse)`.
- **SUC-ABY-22 (Mist Claim & Creeping Blight):** `BeginTurn` (`mom_death_pact.slc`) transfers weakest border city, blights 8-ring, optionally spawns refugee, displays `MOM_EVENT_MIST.tga` with `_CLOSE` (`Stay in Pact`) vs `Break Pact`, and spreads `5%` blight around all Player-`0` cities per Age until sealed.

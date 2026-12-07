# Spell Effects Specification

## Current delivery limitation — compact summon dispatcher (2026-12-07)

The compact spell dispatcher creates Sprites and War Bears directly. These casts
do not register the created units in the shared summon-upkeep ledger. The R12
ledger requirement remains open until that dispatcher is integrated with a
verified upkeep path. Sprite movement and upkeep require in-game verification.
The compact Path Finding spell branch charges mana and reports success without setting its engine flag, so Forester's 50-point precedence remains an engine contract unverified through this branch's spellbook.

Status: ACTIVE

## Current R144/R145 verification receipt

- The audit matched all 37 originally open spell names to `momjr_csv/spells.csv`, including 28 summon aliases and nine other spells. The archived `ff802b7` dispatcher created Phantom Warriors for Stasis and charged mana without a Recall effect; R144 and R145 replace those two branches.
- The shared `ctp2_generator.py` completed against archived `ff802b7` data and this worktree's CSVs with `CTP2_MOM_QA_STAGE=1`, `CTP2_SKIP_WORKBOOK_EXPORT=1`, and `CTP2_GENERATOR_SCENARIO_DIR` pointing to the staging scenario. Its wider generated output was excluded from the branch. Run `tools/generate_spell_effects.py` after the shared generator to reconcile these two effects.
- To integrate the extension into the shared generator, reuse its Stasis target emitter, remove the premature BeginTurn movement drain, add the pending-to-active `BeginTurnUnit` transition and five early movement and battle vetoes, and add Recall's selected singleton land-unit checks and first owned empty city teleport. Generate matching confirmation and Great Library disclosures for both spells.
- Stasis-only, Recall-only, and combined archived-data stages each matched the six asset-aware baseline scenario-validation failures. Four concern the missing Floating Island and Sprites spell-only records, one concerns Chivalry's missing Trade prerequisite, and one concerns missing summon-price policy fields. Each stage passed the spell gate with 214 unique IDs.
- The combined stage's MoM audit reported 62 PASS, 2 FAIL, and 3 WARN, matching baseline. The failures concern the two missing units and the GU109/GU110 sprite headers. The SLIC lint also matched baseline with one failure for non-ASCII bytes in `mom_magic.slc`.
- The pinned Debug-SDL candidate with SHA-256 `9E626E91F93D8B27949CC6250F0A2A12DD599C383BBEF637D4C68C4EA3C5AFCE` parsed both confirmation boxes, Stasis's target and result handlers, its turn and five movement/battle handlers, and Recall's result handlers at 800x600. Both the untouched baseline and combined scenario stopped before turn 1 on the existing `GaiaController.cpp:110` assertion `sm_towerEndgameIndex >= 0`. Gameplay and save/reload acceptance remain open.
- `build_mod_zip.py` passed archive readback and produced 685 members and 4,915,258 bytes.

R145 bounded implementation: Word of Recall returns a selected caster-owned, single-unit land army to the owner's first city as a proxy for the unmodeled summoning circle. The origin and destination must be distinct land tiles; the destination must be unoccupied. A transported unit, transport-capable unit, missing selection, missing city, or invalid target costs no mana. A valid cast costs the policy-scaled spell price once, currently 10 mana, and has no upkeep. This is an immediate overland effect with no persistent state or combat effect. Confirmation and Great Library must disclose the first-city proxy and restrictions. Runtime acceptance remains open.
R144 bounded implementation: Stasis targets one tile and marks each unmarked unit regardless of owner. A successful cast charges the policy-scaled cost once, currently 37 mana; empty or already-marked tiles charge nothing. At each unit's next BeginTurnUnit post-event, pending marks become active and active marks from the prior owner turn expire. Normal movement orders, transport boarding, and direct battles initiated by an army containing an active unit are blocked for that owner turn. Mixed armies are blocked while grouped; forced movement and transport passengers are outside this proxy, and bombardment remains possible. No upkeep applies. Pending and active flags are runtime-only and vanish on reload. The source's repeated resistance checks and Disenchant True support are absent. Confirmation and Great Library disclose these limits. The Stasis generator extension was run twice on archived ff802b7 data with identical output, and static checks verified the cast, charge, and event guards. Runtime acceptance remains open. The installed candidate engine must provide writable unit flags; runtime-verified engine 69993ef27 does not.
Disposition: 35 spell behavior elements remain open. R141 implements Wind Mastery as a saved net transport movement allowance effect with 5-mana upkeep and unpaid expiry; CTP2 uses positive cargo capacity as the transport proxy and does not alter tactical combat movement. Live movement, competing-caster, upkeep, expiry, and reload checks remain open. R140 implements Planar Seal as a saved, 5-mana-upkeep global block on Planar Travel Step; because CTP2 has one overland map and no separate plane boundary, all Step teleports are blocked while active, including the caster's. Haste and Host remain unaffected; live cast, scope, upkeep, expiry, and reload checks remain open. R139 implements Aura of Majesty as a bounded AI-regard proxy using native `ChangeGlobalRegard` events; scenario-regard decay and the absence of treaty/displayed-attitude effects are disclosed, and live diplomacy checks remain open. R138 implements Nature Awareness through persistent owner state and CTP2 Global Radar, with one-map and visibility limitations disclosed; live behavior remains open. R137 implements Charm of Life as a save-persistent owner-wide +25% unit-level HP proxy (minimum +1, rounded up), with immediate and future-unit application, upkeep, and unpaid expiry; CTP2 does not reproduce the source per-figure calculation. R136 confirms Holy Arms' owner state persists through save/reload. R134 implements a bounded Holy Arms effect. R131 implements a bounded Wall of Fire city-tile melee proxy using city-typed runtime user flags; source-boundary fidelity and live checks remain open. R129 implements a bounded Cloak of Fear melee-suppression proxy; CTP2 has no imported MoM base-resistance stat or source figure count, and live behavior remains open. R128 implements a bounded Immolation melee-triggered fire-damage proxy; Fire Resistance is not modeled. R123 implements bounded Invisibility attack-strength effects; R125 implements bounded Wraith Form movement/direct-attack immunity; R122 implements bounded True Sight detection. No game was launched.

R139 implements Aura of Majesty as a bounded AI-regard proxy. The existing CTP2 `ChangeGlobalRegard` SLIC function logs a regard event for each rival player's diplomat, matching the source spell's +10 initial and +1 per paid owner turn. CTP2 applies its normal scenario-regard decay to these events and does not expose the source's continuous diplomacy score or make the event equivalent to a treaty or forced attitude. Paid upkeep stops future +1 events when the enchantment expires; earlier events are not explicitly reversed.

R140 implements the Planar Seal facet. CTP2 has one overland map, while this mod's Planar Travel Step proxies plane crossing with a single-map stack teleport. Planar Seal blocks that Step action for every player while active, charges its scaled cast cost and 5-mana upkeep, persists owner state, and expires unpaid. The proxy blocks all Step teleports because no separate plane boundary exists; Haste and Host variants remain available.

R141 implements Wind Mastery as a bounded transport movement effect. ReMoM adds +50% movement allowance to the caster's transports and -50% to rivals' transports, with each active caster contributing +1 or -1 and opposite effects canceling. CTP2 maps transports to units with positive cargo capacity and applies the net modifier to overland maximum movement allowance only; tactical combat movement remains outside this hook. The active owner array is save-persistent, costs the source 5 mana per owner turn, and expires unpaid. Confirmation and Great Library text must state the transport mapping, stacking, upkeep, expiry, reload behavior, and combat limitation.

## Intent

Every cast offered in the five-sphere spellbook must either produce its stated mechanical effect or a documented, observable proxy that preserves the spell's role. A cast must not report success when it only charges mana or routes to an unrelated summon.

## Requirements

- When a spell is not in the five-sphere spellbook, the dispatcher must not execute its effect.
- When a cast target, caster, or required unit is invalid, the cast must not spend mana or report success.
- When a cast succeeds, it must charge the displayed cost exactly once and report the effect that actually occurred.
- When a proxy differs from the source spell, the confirm text and Great Library article must identify the difference.
- When a summon branch creates a differently named unit record, the Great Library article must name both the requested summon and the created unit record.
- When a source spell row's description redirects to another spell or unit ability, `spells.csv` must describe the actual included spell effect from the canonical source record; an unavailable implementation remains separately labeled as unavailable and no-cost in the generated Great Library article.
- When a summon proxy is known to lose a source role or effect, the Great Library article must state that missing behavior.
- When the Sprites spell succeeds, it must create a distinct `UNIT_SPRITES` Air unit with Forester rather than a Guardian Spirit; generated cast and Great Library text must disclose that the four source figures and repeated ranged attacks are not mechanically reproduced, plus temporary Air Elemental art.
- Unit enchantments must target the selected friendly unit; global enchantments must persist only for the documented lifetime; summons must register their upkeep exactly once.
- When a spellbook summon is cast, `MomCastSpell` must stage its unit and cost; the button arm must resolve the unit rung and call `MomSpawnSphereUnit` sequentially, outside `MomCastSpell`, to respect SLIC call-depth limits.
- When the shared spawn helper cannot create and ledger a repeatable summon, the cast must spend no mana and report no success.
- When a summon is created and its upkeep slot is recorded, the spellbook cast must charge its shipped cost exactly once and report success.
- A fall-through branch must never create Guardian Spirit or any other unit as a generic success response.
- When an included spell has no implemented effect branch, the dispatcher must report that the spell is unavailable and spend no mana until an explicit effect is implemented or the spell is removed from the book.
- When a spell branch fails closed, its Great Library "In this mod" text must say it is unavailable and costs no mana.
- When a spell branch has both a success path and a guarded failure path, its Great Library "In this mod" text MUST summarize the successful effect; a failure message MUST NOT override that summary.
- Runtime-only unit flags must be identified as lost on save/reload wherever they carry an enchantment effect.
- When Charm of Life is cast, it MUST activate one persistent owner-wide effect, add at least 1 HP and otherwise `ceil(base_max_hp / 4)` maximum HP to each owned unit, and heal the unit by the amount added; `base_max_hp` excludes the current HP-max modifier.
- While Charm of Life is active, each owner BeginTurn MUST reconcile every owned unit to exactly the required HP-max bonus without stacking duplicate bonuses.
- When a unit is created for an owner with active Charm of Life, the CreateUnit post-event MUST apply exactly the required HP-max bonus and heal by the amount added before the unit enters play.
- Charm of Life confirmation and Great Library text MUST disclose that the CTP2 unit-level HP proxy does not reproduce the source's per-figure calculation.
- Charm of Life upkeep MUST charge its shipped 10 mana once per owner turn; if unpaid, it MUST clear the global effect, remove the Charm HP bonus from all owned units, clamp current HP to the resulting maximum, and report expiry.
- The Charm owner-active state and each unit's HP-max modifier MUST survive save/reload; the cast MUST fail without spending mana when the owner cannot pay the scaled cast cost or the effect is already active.
- The MoM SLIC surface MUST expose the current HP-max modifier so Charm can distinguish its existing bonus from the unit's base maximum; no other MoM effect may mutate stat 2 while this ownership contract is in force.
- When Nature Awareness is cast by an eligible owner with sufficient mana, it MUST charge the generated cast cost once, persist one owner-active state, enable the CTP2 global-radar behavior, and report success; recasting while active MUST spend no mana.
- While Nature Awareness is active, each owner BeginTurn MUST charge its source upkeep of 7 mana; if unpaid, it MUST clear the owner-active state, disable Nature Awareness radar without disabling an owned Global Radar wonder, and report expiry.
- Nature Awareness MUST permanently mark every CTP2 overland tile explored; expiration MUST stop current global visibility but MUST NOT erase exploration already recorded.
- While Nature Awareness is active, enemy cities and eligible standard-vision units MUST remain visible at every position; armies hidden from Global Radar and units outside the engine's standard-vision class MUST remain hidden.
- Nature Awareness's active owner state MUST survive save/reload; the native global-radar flag MUST be restored from that state before the owner's next turn begins.
- Nature Awareness confirmation and Great Library text MUST disclose the 7-mana upkeep, unpaid expiry, permanent map exploration, CTP2's single-map limit (the source reveals both Arcanus and Myrror), and the engine's Global-Radar unit-visibility limits.
- When Aura of Majesty is cast with sufficient mana and is not already active, it MUST charge its scaled cast cost once, persist one active owner state, and apply a +10 regard event to every rival diplomacy agent; a recast while active MUST spend no mana.
- On each active owner's turn, Aura of Majesty MUST charge 5 mana and apply +1 regard to each rival diplomacy agent; if unpaid, it MUST clear the active state and stop future regard events.
- Aura of Majesty's active owner state MUST survive save/reload. Expiry MUST NOT reverse previously logged regard events.
- Aura of Majesty text MUST disclose that the CTP2 proxy changes rival AI regard, follows native scenario-regard decay, and does not force treaty or attitude changes; it MUST also disclose the 5-mana upkeep and that earlier events are not reversed on unpaid expiry.
- When Planar Seal is cast with sufficient mana and is not already active, it MUST charge its scaled cast cost once and persist one active owner state; a recast while active MUST spend no mana.
- While any Planar Seal owner state is active, every player's Planar Travel Step MUST be blocked before mana is charged; Planar Travel Haste and Host MUST remain unaffected.
- Each active Planar Seal owner MUST pay 5 mana on that owner's turn; if unpaid, its active state MUST clear and Step MUST become available when no other Planar Seal remains active.
- Planar Seal owner state MUST survive save/reload. Confirmation and Great Library text MUST disclose that the single-map proxy blocks all Planar Travel Step teleports, including the caster's, because CTP2 does not represent a separate plane boundary.
- When Wind Mastery is cast with sufficient mana and is not already active for its owner, it MUST charge its scaled cast cost once and persist that owner's active state; recasting MUST spend no mana.
- On movement allowance calculation, each active Wind Mastery owner MUST contribute +1 to that owner's eligible transport units and -1 to every rival's eligible transport units; positive net applies +50%, negative net applies -50%, and zero leaves the allowance unchanged.
- Wind Mastery eligibility MUST use positive CTP2 cargo capacity as the transport proxy. It MUST affect overland maximum movement allowance only; tactical combat movement remains unchanged.
- Each active Wind Mastery owner MUST pay 5 mana at owner BeginTurn; unpaid expiry MUST clear the state and stop its movement contribution. The owner state MUST survive save/reload.
- Wind Mastery confirmation and Great Library text MUST disclose the CTP2 transport proxy, competing-caster stacking, +50%/-50% rule, 5-mana upkeep, unpaid expiry, save/reload persistence, and lack of tactical-combat movement effect.
- Given an active Nature Awareness owner and a standard-vision enemy unit that moves after cast, when CTP2 recalculates visibility, then the unit MUST remain visible regardless of its map position.
- Given an active Nature Awareness owner and an army hidden from Global Radar, when visibility is recalculated, then the army MUST remain hidden.
- Given an active Nature Awareness owner whose upkeep is unpaid, when owner BeginTurn resolves, then the global-radar effect MUST expire while all previously explored tiles remain explored.
- When Nature's Cures is cast, it must target a clicked tile and fully heal wounded units there unless their source record marks them as `death_realm`; it applies to both owners because the source spell says “all units.”
- When Nature's Cures finds no wounded eligible units, it must spend no mana and report that no unit was healed.
- When Nature's Cures source classification changes, its confirmation and Great Library text must continue to describe the exact eligibility rule and both-owner scope.
- When Disenchant True is cast, it must target a clicked tile, clear only supported runtime unit-enchantment flags from rival units on that tile, and spend mana only if at least one flag was present and cleared.
- The Disenchant True confirmation and Great Library text must disclose that building/global enchantments and persistent Heroism/Endurance mutations are outside this proxy.
- When Resist Magic is cast on a valid selected friendly unit, its flag MUST add 5 percentage points to an existing positive resistance threshold against unit-targeted harmful spells that use the mod resistance resolver; the resolver MUST retain its 95% cap.
- When Magic Immunity is cast on a valid selected friendly unit, its runtime flag MUST set the resistance threshold to 95% for harmful unit-targeted spells that use the mod resistance resolver; the resolver MUST still roll and leave a 5% chance to land.
- When Magic Immunity is active, effects that do not use the mod resistance resolver MUST NOT be claimed as blocked; the confirmation and Great Library text MUST disclose this boundary and save/reload loss.
- When an enemy melee attack resolves against a unit with Cloak of Fear, the attacker MUST make one Death-affinity resistance roll; failure suppresses that CTP2 melee attack and success allows it. Ranged attacks MUST NOT invoke this rule. The cast text and Great Library MUST disclose that CTP2 rolls once per unit attack instead of once per source-game figure, uses the mod's Death-affinity tiers because CTP2 has no imported MoM base-resistance stat, and loses the runtime flag on save/reload.
- When Wall of Fire is cast, it MUST mark the player's capital city with runtime user flag 8, charge the shipped 10-mana cost once, and charge 2 mana per marked city at owner BeginTurn; an unpaid marker MUST clear and report expiry. Casting again on the marked city MUST spend no mana.
- The engine SLIC surface MUST provide city-typed user-flag read, set, and clear operations that validate flags in the existing 1–32 range and do not mutate unit vision or movement.
- When an enemy land unit makes its first direct melee attack against a unit defending a city marked by Wall of Fire, the attacker MUST take `5 / attacker armor` direct HP damage before its ordinary attack; the ordinary attack MUST be skipped if this damage kills the attacker. Air units and ranged attacks MUST be unaffected.
- Wall of Fire's confirmation and Great Library text MUST disclose that CTP2's one-tile city combat replaces the source 4×4 town-proper boundary, this proxy triggers on the first direct melee attack rather than each attempted move, ordinary armor/direct HP replaces Immolation Damage, flying/teleport distinctions are not fully represented, and the city flag is lost on save/reload.
- When Stasis targets a tile, it MUST apply the bounded R144 movement-order proxy, spending no mana when no unit is newly marked and creating no substitute summon.
- When Path Finding is active on a walking unit, overland movement checks and deduction MUST charge 50 movement points for each entered tile, regardless of terrain or road improvement; the enchantment MUST NOT grant movement types or water access.
- When Spell Lock is active on a rival unit targeted by the mod's Disenchant True callback, the callback MUST clear Spell Lock itself while preserving every other supported runtime enchantment flag on that unit; mana is charged only for flags actually cleared. Spell Lock MUST NOT claim protection from Banish or dispel mechanisms outside this callback.
- When Water Walking is active on a friendly land/mountain unit, movement checks and deduction MUST allow water tiles at 100 movement points per tile without changing the unit database movement mask; Path Finding's 50-point tile cost takes precedence when both are active. The spell MUST charge 1 mana per owned flagged unit at the start of that owner's turn, clear the flag when upkeep cannot be paid, and disclose runtime-only loss.
- When Flight is active on a friendly land-domain unit, movement checks and deduction MUST use Air movement at 100 points per non-space tile, maximum movement MUST be at least 300, and scouting range MUST rise from 1 to 2; stored database movement values remain unchanged. The spell MUST charge 3 mana per owned flagged unit at owner BeginTurn, clear/revert the effect when upkeep cannot be paid, and disclose runtime-only loss.
- When Wind Walking is active on an eligible friendly land/mountain unit, every member of its current overland army MUST be able to enter Air-accessible terrain and MUST receive 600 movement points per owner turn, spending 100 per entered tile; the army MUST NOT gain Space access. The movement grant MUST be confined to overland travel, and combat movement MUST continue to use each unit's database record. The spell MUST charge 10 mana per owned flagged carrier at owner BeginTurn, clear/revert the stack effect when upkeep cannot be paid or Disenchant True removes the carrier flag, and disclose runtime-only loss. Joining or splitting an army MUST derive the benefit from whether that current army contains a flagged carrier.
- Path Finding is a runtime-only user flag and MUST be disclosed as lost on save/reload. Disenchant True MUST clear it through the supported unit-flag path.
- When a unit source row carries `unit_traits=missile_immune`, generated `mod_UnitRangedAttack` MUST return zero when that unit is the defender; other defenders MUST retain the existing ranged-attack calculation.
- When the Floating Island spell is cast, it MUST create a dedicated `UNIT_FLOATING_ISLAND` record with Air movement, 200 movement points, no combat attack/defense, `MaxCargo 8`, and `CanCarry` for small, medium, and large land units; it MUST NOT repurpose the regular Airship record. The unit MUST be spell-only and its cast MUST retain the shared summon upkeep ledger.
- The Floating Island Great Library and confirmation text MUST state that its gameplay record is the dedicated noncombat transport; until dedicated unit art exists, its Airship art reuse MUST be disclosed.
- The Skeletons spell article MUST disclose that the implemented proxy suppresses all CTP2 ranged attacks.
- The Skeletons spell article MUST disclose that its source attack bonus and Poison, Illusions, Cold, and Death immunities remain unimplemented.
- When a spell branch stages `MomCastSummonType` and its button arm calls `MomSpawnSphereUnit`, the Great Library summary MUST describe the staged summon even when the branch also contains a guarded unavailable message.
- When a current overland army contains a unit record with `Forester`, every eligible member MUST pay exactly 100 movement points when entering a forest; the trait MUST NOT grant forest movement access, affect other terrain costs, or change combat movement. Path Finding's 50-point tile cost MUST take precedence.
- The War Bears unit source row MUST declare `unit_traits=forester`, and the generator MUST emit its persistent `Forester` unit-record field; movement behavior MUST derive from current army membership, not a runtime-only user flag.
- The War Bears spell confirmation and Great Library article MUST describe the implemented Forester stack movement and MUST NOT say that the effect is missing.
- When True Sight is cast on a valid selected friendly unit, its runtime flag MUST add the `Stealth` visibility class to that observer's `CanSee` mask while preserving normal vision range and all other visibility rules.
- When Wraith Form is cast on a selected friendly unit, its runtime flag MUST make every otherwise-enterable overland tile cost 50 movement points for walking units, without granting new movement types or changing combat movement; Flight/Wind Walking keep their domain movement cost, and Path Finding's 50-point cost remains equivalent. While active, the flag MUST suppress direct CTP2 melee and ranged unit attacks against the enchanted unit. The spell MUST charge 3 mana per owned flagged unit at owner BeginTurn, clear the flag when upkeep cannot be paid, and disclose runtime-only loss.
- Wraith Form's generated confirmation and Great Library text MUST disclose that direct CTP2 melee/ranged immunity is the mod's Weapon Immunity mapping and that protections from Walking-only spells remain unsupported.
- When True Sight is removed or its upkeep cannot be paid, the observer MUST stop contributing stealth detection; another friendly observer that can see the target MUST retain its visibility.
- True Sight MUST cost the source's 100 overland mana on a valid cast, charge 2 mana per owned flagged unit at owner BeginTurn, clear and report an unpaid flag, be removable by Disenchant True, and be disclosed as runtime-only.
- True Sight's confirmation and Great Library text MUST disclose that this implementation detects CTP2 `VisionClass: Stealth` units but does not grant Illusion Damage immunity or ranged access through Wall of Darkness.
- Given an active True Sight unit and a stealth-class enemy inside normal vision range, when vision is recalculated, then the enemy MUST become visible to that owner.
- Given an active True Sight unit and a stealth-class enemy outside normal vision range, when vision is recalculated, then the enemy MUST remain hidden.
- Given two friendly observers where only one has True Sight, when that flag is cleared, then only visibility supported by the other observer or ordinary `CanSee` rules MUST remain after the normal temporary-visibility window.
- When Invisibility is cast on a valid selected friendly unit, it MUST set runtime flag 1, charge the shipped spell cost once, charge 10 mana per owned flagged unit at owner BeginTurn, expire and report the flag when unpaid, be removable by Disenchant True, and disclose loss on save/reload.
- When an attacker without the mod's True Sight flag attacks an Invisibility-enchanted defender, the melee and ranged attack hooks MUST reduce positive attack strength by one point, bounded at zero; True Sight MUST cancel that penalty.
- The Invisibility spell and Great Library text MUST disclose that the one-point attack penalty is implemented, while the source's adjacency-based ranged immunity is not represented because CTP2 battles have no tactical unit squares; the enchantment MUST NOT claim overland concealment.
- Given a positive attack value against an Invisibility-enchanted defender, when the attacker lacks True Sight, then the generated melee and ranged hooks MUST each return one point less.
- Given a one-point attack value against an Invisibility-enchanted defender, when the attacker lacks True Sight, then the generated hook MUST return zero rather than a negative attack value.
- Given an attacker with True Sight against an Invisibility-enchanted defender, when either combat hook runs, then the defender's Invisibility MUST NOT reduce attack strength.

## Completed bounded implementation: True Sight

True Sight uses runtime unit flag 20 to add `CanSee: Stealth` to the enchanted observer while retaining its ordinary vision range and all other visibility rules. Setting/clearing the flag recalculates vision; `UndoVision` checks other friendly observers before removing visibility. The source cost and 2-mana owner-turn upkeep are retained through the existing spell cost scaling and enchantment ledger. Disenchant True can clear the flag. Runtime flags are not archived, so the effect is lost on save/reload. The confirmation and Great Library text disclose that Illusion Damage immunity and ranged access through Wall of Darkness are not implemented. The full Debug-SDL Win32 build passed; staged `mom-build` passed 83-row CTPEd QA with zero mismatches, scenario validation with the same three baseline surface findings, and `mom_audit.py` reported 64 PASS / 0 FAIL / 3 WARN. `gate_spells.py` passed 214 unique IDs and the 54-sheet workbook refreshed. Static source/output checks passed. Live casting, range, observer retention, upkeep, dispel, visibility timing, and save/reload remain for the operator.

## Bounded implementation contract: Invisibility

The classic manual defines Invisibility as a one-step reduction to opponents' chance to hit and immunity to ranged attacks unless the attacker is adjacent. CTP2 combat has no tactical unit squares, so the adjacent-attacker exception cannot be evaluated. The bounded mapping is one attack point less for melee and ranged attacks against the enchanted unit, floored at zero; the mod's True Sight flag bypasses that penalty. Do not apply the engine's `IsCloaked` behavior: it hides units on the overland map and causes a separate battle-entry behavior. Invisibility remains runtime-only, costs its source upkeep, is removable by Disenchant True, and must disclose that ranged immunity and overland concealment are not implemented.

## Completed bounded implementation: Forester

The authoritative `unit.cdb` schema declares the persistent `Forester` flag; generated `UnitRecord` parses it, and `ArmyData` derives the trait from current members. Movement eligibility and deduction apply exactly 100 movement points for non-space members entering forest when their current army contains a Forester; Path Finding retains its 50-point precedence. The full Debug-SDL Win32 solution built with 0 errors, and the staged MoM build, scenario gates, audit, spell-ID gate, workbook export, and tagged/untagged source-output checks passed. The effect does not change terrain access, roads, non-forest cost, movement allowance, or combat. Live mixed-stack verification remains under Sweep B.

## Completed bounded implementation: Water Walking

Water Walking sets runtime flag 17 on the selected friendly land-domain unit. The engine adds both deep and shallow water movement access at runtime, charges 100 movement points for water entry, and leaves database movement masks unchanged. Path Finding takes cost precedence at 50 points when both flags are active. Mixed armies still require every member to enter the destination. At owner BeginTurn, each flagged unit costs one mana; if the pool cannot pay, the flag is cleared and expiry is reported. Generated spell and Great Library text disclose target class, water scope, cost, upkeep, and save/reload loss. The engine Debug-SDL build and staged MoM generation/validation passed; live casting, movement, mixed-stack, upkeep, and save/reload checks remain for the user.

## Completed bounded implementation: Flight

Flight is a unit enchantment with a source-owned 3-mana per-unit upkeep. It changes a selected land-domain unit's effective movement class to Air, ensures at least 3 moves, and increases vision from 1 to 2. These effects use runtime user flag 18 without mutating the unit DB record. Every army member passes its own effective movement test. Unpaid upkeep removes the flag and restores ordinary movement and vision behavior; save/reload also removes the effect. The visible cast confirmation and Great Library text name all effects, upkeep, and runtime lifetime. Engine build and generated-source validation passed; live casting, movement, upkeep, vision, mixed-stack, and save/reload checks remain for the user.

## Completed source implementation: Wind Walking

Wind Walking uses runtime flag 19 on one eligible land/mountain carrier. The current army derives Air access and exactly 600 movement points for every non-Space member, with 100 points charged per overland tile; database movement types remain unchanged. Membership changes update the allowance, and removal or loss of the last carrier removes the benefit from the remaining stack. The engine's Debug-SDL Win32 build passed. The staged MoM build, scenario validators, MoM audit (64 PASS / 0 FAIL / 3 unchanged baseline WARN), 214-spell gate, and workbook refresh passed. Generated cast, expiry, confirmation, and Great Library text describe stack scope, movement, upkeep, lack of Space/combat effect, and reload loss. Live movement, joining/splitting, combat, upkeep, dispel, and reload checks remain open under Sweep B.

## Completed bounded implementation: Spell Lock

Spell Lock sets runtime flag 16 on the selected friendly unit. The mod's Disenchant True callback removes Spell Lock itself but preserves the other supported runtime enchantment flags on that unit; it charges mana only when it actually removes one or more flags. This protection does not cover Banish or dispel paths outside that callback, and the runtime flag is lost on reload. Static build and generated-output checks passed; live behavior remains for the user.

## Completed source implementation: Path Finding

The source contract states that a walking unit spends one-half movement point per campaign tile. Map this to 50 CTP2 movement points on every entered tile, ignoring terrain and improvement cost while the runtime flag is active. Keep the unit's existing movement masks unchanged, so the enchantment does not grant Sea, ShallowWater, or Air access. The engine's move-availability check and move deduction must use the same 50-point rule; attack/special-action costs must remain unchanged. Use free unit user flag 15, clearable by the existing Disenchant True path and lost on save/reload. Flag 15 now drives matching engine movement checks and deduction; it remains clearable through Disenchant True and is disclosed as runtime-only. The Gaia Debug-SDL build and staged MoM source/output checks passed. Live terrain and mixed-army behavior remain for the user.

## Completed bounded implementation: Resist Magic

When Resist Magic is cast on a selected friendly unit, it sets a dedicated runtime-only flag. The generated unit-targeted resistance resolver adds 5 percentage points to that unit's positive resistance threshold before applying the existing 95% cap. The flag affects only harmful unit-targeted spells that already use this resolver; it does not create resistance for effects with no resistance check. The confirmation and Great Library text name this exact scope. The flag is lost on save/reload, like the other unit enchantment flags. Static build and generated branch checks pass; live verification remains for the user.

## Completed bounded implementation: Drain Power

When Drain Power has a rival sphere city in the existing mage range, it spends its shipped cost once, selects 50–150 mana, caps the drain at the target's nonnegative pool, and reports the actual amount removed. If no eligible target exists, it reports the range failure and spends no mana. The Great Library and confirmation text describe this behavior. Generated SLIC and Great Library output were inspected after a full generator run; live-game validation remains open.

## Supported effect mechanisms

The generator may use the current verified SLIC surfaces: `CreateUnit`, `KillUnit`, `Terraform`, `CreateBuilding`, `AddGold`, `ModifyUnitStat`, unit user flags, the three combat modifier hooks, `AddMovement`, `SetVeteran`, `HealUnit`, `GetUnitHP`, `GetUnitMaxHP`, `BeginTargetMode` with a click callback at `location[0]`, and the custom summon upkeep ledger. A mechanic requiring an unavailable engine hook must use a clearly described role-preserving proxy; it must not silently claim the original mechanic.

## Partial source implementation: Skeletons ranged-attack immunity

The source row marks Skeletons with `missile_immune`. The generated `mod_UnitRangedAttack` hook returns zero when a tagged unit is defending, using the engine's verified `UnitData::GetRanged` hook. CTP2 exposes a single ranged-attack value at this hook, so the mod suppresses all ranged attacks rather than distinguishing missile from magical ranged attacks. The spell article discloses this broader proxy and the remaining unimplemented Skeletons source abilities. This partial behavior does not close Skeletons' summon-fidelity element; the attack bonus and Poison, Illusions, Cold, and Death immunities remain open.

- Given a Skeletons defender and any ranged attacker, when `UnitData::GetRanged` evaluates the defender, then the generated hook returns zero.
- Given an untagged defender, when `UnitData::GetRanged` evaluates the defender, then the existing ranged value and enchantment modifiers remain in effect.

## Source-backed unit eligibility

`units.csv` owns an optional semicolon-separated `unit_traits` field. The `death_realm` trait marks the 11 active Death creature records listed by the MoM faction roster; Rjak and Malleus remain untagged because their source descriptions identify them as faction leaders/masters. This avoids treating the unit's sphere alone as a realm test. Nature's Cures uses this trait to exclude Death creatures while healing all other units on the clicked tile, regardless of owner. The original spellbook says it completely heals all units on the target square except creatures of Death: [Master of Magic Spellbook, Nature's Cures](https://www.bestoldgames.net/download/games/master-of-magic/master-of-magic-misc.pdf). The original manual classifies undead as creatures of Death ([official manual, summoned creatures and Creates Undead](https://ftp.matrixgames.com/pub/MasterOfMagicClassic/manual.pdf#page=77)); this CTP2 implementation cannot detect when an ordinary base unit is dynamically raised or transformed as undead, and the generated text discloses that limitation.

The source trait is a curated base-roster classification, not an engine-detected condition. Any new unit must receive an explicit trait disposition before it can be considered covered by Nature's Cures. The current CTP2 unit record does not expose a dynamic undead state for units raised or transformed during play, so those units may be healed; confirmation and Great Library text must disclose this limit rather than claim full source-game equivalence. The generated callback excludes exactly the 11 tagged IDs, heals wounded eligible units on the selected tile without an ownership filter, and charges 10 mana only after at least one successful heal. Static cases cover mixed-owner stacks, all-Death stacks, and full-health eligible stacks; engine parsing and live behavior remain unverified.

## Completed bounded implementation: Wraith Form

The generated unit-enchantment path casts runtime flag 3 on the selected friendly unit, charges 3 mana per owned flagged unit at owner BeginTurn, clears the flag when unpaid, and supports removal through Disenchant True. Walking units pay 50 movement points for every otherwise-enterable overland tile; the effect does not grant movement masks or apply to combat movement. Flight/Wind Walking retain their 100-point domain cost; Path Finding is equivalent at 50. The engine combat hooks return zero melee and ranged attack strength against an enchanted defender, and CTP2 combat skips the direct attack resolution for an active Wraith Form defender. This maps CTP2 direct attack channels to the source Weapon Immunity role. Protections from Walking-only spells remain unsupported because the CTP2 source path does not expose a matching class of spell targets; the confirmation and Great Library summary disclose this limit and save/reload loss. Source/output checks and the full staged build passed; engine compilation could not start because the installed Visual Studio lacks `Microsoft.Cpp.Default.props`. No game was launched; live movement, combat, upkeep, dispel, and reload checks remain open.

## Completed bounded implementation: Invisibility

The source row now describes the Chaos unit enchantment, not the unrelated unit ability. The generated callback marks the selected friendly unit with runtime flag 1, charges the source upkeep of 10 mana per owned flagged unit at owner BeginTurn, clears unpaid flags, and supports removal through Disenchant True. In the engine combat hooks, a positive melee or ranged attack strength is reduced by one, floored at zero, unless the attacker has True Sight flag 20. This is a bounded proxy: attack strength is not the classic hit-probability percentage, the CTP2 combat hooks do not expose the classic adjacency condition for ranged immunity, and the existing overland cloaking flag has incompatible visibility/combat behavior. Confirmation and Great Library text disclose those differences and save/reload loss. Source/output checks, three attack permutations, spell gate, staged build, scenario validators, audit, and workbook refresh passed; live combat, upkeep, expiry, dispel, and reload checks remain open.
## Active contract: Immolation

The ReMoM combat source applies strength-four Fireball damage to the opposing
unit whenever the enchanted unit engages in melee, independently of the
ordinary melee hit, and skips the damage when that opponent has Magic
Immunity. The CTP2 adaptation stores Immolation in runtime user flag 4,
charges the shipped upkeep of 2 mana per owner turn, and applies `4 / target
armor` direct figure HP damage on each melee engagement. It applies in normal
attacks and new-combat counterattacks. The opponent's Magic Immunity flag 23
suppresses the extra damage. This is a bounded proxy: CTP2's tactical combat
path has no verified Fireball damage-type/resistance resolver, so the
adaptation preserves strength, timing, and Magic Immunity while using ordinary
armor and direct HP damage. The flag is runtime-only and is lost on save/reload;
Disenchant True can remove it.

Acceptance: Immolation deals extra damage on a melee hit and miss; a
Magic-Immune opponent takes no extra damage; ranged attacks do not trigger the
effect; ordinary melee damage remains unchanged; upkeep, expiry, dispel, and
reload behavior match the disclosed text. Live confirmation remains with the
player.

## Completed bounded implementation: Cloak of Fear (R129)

Cloak of Fear uses runtime flag 6 and the shipped 1-mana upkeep. At each CTP2
direct melee attack against a flagged defender, a dedicated combat callback
rolls the existing Death-affinity resistance model once for the attacker. A
resisted attacker proceeds normally; otherwise that one melee attack is
suppressed. Ranged combat does not call the fear hook. This is a bounded
aggregate proxy: ReMoM checks each figure against the unit's base resistance,
but the MoM base-resistance stat and figure count are not represented in the
CTP2 unit schema, so the mod uses its documented Death-affinity tiers and one
roll per CTP2 unit attack. The flag is runtime-only; Disenchant True clears it.

The selected friendly unit receives flag 6, which is separate from Black
Channels flag 5. The generated cast charges the shipped cost once; the callback
returns unchanged for unflagged defenders; a flagged defender invokes exactly
one resistance roll per direct melee attack; success preserves the attack and
failure suppresses it. Ranged handlers do not call the callback. Generated
cast/upkeep/expiry/Disenchant text and Great Library output state the proxy and
runtime save/reload loss. `mom-build`, spell-ID, upkeep, scenario, audit,
workbook, generated-output, and modified-object compile checks passed. No full
executable was produced because the build stops on 13 existing ANet Unix
context-argument errors in `dpio.c`. Live combat, upkeep, dispel, and reload
remain for the operator.

## Implemented bounded contract: Wall of Fire (R131)

The source uses a 4×4 town-proper battlefield boundary: during melee target
selection, ground attackers outside the wall cannot attack targets inside it,
and the spell separately describes a strength-five Immolation Damage strike
when ground units attempt entry. CTP2 has one strategic city tile and no
matching town-proper coordinates. The implemented proxy marks the capital city
with runtime user flag 8, charges the source 10-mana cast cost and 2-mana
per-city upkeep, and expires without mana when upkeep is unpaid. The first
enemy land melee attack against a city defender applies `5 / armor` direct HP
damage to the attacker before its ordinary attack; a killed attacker does not
complete that attack. Air units and ranged attacks are excluded. This cannot
distinguish all source movement modes or replay the 4×4 boundary. The flag is
runtime-only and is lost on save/reload. The source/build implementation and generated text are complete. City-flag cast/upkeep logic and the modified engine objects compiled, and generated gates passed. Live casting, damage, upkeep, expiry, and reload checks remain for the operator.

## Bounded implementation contract: Holy Arms

The source spell gives friendly Normal Units and Heroes Holy Weapon (+10% to hit) and lets them attack Weapon Immune targets. CTP2 exposes attack strength rather than the source's hit chance. Implement a disclosed proxy: every unit owned by the casting wizard receives +1 melee attack strength, matching this mod's unit-level Holy Weapon mapping, and that owner's melee attacks bypass this mod's Wraith Form attack block. Do not change ranged attack strength or other players' attacks. The effect is one active instance per owner, has no stacking, costs the source 10 mana at each owner turn start, expires and reports when unpaid, and its active owner state persists on save/reload. The scope includes all owner units because this CTP2 data has no verified Normal/Hero category contract; the Great Library text must state that breadth and the melee-only proxy.

- When a wizard lacks the currently scaled 180-mana cast cost (from the source 900), Holy Arms must leave mana and active state unchanged.
- When that wizard already has Holy Arms active, recasting must leave mana and state unchanged.
- After a valid cast, that owner's units must receive +1 melee attack; enemy and neutral units must be unchanged.
- Against a Wraith Form defender, a Holy Arms owner's normal melee attack must use the base attack plus supported bonuses; an attacker without Holy Arms must retain the current immunity behavior.
- At owner turn start, active Holy Arms must charge 10 mana; with less than 10 mana it must expire without a charge and report expiry.
- Generated cast confirmation and Great Library text must disclose the +1 melee proxy, owner-wide CTP2 scope, Wraith Form bypass, upkeep, expiry, and save/reload persistence.

## Completed bounded implementation: Holy Arms (R134)

The generator stores one active Holy Arms bit per player. A valid cast charges the current scaled cost of 180 mana (from the source's 900), refuses recasts without cost, and activates that caster's bit. `mod_UnitAttack` adds +1 to the owner's melee attack and bypasses the mod's Wraith Form zero-attack response; ranged attacks receive no Holy Arms bonus and Wraith Form's ranged block remains. At each owner `BeginTurn`, the active owner pays 10 mana or the effect clears and reports expiry. Engine serialization saves the SLIC symbol table, integer arrays, and their values, so the active owner bit survives save/reload. The generated confirmation and Great Library article disclose the proxy, broad CTP2 owner scope, missing exact hit chance, melee-only effect, upkeep, and persistence. Staged `mom-build` passed CTPEd QA (84 rows, zero mismatches), scenario grammar gates, baseline comparison (2 unchanged surface findings), and `mom_audit.py` (64 PASS / 0 FAIL / 3 baseline WARN). `gate_spells.py` passed 214 unique IDs; `gate_mana_upkeep.py` passed; targeted generated cast/hook/upkeep/text checks passed. Live owner isolation, melee, Wraith Form bypass, upkeep, expiry, and reload checks remain open.

## Current coverage and open elements

R143 source classification: Stasis targets a map tile, immobilizes every unit on that tile for its controller's next turn, then rolls resistance at -5 at the start of each later turn; this is targeted unit movement suppression, separate from Time Stop's global rival-turn and economy control. R144 supersedes the staged fail-closed dispatcher with the documented bounded proxy.

R142 architecture receipt: ReMoM `AIDUDES.c` skips rival AI players during Time Stop, while `NEXTTURN.c` replaces normal shared turn/economy processing and charges upkeep. The classic spell description also suspends town production, food consumption, research, and most upkeep. CTP2 spreads turn execution across `TurnCount::EndThisTurn`, player bookkeeping across `Player::EndTurn`, and city queue processing across `CityData::EndTurn`; no existing scenario callback covers this combined effect. The shared-generator stage leaves Time Stop fail-closed; this historical receipt did not reduce the then-current 37-item open count.

R141 source/build receipt: ReMoM `NEXTTURN.c` and `Combat.c` count active Wind Mastery owners for transport units, using a +1 caster/-1 rival net; `COMBINIT.c` confirms the source effect is transport-specific. The CTP2 implementation reads save-persistent `MomWindMasteryActive`, treats positive cargo capacity as the transport proxy, and applies +50%/-50% only to overland maximum movement allowance. Cast/refusal, 5-mana upkeep, unpaid expiry, and player/Great Library disclosures are generated. Five source-stacking permutations and focused dispatcher/output assertions passed. The Debug-SDL Win32 build passed with 0 errors; `mom-build` passed 84-row QA, scenario gates, and 64 PASS / 0 FAIL / 3 WARN audit; SLIC lint, 214-ID spell gate, upkeep gate, and 54-sheet workbook export passed. No game launched; live movement, competing-caster, upkeep, expiry, and reload checks remain open.

The included book has 135 positive-cost non-flavour spells: 37 summons, 31 unit enchantments, 28 instant damage, 22 global enchantments, 16 city enchantments, and 1 dispel.

The current audit identifies 35 spell behavior elements requiring explicit resolution after removing the R144 bounded Stasis and R145 bounded Word of Recall proxies alongside the previously completed bounded effects. In the shared-generator stage, all 37 direct spellbook summon branches route through the shared upkeep ledger and charge only after successful creation (R90); their identity and role fidelity remain unresolved where proxies are used. The published branch retains its older dispatcher outside the two R144/R145 branches, so the shared-stage behavior must not be assumed there. The remaining behaviors require resolution:

- **0 unit enchantments remain open.** R129 closes Cloak of Fear with a bounded melee-suppression proxy; its per-figure source resistance is represented by one Death-affinity roll per CTP2 unit attack. R125 closes Wraith Form with half-cost movement on otherwise-enterable overland tiles and immunity to direct CTP2 melee/ranged unit attacks; protections from Walking-only spells remain unsupported and disclosed. Immolation has the bounded melee-damage proxy above; its Fire Resistance difference is disclosed. True Sight has bounded stealth detection; Magic Immunity has a bounded 95% resolver effect; their other source-game protections remain outside those implementations.
- **0 city enchantments remain open.** R131 implements Wall of Fire as a bounded city marker/upkeep effect and pre-attack damage proxy. The 4×4 boundary, Immolation Damage type, complete teleport/flying distinctions, and runtime persistence are not represented; live behavior remains open.
- **1 global enchantment remains open:** Time Stop needs coordinated owner-aware control over rival turn execution, city production, food consumption, research/mana generation, and upkeep exceptions. Source review R142 found these operations split across CTP2 `TurnCount::EndThisTurn`, `Player::EndTurn`, and `CityData::EndTurn`; no existing scenario callback covers the combined contract. The shared-generator stage keeps the spell fail-closed pending an engine-level integration contract. R137–R141 describe additional bounded effects in that staged generator output.
- **2 instant spells:** Spell Blast and Warp Node. Spell Blast needs an active rival-cast interrupt; Warp Node needs a node-output/state mutation surface.
- **3 unresolved utility spells:** Plane Shift, Move Fortress, and Chaos Channels. Nature's Cures is implemented as a bounded tile-heal effect using the `death_realm` source trait; the current trait set covers the 11 active Death creature records, while any future unit still needs an explicit trait disposition. These require cross-plane teleport, fortress relocation, or unit-transformation effects beyond the verified hooks.
- **28 remaining summon aliases:** Unicorns, Angel, Incarnation, Arch Angel, Basilisk, Cockatrices, Giant Spiders, Gorgons, Stone Giant, Colossus, Nagas, Djinn, Sky Drake, Ghouls, Skeletons, Lycanthropy, Night Stalker, Shadow Demons, Wraiths, Death Knights, Demon Lord, Hell Hounds, Chimeras, Doom Bat, Fire Giant, Gargoyles, Chaos Spawn, and Great Drake. R132 resolves the Sprite→Guardian Spirit mismatch by creating a distinct Air/Forester record; its source figure count and repeated ranged attacks remain unsupported and disclosed. War Bears is resolved in the completed Forester implementation above; Floating Island now creates its dedicated eight-unit Air transport (R121). Other casts still create a different unit record or fail to preserve the source spell's transformation/support role; exact differences are disclosed where known.
- **1 dispel:** Disjunction True. The shared-generator stage leaves it unavailable because draining mana does not remove enchantments and no verified dispel hook exists. The older published dispatcher still drains rival mana.

The current inventory is 35 (0 + 0 + 1 + 2 + 3 + 28 + 1). R139 implements Aura of Majesty using saved owner state and native `ChangeGlobalRegard`: +10 initial and +1 each paid owner turn, with 5-mana upkeep and unpaid expiry. CTP2 applies scenario-regard decay and does not expose source continuous diplomacy points or treaty/attitude changes; the generated text states this limit. Cast, upkeep, expiry, and text assertions, scenario gates, spell/upkeep gates, SLIC lint, and the 54-sheet workbook passed; live AI regard and reload remain for the operator. R138 implements Nature Awareness using CTP2 Global Radar with persistent owner state, permanent exploration, 7-mana upkeep, unpaid expiry, and saved-state reactivation. The generated text discloses one-map scope and engine visibility limits; engine build, generator gates, spell gate, mana-upkeep gate, and SLIC lint passed. Live visibility, upkeep, expiry, and save/reload remain for the operator. R137 implements Charm of Life as a save-persistent owner-wide +25% CTP2 unit-level HP proxy (rounded up, minimum +1), applies it to existing and newly created units, heals by the added amount, charges 10 mana per owner turn, and removes the modifier with an HP clamp when unpaid. Its confirmation and Great Library text disclose that CTP2 does not reproduce the source per-figure calculation. Formula, cast guard, future-unit hook, upkeep/expiry, generated text, scenario gates, and the Debug-SDL Win32 build passed; live HP values, ownership, upkeep, expiry, and save/reload remain for the operator. R134 implements Holy Arms as a disclosed owner-wide +1 melee attack proxy with Wraith Form melee bypass, scaled cast cost, upkeep, and unpaid expiry. R136 confirms that its active state persists through save/reload. The source's exact +10% hit chance, ranged bonus, and Normal/Hero-only scope are not represented. Its live combat, upkeep, unpaid-expiry, competing-player, and persistence checks remain open. R129 implements Cloak of Fear as the bounded proxy specified above; its live melee, upkeep, dispel, and reload checks remain with the player. R128 implements bounded Immolation; its live combat, upkeep, dispel, and reload checks also remain with the player. R121 passed its generated-source gates; its live transport behavior remains a separate Sweep B acceptance check. R122 passed source/build gates for bounded True Sight, R123 for bounded Invisibility, and R125 for bounded Wraith Form; their gameplay checks remain open. Disenchant True is tracked separately as a bounded proxy, not as full equivalence to the source spell's complete tile dispel. Fail-closed behavior prevents false success but does not satisfy intended-effect completion. Keep the remaining 35 listed elements open until implemented or removed from player availability; do not infer equivalence from text disclosure.

The shared-generator stage emits fail-closed handling for unavailable effects, including Time Stop, Spell Blast, Warp Node, Disjunction True, and the three unresolved utilities. Its stage disclosures report unavailable casts without mana cost. The published branch preserves the archived dispatcher outside R144/R145, and some older branches still charge mana or create unrelated units. Those behaviors and the shared-stage summon ledger require separate reconciliation before the shared-stage claims apply to the published branch.

Historical R81 baseline: a source/output scan confirmed 29 unavailable SLIC branches and 29 matching Great Library status lines. R96, R97, R100, R108-R111, R122-R123, R125, R128, R129, R131, R134, R137, and R138 implement bounded effects or protections in the shared-generator stage. The later pre-R144 stage counted nine fail-closed spell pages, including five utilities. R144/R145 replace two of those utility branches in the published branch; the older published dispatcher remains distinct from that historical staged inventory.

Other explicit proxies remain valid only when their source difference is documented and their effect is observable. The historical claim that all summons or all enchantments already work is superseded by the current generated-branch audit.

## Acceptance

1. Every one of the 135 included spell IDs has one explicit effect disposition and no generic unrelated fallback.
2. Each of the 35 open behavior elements is either implemented or deliberately removed from player availability with its cost and text reconciled; Disenchant True's partial proxy remains explicitly bounded and disclosed.
3. Cost is charged only after eligibility and target checks pass; each successful branch charges once.
4. Every repeatable spellbook summon uses the shared spawn helper; successful creation and one upkeep slot are coupled, while failed creation or a full ledger costs no mana.
5. Generated SLIC and Great Library effect descriptions agree for every changed spell.
6. Every differently named summon branch identifies both names in its Great Library summary, with known lost roles stated explicitly.
7. The source-to-generated audit and the MoM audit pass with no new failures; any baseline warning is compared to its recorded baseline.
8. A live game check confirms the changed spell families without saving the test game.
9. Each of the 37 staged spellbook summons has a generated Great Library summary that describes its actual staged summon or documented proxy, not an unavailable or mana-only fallback.
9. Given an already-resisting target with Resist Magic, when a covered harmful spell resolves, then its resistance threshold rises by 5 percentage points up to 95; an unflagged target is unchanged.


## Completed bounded implementation: Nature's Cures

Nature's Cures opens a clicked-tile callback, scans that tile, skips units whose authoritative `units.csv` row carries `death_realm`, and heals wounded remaining units to full regardless of owner. It spends the shipped 10 mana only if at least one `HealUnit` call succeeds; empty, all-Death, and already-full targets cost no mana. Confirmation and Great Library text describe the base-roster scope and disclose that dynamically raised or transformed undead are not identified. The original spell excludes undead and all Fantastic Creatures from the Death Realm; the engine-backed mod effect is therefore a bounded proxy, not full source-game equivalence. Source/output joins, mixed/all-Death/full-health static cases, the full staged build, the spell gate, and workbook refresh passed. Engine parsing, target interaction, HP changes, and mana behavior remain for the user to test.

## Completed bounded implementation: Magic Immunity

Magic Immunity sets a runtime-only unit flag on the selected friendly unit. Each harmful unit-targeted spell branch that uses the generated resistance resolver sets that target's resistance chance to 95%, then uses the existing `Random(100)` roll; 5% of those covered casts can still land. It does not block indirect or unhooked effects, and the flag is lost on save/reload. Confirmation and Great Library text disclose those limits. Static threshold permutations and generated-output checks pass; live engine behavior remains for the user.

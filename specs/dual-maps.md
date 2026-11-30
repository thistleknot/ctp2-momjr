# Dual Maps: Arcanus and Myrror

**Status:** Draft, source-grounded feature specification; no implementation claimed.
**Scope:** Add MoM's two-plane strategic world experience to the CTP2 MoM scenario. This document defines player-visible behavior and the smallest supported implementation path before code work.

## Current disposition

Recommend two independently viewed and persisted planes named **Arcanus** and **Myrror**, connected through paired Towers and source-supported plane travel. Do not introduce a third world called the Abyss: the extracted ReMoM source and its current world requirements describe two planes, and a source search found no `Abyss` symbol or content. “Abyss” remains a possible future name/theme decision, not a sourced mechanic.

**Implementation hypothesis:** a true second persistent plane requires CTP2 executable support for plane identity, rendering, movement, and save/load; this scenario-data repository has not established a SLIC-only seam for those capabilities. Confirm the engine's existing map and persistence interfaces before implementation. Scenario data can supply names and plane-specific content after that contract exists.

## Before and after

| State | Player-visible capability |
|---|---|
| Before | The MoM scenario uses the CTP2 strategic map model; a second persistent, independently explored plane is not established by scenario data. |
| After | The player can view Arcanus or Myrror, explore each with separate visibility, command armies on either, and travel between them through legal source-style plane-transfer routes. Both planes and their state survive save/load. |

## Evidence and interpretation

- `H:\mom\msdos_mom\docs\requirements.md` F07-F10 defines Arcanus and Myrror, generation of both planes, Tower travel, and per-plane exploration/visibility.
- `H:\mom\msdos_mom\docs\use_cases\world\UC-002-explore-the-worlds.md` gives the player flow for viewing and exploring a selected plane.
- `H:\mom\msdos_mom\docs\use_cases\world\UC-003-command-armies-and-travel.md` defines plane-aware movement and Tower/ability-gated transfers.
- `H:\mom\msdos_mom\docs\entity_model\world.md` keys a location by its world identity and coordinates and models independent visibility, armies, and paired Tower endpoints.
- Extracted source: `H:\mom\msdos_mom\ReMoM-source\MoM\src\MAPGEN.c` iterates `NUM_PLANES` during map generation; `MainScr_Maps.c` and `MainScr_Maps.h` pass a plane argument through map rendering and map operations. Source constants are included from a sibling `MoX` tree that is not present in this extracted checkout, so the exact constant definition was not independently inspected here.
- The source's current plane model is two planes. A literal third Abyss plane would change the source model and requires a separate product decision and implementation scope.
- “Alpha Centauri-style” is interpreted here only as the user’s analogy for a second strategic map. No unverified claim about Alpha Centauri's exact mechanics is used.

## Requirements

1. **DM-REQ-01:** When a new MoM game starts, the system shall create the Arcanus and Myrror map planes with stable, distinct plane identities.
2. **DM-REQ-02:** When the player selects a plane view, the system shall display that plane's terrain, entities, and the player's knowledge of that plane.
3. **DM-REQ-03:** When the player explores one plane, the system shall update that wizard's explored and currently visible state only for locations on that plane.
4. **DM-REQ-04:** When the player moves an army, the system shall keep each unit's plane as part of its location and reject movement to a different plane unless the unit or route satisfies the plane-travel rules.
5. **DM-REQ-05:** When an army uses a paired Tower route, the system shall apply the route's source-supported eligibility and destination rules, then update the moved units' plane and coordinates together.
6. **DM-REQ-06:** When the player saves and resumes a game, the system shall restore both planes and their terrain, entities, visibility, and cross-plane links without merging state between planes.
7. **DM-REQ-07:** The system shall not claim Dual Maps support when only SLIC or scenario data has changed; acceptance requires executable support for plane-aware world state, map view, movement, and persistence.

## Business use case: Explore and travel between the worlds

**Primary actor:** Human Wizard
**Goal:** Explore Arcanus and Myrror and move eligible armies between them.
**Trigger:** The player chooses another plane to view or orders an army to a cross-plane destination.

### Main success flow

1. The player switches the strategic view to Arcanus or Myrror.
2. The system displays that plane using the player's independent exploration and visibility state.
3. The player selects an army on the viewed plane and chooses a destination.
4. The system checks the army's movement abilities, route, Tower pairing, ownership/guard conditions, and remaining movement as applicable.
5. The system shows or executes only a legal route.
6. The system updates moved units' plane, coordinates, remaining movement, and the destination plane's visible area.
7. The player continues exploring or switches views again.

### Alternatives

- **No eligible unit on the viewed plane:** show the player's known map; do not move an army implicitly.
- **No legal cross-plane route:** explain that the selected army cannot use the requested transfer and preserve all unit locations.
- **Destination plane has unexplored locations:** keep those locations hidden until normal exploration reveals them.
- **Save/resume:** restore the active plane view and both planes' independent state; no plane's hidden map is exposed through the other.

## System use case: Initialize, view, transfer, and persist planes

### Preconditions

- The MoM game ruleset declares the two supported plane identities and their content.
- The executable provides plane-aware world, unit, map-view, movement, and save/load contracts.

### Main success flow

1. Initialize storage for Arcanus and Myrror with separate location identity spaces.
2. Generate each plane and its terrain, entities, and plane-specific links.
3. Initialize per-wizard exploration and visibility independently per plane.
4. On a view change, render the requested plane and its known state without changing unit locations.
5. On a movement request, validate the route and every participating unit's transfer eligibility.
6. On legal transfer, update each moved unit's plane and destination atomically; otherwise preserve the prior state.
7. Serialize and restore both planes, all plane-qualified entities, visibility, and paired links.

### Invariants

- Every strategic location and unit has exactly one valid plane identity.
- Coordinates are interpreted within the unit's or location's plane.
- Exploration and current visibility are keyed by wizard and plane.
- A rejected transfer changes neither unit plane nor coordinates.
- The game never renders hidden knowledge from one plane as if it were known on the other.

## Options and recommendation

| Option | Fit to extracted MoM source | Scope | Disposition |
|---|---|---|---|
| A second map treated as a generic detached layer | The analogy does not specify MoM plane identity, travel, visibility, or persistence rules. | Requires inventing those rules. | Do not use as the implementation contract. |
| Two MoM planes: Arcanus and Myrror, Tower/ability-gated travel | Directly matches F07-F10, UC-002/UC-003, the world model, and `NUM_PLANES` source paths. | Still requires binary engine support in the CTP2 host. | **Recommended minimum.** |
| Add a third plane named Abyss | Not represented in the extracted source's current two-plane model. | Adds map generation, identities, rules, content, UI, and persistence beyond this request's evidence. | Defer; only add after a requirement explicitly defines it. |

## Smallest supported implementation path

1. **Prove the engine seam first:** inspect the CTP2 source for map, tile, unit-location, visibility, movement, and savegame structures; determine whether an existing plane field can be extended without breaking base-game saves.
2. **Define the binary contract:** plane-qualified tile/location and unit identity; view switching; legal cross-plane route checks; independent exploration; save/load versioning.
3. **Implement and test engine behavior:** initialize two planes; switch views; reject illegal transfer; execute a legal paired-Tower transfer; preserve visibility and state across save/load.
4. **Add MoM scenario content:** plane names, terrain/content differences, paired Towers, and translation/UI labels.
5. **Accept in gameplay:** start a new game at 800x600, inspect both views, explore each independently, transfer an eligible army, reject an ineligible transfer, and save/reload with both planes intact.

**Build gate:** Do not begin scenario-only content work as if it completes Dual Maps. If the CTP2 engine has no extensible plane-aware world/persistence seam, the next deliverable is a binary architecture plan, not a SLIC workaround.

---
description: 'The J hotkey and Workings entry open the same sphere-specific spellbook landing page. Magic status and summon ordering remain a separate panel.'
---

***definitions***

- :Hub: is the player’s sphere-specific `MomSpellHub_<sphere>` landing page, opened by `j` and by the Workings entry.
- :Spoke: is a segment reached from a :Hub: arm, owning one kind of action.
- :StatusPanel: is the separate `MagicMenu` panel showing mana state and summon actions; it is not the spellbook landing page.
- :NavArm: is a button whose whole job is to open another segment.
- :ActArm: is a button that spends, casts or commits.
- :Affordance: is an arm shown only when its precondition holds — you do not see
  Wishes without a lamp.

***requirements***

**J and Workings SHALL open the same spellbook landing page.** The engine reads the active player’s `MomSphere` value and opens the corresponding `MomSpellHub_<sphere>`. The separate `MagicMenu` status panel remains available through its existing entry.

> This repairs the reported route mismatch: `j` and Workings must land on the same spellbook page. The status panel is a separate magic surface.

**The spellbook landing page SHALL remain reachable from both `j` and Workings.** Both entries resolve to the same sphere-specific segment.

**The spellbook hub SHALL keep Very Rare spells and Magic Status reachable.** Its `More` arm opens a second page with Very Rare spells, Magic Status, and Back, while Close remains available on both pages.

**There SHALL be no new hotkeys.**

> `j` remains the single bespoke engine hotkey. Its route reads the active
> player's sphere and chooses one of the five existing spellbook hub segments;
> the change adds no new hotkey.

**A :NavArm: SHALL `Kill()` its own box before opening the next.**

> Boxes STACK; they do not replace. A stacked pair freezes the turn loop, and the
> dismiss path aims at the last-declared arm — which is how clearing a box once
> re-fired Summon instead of closing it. Chaining is base-verified
> (`tut2_msg.slc`: `TMTurn0` -> `TMTurn0B` -> `TMGoodPlaces`, and back), so the
> pattern is proven; the ordering is the part that bites.

**Every :Spoke: SHALL carry a way back to the :Hub:.** A tree the player can only
descend is a trap.

**An :ActArm: SHALL state its price in its label** and SHALL be hidden or refused
when unaffordable — never silently inert.

**A label SHALL NOT interpolate.** Costs that vary at runtime belong in the body.

> MEASURED: `"Summon Creature ({MomSummonCostDisp})"` printed the braces
> verbatim while the body beside it substituted correctly. Static costs
> (`Flame Strike (50)`) are fine in a label because they are literals in the
> cast; the rung-scaled summon price is not.

**An :Affordance: SHALL be driven by state the player can see.**

**A segment SHALL declare AT MOST FIVE arms, and `Close` SHALL be declared
FIRST.**

> MEASURED 2026-08-03, eight arms declared, five rendered:
> `[ARM 4] [ARM 3] [ARM 2] [ARM 1] [Summon Creature]`. Two facts, and the second
> is a trap. Render order is REVERSED against declaration order. Overflow is
> dropped from the TAIL of the declaration list, silently — so ARM 5, ARM 6 and
> **`Close` itself** all disappeared. A sixth arm deletes your close button and
> nothing says so.
>
> Hence the ordering rule: declaring `Close` first is what guarantees it
> survives, and it lands rightmost on screen because of the reversal. The tree
> below fits with one slot spare at every node.

**Numbered buttons SHALL be declared in DESCENDING order** (`BTN_3`, `BTN_2`,
`BTN_1`) so they render left-to-right as `[1] [2] [3]`.

> MEASURED 2026-08-08: spellbook pages declared BTN_1 first → rendered as
> `[3] [2] [1]` on screen, while the summon picker (which declared BTN_3 first)
> rendered correctly as `[1] [2] [3]`. The generator now emits spell buttons in
> reverse declaration order, matching the proven summon picker pattern. The
> canonical declaration sequence for a 3-spell page is:
> `Close → Next → Prev → BTN_3 → BTN_2 → BTN_1` (rightmost to leftmost).

***decisions***

Three questions were left open when this tree was first drafted. Settled:

- **Summon stays a single roll; it does NOT become a spoke with rung choice.**
  Letting a player pick the rung collapses the ladder into one decision — always
  take the dearest you can afford — and it deletes the gamble that makes a
  summon feel like magic rather than a purchase. The caster chooses WHETHER to
  call and pays a known price; the void chooses what answers.
- **An artifact is a UNIT, not a building or a player flag.** This is decided by
  the hero requirement, not by convenience: a hero must be able to BEAR an
  artifact, which means the artifact has to be portable, co-locatable and
  losable. A player flag cannot be taken from you, and a building cannot travel.
  A unit can be carried, captured, killed and banished — which is also exactly
  what the :Binding: loop needs.
- **Bearing is CO-LOCATION, not an equipment slot.** CTP2 has no inventory. A
  hero bears an artifact while they share a tile or army, so "equipping" is
  moving, and losing the hero in the field risks the artifact with them.

***the tree***

```
SPELLBOOK  (j / Workings -- same sphere-specific Hub)
   |-- Common / Uncommon / Rare / More
   |      +-- Very Rare
   |      +-- Magic Status -> Summon / Artifacts / Workings
   |      +-- Back
   |      +-- numbered spell list
   |      +-- spell detail -> 0 cancel / 1 cast
   +-- Close

MAGIC STATUS  (MagicMenu -- separate panel)
   |-- Summon Creature -> pending creature review -> 0 cancel / 1 commit
   +-- Artifacts / Wishes / Workings
```

Every leaf already exists in some form. `MOM_MSG_BTN_STORE` ("Store Power") was
authored and never bound; it belongs here, as the honest third option beside
spend-50 and spend-100, and it makes the body's promise — *"or store your power
for later"* — true. `MomMsgSlicAlive` is dead PoC scaffolding and is deleted.

***scenarios***

**Given** a player pressing `j`, **when** the spellbook opens, **then** it SHALL display the same sphere-specific page as the Workings entry and SHALL spend nothing.

**Given** the Workings entry, **when** it is selected, **then** the same sphere-specific :Hub: opened by `j` SHALL be displayed.

**Given** a :NavArm:, **when** it is clicked, **then** exactly one box SHALL be
on screen afterwards.

**Given** a player with no lamp, **when** the Artifacts spoke opens, **then**
Wishes SHALL be refused with the existing message.

> The engine now selects among the five existing `MomSpellHub_<sphere>` segments by reading the active player’s `MomSphere` SLIC array value. The static `MagicMenu` panel remains separate; its artifact affordance limitations apply only there.

**Given** a working the player cannot afford, **when** the Workings :Spoke:
opens, **then** that arm SHALL be absent or SHALL refuse with a stated reason.

***acceptance***

**Assertions** — these fail the build:

1. Every segment defined in `mom_*.slc` is reachable: shown by `Message()`,
   opened by a `trigger`, or named by the engine. The orphan check that found
   `MagicMenu`, `MomMsgSlicAlive` and `MOM_MSG_BTN_STORE` becomes a gate.
2. Every authored `MOM_MSG_BTN_*` key is bound to a `Button(ID_...)`.
3. No `Button` uses a stock `ID_BUTTON_*` string — that is what made a finished
   spellbook read as "Research" and "Goal".
4. Every :NavArm: body contains a `Kill()`.
5. No new engine hotkey: `J` selects only among the existing sphere-specific spellbook hub segments.

**Diagnostics**:

6. The reachable tree, printed from the segment graph, so a spoke that falls off
   is visible without a playthrough.

***rejected***

- **A second hotkey per menu.** Each one is an engine patch; the tree is free.
- **Different landing pages for `J` and Workings.** Both must open the same sphere-specific hub.
- **Opening a box without killing the caller.** Stacks, then freezes the turn.

***open***

- **What happens at exactly five arms plus a Back arm.** The tree fits today,
  but Artifacts is a list whose length is the player's, not the designer's. A
  list longer than four entries needs paging, and paging costs two arms.
- **The panel quotes the UNDISCOUNTED price before the sphere-root grant lands.**
  At rung 0 it reads "a summon costs 45 mana" — the lazy 100% default, before
  the civ percentage is assigned. Cosmetic, and only visible on turn 1.

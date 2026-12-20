# Plan — CURRENT (2026-12-19): Astra Spec Evaluation & Refinement

**Decision.** Reopen campaign behavior for review. The earlier package and validator receipts stand for the artifacts they checked. They cannot establish when a portal appears, who can cross it, or who wins. This pass covers evaluation and planning only. Gameplay, save loading and balance remain **NOT TESTED**. No implementation, board import, build, packaging or launch is authorized by this pass.

**Binding operator correction, 2026-12-19.** Age 1 has no Obelisk on either plane, including an invisible or disabled one. Players and AI cannot build it. Dismantling a city cannot remove it. In Age 2 the Obelisk appears **like a stargate** through SLIC in a tile where **nothing has been explored**, in the **most unexplored / isolated region furthest from civilization** including cities and units. Only if the entire surface is discovered, place it **furthest away from currently visible units/cities**. **Age 3 is the first monster emergence.** These instructions supersede the old closed Ages 1–2, pre-existing pair, turn-zero guardian and discovery-wave coupling in BR-ABY-01, D8/D10 and SUC-ABY-01/03/13. Keep one pair across exactly two planes. Appearance, first crossing and first incursion are separate events.

## What changes the plan

- **OPEN — Age truth.** Feudalism and Chivalry are Age 2 advances that currently set the wave stage by themselves. The engine counts advances. Age 5 has only five records across five school gates, and Ages 8–10 have none. Prove a legal progression for each school before promising late content. Never substitute a research proxy for the Age 2/3 triggers.
- **OPEN — Geography.** The current center placement has no exploration, distance, occupancy or success test. SLIC can drive timing and placement. Exact selection needs access to exploration history, current visibility and both planes. Preserve the existing build and city-removal protections.
- **OPEN — Outcomes.** A missing unit can be counted as a dead warden or victory. Dungeons pay before combat. Heroes, seals and curses have helpers without the required paths from player actions. The coverage matrix must trace the actual caller, state change and observable result for each branch.

## Placement contract for review

Use one authoritative world-age transition and a saved pending placement. At the first Age 2 transition evaluate a single consistent snapshot. Proposed interpretation of civilization is the union of participating living human and AI wizards, excluding player 0. Record whether eliminated empires' historical discoveries count before relying on a living-only union. Use the surface as the exploration domain. A tile previously explored but now dark still counts as explored. Do not reveal the selected location, center the camera, or expose the search through the UI.

1. Examine the entire surface for discovery **before** terrain filtering. Enumerate in-bounds twins at the same x,y. Require two legal, vacant, traversable land tiles with usable approaches, no city, unit, competing improvement, reserved encounter or blocking exit. Check neighbors with the map's wrap rules. Preserve both terrains. A legal edge tile remains eligible.
2. If any surface tile is unexplored, consider only legal never-explored surface candidates. Proposed ranking maximizes the radius of wholly unexplored surroundings, then the minimum wrapped distance to **any** living civilization city or unit, then the number of unexplored neighboring tiles. Resolve ties by ascending y,x. Compare against the pure maximum-distance alternative on a map where they disagree. Radius before distance is a reviewable interpretation of “most unexplored”, not an operator-set weight.
3. Only when **all** surface tiles are discovered, maximize the minimum distance to **currently visible** surface units and cities across the agreed viewers. Exclude remembered positions and invisible units. Prefer a hidden tile on equal distance, then ascending y,x. With no visible anchors all distances tie. With no civilization anchors in the primary branch use the unexplored score and stable tie-break. A unit counts even if its owner has no city.
4. If only water remains unexplored or every valid twin is blocked, preserve pending state, report the reason once without coordinates and retry on a later round. This is a proposed exception to timely appearance needing explicit disposition. Never silently substitute center or an explored tile. If placement succeeds verify both finished portals, save the pair and announce once. Reconcile partial or legacy pairs in place before any retry. A missing twin is never a reason to create a second site.

## Player choices and pacing

These are proposals for comparison, not measured balance or newly approved requirements. Keep the ten-age presentation only if A2 proves reachability. If late ages remain unreachable, choose between revising the research path and separately named campaign milestones after Age 3. Preserve the operator's early ages in either case.

| Age | Decision the player can make | Threat and visible feedback |
|---|---|---|
| 1 | Scout, research a school, provision a patrol or save mana. | No gate, guardian, portal marker, crossing or raids. |
| 2 | Find the gate by exploration, fortify approaches or keep expanding. | One distant pair, an atmospheric message without coordinates, no monster. Proposed dormant crossing until Age 3. |
| 3 | Defend the rim or confront the guardian to open an expedition route. | First small raid with warning. Make the guardian a separate encounter, never an indefinite veto on the first incursion. |
| 4 | Risk a blind dungeon or reserve mana for a first eligible hero. | Show the reward category and retry rule, hide enemy stats until combat. |
| 5 | Seal at the cost of stranding an expedition, or contest raiders at their source. | Explain the anchor city, reopening rule and paused pressure. |
| 6 | Invest in a supply route to a mineral outpost or reinforce the surface. | Display food risk, plane effects and the next raid window. |
| 7 | Commit a specialist hero and a carried item or split forces between fronts. | Introduce lieutenants within a capped wave budget. |
| 8 | Rescue an isolated defender, withdraw or hold the breach. | Warn before danger. No automatic conversion from narrative art. |
| 9 | Choose among two Lich and two Vampire strongholds. | Each confirmed defeat removes that source. Show remaining wardens. |
| 10 | Finish surviving wardens or face the Queen if already summoned. | The fourth confirmed death triggers the Queen immediately, even at Age 9. Age 10 never spawns a duplicate or grants victory. |

**Balance hypothesis.** Start by comparing one small global wave every three rounds with the current 4/8/12 attempted units every qualifying seat-1 turn. Budget by actual unit stats and live sources, reserve a recovery interval after a blocked exit, and never release a backlog at once. Offer one eligible hero per school before widening the roster. Compare a one-active-hero opening limit with a mana-only limit under the same income, upkeep and arrival delay. Record missed defense windows, eligible options by school and simultaneous threats. Thematic proposals in S-DESIGN-1..3 stay separate from mechanics already supported.

## Alternatives and order

Subjective estimates of which approach best fits the placement constraints, not measured success rates: **65%** SLIC timing with a read-only engine site selector and checked placement, **25%** SLIC scoring through generic vision and plane queries, **10%** pure SLIC with distance alone. Combine the first approach with an independent reference score from the second. Generic queries remain an option if bounded map scans prove affordable. Distance alone fails on explored fog. Engine auto-placement at start contradicts Age 1.

**One ledger** in `critique-todo.md`, evidence in the dated Astra receipt appended to `critique.md`. All 14 follow-up items are OPEN. Four proposed sequential waves, each requiring its listed checks before downstream acceptance.

1. **Contract and feasibility** — A1–A3, three checks. Reconcile the use cases, prove age reachability and specify the minimum missing engine interface.
2. **Campaign continuity** — A4–A8, five checks. Establish one clock, place and protect the gate, validate crossings, track real casualties and bound waves.
3. **Player actions** — A9–A13, five checks. Resolve dungeons, summon pacing, items, curses, plane rules and player feedback.
4. **Acceptance** — A14, one evidence audit. Prepare and verify data and SLIC assertions first. Keep engine changes in a separate final tranche and block only checks that depend on missing capabilities. No unsupported calls in published data.

## History

The following plan is preserved verbatim. Its earlier CURRENT and pause labels are historical. The evaluation above governs the next review.

---

# Plan — CURRENT (2026-12-19): Abyss campaign, mod-only first, binary last

**WAVES 0–8 DONE (2026-12-19 14:57 PST).** All mod-only Abyss & Hero waves are implemented, QA'd (`ctpedit.py mom-build` 132 rows), validated (`validate_scenario.py` 0 failures, `exe_has.py` 0 missing engine builtins), and packaged into `mom.zip` (720 files, 6,117,261 bytes). Coverage matrix: `specs/abyss-coverage-matrix.md`. Runtime behavior is **NOT TESTED** per operator no-headless order. Wave 9 (binary/engine items: real Famine food write, 11 gated builtins + `Forester`, Life carve-out combat skip) and `S-DESIGN-1..3` / `SUC-ABY-15..17` remain deferred for operator review.

**Paused again 2026-12-19 on operator order.** S3-3 is partial. Resume from the checkpoint in `critique.md` and `critique-todo.md`. Use Scout for recon, Fighter or Ranger for implementation, and deterministic-watchdog for long work. Consult Oracle once per task iteration set, then replan the governing system use case if the revised attempts are exhausted.

**Paused 2026-12-19 ~06:40 on the operator's order ("save your work to plan-todo artifacts and pause").** No agent is running. Resume at **Next step** below.

**Objective (operator, 2026-12-19, verbatim):** "continue until the mom mod is fully updated with all these mods, defer any binary changes (hopefully we have none, but if we do, defer those features until the end, becuase I want to separate mod specific changes from binary)". And: "tbh I don't really want you to test anything yet. I just want you to sign off on implementation of system use cases" / "iow no headless testing. Assertions are fine (deterministic tests)".

**What "done" means now.** Each system use case (SUC-ABY-01..14 in `specs/abyss-use-cases.md`, plus the hero use cases from Wave 7) is signed off by a coverage matrix: each scenario step, mapped to the file:line that implements it and to a deterministic check (validator, scratch regeneration, `exe_has.py`, record-prefix checks, assert scripts over generated text). Runtime behaviour is marked NOT TESTED, never passed. **No game launch, no uiwalk, no probe runs** until the operator lifts this.

**Governing plan for Waves 5-9:** `.tmp/guidance/abyss-mod-plan.md` (Oracle, 2026-12-19; decisions D1-D26, the binary list B9-1..B9-8). It is not yet merged into `critique-todo.md`. Its Wave 5 runtime probes are REPLACED by static reads of the engine source (`H:\Games\civctp2-test-agg`, the tree of the installed exes) plus the safe design choice when a static read cannot settle a question (see critique-todo "Wave 5 (static)").

**State at pause.**
- DONE 2026-12-19: S2-3, S2-4 (spec repair and operator answers), S3-1 (8 items in the control plane), S3-2 (the generator gates engine functions the installed exes lack). Receipts in `critique.md` "S3-1", "S3-2", "2026-12-19 coordinator".
- Live `scen0000` is UNCHANGED this session. Every regeneration went to `.tmp/regen/scen0000` only.
- Probe rig built but not to be used: `.tmp/probes/rig.md` (isolated tree `H:\...\Call To Power 2\.tmp\headless-probe`). Its one boot attempt failed at the DB load (receipt in `critique.md`).

**Next step (S3-3, publish).** Publish the regeneration into live `scen0000`. Pre-conditions found 2026-12-19: (1) the generator emits `UNIT_FLOATING_ISLAND` and `UNIT_SPRITES` BEFORE `UNIT_SETTLER`, which shifts Settler/Peasants/City indices; they must move to the tail. (2) A publish on 2026-12-10 was reverted (`2b63af7`, "the regenerated scenario needs engine builtins that are not installed"); S3-2's gate is the fix for that, so check that no gated call survives. (3) Classify the live-vs-regen drift per file before overwriting (table in `critique.md`, "2026-12-19 coordinator").

---

# Plan — SUPERSEDED (2026-12-18): Abyss campaign, art batch, and control-plane reconciliation (MoM mod)

<!-- Skill: plan-todo. Governing intent: specs/abyss-use-cases.md (SUC-ABY-01..14; Oracle-reviewed 2026-12-18, APPROVED WITH CHANGES; SUC-ABY-13/14 added after the review and not yet reviewed). Task ledger with prompts and commands: .tmp/critique-todo.md. Elements to process and evidence receipts: .tmp/critique.md. -->

**Status (2026-12-18 evening): HANDED OFF TO CODEX.** Waves 0 and 1 are done (art candidates and spec revisions). The campaign now stops at the **Wave 2 operator gate**: Codex does not start Wave 3 until the operator records art picks and design decisions in `critique-todo.md` S2-1 and S2-2. Read "Codex handoff" at the bottom of this file first.

Earlier owner: Sonnet did Waves 0–1, Opus (Oracle) wrote the plan and reviewed the use cases. The operator moved the remaining work to Codex on 2026-12-18. Subagents in the Claude session use haiku (operator, 2026-12-18).

## Objective (operator, 2026-12-18, in their words)

- Fold the Abyss brainstorm into `Scenarios\mom`, starting from system use cases. The Abyss "IS meant to be the 2nd plane ... do not introduce a 3rd". It is darker: magic, evil and undead are stronger there. One portal; closed, then discovery, then tower defense, then bosses. Huts become dungeons with MoM tower art. Big monsters own Abyss provinces.
- "We should definitely have werewolves." "If you want to create dark dwarves, now would be a good time." Generate "images for our wands, scrolls, rings, potions and any other elements added in recent commits that we didn't pair with icons", using ComfyUI at `192.168.3.17`.
- "Look through commit history in regards to how elements are updated within each dimension ... so we don't miss easter eggs for the user to find (such as .txt or slic errors, or fudging up saved indices)."
- "Sonnet will be doing all the doing and only escalate when stuck."

## Order of work (binding sequence, as the operator set it)

1. Unit-to-tribe partition: **DONE** (Astra, `.tmp/astra/unit-partition.md`).
2. System use cases drafted: **DONE** (`specs/abyss-use-cases.md`).
3. Use-case review: **DONE by Oracle (Opus)**. Verdict APPROVED WITH CHANGES; findings in `critique.md` under "Oracle review of the use cases".
4. Plan-todo artifacts: **DONE** (these three files).
5. Review of the plan-todo artifacts: the operator reads them. Astra may also review if available (optional).
6. Waves 0–1 executed by Sonnet (DONE). Waves 3–4 are Codex's, after the Wave 2 gate.

## What the evidence changed (summary; receipts in critique.md)

- [observed] The mod tree and its control plane have **drifted**. `validate_scenario.py` reports 5 failures today. Two spell units the policy declares (`UNIT_FLOATING_ISLAND`, `UNIT_SPRITES`) are not in `Units.txt`, and `ADVANCE_CHIVALRY` lost its control-plane prerequisite. Cause: commit `2b63af7` restored `scen0000` to an older build after the regenerated scenario called builtins the installed exe lacks.
- [observed] The craftable items (commit `49b7322`, 318 lines) were **hand-added to the generated `Units.txt`**. They are not in `momjr_csv/units.csv`, so the next regeneration deletes them. `mom.zip` was not rebuilt after `49b7322` or `c395225`.
- [observed] Every builtin the mod's SLIC calls is present in the installed `ctp2.exe` (12-16 build). `CreateCity`, `SetVeteran`, `ModifyUnitStat`, `DamageUnit`, `HealUnit` and `BeginTargetModeEx` are present. `GetUnitHPMaxMod`, `CityHasUserFlag`, `SetGlobalRadar`, `Forester`, `AddStatModifier` and `NoHeal` are absent.
- Effect: the art can be generated now. Installing it, and any new unit row, waits until the control plane is reconciled, or the next regeneration repeats the `2b63af7` crash and erases the items.

## Waves (fixed count: 5 waves; pass target 1 per wave)

| Wave | Type | Content | Owner | Exit condition |
|---|---|---|---|---|
| 0 | sequential | Baseline the easter-egg checks. Record validator output, regeneration diff and exe builtin list before touching anything (TODO S0-1..S0-3) | Sonnet (Ranger) | Baseline receipts appended; nothing changed |
| 1 | parallel | **Image generation**: 14 art subjects, candidates only, in `.tmp/art/` (S1-1..S1-3). Spec revisions from the Oracle review (S1-4) | Sonnet (Fighter per task) | `.tmp/art/review.html` with every subject at 96x72 and 4x; spec revised |
| 2 | gate | Operator picks the art, and decides the open design items (S2-1, S2-2) | Operator | Picks recorded in `critique.md`; decisions dated in `interpretations.md` |
| 3 | sequential | Reconcile the control plane so regeneration reproduces the current tree plus items, without builtins the exe lacks (S3-1..S3-3) | Sonnet (Ranger) | Regeneration diff contains only intended changes; validator 0 FAIL |
| 4 | sequential | Install the chosen art, add dark dwarf and werewolf units (append-only), rewire item icons, rebuild `mom.zip`, run the headless battery (S4-1..S4-5) | Sonnet (Ranger) | Validator 0 FAIL; new game and Freya save both load; screenshots of each new icon in game |

The Abyss mechanics (SUC-ABY-01..08, 11) are **not** in these waves. They depend on runtime probes (OQ-ABY-01, -02, -07, -08, -09) and the operator decisions in Wave 2. After Wave 4 they get their own plan revision, using the same order.

## Image generation (the art item)

- **Subjects (15):** 4 potions, 1 ring, 1 wand, 2 scrolls, 3 dark dwarves (warrior, crossbow, runesmith), 1 werewolf, Floating Island and Sprites (which have no art of their own), and the **Dark Queen** (operator idea 2026-12-18, final Abyss boss). The full list with current state is in `critique.md` under "Elements to process".
- **Settings actually used (verified from `tools/zimage_graph.py`, not assumed):** Z-Image Turbo (`z_image_turbo_fp8_e4m3fn.safetensors`), CLIP `qwen_3_4b.safetensors` (type lumina2), VAE `ae.safetensors`, LoRA `elusarca-pixel-art-zimage.safetensors` at 0.8, sampler `lcm`, scheduler `simple`, cfg 1.0, 12 steps, denoise 1.0. The `regenerate` preset's own size is **512x384**; `gen_art.py` forces 320x240 unless `--size 512x384` is passed. The server has no `FastUnsharpSharpen` node, so `sharpen=0`.
- **Operator review of round 1 (2026-12-18):** the Dark Queen "needs some more color"; the dark dwarf crossbow "looks like a rifle". Round 2 (candidate 2) re-prompts both at 512x384; see `critique-todo.md` S1-6. A tiny-seed `harmonise` of the stock dwarf art is the likely cause of the rifle (no crossbow anchor); candidate 2 uses `regenerate` with an explicit crossbow description.
- **Tooling (incumbents only; do not write a second generator):** `tools/zimage_graph.py` (ComfyUI `http://192.168.3.17:8188`, presets `regenerate` for text-to-image and `harmonise` for restyling a seed image), `tools/make_vessel_art.py` (`_write_tga16`, TGA format contract), `tools/install_crafted_art.py` (`--file IDENT=PATH --apply`: the only install path), `tools/csv_to_html.py` (review page, `--sheet`), `tools/build_sprites.py` (map sprites).
- **Driver:** one scratch script, `Scenarios/mom/.tmp/art/gen_art.py`, which imports `zimage_graph` and sets `prompt`/`seed`/`image` per subject. Its spec, prompts and commands are in `critique-todo.md` S1-1..S1-3.
- **Bounds:** round 1 makes 1 candidate per subject (about 14 x 40 s, roughly 10 min). Round 2 makes 2 more only for subjects the operator rejects. Never run more than one ComfyUI job at a time.

## Acceptance for this plan

- Every todo item cites the use case, open question, commit or operator line it serves, and carries a `_Verify:` command.
- No file under `scen0000` or `momjr_csv` changes before Wave 3. Waves 0–2 write only to `.tmp/`, `specs/` and `interpretations.md`.
- A unit, advance or building record is only ever **appended**, never inserted or reordered. The `QUICKSAVE-Freya` save must still load after every Wave 4 change.
- `mom.zip` is rebuilt with `tools/build_mod_zip.py` in the same commit as any `scen0000` change.

## Blockers

- **Wave 2 gate (operator):** art picks, the Dark Queen answers (OQ-ABY-14: appears when the 4th warden dies or at a fixed turn; summoned only or a fifth province-owning boss), and the design decisions in S2-2.
- **Authority conflict to settle before Wave 3:** repo `AGENTS.md` says Codex "never writes Scenarios\mom data or userprofile.txt". Waves 3 and 4 edit `Scenarios\mom\momjr_csv` and the generated `Scenarios\mom\scen0000`. The operator must authorise Codex for those paths, task by task, or name another executor. Codex must not assume that authority.
- Wave 3 may need a harness-repo change (`tools/ctp2_generator.py`); that is a multi-file Ranger task and the most likely place to escalate.
- Untracked in the harness repo and not part of this campaign: `tools/ctp2_generator.py` (`??`, dated 2026-12-10) and the modified `scen0000/default/graphics/tiles/abyss555.til` and `abyss565.til`. Do not commit them without the operator.

## Codex handoff (operator, 2026-12-18)

**Objective in the operator's words:** fold the Abyss brainstorm into `Scenarios\mom` starting from system use cases ("Abyss IS the 2nd plane, no third"); add werewolves, dark dwarves and the Dark Queen; give every item added in recent commits an icon.

**Read first, in order:** this file, `critique-todo.md`, `critique.md` (the Wave 1 receipts at the bottom), `specs/abyss-use-cases.md`, `Scenarios/mom/AGENTS.md`, `last_known_good.md`.

**Dispatch** (repo `AGENTS.md`): `codex exec --dangerously-bypass-approvals-and-sandbox -C "H:/Program Files(x86)/Activision/Call To Power 2" - < <brief>`. Briefs state the goal, repo and branch, exact steps, verdict format and hard limits. Escalation under Codex: up to three attempts, one Oracle consult, up to three more, one `gpt-6.3-astra` consult, up to three final; stop and report after nine.

**Ready for Codex now (no operator input needed):**
- S1-6 art round 2 and any further art rounds through `python -I Scenarios/mom/.tmp/art/gen_art.py` (the ComfyUI host `192.168.3.17:8188` is up since the operator restarted the container with `./start.sh` on 2026-12-18; `Y:\comfyui\output` holds the server's images).
- Review-page rebuild: `python -I Scenarios/mom/.tmp/art/build_review.py`, then republish the artifact `8aa35471-60cd-449a-a0ee-3d2a0ebbc03e` (current link https://claude.ai/artifact/J7wNmm5ZGUkEvPCmcm5Du7).

**Not ready (blocked on the operator):** every Wave 2 item, then Waves 3 and 4.

**Hard limits for every Codex task:** no change to `scen0000` or `momjr_csv` before Wave 3; records append-only (the old `^UNIT_` list must be a prefix of the new one; `QUICKSAVE-Freya` must still load); rebuild `mom.zip` in the same commit as any `scen0000` change; never edit `userprofile.txt`; launch the game only through `tools/uiwalk/uiwalk.py`; do not commit `abyss555.til`, `abyss565.til` or `tools/ctp2_generator.py` unless the task is the generator change; no push unless the operator asks. Report each verify as: command, verbatim decisive line, verdict.

**Done when (operator):** validator 0 failures, new game and Freya save both load, the `j` menu opens, and each new icon is seen in game.

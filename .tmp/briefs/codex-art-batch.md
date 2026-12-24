# Brief: candidate art for new items and new units (scratch only; nothing installed)

Governing intent (operator, 2026-12-18): "generate images for our wands, scrolls, rings, potions and any other elements added in recent commits that we didn't pair with icons", plus "dark dwarves" and "werewolves". Use ComfyUI at http://192.168.3.17:8188 (verified up, version 0.33.2). Candidates go to scratch for the operator to review at SHIPPING size. Nothing is installed, nothing under scen0000 or momjr_csv is edited.

Repo: H:/Program Files(x86)/Activision/Call To Power 2 (tools/ is at the repo root; the mod is Scenarios/mom).

## Subjects (12)
Items (all currently share ICON_UNIT_LAMP; see `git show 49b7322 -- scen0000/default/gamedata/Units.txt` in Scenarios/mom):
1 UNIT_POTION_HEALING   2 UNIT_POTION_POISON   3 UNIT_POTION_GREEK_FIRE   4 UNIT_POTION_TORCH
5 UNIT_RING_MIGHT   6 UNIT_WAND_FIREBALLS   7 UNIT_SCROLL_FIREBALL   8 UNIT_SCROLL_LIGHTNING
New units: 9 Dark Dwarf Warrior   10 Dark Dwarf Crossbow   11 Dark Dwarf Runesmith   12 Werewolf
Seed for 9-11: the existing Dwarf Warrior / Crossbow / Runesmith art (find it under Scenarios/mom/scen0000/default/graphics/pictures and the icon TGAs). Dark = grim, ashen skin, blackened iron, ember-lit.

## Audit first (report only)
List every ICON_ reference added in commits since 2026-12-01 in Scenarios/mom that resolves to ICON_UNIT_LAMP or to a file that does not exist. Report the list at the top of the review file; add any extra subjects it finds to the batch (cap the whole batch at 16).

## How (incumbents; do not write a second generator)
- Read tools/zimage_graph.py (presets, `--run IMAGE --out`), tools/make_vessel_art.py (the Lamp was authored as code; reuse its `_write_tga16` and its format contract) and the lessons in memory-bank notes named ctp2-crispness-comes-from-the-downsample and feedback-judge-art-at-shipping-size.
- Items: author a simple seed with the make_vessel_art approach (a clear silhouette per item), then restyle it through the zimage_graph `regenerate` preset so the items match the unit art. Units 9-12: seed from the existing dwarf art or a rough silhouette, preset `regenerate` or `harmonise`.
- Final step per image: ONE BOX downsample, no LANCZOS. Background is the exact key colour (0,0,0); outlines must not be pure black. Output format for the icon candidate: 160x120, 16bpp ARGB1555, 18-byte header, descriptor byte 0, no footer (38418 bytes). Also save a PNG copy of each.
- Up to 3 candidates per subject. Pick nothing: the operator chooses.

## Bounds (Article VII)
- Time the FIRST image end to end and print it. Compute the ETA for the whole batch. If the ETA is over 15 minutes, cut to 1 candidate per subject and say so.
- Stop at 15 minutes of wall time in any case. Save each image the moment it is made (resume by skipping existing files).
- Run one ComfyUI job at a time.

## Output (the only places you may write)
- Scenarios/mom/.tmp/art/<subject>/cand_N.png and cand_N.tga
- Scenarios/mom/.tmp/art/review.html: a single page with each subject's candidates shown at TRUE shipping size (icons are shown at 96x72 CSS pixels with image-rendering: pixelated) and again at 4x, plus the audit list on top. Include the sprite-sheet column only if a sheet exists; do not make one.
- Scenarios/mom/.tmp/art/RESULT.md: counts, per-image seconds, the exact commands run, anything that failed.

## Verdict format
Per subject: candidates produced / failed. Then totals and the measured seconds per image. If a step fails, report the exact error line; do not retry the same call more than twice.

## Hard limits
No git commit or push. No edit outside Scenarios/mom/.tmp/art/. No edit of tools/ (write any new helper inside .tmp/art/). No deletes. No game launch. Do not change any ComfyUI saved workflow.

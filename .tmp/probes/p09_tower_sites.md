# P09 — Warden sites on the MoM scenario map

Question: how many sites can hold an Abyss warden (Lich/Vampire)? Design wants 4 on the Abyss plane.

## Result: NOT DETERMINABLE STATICALLY — NOT TESTED

## 1. Scenario map / save
- scen0000/ contains: default/, english/, scenario.txt, scenicon.tga, ae_mod_readme.txt. No savegame.c2g, no *.map anywhere within depth 3.
- Map is generated at game start; no pre-built map to read. No site positions readable without the game.

## 2. Tower / portal records in gamedata
- Hits per file: Wonder.txt 6, tileimp.txt 4, uniticon.txt 3, wondericon.txt 2. No .slc hits. (terrain.txt 0 for tower/portal.)
- Verbatim:
  - tileimp.txt:1340: `## Plane portal (DM-ENG-REQ-027..030): same x,y on every plane; any army crosses with the plane key ##`
  - tileimp.txt:1342: `TILEIMP_PLANE_PORTAL {`
  - tileimp.txt:1355: `      IsPlanePortal`
  - Wonder.txt:90: `WONDER_MYSTIC_XS_TOWER {`
  - Wonder.txt:164: `WONDER_MESMERS_TOWER {`
- Wonder hits are unrelated wonders. No record defines a leftover-tower / warden site count.

## 3. Goody huts and warden-site definition
- Hut frequency: Const.txt 0 hits, const.txt 0 hits. terrain.txt has HutTilesetIndexA/B only (tile art indices, not frequency). Hut placement is generator-side, not in these files.
- specs/abyss-use-cases.md:155: `1. When the stage reaches discovery, the system holds the warden sites (leftover towers) as guarded and neutral.`
- specs/abyss-use-cases.md:158: `4. When the stage reaches bosses, the system sets each of the four bosses as the owner of one warden site.`
- specs/abyss-use-cases.md:341 (OQ-ABY-21): `How many warden sites exist? Only Lich and Vampire own provinces (operator 2026-12-19). Is the count two Lich and two Vampire, or does it include the wandering Death Knight and Dracolich bosses? ... this is unconfirmed.`
- specs/dual-maps.md:21 has no warden-site count.

## Verdict for D3
- D3 (4 sites): NOT TESTED. The count is unconfirmed in spec (OQ-ABY-21, operator decision) and the map is generated at runtime.
- Runtime check that answers it: start a new game on scen0000, count tower/warden-site tiles on the Abyss plane (or log the site count at the discovery stage), and compare to 4. Fewer than 4 reopens D3.

"""build_review.py - one self-contained review page for the art candidates.

NO GOVERNING SPEC. Basis: operator rules "judge art at SHIPPING size, never zoomed" and
"always provide the sprite sheet with the html each pass" (memory notes, 2026-09), plus
plan.md todo S1-3. Scratch tool: reads .tmp/art/**, writes .tmp/art/review.html only.

Each row shows: the candidate at TRUE shipping size (96x72 CSS px, pixelated) and at 4x,
beside the art it would replace (ICON_UNIT_LAMP for items, the existing dwarf icon for the
dark dwarves). A contact sheet of every candidate sits at the top.
Usage: python -I build_review.py
Guarantee: images are embedded as base64, so the page works as a single file or artifact.
"""
from __future__ import annotations

import base64
import csv
import io
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
PICTURES = Path("H:/Program Files(x86)/Activision/Call To Power 2/Scenarios/mom/scen0000/default/graphics/pictures")
REPLACES = {
    "icon": "ICON_UNIT_LAMP.tga",
    "DARK_DWARF_WARRIOR": "ICON_UNIT_DWARF_WARRIOR.tga",
    "DARK_DWARF_CROSSBOW": "ICON_UNIT_DWARF_CROSSBOW.TGA",
    "DARK_DWARF_RUNESMITH": "ICON_UNIT_DWARF_RUNESMITH.tga",
}


def data_uri(image: Image.Image) -> str:
    buffer = io.BytesIO()
    image.convert("RGB").save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def replaces_for(row: dict) -> Image.Image | None:
    name = REPLACES.get(row["subject"]) or (REPLACES["icon"] if row["family"] == "icon" else None)
    return Image.open(PICTURES / name) if name else None


def main() -> int:
    with open(HERE / "subjects.csv", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    found = [(r, sorted((HERE / r["subject"]).glob("cand_*.png"))) for r in rows]
    found = [(r, [p for p in paths if "_raw" not in p.name]) for r, paths in found]

    sheet_images = [Image.open(paths[0]) for _, paths in found if paths]
    columns = 7
    sheet = Image.new("RGB", (columns * 160, ((len(sheet_images) + columns - 1) // columns) * 120), (0, 0, 0))
    for index, image in enumerate(sheet_images):
        sheet.paste(image.convert("RGB"), ((index % columns) * 160, (index // columns) * 120))

    cells = []
    for row, paths in found:
        if not paths:
            cells.append(f"<tr><td>{row['subject']}</td><td colspan=3>NO CANDIDATE</td></tr>")
            continue
        replaced = replaces_for(row)
        old = (f"<img class=px src='{data_uri(replaced)}' width=96 height=72>"
               if replaced else "<em>no current art</em>")
        for path in paths:
            uri = data_uri(Image.open(path))
            cells.append(
                f"<tr><td><b>{row['subject']}</b><br>{path.stem}<br><small>{row['family']}, {row['mode']}</small></td>"
                f"<td><img class=px src='{uri}' width=96 height=72><br><small>96x72 (shipping)</small></td>"
                f"<td><img class=px src='{uri}' width=384 height=288><br><small>4x</small></td>"
                f"<td>{old}<br><small>replaces</small></td></tr>")

    html = ("<!DOCTYPE html><meta charset=utf-8><title>MoM art candidates, round 1</title>"
            "<meta name='claude:search' content='A review sheet of pixel-art icon candidates for a fantasy strategy "
            "game mod: potions, a ring, a wand, scrolls and dark dwarves. Each candidate is shown at true "
            "96x72 shipping size and at 4x beside the art it would replace. Dark grid layout.'>"
            "<style>body{background:#202020;color:#ddd;font:14px sans-serif;margin:16px}"
            "table{border-collapse:collapse}td{padding:8px;border:1px solid #444;vertical-align:top}"
            ".px{image-rendering:pixelated;background:#000}</style>"
            "<h1>MoM art candidates, round 1 (judge at 96x72)</h1>"
            "<p>Background is the exact key colour (0,0,0). Tell me which candidate to keep per subject, "
            "or which to redo and what to change.</p>"
            f"<h2>Sheet (all candidates, 160x120 each)</h2><img class=px src='{data_uri(sheet)}'>"
            f"<h2>Candidates</h2><table>{''.join(cells)}</table>")
    out = HERE / "review.html"
    out.write_text(html, encoding="utf-8")
    print(f"{out} {out.stat().st_size} bytes, {len(found)} subjects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

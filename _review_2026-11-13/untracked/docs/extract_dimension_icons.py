"""Extract icons for all dimensions (advances, buildings, terrain) from named TGA files."""
import csv
import struct
from pathlib import Path
from PIL import Image
import numpy as np

TGA_DIR = Path(__file__).parent.parent / "scen0000" / "default" / "graphics" / "pictures"
CSV_DIR = Path(__file__).parent.parent / "tools" / "momjr_csv"
IMG_DIR = Path(__file__).parent / "img"


def read_tga_rgb(path):
    with open(path, "rb") as f:
        data = f.read()
    id_len = data[0]
    w = struct.unpack_from("<H", data, 12)[0]
    h = struct.unpack_from("<H", data, 14)[0]
    if data[16] != 16:
        return None
    ps = 18 + id_len
    img = Image.new("RGB", (w, h), (0, 0, 0))
    px = img.load()
    for y in range(h):
        for x in range(w):
            off = ps + ((h - 1 - y) * w + x) * 2
            if off + 2 > len(data):
                break
            val = struct.unpack_from("<H", data, off)[0]
            px[x, y] = (((val >> 10) & 0x1F) * 255 // 31,
                        ((val >> 5) & 0x1F) * 255 // 31,
                        (val & 0x1F) * 255 // 31)
    return img


def make_icon(img, out_path, size=(80, 80)):
    canvas = Image.new("RGB", (size[0] + 10, size[1] + 10), (24, 24, 24))
    img.thumbnail(size, Image.NEAREST)
    x = (canvas.width - img.width) // 2
    y = (canvas.height - img.height) // 2
    canvas.paste(img, (x, y))
    canvas.save(out_path)


def extract_advances():
    out = IMG_DIR / "advances"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    with open(CSV_DIR / "advances.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            icon_id = r.get("icon", "").strip()
            if not icon_id:
                continue
            tga_path = TGA_DIR / f"{icon_id}.tga"
            if not tga_path.exists():
                # Try uppercase
                tga_path = TGA_DIR / f"{icon_id}.TGA"
            if not tga_path.exists():
                continue
            img = read_tga_rgb(tga_path)
            if img:
                slug = icon_id.replace("ICON_ADVANCE_", "").lower()
                make_icon(img, out / f"{slug}.png")
                count += 1
    print(f"  Advances: {count} icons")


def extract_buildings():
    out = IMG_DIR / "buildings"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    with open(CSV_DIR / "improvements.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            icon_id = r.get("icon", "").strip()
            if not icon_id:
                continue
            tga_path = TGA_DIR / f"{icon_id}.tga"
            if not tga_path.exists():
                tga_path = TGA_DIR / f"{icon_id}.TGA"
            if not tga_path.exists():
                continue
            img = read_tga_rgb(tga_path)
            if img:
                slug = icon_id.replace("ICON_IMPROVE_", "").lower()
                make_icon(img, out / f"{slug}.png")
                count += 1
    print(f"  Buildings: {count} icons")


def extract_terrain():
    out = IMG_DIR / "terrain"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    with open(CSV_DIR / "terrain.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            icon_id = r.get("icon", "").strip()
            if not icon_id:
                continue
            tga_path = TGA_DIR / f"{icon_id}.tga"
            if not tga_path.exists():
                tga_path = TGA_DIR / f"{icon_id}.TGA"
            if not tga_path.exists():
                continue
            img = read_tga_rgb(tga_path)
            if img:
                slug = icon_id.replace("ICON_TERRAIN_", "").lower()
                make_icon(img, out / f"{slug}.png")
                count += 1
    print(f"  Terrain: {count} icons")


if __name__ == "__main__":
    print("Extracting dimension icons...")
    extract_advances()
    extract_buildings()
    extract_terrain()
    print("Done.")

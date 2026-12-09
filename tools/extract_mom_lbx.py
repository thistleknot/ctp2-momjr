#!/usr/bin/env python3
"""Extract Master of Magic (MS-DOS) LBX graphics assets to PNGs.

Binary references:
  - ReMoM-source/MoM/src/LOADER.c (Terrain_Init, LBX_Load)
  - ReMoM-source/MoM/src/MainScr_Maps.c (terrain_lbx_000 EMM page/offset math)
  - ReMoM-source/MoM/src/TerrType.h (Myrror wp=1 offset = 762)

Extracts:
  - terrain.lbx (Myrror wp=1 tiles at lookup offset 762..1523)
  - mapback.lbx (magic nodes 63-67, towers 69-70, lairs 71-75, minerals 78-86)
  - chriver.lbx (chaos river / lava / curse overlays)
using the 256-color VGA palette from fonts.lbx entry 2 (6-bit DAC -> 8-bit RGB).
"""

from __future__ import annotations

import argparse
import os
import struct
from pathlib import Path
from typing import List, Optional, Tuple

from PIL import Image


LBX_MAGIC = 0xFEAD
MYRROR_TERRAIN_BASE = 762
TERRAIN_TILE_STRIDE = 384
EMM_PAGE_SIZE = 16384
TERRAIN_HEAD_OFFSET = 0xC0


def read_lbx_entries(path: Path) -> List[bytes]:
    data = path.read_bytes()
    count, magic, _unk = struct.unpack_from("<HHH", data, 0)
    if magic != LBX_MAGIC:
        raise ValueError(f"{path}: unexpected LBX magic 0x{magic:04X} (expected 0x{LBX_MAGIC:04X})")
    offsets = struct.unpack_from(f"<{count + 1}I", data, 8)
    return [data[offsets[i] : offsets[i + 1]] for i in range(count)]


def load_mom_palette(fonts_lbx: Path, palette_entry: int = 2) -> List[Tuple[int, int, int]]:
    entries = read_lbx_entries(fonts_lbx)
    raw = entries[palette_entry]
    if len(raw) < 768:
        raise ValueError(f"{fonts_lbx}[{palette_entry}] too short for 256*3 palette: {len(raw)}")
    palette: List[Tuple[int, int, int]] = []
    for i in range(256):
        r6, g6, b6 = raw[i * 3], raw[i * 3 + 1], raw[i * 3 + 2]
        r8 = (r6 << 2) | (r6 >> 4)
        g8 = (g6 << 2) | (g6 >> 4)
        b8 = (b6 << 2) | (b6 >> 4)
        palette.append((r8, g8, b8))
    return palette


def decode_flic_frames(entry: bytes, palette: List[Tuple[int, int, int]]) -> List[Image.Image]:
    if len(entry) < 18:
        return []
    width, height, _cur_frame, num_frames, _loop_frame = struct.unpack_from("<HHHHH", entry, 0)
    if width == 0 or height == 0 or num_frames == 0:
        return []
    frame_offsets = struct.unpack_from(f"<{num_frames + 1}I", entry, 18)

    # Persistent canvas for delta frames across animations.
    canvas = [[None for _ in range(width)] for _ in range(height)]
    frames: List[Image.Image] = []

    for fi in range(num_frames):
        fd = entry[frame_offsets[fi] : frame_offsets[fi + 1]]
        if not fd:
            continue
        frame_type = fd[0]
        if frame_type == 0x00:
            # Full-frame reset
            canvas = [[None for _ in range(width)] for _ in range(height)]

        pos = 1
        col = 0
        while pos < len(fd) and col < width:
            op = fd[pos]
            if op == 0xFF:
                pos += 1
                col += 1
            elif op in (0x00, 0x80):
                clen = fd[pos + 1]
                cend = pos + 2 + clen
                p = pos + 2
                y = 0
                while p < cend:
                    if op == 0x00:
                        rlen = fd[p]
                        yoff = fd[p + 1]
                        p += 2
                        y += yoff
                        for k in range(rlen):
                            if 0 <= y < height:
                                canvas[y][col] = fd[p + k]
                            y += 1
                        p += rlen
                    else:
                        elen = fd[p]
                        yoff = fd[p + 1]
                        p += 2
                        y += yoff
                        end_p = p + elen
                        while p < end_p:
                            b = fd[p]
                            p += 1
                            if b >= 0xE0:
                                cnt = b - 0xDF
                                pix = fd[p]
                                p += 1
                                for _ in range(cnt):
                                    if 0 <= y < height:
                                        canvas[y][col] = pix
                                    y += 1
                            else:
                                if 0 <= y < height:
                                    canvas[y][col] = b
                                y += 1
                pos = cend
                col += 1
            else:
                raise ValueError(f"Unknown FLIC column opcode 0x{op:02X} at pos={pos}")

        img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        px = img.load()
        for yy in range(height):
            for xx in range(width):
                idx = canvas[yy][xx]
                if idx is not None:
                    r, g, b = palette[idx]
                    px[xx, yy] = (r, g, b, 255)
        frames.append(img)

    return frames


def extract_terrain_myrror(
    terrain_lbx: Path,
    palette: List[Tuple[int, int, int]],
    out_dir: Path,
) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = read_lbx_entries(terrain_lbx)
    e0, e1 = entries[0], entries[1]
    count = 0
    for local_idx in range(MYRROR_TERRAIN_BASE):
        lookup_idx = MYRROR_TERRAIN_BASE + local_idx
        b0 = e1[lookup_idx * 2]
        b1 = e1[lookup_idx * 2 + 1]
        page = b0 & 0x7F
        if page == 0:
            off = TERRAIN_HEAD_OFFSET + (b1 - 2) * TERRAIN_TILE_STRIDE
        else:
            off = (page * EMM_PAGE_SIZE) + (b1 * TERRAIN_TILE_STRIDE) - TERRAIN_HEAD_OFFSET - TERRAIN_TILE_STRIDE
        w, h = struct.unpack_from("<HH", e0, off)
        if (w, h) != (20, 18):
            raise ValueError(f"Unexpected terrain tile dims {(w, h)} at index {lookup_idx}")
        pixels = e0[off + 16 : off + 16 + w * h]
        img = Image.new("RGBA", (w, h), (0, 0, 0, 255))
        px = img.load()
        for yy in range(h):
            for xx in range(w):
                r, g, b = palette[pixels[yy * w + xx]]
                px[xx, yy] = (r, g, b, 255)
        img.save(out_dir / f"myrror_{local_idx:03d}.png")
        count += 1
    return count


def extract_flic_entries(
    lbx_path: Path,
    indices: List[int],
    palette: List[Tuple[int, int, int]],
    out_dir: Path,
    prefix: str,
) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = read_lbx_entries(lbx_path)
    saved = 0
    for idx in indices:
        if idx < 0 or idx >= len(entries):
            continue
        frames = decode_flic_frames(entries[idx], palette)
        if not frames:
            continue
        frames[0].save(out_dir / f"{prefix}_{idx:03d}.png")
        saved += 1
        for fi, frame in enumerate(frames):
            if len(frames) > 1:
                frame.save(out_dir / f"{prefix}_{idx:03d}_f{fi}.png")
    return saved


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract MoM LBX terrain/mapback/chriver assets to PNGs.")
    parser.add_argument("--mom-dir", type=Path, default=Path(r"H:\mom\msdos_mom"))
    parser.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "extracted_mom")
    args = parser.parse_args()

    palette = load_mom_palette(args.mom_dir / "fonts.lbx", 2)

    n_terrain = extract_terrain_myrror(
        args.mom_dir / "terrain.lbx",
        palette,
        args.out_dir / "terrain_myrror",
    )
    mapback_indices = (
        list(range(63, 68))   # magic nodes
        + [69, 70]            # towers (unowned / owned)
        + list(range(71, 76)) # lairs
        + list(range(78, 87)) # minerals
    )
    n_mapback = extract_flic_entries(
        args.mom_dir / "mapback.lbx",
        mapback_indices,
        palette,
        args.out_dir / "mapback",
        "mapback",
    )
    n_chriver = extract_flic_entries(
        args.mom_dir / "chriver.lbx",
        list(range(33)),
        palette,
        args.out_dir / "chriver",
        "chriver",
    )
    print(f"Extracted: terrain_myrror={n_terrain}, mapback={n_mapback}, chriver={n_chriver} -> {args.out_dir}")


if __name__ == "__main__":
    main()

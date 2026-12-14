#!/usr/bin/env python3
"""Convert extracted MoM Myrror PNGs into CTP2 16-bit TGAs and pack abyss555.til / abyss565.til.

Reads:
  - tools/extracted_mom/terrain_myrror/myrror_*.png
  - tools/extracted_mom/mapback/mapback_069.png (Tower of Wizardry -> TilesetIndex 79 portal)
  - tools/extracted_mom/chriver/chriver_*.png (Chaos/lava river overlays)
  - Base game gtset555.til / gtset565.til as structural template (transforms, transitions, megatiles)

Outputs:
  - tools/extracted_mom/tga/{TILE*.tga (94x72), RIVE*.tga (94x68), TIMP0079.tga (94x59)}
  - scen0000/default/graphics/tiles/abyss555.til
  - scen0000/default/graphics/tiles/abyss565.til
"""

from __future__ import annotations

import argparse
import struct
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image


TILE_WIDTH = 94
TILE_HEIGHT = 48
TILE_GRID_HEIGHT = 72
RIVE_HEIGHT = 68
TIMP_HEIGHT = 59

K_16_SKIP = 0x0000
K_16_COLORIZE = 0x03FF
K_16_SHADOW = 0x7C1F

K_TILE_SKIP_RUN_ID = 0x0A
K_TILE_COLORIZE_RUN_ID = 0x0B
K_TILE_COPY_RUN_ID = 0x0C
K_TILE_SHADOW_RUN_ID = 0x0D
K_TILE_EOLN_ID = 0xE0

# Map CTP2 TerrainRecord::TilesetIndex (baseType 1..26) -> MoM TerrType.h local indices (0..761)
BASE_TYPE_TO_MOM_TILES: Dict[int, List[int]] = {
    1:  [162],                                # TERRAIN_PLAINS -> Myrror Grasslands
    2:  [167],                                # TERRAIN_TUNDRA -> Myrror Tundra
    3:  [167],                                # TERRAIN_GLACIER -> Myrror Frozen Tundra
    4:  [162],                                # TERRAIN_GRASSLAND -> Myrror Grasslands
    5:  [165],                                # TERRAIN_DESERT -> Myrror Desert
    6:  [166],                                # TERRAIN_SWAMP -> Myrror Swamp
    7:  [183],                                # TERRAIN_JUNGLE -> Myrror Jungle
    8:  [164],                                # TERRAIN_MOUNTAIN -> Myrror Mountains
    9:  [171],                                # TERRAIN_HILL -> Myrror Hills
    10: [168],                                # TERRAIN_WATER_SHALLOW -> Solid Myrror Ocean
    11: [168],                                # TERRAIN_WATER_DEEP -> Solid Myrror Ocean
    12: [179],                                # TERRAIN_WATER_VOLCANO -> Myrror Volcano
    13: [197],                                # TERRAIN_WATER_BEACH -> Myrror Shallow Coastal Water
    14: [197, 168],                           # TERRAIN_WATER_SHELF -> Myrror Shelf/Ocean
    15: [168],                                # TERRAIN_WATER_TRENCH -> Solid Myrror Ocean
    16: [179, 168],                           # TERRAIN_WATER_RIFT -> Myrror Volcano/Ocean
    17: [179, 165],                           # TERRAIN_DEAD -> Myrror Volcano/Desert
    18: [171],                                # TERRAIN_BROWN_HILL -> Myrror Hills
    19: [164],                                # TERRAIN_BROWN_MOUNTAIN -> Myrror Mountains
    20: [171],                                # TERRAIN_WHITE_HILL -> Myrror Hills
    21: [164],                                # TERRAIN_WHITE_MOUNTAIN -> Myrror Mountains
    22: [163],                                # TERRAIN_FOREST -> Myrror Forest
    23: [197, 168],                           # TERRAIN_WATER_KELP -> Myrror Coastal/Ocean
    24: [197, 168],                           # TERRAIN_WATER_REEF -> Myrror Coastal/Ocean
    25: [168],                                # TERRAIN_SPECIAL1 -> Myrror Ocean/Node
    26: [168],                                # TERRAIN_SPECIAL2 -> Myrror Ocean/Node
}


def start_pixel(y: int) -> int:
    return 2 * (23 - y) if y < 24 else 2 * (y - 24)


def rgb_to_555(r: int, g: int, b: int, min_val: int = 4) -> int:
    val = ((r >> 3) << 10) | ((g >> 3) << 5) | (b >> 3)
    if val < min_val:
        val = 0x0421  # dark non-zero pixel (>= 4 so it is never a transition marker 0..3)
    if val == K_16_SHADOW or val == 0x7C1E:
        val = (30 << 10) | (2 << 5) | 30
    elif val == K_16_COLORIZE:
        val ^= 0x0001
    return val


def convert_555_to_565(p555: int) -> int:
    return ((p555 & 0x7FE0) << 1) | (p555 & 0x001F)


def _sample_with_fallback(
    px, w: int, h: int, fpx, fw: int, fh: int, u: float, v: float
) -> Tuple[float, float, float]:
    r, g, b, a = px[min(max(int(u * w), 0), w - 1), min(max(int(v * h), 0), h - 1)]
    if a < 128 or (r < 10 and g < 10 and b < 10):
        r, g, b, _ = fpx[min(max(int(u * fw), 0), fw - 1), min(max(int(v * fh), 0), fh - 1)]
    return float(r), float(g), float(b)


def _sample_seamless_rgb(
    px, w: int, h: int, fpx, fw: int, fh: int, u: float, v: float, margin: float = 0.18
) -> Tuple[float, float, float]:
    """Sample (u, v) with separable edge crossfade so u=0<->1 and v=0<->1 tile seamlessly."""
    du = min(u, 1.0 - u)
    dv = min(v, 1.0 - v)
    su = 0.5 * (margin - du) / margin if du < margin else 0.0
    sv = 0.5 * (margin - dv) / margin if dv < margin else 0.0

    def sample_u(uu: float, vv: float) -> Tuple[float, float, float]:
        c0 = _sample_with_fallback(px, w, h, fpx, fw, fh, uu, vv)
        if su <= 0.0:
            return c0
        c1 = _sample_with_fallback(px, w, h, fpx, fw, fh, 1.0 - uu, vv)
        return (
            c0[0] * (1.0 - su) + c1[0] * su,
            c0[1] * (1.0 - su) + c1[1] * su,
            c0[2] * (1.0 - su) + c1[2] * su,
        )

    c_uv = sample_u(u, v)
    if sv <= 0.0:
        return c_uv
    c_u1v = sample_u(u, 1.0 - v)
    return (
        c_uv[0] * (1.0 - sv) + c_u1v[0] * sv,
        c_uv[1] * (1.0 - sv) + c_u1v[1] * sv,
        c_uv[2] * (1.0 - sv) + c_u1v[2] * sv,
    )


def warp_mom_to_diamond_rgb(
    img: Image.Image, fallback_img: Image.Image
) -> Tuple[List[Tuple[float, float, float]], List[Tuple[float, float]]]:
    """Warp a MoM tile into CTP2's 2304-pixel diamond as seamless RGB floats + (u, v) coords."""
    w, h = img.size
    fw, fh = fallback_img.size
    px = img.load()
    fpx = fallback_img.load()
    rgb_out: List[Tuple[float, float, float]] = []
    uv_out: List[Tuple[float, float]] = []
    for y in range(TILE_HEIGHT):
        sx = start_pixel(y)
        ex = TILE_WIDTH - sx
        for x in range(sx, ex):
            dx = (x - 47.0) / 47.0
            dy = (y - 24.0) / 24.0
            u = min(max((dx + dy + 1.0) * 0.5, 0.0), 0.999)
            v = min(max((dy - dx + 1.0) * 0.5, 0.0), 0.999)
            rgb_out.append(_sample_seamless_rgb(px, w, h, fpx, fw, fh, u, v))
            uv_out.append((u, v))
    assert len(rgb_out) == 2304
    return rgb_out, uv_out


def warp_mom_to_diamond_555(img: Image.Image, fallback_img: Image.Image) -> List[int]:
    """Warp a MoM tile into CTP2's 2304-pixel isometric diamond (seamless RGB555)."""
    rgb_out, _ = warp_mom_to_diamond_rgb(img, fallback_img)
    return [rgb_to_555(int(round(r)), int(round(g)), int(round(b)), min_val=4) for r, g, b in rgb_out]


def encode_tile_16(pixels_555: List[int], width: int, height: int) -> bytes:
    """Exact Python equivalent of tileutils_EncodeTile16 (RGB555 input)."""
    row_offsets: List[int] = []
    data_words: List[int] = []
    first_non_empty = -1
    last_non_empty = -1

    for y in range(height):
        row = pixels_555[y * width : (y + 1) * width]
        start_word_idx = len(data_words)
        pos = 0
        empty = False

        while pos < width:
            pix = row[pos]
            if pix == K_16_SKIP:
                run_len = 0
                while pos < width and row[pos] == K_16_SKIP:
                    pos += 1
                    run_len += 1
                if run_len < width:
                    tag = (K_TILE_SKIP_RUN_ID << 8) | run_len
                    if pos >= width:
                        tag |= K_TILE_EOLN_ID << 8
                    data_words.append(tag)
                else:
                    empty = True
            elif pix == K_16_COLORIZE:
                run_len = 0
                while pos < width and row[pos] == K_16_COLORIZE:
                    pos += 1
                    run_len += 1
                tag = (K_TILE_COLORIZE_RUN_ID << 8) | run_len
                if pos >= width:
                    tag |= K_TILE_EOLN_ID << 8
                data_words.append(tag)
            elif pix == K_16_SHADOW:
                run_len = 0
                while pos < width and row[pos] == K_16_SHADOW:
                    pos += 1
                    run_len += 1
                tag = (K_TILE_SHADOW_RUN_ID << 8) | run_len
                if pos >= width:
                    tag |= K_TILE_EOLN_ID << 8
                data_words.append(tag)
            else:
                run_pixels: List[int] = []
                while pos < width and row[pos] not in (K_16_SKIP, K_16_SHADOW, K_16_COLORIZE):
                    run_pixels.append(row[pos])
                    pos += 1
                tag = (K_TILE_COPY_RUN_ID << 8) | len(run_pixels)
                if pos >= width:
                    tag |= K_TILE_EOLN_ID << 8
                data_words.append(tag)
                data_words.extend(run_pixels)

        if not empty:
            if first_non_empty == -1:
                first_non_empty = y
            row_offsets.append(start_word_idx)
            last_non_empty = y
        else:
            if first_non_empty != -1:
                row_offsets.append(0xFFFF)

    if last_non_empty == -1:
        raise ValueError("Cannot encode completely empty tile")

    trimmed_offsets = row_offsets[: last_non_empty - first_non_empty + 1]
    header = struct.pack(f"<HH{len(trimmed_offsets)}H", first_non_empty, last_non_empty, *trimmed_offsets)
    body = struct.pack(f"<{len(data_words)}H", *data_words) if data_words else b""
    return header + body


def convert_rle_555_to_565(blob: bytes) -> bytes:
    """Exact Python equivalent of tileutils_ConvertPixelFormatFrom555."""
    if not blob:
        return blob
    words = list(struct.unpack(f"<{len(blob) // 2}H", blob))
    start = words[0]
    end = words[1]
    table_len = end - start + 1
    data_start = 2 + table_len
    for j in range(table_len):
        rel = words[2 + j]
        if rel == 0xFFFF:
            continue
        idx = data_start + rel
        while True:
            tag = words[idx]
            idx += 1
            run_id = (tag & 0x0F00) >> 8
            if run_id == K_TILE_COPY_RUN_ID:
                cnt = tag & 0x00FF
                for k in range(cnt):
                    words[idx + k] = convert_555_to_565(words[idx + k])
                idx += cnt
            if (tag & 0xF000) != 0:
                break
    return struct.pack(f"<{len(words)}H", *words)


def write_tga16(path: Path, pixels_555: List[int], width: int, height: int) -> None:
    """Write a 16-bit uncompressed TGA (imgtype=2, top-down)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    # descriptor bit 5 (0x20) = top-to-bottom origin
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, width, height, 16, 0x20)
    body = struct.pack(f"<{len(pixels_555)}H", *pixels_555)
    path.write_bytes(header + body)


def sprite_to_timp_555(sprite: Image.Image, width: int, height: int) -> List[int]:
    """Scale a MoM sprite cleanly onto a centered width x height canvas (RGB555, 0x0000=skip)."""
    sw, sh = sprite.size
    scale = min((width - 8) / sw, (height - 6) / sh, 3.0)
    nw, nh = max(1, int(round(sw * scale))), max(1, int(round(sh * scale)))
    resized = sprite.resize((nw, nh), Image.Resampling.LANCZOS if max(sw, sh) > 64 else Image.Resampling.NEAREST)
    ox = (width - nw) // 2
    oy = (height - nh) // 2
    canvas = [K_16_SKIP] * (width * height)
    px = resized.load()
    for yy in range(nh):
        for xx in range(nw):
            r, g, b, a = px[xx, yy]
            if a >= 128:
                canvas[(oy + yy) * width + (ox + xx)] = rgb_to_555(r, g, b, min_val=1)
    return canvas


def build_til_pair(
    gtset555_path: Path,
    gtset565_path: Path,
    extracted_dir: Path,
    out_tiles_dir: Path,
    tga_out_dir: Path,
) -> Tuple[int, int]:
    d555 = gtset555_path.read_bytes()
    d565 = gtset565_path.read_bytes()

    # Load extracted MoM terrain PNGs (prefer ComfyUI upscaled/ when present)
    mom_terrain: Dict[int, Image.Image] = {}
    for idx in range(762):
        up_p = extracted_dir / "upscaled" / f"myrror_{idx:03d}.png"
        p = extracted_dir / "terrain_myrror" / f"myrror_{idx:03d}.png"
        if up_p.exists():
            mom_terrain[idx] = Image.open(up_p).convert("RGBA").resize((94, 94), Image.Resampling.LANCZOS)
        elif p.exists():
            mom_terrain[idx] = Image.open(p).convert("RGBA")

    # Load chriver PNGs (non-empty)
    chriver_imgs = [
        Image.open(p).convert("RGBA")
        for p in sorted((extracted_dir / "chriver").glob("chriver_???.png"))
    ]
    # Load Tower of Wizardry (prefer ComfyUI upscaled/mapback_069.png when present)
    up_tower = extracted_dir / "upscaled" / "mapback_069.png"
    tower_path = up_tower if up_tower.exists() else (extracted_dir / "mapback" / "mapback_069.png")
    tower_img = Image.open(tower_path).convert("RGBA")

    # Parse gtset555.til structure
    off = 0
    num_transforms = struct.unpack_from("<H", d555, off)[0]
    transforms_end = 2 + num_transforms * 30
    transforms_blob = d555[off:transforms_end]
    off = transforms_end

    trans_count, trans_size = struct.unpack_from("<II", d555, off)
    transitions_end = off + 8 + trans_count * (4 + 4 * trans_size)
    trans_pairs: List[Tuple[int, int]] = []
    toff = off + 8
    for _ in range(trans_count):
        f_bt, t_bt = struct.unpack_from("<hh", d555, toff)
        trans_pairs.append((f_bt, t_bt))
        toff += 4 + 4 * trans_size
    off = transitions_end

    base_count = struct.unpack_from("<I", d555, off)[0]
    off += 4

    # Precompute seamless RGB diamonds per btype and extract the 4x352 transition pixel indices from tile 1
    btype_rgb: Dict[int, List[Tuple[float, float, float]]] = {}
    diamond_uvs: List[Tuple[float, float]] = []
    for bt, choices in BASE_TYPE_TO_MOM_TILES.items():
        fb = 168 if bt in (10, 11, 13, 14, 15, 16, 23, 24) else 162
        rgb_list, uv_list = warp_mom_to_diamond_rgb(mom_terrain[choices[0]], mom_terrain[fb])
        btype_rgb[bt] = rgb_list
        if not diamond_uvs:
            diamond_uvs = uv_list

    # Read first BaseTile (tnum=1, flags=15) to get the exact 352 pixel indices for each edge k=0..3
    _t1_num, _t1_bt, _t1_fl, t1_len = struct.unpack_from("<HBBH", d555, off)
    t1_words = struct.unpack(f"<{t1_len // 2}H", d555[off + 6 : off + 6 + t1_len])
    edge_indices: List[List[int]] = [[p for p, w in enumerate(t1_words) if w == k] for k in range(4)]
    expected_pix = trans_size // 2
    assert all(len(idxs) == expected_pix for idxs in edge_indices), "Unexpected template transition mask size"

    # Synthesize Myrror-native transitions (555 and 565) instead of copying Arcanus gtset transitions
    trans_555_chunks = [struct.pack("<II", trans_count, trans_size)]
    trans_565_chunks = [struct.pack("<II", trans_count, trans_size)]
    trans_band = 0.30
    for f_bt, t_bt in trans_pairs:
        hdr = struct.pack("<hh", f_bt, t_bt)
        trans_555_chunks.append(hdr)
        trans_565_chunks.append(hdr)
        f_rgb = btype_rgb.get(f_bt, btype_rgb[1])
        t_rgb = btype_rgb.get(t_bt, btype_rgb[1])
        for k in range(4):
            pix_555: List[int] = []
            for p in edge_indices[k]:
                u, v = diamond_uvs[p]
                # Distance from edge k: 0=SW (1-v), 1=NW (u), 2=NE (v), 3=SE (1-u)
                dist = (1.0 - v) if k == 0 else (u if k == 1 else (v if k == 2 else (1.0 - u)))
                alpha = 0.5 * max(0.0, 1.0 - dist / trans_band)
                rf, gf, bf = f_rgb[p]
                rt, gt, bt_c = t_rgb[p]
                r = int(round(rf * (1.0 - alpha) + rt * alpha))
                g = int(round(gf * (1.0 - alpha) + gt * alpha))
                b = int(round(bf * (1.0 - alpha) + bt_c * alpha))
                pix_555.append(rgb_to_555(r, g, b, min_val=4))
            pix_565 = [convert_555_to_565(w) for w in pix_555]
            trans_555_chunks.append(struct.pack(f"<{expected_pix}H", *pix_555))
            trans_565_chunks.append(struct.pack(f"<{expected_pix}H", *pix_565))

    transitions_555_blob = b"".join(trans_555_chunks)
    transitions_565_blob = b"".join(trans_565_chunks)

    out555_parts = [transforms_blob, transitions_555_blob, struct.pack("<I", base_count)]
    out565_parts = [transforms_blob, transitions_565_blob, struct.pack("<I", base_count)]

    seen_btype_tga = set()
    for i in range(base_count):
        tnum, btype, flags, tlen = struct.unpack_from("<HBBH", d555, off)
        off += 6
        tmpl_tdata = d555[off : off + tlen]
        off += tlen
        hsize = struct.unpack_from("<H", d555, off)[0]
        off += 2
        hdata = d555[off : off + hsize]
        off += hsize
        if btype in (7, 8, 12, 18, 19, 20, 21, 22, 25):
            # Drop Arcanus terrain overhangs (snow peaks, green canopy, hills) so Myrror uses its own art
            hdata = b""
            hsize = 0

        mom_choices = BASE_TYPE_TO_MOM_TILES.get(btype, [162])
        mom_idx = mom_choices[tnum % len(mom_choices)]
        fb_idx = 168 if btype in (10, 11, 13, 14, 15, 16, 23, 24) else 162
        warped_555 = warp_mom_to_diamond_555(mom_terrain[mom_idx], mom_terrain[fb_idx])

        # Preserve <4 transition markers from template BaseTile, clamping each edge to <= expected_pix
        tmpl_words = struct.unpack(f"<{len(tmpl_tdata) // 2}H", tmpl_tdata)
        edge_seen = [0, 0, 0, 0]
        merged_555: List[int] = []
        for k in range(len(tmpl_words)):
            w = tmpl_words[k]
            if w < 4 and edge_seen[w] < expected_pix:
                edge_seen[w] += 1
                merged_555.append(w)
            else:
                merged_555.append(warped_555[k])
        merged_565 = [
            w if w < 4 else convert_555_to_565(w)
            for w in merged_555
        ]

        # Emit representative 94x72 TILE*.tga
        if tnum not in seen_btype_tga and (tnum <= 26 or tnum % 100 == 1):
            seen_btype_tga.add(tnum)
            grid = [K_16_SKIP] * (TILE_WIDTH * TILE_GRID_HEIGHT)
            k = 0
            for yy in range(TILE_HEIGHT):
                sx = start_pixel(yy)
                ex = TILE_WIDTH - sx
                for xx in range(sx, ex):
                    grid[(24 + yy) * TILE_WIDTH + xx] = merged_555[k]
                    k += 1
            write_tga16(tga_out_dir / f"TILE{tnum:04d}.tga", grid, TILE_WIDTH, TILE_GRID_HEIGHT)

        tdata_555 = struct.pack(f"<{len(merged_555)}H", *merged_555)
        tdata_565 = struct.pack(f"<{len(merged_565)}H", *merged_565)
        hdata_565 = convert_rle_555_to_565(hdata) if hsize > 0 else b""

        out555_parts.append(struct.pack("<HBBH", tnum, btype, flags, len(tdata_555)))
        out555_parts.append(tdata_555)
        out555_parts.append(struct.pack("<H", len(hdata)))
        out555_parts.append(hdata)

        out565_parts.append(struct.pack("<HBBH", tnum, btype, flags, len(tdata_565)))
        out565_parts.append(tdata_565)
        out565_parts.append(struct.pack("<H", len(hdata_565)))
        out565_parts.append(hdata_565)

    # Rivers (94x68 RLE)
    num_rtrans = struct.unpack_from("<H", d555, off)[0]
    off += 2
    out555_parts.append(struct.pack("<H", num_rtrans))
    out565_parts.append(struct.pack("<H", num_rtrans))
    for i in range(num_rtrans):
        rtrans_bytes = d555[off : off + 20]
        off += 20
        rlen = struct.unpack_from("<I", d555, off)[0]
        off += 4
        rdata = d555[off : off + rlen]
        off += rlen

        if False and rlen > 0 and chriver_imgs:
            c_img = chriver_imgs[i % len(chriver_imgs)]
            # Warp chriver onto 94x68 (centered in 94x48 diamond at y_off=20)
            rive_555 = [K_16_SKIP] * (TILE_WIDTH * RIVE_HEIGHT)
            cw, ch = c_img.size
            cpx = c_img.load()
            for yy in range(TILE_HEIGHT):
                sx = start_pixel(yy)
                ex = TILE_WIDTH - sx
                for xx in range(sx, ex):
                    dx = (xx - 47.0) / 47.0
                    dy = (yy - 24.0) / 24.0
                    u = min(max((dx + dy + 1.0) * 0.5, 0.0), 0.999)
                    v = min(max((dy - dx + 1.0) * 0.5, 0.0), 0.999)
                    r, g, b, a = cpx[int(u * cw), int(v * ch)]
                    if a >= 128:
                        rive_555[(20 + yy) * TILE_WIDTH + xx] = rgb_to_555(r, g, b, min_val=1)
            if any(p != K_16_SKIP for p in rive_555):
                if i < 4:
                    write_tga16(tga_out_dir / f"RIVE{i:04d}.tga", rive_555, TILE_WIDTH, RIVE_HEIGHT)
                rdata_555 = encode_tile_16(rive_555, TILE_WIDTH, RIVE_HEIGHT)
            else:
                rdata_555 = rdata
        else:
            rdata_555 = rdata

        rdata_565 = convert_rle_555_to_565(rdata_555) if rdata_555 else b""
        out555_parts.append(rtrans_bytes + struct.pack("<I", len(rdata_555)) + rdata_555)
        out565_parts.append(rtrans_bytes + struct.pack("<I", len(rdata_565)) + rdata_565)

    # Improvements (94x59 RLE) - replace TilesetIndex 79 with Tower of Wizardry portal
    num_imps = struct.unpack_from("<H", d555, off)[0]
    off += 2
    out555_parts.append(struct.pack("<H", num_imps))
    out565_parts.append(struct.pack("<H", num_imps))

    portal_555_canvas = sprite_to_timp_555(tower_img, TILE_WIDTH, TIMP_HEIGHT)
    write_tga16(tga_out_dir / "TIMP0079.tga", portal_555_canvas, TILE_WIDTH, TIMP_HEIGHT)
    portal_rle_555 = encode_tile_16(portal_555_canvas, TILE_WIDTH, TIMP_HEIGHT)

    for i in range(num_imps):
        inum, ilen = struct.unpack_from("<HI", d555, off)
        off += 6
        idata = d555[off : off + ilen]
        off += ilen

        if inum == 79:
            idata_555 = portal_rle_555
        else:
            idata_555 = idata

        idata_565 = convert_rle_555_to_565(idata_555) if idata_555 else b""
        out555_parts.append(struct.pack("<HI", inum, len(idata_555)) + idata_555)
        out565_parts.append(struct.pack("<HI", inum, len(idata_565)) + idata_565)

    # MegaTiles (identical structural table)
    mega_tail = d555[off:]
    out555_parts.append(mega_tail)
    out565_parts.append(mega_tail)

    out_tiles_dir.mkdir(parents=True, exist_ok=True)
    p555 = out_tiles_dir / "abyss555.til"
    p565 = out_tiles_dir / "abyss565.til"
    b555 = b"".join(out555_parts)
    b565 = b"".join(out565_parts)
    p555.write_bytes(b555)
    p565.write_bytes(b565)
    return len(b555), len(b565)


def verify_til(path: Path) -> None:
    data = path.read_bytes()
    off = 0
    num_t = struct.unpack_from("<H", data, off)[0]
    off += 2 + num_t * 30
    tc, ts = struct.unpack_from("<II", data, off)
    off += 8 + tc * (4 + 4 * ts)
    bc = struct.unpack_from("<I", data, off)[0]
    off += 4
    for _ in range(bc):
        _tnum, _bt, _fl, tl = struct.unpack_from("<HBBH", data, off)
        off += 6 + tl
        hl = struct.unpack_from("<H", data, off)[0]
        off += 2 + hl
    nr = struct.unpack_from("<H", data, off)[0]
    off += 2
    for _ in range(nr):
        off += 20
        rl = struct.unpack_from("<I", data, off)[0]
        off += 4 + rl
    ni = struct.unpack_from("<H", data, off)[0]
    off += 2
    imp79_len = 0
    for _ in range(ni):
        inum, il = struct.unpack_from("<HI", data, off)
        off += 6 + il
        if inum == 79:
            imp79_len = il
    nm = struct.unpack_from("<H", data, off)[0]
    off += 2
    for _ in range(nm):
        ml = struct.unpack_from("<H", data, off)[0]
        off += 2 + ml * 4
    assert off == len(data), f"{path}: parsed {off} != {len(data)}"
    assert imp79_len > 0, f"{path}: missing Imp[79] portal"


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Build abyss555.til and abyss565.til from extracted MoM PNGs.")
    parser.add_argument(
        "--ctp2-tiles",
        type=Path,
        default=Path(r"H:\Program Files(x86)\Activision\Call To Power 2\ctp2_data\default\graphics\tiles"),
    )
    parser.add_argument("--extracted-dir", type=Path, default=repo_root / "tools" / "extracted_mom")
    parser.add_argument("--out-tiles-dir", type=Path, default=repo_root / "scen0000" / "default" / "graphics" / "tiles")
    parser.add_argument("--tga-out-dir", type=Path, default=repo_root / "tools" / "extracted_mom" / "tga")
    args = parser.parse_args()

    s555, s565 = build_til_pair(
        args.ctp2_tiles / "gtset555.til",
        args.ctp2_tiles / "gtset565.til",
        args.extracted_dir,
        args.out_tiles_dir,
        args.tga_out_dir,
    )
    verify_til(args.out_tiles_dir / "abyss555.til")
    verify_til(args.out_tiles_dir / "abyss565.til")
    print(f"Built & verified abyss555.til ({s555} B) and abyss565.til ({s565} B)")


if __name__ == "__main__":
    main()

"""gen_art.py - candidate art for the MoM items and new units, through ComfyUI.

NO GOVERNING SPEC. Basis: operator instruction 2026-12-18 ("generate images for our
wands, scrolls, rings, potions and any other elements ... that we didn't pair with
icons"; "dark dwarves"; "werewolves"). Plan: Scenarios/mom/.tmp/plan.md, todo S1-1..S1-3.
Scratch tool: writes ONLY under Scenarios/mom/.tmp/art/. Installs nothing.

Pipeline per subject (incumbents only; no second generator):
  1. zimage_graph.PRESETS[mode] with the subject prompt, one seed per subject.
     - regenerate : text-to-image at 320x240.
     - harmonise  : restyle the existing dwarf art (seed TGA converted to PNG first).
  2. BiRefNetRMBG on the server gives a REAL mask (operator rule 2026-09-26: one exact
     key colour, no flood fill, no tolerance keying). The mask is thresholded at 128.
  3. Background pixels become exactly (0,0,0); art pixels are floored to channel 16 so
     RGB555 cannot land on the key (install_crafted_art.py documents why).
  4. ONE resample into the 160x120 frame (BOX when shrinking, NEAREST when enlarging),
     content centred, feet on row 117 (0.97 of the height; sprite extent gate).
  5. Written with make_vessel_art._write_tga16: 160x120, 16bpp, 38418 bytes.

Usage: python -I gen_art.py [--only SUBJECT ...] [--candidate N] [--budget-min 15]
Require: ComfyUI reachable at zimage_graph.COMFY_HOST; subjects.csv beside this file.
Guarantee: skips outputs that already exist (resume); stops starting new images after
  the wall-time budget; prints seconds per image and the batch ETA after the first.
Assert: every .tga written is exactly 38418 bytes.
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import json
import sys
import time
from pathlib import Path

from PIL import Image

HARNESS = Path("H:/Program Files(x86)/Activision/Call To Power 2")
sys.path.insert(0, str(HARNESS / "tools"))
import make_vessel_art  # noqa: E402  (the TGA writer and format contract)
import zimage_graph as zg  # noqa: E402

HERE = Path(__file__).resolve().parent
PICTURES = HARNESS / "Scenarios/mom/scen0000/default/graphics/pictures"
FRAME_W, FRAME_H = 160, 120
WORK_W, WORK_H = 320, 240            # exactly 2x the frame; both edges divisible by 16
SHARED_SUFFIX = (", single subject, full body, centred, plain pure black background, "
                 "painted fantasy strategy game unit art, pixel art, crisp edges, no text")
KEY = (0, 0, 0)
ART_FLOOR = 16                       # first channel value that survives RGB555 clear of the key
TGA_BYTES = 18 + FRAME_W * FRAME_H * 2
FEET_ROW = 117                       # 0.97 * 120
FIT_W, FIT_H = 128, 104              # content box inside the frame


def seed_png(seed_name: str) -> Path:
    """Convert a seed TGA from the shipped pictures into a PNG the server accepts."""
    src = PICTURES / seed_name
    dest = HERE / "_seeds" / (src.stem + ".png")
    dest.parent.mkdir(exist_ok=True)
    Image.open(src).convert("RGB").save(dest)
    return dest


def run_graph(api: dict) -> list[dict]:
    history = zg.run(api, zg.COMFY_HOST, timeout=900)
    status = history.get("status", {}).get("status_str")
    images = history.get("outputs", {}).get("save", {}).get("images", [])
    if status != "success" or not images:
        raise RuntimeError(f"graph status={status}: {json.dumps(history.get('status', {}).get('messages', [])[-3:])[:400]}")
    return images


def generate(row: dict, seed: int, dest: Path) -> None:
    """Run the subject's preset and download the raw 320x240 PNG to `dest`."""
    preset = zg.PRESETS[row["mode"]]
    prompt = row["prompt"] + SHARED_SUFFIX
    # sharpen=0: the server has no FastUnsharpSharpen node (HTTP 400 missing_node_type,
    # 2026-12-18). The final BOX downsample below does the hardening instead.
    pipeline = dataclasses.replace(preset, prompt=prompt, seed=seed, sharpen=0,
                                   width=WORK_W, height=WORK_H, filename_prefix="mom_art")
    if row["mode"] == "harmonise":
        pipeline = dataclasses.replace(pipeline, image=zg.upload(seed_png(row["seed_image"])))
    images = run_graph(pipeline.to_api())
    zg.fetch_output(images[0], dest)


def mask_for(raw_png: Path) -> Image.Image:
    """Ask the server for a BiRefNet mask of `raw_png`; return it as an 'L' image."""
    name = zg.upload(raw_png)
    api = {
        "1": {"class_type": "LoadImage", "inputs": {"image": name}},
        # Optional inputs must be given explicitly over the API: omitting mask_blur raised
        # "Error in image processing: 'mask_blur'" (2026-12-18). Values are the node defaults.
        "2": {"class_type": "BiRefNetRMBG", "inputs": {
            "image": ["1", 0], "model": "BiRefNet-general", "sensitivity": 1.0,
            "mask_blur": 0, "mask_offset": 0, "invert_output": False,
            "refine_foreground": False, "unload_model": False,
            "background": "Alpha", "background_color": "#222222"}},
        "3": {"class_type": "SaveImage", "inputs": {"images": ["2", 2], "filename_prefix": "mom_mask"}},
    }
    history = zg.run(api, zg.COMFY_HOST, timeout=300)
    images = history.get("outputs", {}).get("3", {}).get("images", [])
    if not images:
        raise RuntimeError("BiRefNet produced no mask image")
    tmp = HERE / "_seeds" / "_mask.png"
    tmp.parent.mkdir(exist_ok=True)
    zg.fetch_output(images[0], tmp)
    return Image.open(tmp).convert("L")


def frame_master(raw_png: Path, mask: Image.Image) -> Image.Image:
    """Key by the real mask, crop to the content, and place it with ONE resample."""
    rgb = Image.open(raw_png).convert("RGB")
    mask = mask.resize(rgb.size, Image.NEAREST).point(lambda v: 255 if v >= 128 else 0)
    keyed = Image.new("RGB", rgb.size, KEY)
    keyed.paste(rgb, (0, 0), mask)
    bbox = mask.getbbox()
    if bbox is None:
        raise RuntimeError("mask is empty: nothing was segmented")
    crop = keyed.crop(bbox)
    mask_crop = mask.crop(bbox)
    scale = min(FIT_W / crop.width, FIT_H / crop.height)
    size = (max(1, round(crop.width * scale)), max(1, round(crop.height * scale)))
    method = Image.BOX if scale <= 1.0 else Image.NEAREST
    crop = crop.resize(size, method)
    mask_crop = mask_crop.resize(size, method).point(lambda v: 255 if v >= 128 else 0)
    frame = Image.new("RGB", (FRAME_W, FRAME_H), KEY)
    left = (FRAME_W - size[0]) // 2
    top = FEET_ROW - size[1] + 1
    # Floor art pixels off the key; background stays exactly (0,0,0).
    floored = Image.merge("RGB", [band.point(lambda v: max(v, ART_FLOOR)) for band in crop.split()])
    frame.paste(floored, (left, top), mask_crop)
    return frame


def build_subject(row: dict, number: int, candidate: int) -> float:
    """Make candidate `candidate` for one subject; returns seconds taken."""
    folder = HERE / row["subject"]
    folder.mkdir(exist_ok=True)
    tga = folder / f"cand_{candidate}.tga"
    if tga.exists():
        print(f"[{row['subject']}] cand_{candidate}: have it, skipping")
        return 0.0
    started = time.time()
    raw = folder / f"cand_{candidate}_raw.png"
    generate(row, seed=1000 + number * 10 + candidate, dest=raw)
    frame = frame_master(raw, mask_for(raw))
    frame.save(folder / f"cand_{candidate}.png")
    make_vessel_art._write_tga16(frame, tga)
    size = tga.stat().st_size
    assert size == TGA_BYTES, f"{tga} is {size} bytes, expected {TGA_BYTES}"
    return time.time() - started


def main() -> int:
    global WORK_W, WORK_H
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", nargs="*", default=[], help="subject names to run")
    parser.add_argument("--candidate", type=int, default=1)
    parser.add_argument("--budget-min", type=float, default=15.0)
    parser.add_argument("--size", default=f"{WORK_W}x{WORK_H}",
                        help="generation size WxH (the regenerate preset itself uses 512x384)")
    args = parser.parse_args()
    WORK_W, WORK_H = (int(part) for part in args.size.lower().split("x"))
    assert WORK_W % 16 == 0 and WORK_H % 16 == 0, f"--size {args.size}: both edges must divide by 16"

    with open(HERE / "subjects.csv", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if args.only:
        rows = [r for r in rows if r["subject"] in args.only]
    batch_start = time.time()
    done = failed = 0
    seconds = []
    for number, row in enumerate(rows, 1):
        if time.time() - batch_start > args.budget_min * 60:
            print(f"BUDGET: {args.budget_min} min reached; stopping before {row['subject']}")
            break
        try:
            took = build_subject(row, number, args.candidate)
        except Exception as error:  # report and continue: one bad subject must not stop the batch
            failed += 1
            print(f"[{row['subject']}] FAILED: {error}")
            continue
        if took:
            seconds.append(took)
            done += 1
            remaining = len(rows) - number
            print(f"[{row['subject']}] ok {took:.0f}s; ETA for {remaining} more: "
                  f"{remaining * sum(seconds) / len(seconds) / 60:.1f} min")
    print(f"\n{done} generated, {failed} failed, "
          f"{(sum(seconds) / len(seconds)) if seconds else 0:.0f}s per image -> {HERE}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Upscale extracted MoM Myrror terrain tiles and Tower sprite via ComfyUI on 192.168.3.17:8188.

Workflow per asset:
  1. Upload source PNG from tools/extracted_mom/ to ComfyUI (/upload/image).
  2. Resize to 512x512 -> VAEEncode -> KSampler img2img (dreamshaperXL_lightningDPMSDE.safetensors,
     6 steps, cfg 2.0, denoise 0.42) with augmented MoM Myrror/Abyss prompt.
  3. For sprites (e.g. Tower of Wizardry mapback_069.png), run BiRefNetRMBG to isolate the subject
     with a clean alpha channel.
  4. Save downloaded outputs under tools/extracted_mom/upscaled/ for build_abyss_tileset.py.
"""

from __future__ import annotations

import argparse
import json
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Dict, Optional, Tuple


COMFY_URL = "http://192.168.3.17:8188"
CKPT_NAME = "dreamshaperXL_lightningDPMSDE.safetensors"

# Core Myrror terrain tiles (terrain_myrror/myrror_XXX.png) + augmented descriptions
TERRAIN_JOBS: Dict[int, str] = {
    162: "dark purple-tinted fantasy grassland terrain texture, Master of Magic Myrror plane, subtle obsidian moss and glowing violet grass blades, top-down strategy game map tile, seamless, no text, no border",
    163: "top-down strategy game map terrain texture, dense enchanted dark purple and deep emerald Myrror forest canopy, gnarled ancient trees and dark moss floor, painterly pixel-art texture, seamless, no symmetry",
    164: "top-down strategy game map terrain texture, jagged dark obsidian and amethyst mountain ridges on dark rocky ground, Master of Magic Myrror plane, painterly fantasy map texture, seamless",
    165: "top-down strategy game map terrain texture, barren dark crimson and volcanic ash desert sand dunes, cracked red-brown earth, Master of Magic Myrror plane, painterly map texture, seamless",
    166: "top-down strategy game map terrain texture, dark toxic bog with deep purple marsh pools and twisted reeds, Master of Magic Myrror plane, painterly map texture, seamless",
    167: "top-down strategy game map terrain texture, frozen dark slate tundra with pale lavender frost and snow patches, Master of Magic Myrror plane, painterly map texture, seamless",
    168: "top-down strategy game map terrain texture, deep dark indigo and sapphire ocean water with subtle natural wave ripples, Master of Magic Myrror plane, matte painterly water, seamless",
    171: "top-down strategy game map terrain texture, dark purple-brown rocky hills and weathered stone ridges, Master of Magic Myrror plane, painterly map texture, seamless",
    179: "top-down strategy game map terrain texture, dark basalt volcanic rock with glowing molten lava fissures, Master of Magic Myrror plane, painterly map texture, seamless",
    183: "top-down strategy game map terrain texture, dense dark Myrror jungle canopy with giant alien ferns, purple-tinted tropical foliage and vines, Master of Magic Myrror plane, painterly map texture, seamless",
    197: "top-down strategy game map terrain texture, shallow dark turquoise-indigo coastal water over dark volcanic sandbar shoals, gentle shoreline ripples, Master of Magic Myrror plane, matte painterly water, seamless",
}


def upload_image(comfy_url: str, path: Path) -> str:
    boundary = uuid.uuid4().hex
    data = path.read_bytes()
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="image"; filename="{path.name}"\r\n'
        f"Content-Type: image/png\r\n\r\n"
    ).encode("utf-8") + data + f"\r\n--{boundary}--\r\n".encode("utf-8")
    req = urllib.request.Request(
        f"{comfy_url}/upload/image",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        res = json.loads(resp.read().decode("utf-8"))
    return res["name"]


def build_img2img_workflow(
    uploaded_name: str,
    prompt_text: str,
    neg_text: str,
    denoise: float,
    seed: int,
    remove_bg: bool,
    prefix: str,
) -> Dict:
    wf: Dict = {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": CKPT_NAME}},
        "2": {"class_type": "LoadImage", "inputs": {"image": uploaded_name}},
        "11": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "4x-PixelPerfectV4.pth"}},
        "12": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["11", 0], "image": ["2", 0]}},
        "3": {
            "class_type": "ImageScale",
            "inputs": {
                "image": ["12", 0],
                "upscale_method": "lanczos",
                "width": 512,
                "height": 512,
                "crop": "disabled",
            },
        },
        "4": {"class_type": "VAEEncode", "inputs": {"pixels": ["3", 0], "vae": ["1", 2]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt_text, "clip": ["1", 1]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": neg_text, "clip": ["1", 1]}},
        "7": {
            "class_type": "KSampler",
            "inputs": {
                "model": ["1", 0],
                "positive": ["5", 0],
                "negative": ["6", 0],
                "latent_image": ["4", 0],
                "seed": seed,
                "steps": 8,
                "cfg": 2.5,
                "sampler_name": "dpmpp_sde",
                "scheduler": "karras",
                "denoise": denoise,
            },
        },
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["1", 2]}},
    }
    if remove_bg:
        wf["9"] = {
            "class_type": "BiRefNetRMBG",
            "inputs": {
                "image": ["8", 0],
                "model": "BiRefNet-general",
                "mask_blur": 0,
                "mask_offset": 0,
                "invert_output": False,
                "refine_foreground": True,
                "background": "Alpha",
            },
        }
        save_src = ["9", 0]
    else:
        save_src = ["8", 0]
    wf["10"] = {"class_type": "SaveImage", "inputs": {"images": save_src, "filename_prefix": prefix}}
    return wf


def submit_and_wait(comfy_url: str, wf: Dict, timeout_s: int = 120) -> Tuple[str, str, str]:
    payload = json.dumps({"prompt": wf}).encode("utf-8")
    req = urllib.request.Request(
        f"{comfy_url}/prompt",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        prompt_id = json.loads(resp.read().decode("utf-8"))["prompt_id"]

    deadline = time.time() + timeout_s
    while time.time() < deadline:
        with urllib.request.urlopen(f"{comfy_url}/history/{prompt_id}", timeout=10) as resp:
            hist = json.loads(resp.read().decode("utf-8"))
        if prompt_id in hist:
            entry = hist[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"ComfyUI error for {prompt_id}: {status}")
            imgs = entry.get("outputs", {}).get("10", {}).get("images", [])
            if imgs:
                im = imgs[0]
                return im["filename"], im.get("subfolder", ""), im.get("type", "output")
        time.sleep(1.5)
    raise TimeoutError(f"ComfyUI prompt {prompt_id} timed out after {timeout_s}s")


def download_output(comfy_url: str, filename: str, subfolder: str, ftype: str, dest: Path) -> None:
    qs = urllib.parse.urlencode({"filename": filename, "subfolder": subfolder, "type": ftype})
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(f"{comfy_url}/view?{qs}", timeout=15) as resp:
        dest.write_bytes(resp.read())


def run_job(comfy_url: str, src: Path, dest: Path, prompt: str, denoise: float, remove_bg: bool, seed: int) -> None:
    uploaded = upload_image(comfy_url, src)
    neg = "text, watermark, ui, frame, border, blurry, modern buildings, neon magenta, glossy, plastic, 3d render, glass orbs, spheres, symmetrical emblem, tarot, abstract ribbons"
    wf = build_img2img_workflow(uploaded, prompt, neg, denoise, seed, remove_bg, f"mom_{src.stem}")
    fn, sub, ftype = submit_and_wait(comfy_url, wf)
    download_output(comfy_url, fn, sub, ftype, dest)
    print(f"OK {src.name} -> {dest}")


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Upscale MoM terrain & tower sprites via ComfyUI.")
    parser.add_argument("--comfy-url", default=COMFY_URL)
    parser.add_argument("--only-sample", action="store_true", help="Only run myrror_162 and mapback_069")
    parser.add_argument("--denoise", type=float, default=0.45)
    args = parser.parse_args()

    ext_dir = repo_root / "tools" / "extracted_mom"
    up_dir = ext_dir / "upscaled"

    # 1. Tower of Wizardry portal sprite (isolated, transparent background)
    tower_src = ext_dir / "mapback" / "mapback_069.png"
    tower_dst = up_dir / "mapback_069.png"
    if not tower_dst.exists():
        run_job(
            args.comfy_url,
            tower_src,
            tower_dst,
            "isolated dark arcane stone Wizard Tower obelisk with glowing blue rune portal, isometric 3/4 fantasy strategy game sprite, crisp detail, solid black background",
            denoise=0.65,
            remove_bg=True,
            seed=42069,
        )

    # 2. Myrror terrain tiles
    ids = [162] if args.only_sample else sorted(TERRAIN_JOBS.keys())
    for idx in ids:
        src = ext_dir / "terrain_myrror" / f"myrror_{idx:03d}.png"
        dst = up_dir / f"myrror_{idx:03d}.png"
        if dst.exists():
            print(f"SKIP {dst.name} (already exists)")
            continue
        run_job(
            args.comfy_url,
            src,
            dst,
            TERRAIN_JOBS[idx],
            denoise=args.denoise,
            remove_bg=False,
            seed=42000 + idx,
        )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Checkpointed ComfyUI generator for MoM card artwork (RGB555 TGA: 160x120 spells, 80x60 events, 72x54 spellbook hubs).

Uses the golden Klein workflow (klein_flux3_mom_blend.api.json) on 192.168.3.17:8188
under gpu_schedule.py single-flight p5200 burst lease.

Style anchored to the majority non-pixel art clusters in mom_dimension_inventory.xlsx
(`painterly_dark_fantasy_core` + `vivid_high_chroma_magic` / `vivid_high_chroma_magic_2`)
and existing `MOM_EVENT_MIST.tga`.
"""
import argparse
import json
import mimetypes
import re
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parents[1]
PIC_DIR = REPO / "scen0000" / "default" / "graphics" / "pictures"
SCEN_STR = REPO / "scen0000" / "english" / "gamedata" / "scen_str.txt"
WORKFLOW = Path(r"C:\Users\user\Documents\wiki\comfyui\klein_flux3_mom_blend.api.json")
SCHED = Path(r"C:\Users\user\Documents\ComfyUI\gpu_schedule.py")
HOST = "http://192.168.3.17:8188"
PY = sys.executable

STYLE_ANCHOR_TGA = PIC_DIR / "MOM_EVENT_MIST.tga"

SPHERE_THEME = {
    "Life": "warm gold, alabaster white, and soft dawn-sky accents, radiant sacred lighting",
    "Nature": "vibrant emerald, moss, amber, and natural daylight accents, organic primal energy",
    "Sorcery": "electric cyan, cobalt sapphire, and silver-violet arcane accents, crisp astral contrast",
    "Chaos": "molten crimson, fiery orange, ember-magenta, and dark charcoal accents, volatile dynamic energy",
    "Death": "pale bone, necrotic amethyst, cold teal soul-fire, and deep obsidian shadow accents",
    "Event": "dramatic dark-fantasy world omen, sweeping atmospheric lighting, painterly gothic realism, rich contrast, high-chroma focal accent",
}

EVENT_PROMPTS = {
    "MOM_MSG_ABYSS_DISCOVERY": ("MOM_EVENT_ABYSS_DISCOVERY.tga", "A towering ancient black obsidian obelisk emerging from mist-shrouded uncharted hills, glowing violet runes cracking the stone, ominous storm sky"),
    "MOM_MSG_ABYSS_HEATING": ("MOM_EVENT_ABYSS_HEATING.tga", "The obsidian Abyssal Obelisk blazing open with a swirling crimson-violet dimensional rift, shadowy monsters surging into the wilderness"),
    "MOM_MSG_ABYSS_OVERRUN": ("MOM_EVENT_ABYSS_OVERRUN.tga", "A raging dimensional breach pouring clawed werewolves and armored dark lieutenants across burning hills under a blood-violet sky"),
    "MOM_MSG_ABYSS_BOSSES": ("MOM_EVENT_ABYSS_BOSSES.tga", "Four sinister silhouettes standing on an obsidian ridge before a glowing portal: two crowned skeletal liches and two aristocratic vampire lords"),
    "MOM_MSG_ABYSS_GUARDIAN_SLAIN": ("MOM_EVENT_ABYSS_GUARDIAN_SLAIN.tga", "A fallen colossal demonic guardian shattering into embers before an open glowing portal archway into a subterranean abyssal realm"),
    "MOM_MSG_ABYSS_SEALED": ("MOM_EVENT_ABYSS_SEALED.tga", "Golden and sapphire arcane ward chains binding shut a dark obsidian portal obelisk, brilliant rune seal radiating peace across hills"),
    "MOM_MSG_ABYSS_UNSEALED": ("MOM_EVENT_ABYSS_UNSEALED.tga", "Golden rune seals shattering in shards around a dark obsidian obelisk as violet abyssal lightning bursts skyward"),
    "MOM_MSG_ABYSS_BREACH_WARN": ("MOM_EVENT_ABYSS_BREACH_WARN.tga", "Lonely medieval scouts holding torches on a misty border road as glowing-eyed abyssal raiders emerge from dark treeline"),
    "MOM_MSG_ABYSS_PACT_WAITING": ("MOM_EVENT_ABYSS_PACT_WAITING.tga", "A lone hooded wizard envoy standing before a humming obsidian obelisk at dusk, holding a glowing lantern awaiting an ally"),
    "MOM_MSG_ABYSS_PACT_OPENED": ("MOM_EVENT_ABYSS_PACT_OPENED.tga", "Two rival wizard champions touching glowing staves together before an obsidian obelisk, forming a twin golden-violet arcane pact bridge"),
    "MOM_MSG_ABYSS_PACT_BROKEN": ("MOM_EVENT_ABYSS_PACT_BROKEN.tga", "A shattered glowing arcane pact bridge splintering in crimson sparks before a dark obelisk under brooding storm clouds"),
    "MOM_MSG_ABYSS_DUNGEON_CLEARED": ("MOM_EVENT_ABYSS_DUNGEON_CLEARED.tga", "Victorious fantasy adventurers standing amidst fallen skeletal guardians in a torchlit ancient vault surrounded by gleaming gold chests"),
    "MOM_MSG_DARK_QUEEN_SUMMONED": ("MOM_EVENT_DARK_QUEEN_SUMMONED.tga", "A terrifying winged dark queen with crimson-lined bat wings and obsidian horns rising from a shattered portal throne in violet fire"),
    "MOM_MSG_ABYSS_VICTORY": ("MOM_EVENT_ABYSS_VICTORY.tga", "Golden sunrise breaking over a quiet cracked obsidian obelisk as spectral shadows dissipate into radiant light, triumphant dark-fantasy vista"),
    "MOM_MSG_ABYSS_DARK_MASTERY": ("MOM_EVENT_ABYSS_DARK_MASTERY.tga", "A pale necromancer monarch wearing a bone crown seated atop an obsidian spire overlooking a vast violet-lit subterranean realm"),
    "MOM_MSG_ALREADY_SUMMONED": ("MOM_EVENT_ALREADY_SUMMONED.tga", "An empty smoking summoning circle carved into cold stone with fading violet sigils, a lone hooded caster pausing in stillness"),
    "MOM_MSG_CARD_DRAWN": ("MOM_EVENT_CARD_DRAWN.tga", "A glowing gilded tarot card rising dramatically from a leather astral deck on a dark candlelit oak desk, swirling starlight"),
    "MOM_MSG_WORLD_EVENT_GLOBAL": ("MOM_EVENT_WORLD_GLOBAL.tga", "A massive celestial alignment of glowing planets and a twin-tailed comet arcing across a dramatic twilight sky above a fantasy citadel"),
    "MOM_MSG_WORLD_EVENT_LOCAL": ("MOM_EVENT_WORLD_LOCAL.tga", "A dramatic beam of arcane fate light piercing dark clouds to strike a walled medieval fantasy town on green hills"),
    "MOM_MSG_ASTROLOGY_REACTION": ("MOM_EVENT_ASTROLOGY_REACTION.tga", "A glowing celestial astrolabe and floating tarot card resonating with brilliant gold and cyan lightning under a starry night dome"),
    "MOM_MSG_CITY_PLUNDER": ("MOM_EVENT_CITY_PLUNDER.tga", "Heaped chests of glittering gold coins, jeweled goblets, and banners spilling from a breached medieval fortress treasury in firelight"),
    "MOM_MSG_ABYSS_NIGHT_FALLS": ("MOM_EVENT_ABYSS_NIGHT_FALLS.tga", "A total crimson-black eclipse swallowing the sky above jagged obsidian spires, ghostly torches flickering in sudden eternal night"),
    "MOM_MSG_ABYSS_DAWN_BREAKS": ("MOM_EVENT_ABYSS_DAWN_BREAKS.tga", "First brilliant golden shafts of dawn piercing thick purple-black clouds above jagged abyssal mountains and misty valleys"),
    "MOM_MSG_MAJOR_WISH": ("MOM_EVENT_MAJOR_WISH.tga", "A colossal volcano erupting molten rivers beside three silhouetted wizards raising glowing staves in a fiery twilight storm"),
    "MOM_MSG_RESOURCE_EXHAUSTED": ("MOM_EVENT_RESOURCE_EXHAUSTED.tga", "An abandoned collapsing timber mine shaft entrance strewn with dark empty ore carts and dim dying lanterns in rocky hills"),
    "MOM_MSG_RESOURCE_DISCOVERED": ("MOM_EVENT_RESOURCE_DISCOVERED.tga", "Miners holding lanterns discovering a dazzling glowing vein of raw crystal and precious ore deep inside a cavernous stone mountain"),
    "MOM_MSG_BANK_RUN": ("MOM_EVENT_BANK_RUN.tga", "A panicked medieval merchant crowd surging before stone guild bank doors, scattered ledger scrolls and tarnished coins in stormy dusk"),
    "MOM_MSG_ABYSS_ESC_AGE3": ("MOM_EVENT_ESC_AGE3.tga", "A massive glowing portal rift cracking open in moonlit fog as a snarling werewolf and winged vampire siren emerge into Arcanus"),
    "MOM_MSG_ABYSS_ESC_AGE4": ("MOM_EVENT_ESC_AGE4.tga", "A dread Death Knight in blackened plate riding a burning-eyed spectral warhorse emerging from a glowing violet portal fog"),
    "MOM_MSG_ABYSS_ESC_AGE5": ("MOM_EVENT_ESC_AGE5.tga", "An aristocratic pale Vampire Lord in crimson velvet cape stepping out of swirling night mist beneath a huge blood moon"),
    "MOM_MSG_ABYSS_ESC_AGE6": ("MOM_EVENT_ESC_AGE6.tga", "An ancient skeletal Lich archmage holding a blazing emerald-violet staff hovering forth from a shattered obsidian doorway"),
    "MOM_MSG_ABYSS_ESC_AGE7": ("MOM_EVENT_ESC_AGE7.tga", "The towering Dark Queen with crimson-black dragon wings striding across a burning bridge from the Abyss toward a glowing horizon"),
    "MOM_MSG_DARK_OMEN_CURSE": ("MOM_EVENT_DARK_OMEN_CURSE.tga", "A lone armored knight clutching his head in anguish beneath a huge pale full moon as ghostly mist tendrils coil around him"),
    "MOM_MSG_OMEN_TRANSFORMED": ("MOM_EVENT_OMEN_TRANSFORMED.tga", "A ferocious werewolf howling atop rocky crags beneath a bright pale moon, shredded knight cloak fluttering in midnight wind"),
    "MOM_MSG_COALITION_DARK": ("MOM_EVENT_COALITION_DARK.tga", "Three dark-bannered armies of death, chaos, and shadow raising glowing violet standards together under a crimson eclipsed sky"),
    "MOM_MSG_COALITION_DAWN": ("MOM_EVENT_COALITION_DAWN.tga", "Three sunlit armies of life, nature, and sorcery raising golden emerald and sapphire banners on a hill confronting dark clouds"),
}


def sched(*args: str) -> int:
    if not SCHED.exists():
        return 0
    res = subprocess.run([PY, str(SCHED), *args], capture_output=True, text=True)
    if res.stdout.strip():
        print(res.stdout.strip())
    if res.stderr.strip():
        print(res.stderr.strip(), file=sys.stderr)
    return res.returncode


def export_style_anchor_png(dest: Path) -> Path:
    raw = STYLE_ANCHOR_TGA.read_bytes()
    w, h, bpp, desc = struct.unpack_from("<HHBB", raw, 12)
    pix = struct.unpack_from(f"<{w * h}H", raw, 18)
    rgbs = [(((v >> 10) & 0x1F) * 255 // 31, ((v >> 5) & 0x1F) * 255 // 31, (v & 0x1F) * 255 // 31) for v in pix]
    im = Image.new("RGB", (w, h))
    im.putdata(rgbs)
    if (desc & 0x20) == 0:
        im = im.transpose(Image.FLIP_TOP_BOTTOM)
    im.resize((512, 384), Image.LANCZOS).save(dest)
    return dest


def save_rgb555_tga(src_png: Path, dest_tga: Path, size: tuple[int, int] = (160, 120)) -> None:
    w, h = size
    im = Image.open(src_png).convert("RGB").resize((w, h), Image.LANCZOS)
    im_bot = im.transpose(Image.FLIP_TOP_BOTTOM)
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 16, 0)
    data = bytearray(header)
    for r, g, b in im_bot.getdata():
        v = ((r * 31 // 255) << 10) | ((g * 31 // 255) << 5) | (b * 31 // 255)
        data += struct.pack("<H", v & 0x7FFF)
    assert len(data) == 18 + w * h * 2
    dest_tga.write_bytes(data)


def upload_image(path: Path) -> str:
    boundary = uuid.uuid4().hex
    ctype = mimetypes.guess_type(path.name)[0] or "image/png"
    body = b"".join([
        f"--{boundary}\r\n".encode(),
        f'Content-Disposition: form-data; name="image"; filename="{path.name}"\r\n'.encode(),
        f"Content-Type: {ctype}\r\n\r\n".encode(),
        path.read_bytes(),
        f"\r\n--{boundary}\r\n".encode(),
        b'Content-Disposition: form-data; name="overwrite"\r\n\r\ntrue',
        f"\r\n--{boundary}--\r\n".encode(),
    ])
    req = urllib.request.Request(
        f"{HOST}/upload/image",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    return json.loads(urllib.request.urlopen(req, timeout=30).read())["name"]


def clean_spell_blurb(raw: str) -> str:
    # Strip headers, SLIC placeholders, game-mechanic numbers, and card/UI jargon
    # so Klein paints pure atmospheric imagery with zero text rendered on the canvas.
    s = raw.replace("\\n", " ")
    s = re.sub(r"\{[^}]+\}", "", s)
    s = re.sub(r"^[^-]+-\s*(Life|Nature|Sorcery|Chaos|Death|Arcane),\s*[A-Za-z ]+\s*", "", s)
    s = re.sub(r"Realm\s+(Life|Nature|Sorcery|Chaos|Death|Arcane)\s+Spell.*?(Effects|Properties)\s*", "", s, flags=re.I)
    s = re.sub(r"(Mana|Cast|Cost|Upkeep|Research|Combat Cost|Lost when|Enchants the selected unit|This article).*$", "", s, flags=re.I)
    s = re.sub(r"[+\-]\d+\s*(attack|defense|move|moves|hp|mana|gold|unrest|fame|resistance)?", "", s, flags=re.I)
    s = re.sub(r"\b(Mana|Cast|Cost|Turn|Turns|Selected|Unit|Wizard|Town|City|Game|Reloaded|Spell|Spells)\b", "", s, flags=re.I)
    s = re.sub(r"<g:[^>]+>", "", s)
    s = re.sub(r"[^A-Za-z ,.'-]", " ", s)
    s = re.sub(r"\s+", " ", s).strip(" ,.-:")
    return s[:160]


def load_spell_jobs() -> list[tuple[str, str, str, str]]:
    """Return list of (str_key, tga_name, sphere, prompt)."""
    txt = SCEN_STR.read_text(encoding="latin-1")
    jobs = []
    for m in re.finditer(r'^(MOM_SPELL_DESC_(\d+))\s+"(.*)"\s*$', txt, re.M):
        key, sid, body = m.group(1), m.group(2), m.group(3)
        hm = re.search(r"([A-Za-z0-9' -]+?)\s*-\s*(Life|Nature|Sorcery|Chaos|Death|Arcane),\s*([A-Za-z ]+?)(?:\\n|$)", body)
        name = hm.group(1).strip() if hm else f"Arcane Wonder"
        sphere = hm.group(2).strip() if hm else "Sorcery"
        blurb = clean_spell_blurb(body)
        palette = SPHERE_THEME.get(sphere, SPHERE_THEME["Sorcery"])
        scene = f"{name} — {blurb}" if blurb else name
        prompt = (
            f"Dramatic oil painting depicting {scene}. "
            f"Unique composition focused tightly on the literal subject and action. "
            f"Color accent: {palette}. "
            f"Rich painterly dark-fantasy brushwork, strong figure-ground contrast, vivid magical focal point, "
            f"full-bleed edge-to-edge painting, cinematic lighting. "
            f"Zero text, no words, no title, no caption, no runes forming letters, no frame, no border, no card layout, no UI."
        )
        jobs.append((key, f"MOM_SPELL_{int(sid):03d}.tga", sphere, prompt))
    return jobs


def load_event_jobs() -> list[tuple[str, str, str, str]]:
    jobs = []
    for key, (tga, scene) in EVENT_PROMPTS.items():
        prompt = (
            f"Dramatic painterly dark-fantasy RPG random event illustration. Depict: {scene}. "
            f"{SPHERE_THEME['Event']}. Full-bleed 4:3 atmospheric composition matching the painted brushwork "
            f"and moody lighting quality of image 1, crisp focal subject readable at small card size. "
            f"No text, no letters, no border, no frame, no UI."
        )
        jobs.append((key, tga, "Event", prompt))
    return jobs


def wire_scen_str(mapping: dict[str, str]) -> int:
    """Idempotently append \\n<g:FILE.tga> to matching string entries if missing."""
    lines = SCEN_STR.read_text(encoding="latin-1").splitlines()
    updated = 0
    for i, line in enumerate(lines):
        for key, tga in mapping.items():
            if line.startswith(key + "\t") or line.startswith(key + " "):
                if "<g:" in line:
                    continue
                if line.rstrip().endswith('"'):
                    lines[i] = line.rstrip()[:-1] + f"\\n<g:{tga}>\""
                    updated += 1
    if updated:
        SCEN_STR.write_text("\n".join(lines) + "\n", encoding="latin-1")
    return updated


def run_one(anchor_remote: str | None, wf_template: dict, tga_name: str, prompt: str, seed: int, tmp_png: Path) -> float:
    wf = json.loads(json.dumps(wf_template))
    # Events use MOM_EVENT_MIST.png as image1 for cohesive world-omen framing;
    # Spells run pure text-to-image Klein so every spell gets a unique scene (no Mist town bleed).
    if anchor_remote:
        wf["4"]["inputs"]["image"] = anchor_remote
        wf.pop("5", None)
        wf.pop("7", None)
        wf.pop("11", None)
        wf["16"]["inputs"]["positive"] = ["10", 0]
    else:
        for nid in ("4", "5", "6", "7", "10", "11"):
            wf.pop(nid, None)
        wf["16"]["inputs"]["positive"] = ["8", 0]
    wf["8"]["inputs"]["text"] = prompt
    wf["12"]["inputs"]["width"] = 512
    wf["12"]["inputs"]["height"] = 384
    wf["15"]["inputs"]["width"] = 512
    wf["15"]["inputs"]["height"] = 384
    wf["15"]["inputs"]["steps"] = 6
    wf["13"]["inputs"]["noise_seed"] = seed
    wf["19"]["inputs"]["filename_prefix"] = f"mom_card/{Path(tga_name).stem}"

    payload = json.dumps({"prompt": wf, "client_id": uuid.uuid4().hex}).encode()
    req = urllib.request.Request(f"{HOST}/prompt", data=payload, headers={"Content-Type": "application/json"}, method="POST")
    t0 = time.time()
    pid = json.loads(urllib.request.urlopen(req, timeout=30).read())["prompt_id"]
    while time.time() - t0 < 180:
        hist = json.loads(urllib.request.urlopen(f"{HOST}/history/{pid}", timeout=15).read())
        if pid in hist:
            st = hist[pid].get("status", {})
            if st.get("status_str") == "error":
                raise RuntimeError(json.dumps(st))
            outs = hist[pid].get("outputs", {})
            if outs:
                info = outs["19"]["images"][0]
                qs = urllib.parse.urlencode({"filename": info["filename"], "subfolder": info.get("subfolder", ""), "type": info.get("type", "output")})
                tmp_png.write_bytes(urllib.request.urlopen(f"{HOST}/view?{qs}", timeout=30).read())
                return time.time() - t0
        time.sleep(1.0)
    raise TimeoutError(f"Timeout waiting for {tga_name}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["pilot", "pilot-spells", "events", "spells", "all", "wire-only"], required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", default="", help="Comma-separated TGA filenames to generate/re-roll")
    ap.add_argument("--no-anchor", action="store_true", help="Run pure text-to-image (no Mist image1 anchor)")
    ap.add_argument("--sheet-out", default="")
    args = ap.parse_args()

    event_jobs = load_event_jobs()
    spell_jobs = load_spell_jobs()

    if args.mode == "wire-only":
        m = {k: tga for k, tga, _, _ in event_jobs + spell_jobs if (PIC_DIR / tga).exists()}
        n = wire_scen_str(m)
        print(f"WIRED {n} new <g:...> tags ({len(m)} TGAs present on disk)")
        return

    if args.mode == "pilot":
        # 1 spell per sphere + 5 key random events
        picked_sp = {}
        for j in spell_jobs:
            if j[2] not in picked_sp:
                picked_sp[j[2]] = j
        pilot_ev = [j for j in event_jobs if j[0] in (
            "MOM_MSG_ABYSS_DISCOVERY",
            "MOM_MSG_DARK_OMEN_CURSE",
            "MOM_MSG_OMEN_TRANSFORMED",
            "MOM_MSG_COALITION_DARK",
            "MOM_MSG_ABYSS_ESC_AGE4",
        )]
        jobs = list(picked_sp.values()) + pilot_ev
    elif args.mode == "pilot-spells":
        picked_sp = {}
        for j in spell_jobs:
            if j[2] not in picked_sp:
                picked_sp[j[2]] = j
        jobs = list(picked_sp.values())
    elif args.mode == "events":
        jobs = event_jobs
    elif args.mode == "spells":
        jobs = spell_jobs
    else:
        jobs = event_jobs + spell_jobs

    if args.only:
        want = {x.strip() for x in args.only.split(",") if x.strip()}
        jobs = [j for j in jobs if j[1] in want]
    elif not args.force:
        jobs = [j for j in jobs if not (PIC_DIR / j[1]).exists()]
    if args.limit > 0:
        jobs = jobs[: args.limit]

    print(f"JOBS TO GENERATE: {len(jobs)} (mode={args.mode})")
    if not jobs:
        return

    tmp_dir = REPO / ".tmp_card_gen"
    tmp_dir.mkdir(exist_ok=True)
    anchor_png = export_style_anchor_png(tmp_dir / "style_anchor_mist.png")
    wf_template = json.loads(WORKFLOW.read_text(encoding="utf-8"))

    job_id = f"ctp2-cards-{args.mode}-{uuid.uuid4().hex[:6]}"
    eta = max(60, len(jobs) * 25)
    sched("request", "--job-id", job_id, "--resource", "p5200", "--repo", "ctp2", "--priority", "burst", "--job", f"mom-cards-{args.mode}", "--eta", str(eta))
    rc = sched("acquire", "--job-id", job_id, "--resource", "p5200", "--repo", "ctp2", "--priority", "burst", "--job", f"mom-cards-{args.mode}", "--eta", str(eta), "--wait", "--budget", "120")
    if rc != 0:
        raise SystemExit(f"Failed to acquire p5200 lease (rc={rc})")

    done_times = []
    wired_map = {}
    try:
        anchor_remote = None if args.no_anchor else upload_image(anchor_png)
        for idx, (key, tga, sphere, prompt) in enumerate(jobs, 1):
            tmp_png = tmp_dir / f"{Path(tga).stem}.png"
            seed = 1000 + (sum(ord(c) for c in tga) % 90000)
            use_anchor = None if args.no_anchor else (anchor_remote if sphere == "Event" else None)
            elapsed = run_one(use_anchor, wf_template, tga, prompt, seed, tmp_png)
            if tga.startswith("MOM_SLIC_HUB_") or sphere == "Hub":
                tga_size = (72, 54)
            elif sphere == "Event":
                tga_size = (80, 60)
            else:
                tga_size = (160, 120)
            save_rgb555_tga(tmp_png, PIC_DIR / tga, size=tga_size)
            wired_map[key] = tga
            done_times.append(elapsed)
            avg = sum(done_times) / len(done_times)
            rem = avg * (len(jobs) - idx)
            print(f"[{idx}/{len(jobs)}] {tga} ({sphere}) {elapsed:.1f}s | avg={avg:.1f}s ETA_rem={rem/60:.1f}m", flush=True)
    finally:
        sched("release", "--job-id", job_id, "--note", f"generated {len(done_times)}/{len(jobs)}")
        if wired_map:
            n = wire_scen_str(wired_map)
            print(f"WIRED {n} <g:...> tags into scen_str.txt")

    if args.sheet_out and wired_map:
        from PIL import ImageDraw
        items = list(wired_map.items())
        cols = min(5, len(items))
        rows = (len(items) + cols - 1) // cols
        sh = Image.new("RGB", (cols * 172 + 8, rows * 144 + 8), (20, 20, 24))
        dr = ImageDraw.Draw(sh)
        for i, (key, tga) in enumerate(items):
            r, c = divmod(i, cols)
            p = tmp_dir / f"{Path(tga).stem}.png"
            im = Image.open(p).convert("RGB").resize((160, 120), Image.LANCZOS)
            sh.paste(im, (c * 172 + 8, r * 144 + 20))
            dr.text((c * 172 + 8, r * 144 + 4), Path(tga).stem.replace("MOM_", ""), fill=(235, 220, 170))
        sh.save(args.sheet_out)
        print("SHEET:", args.sheet_out)


if __name__ == "__main__":
    main()

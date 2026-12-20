#!/usr/bin/env python3
"""Generate canonical Unlocks: summaries for every active advance in Great_Library.txt."""
import pathlib
import re

ROOT = pathlib.Path(r"H:\Program Files(x86)\Activision\Call To Power 2")
GD = ROOT / "Scenarios" / "mom" / "SCEN0000" / "default" / "gamedata"
EN = ROOT / "Scenarios" / "mom" / "SCEN0000" / "english" / "gamedata"

CIV_TAG = {
    "TRIBES_LIFE": "Life only",
    "TRIBES_NATURE": "Nature only",
    "TRIBES_SORCERY": "Sorcery only",
    "TRIBES_DEATH": "Death only",
    "TRIBES_CHAOS": "Chaos only",
}


def load_names() -> dict[str, str]:
    names: dict[str, str] = {}
    for fn in ("gl_str.txt", "unit_str.txt", "bld_str.txt", "wonder_str.txt"):
        p = EN / fn
        if not p.exists():
            continue
        for line in p.read_text(encoding="latin-1").splitlines():
            m = re.match(r'^([A-Z0-9_]+)\s+"([^"]*)"', line.strip())
            if m:
                names[m.group(1)] = m.group(2)
    return names


def parse_records(path: pathlib.Path, prefix: str) -> dict[str, dict]:
    text = re.sub(r"//.*", "", path.read_text(encoding="latin-1"))
    recs: dict[str, dict] = {}
    for m in re.finditer(rf"^({prefix}[A-Z0-9_]+)\s*\{{", text, re.M):
        ident = m.group(1)
        pos = m.end()
        depth = 1
        while pos < len(text) and depth > 0:
            if text[pos] == "{":
                depth += 1
            elif text[pos] == "}":
                depth -= 1
            pos += 1
        body = text[m.end() : pos - 1]
        advs = re.findall(r"^\s*EnableAdvance\s+(ADVANCE_[A-Z0-9_]+)", body, re.M)
        prereqs = re.findall(r"^\s*Prerequisites\s+(ADVANCE_[A-Z0-9_]+)", body, re.M)
        civ = re.search(r"^\s*CivilisationOnly\s+([A-Z0-9_]+)", body, re.M)
        cost_m = re.search(r"^\s*Cost\s+(\d+)", body, re.M)
        age_m = re.search(r"^\s*Age\s+(\S+)", body, re.M)
        recs[ident] = {
            "enable": advs,
            "prereqs": prereqs,
            "civ": civ.group(1) if civ else None,
            "cant_build": bool(re.search(r"^\s*CantBuild\b", body, re.M)),
            "gl_hidden": bool(re.search(r"^\s*GLHidden\b", body, re.M)),
            "cost": cost_m.group(1) if cost_m else "?",
            "age": age_m.group(1) if age_m else "?",
        }
    return recs


def main() -> None:
    names = load_names()
    advances = parse_records(GD / "Advance.txt", "ADVANCE_")
    units = parse_records(GD / "Units.txt", "UNIT_")
    buildings = parse_records(GD / "buildings.txt", "IMPROVE_")
    wonders = parse_records(GD / "Wonder.txt", "WONDER_")
    tileimps = parse_records(GD / "tileimp.txt", "TILEIMP_")
    governs = parse_records(GD / "govern.txt", "GOVERNMENT_")

    unlocks: dict[str, dict[str, list[str]]] = {
        adv: {"units": [], "buildings": [], "wonders": [], "other": []}
        for adv in advances
    }

    def tag_item(ident: str, rec: dict) -> str:
        disp = names.get(ident, ident)
        tags = []
        if rec["civ"] in CIV_TAG:
            tags.append(CIV_TAG[rec["civ"]])
        if rec["cant_build"]:
            tags.append("Summon/Special")
        return f"{disp} ({', '.join(tags)})" if tags else disp

    for uid, rec in units.items():
        for adv in rec["enable"]:
            if adv in unlocks:
                unlocks[adv]["units"].append(tag_item(uid, rec))
    for bid, rec in buildings.items():
        for adv in rec["enable"]:
            if adv in unlocks:
                unlocks[adv]["buildings"].append(tag_item(bid, rec))
    for wid, rec in wonders.items():
        for adv in rec["enable"]:
            if adv in unlocks:
                unlocks[adv]["wonders"].append(tag_item(wid, rec))
    for tid, rec in tileimps.items():
        for adv in rec["enable"]:
            if adv in unlocks:
                unlocks[adv]["other"].append(names.get(tid, tid))
    for gid, rec in governs.items():
        for adv in rec["enable"]:
            if adv in unlocks:
                unlocks[adv]["other"].append(names.get(gid, gid))

    gl_path = EN / "Great_Library.txt"
    text = gl_path.read_text(encoding="latin-1")

    # Normalize any gl_str-style ADVANCE_MINOTAUR_TRAINING_* tail into [SECTION]...[END]
    tail_pat = re.compile(r"\nADVANCE_MINOTAUR_TRAINING_GAMEPLAY\s+\".*", re.S)
    if tail_pat.search(text):
        text = tail_pat.sub("", text)
        text = text.rstrip() + (
            "\n\n[ADVANCE_MINOTAUR_TRAINING_GAMEPLAY]\n"
            "<c:245,240,225><h:0,0,0>Chaos-exclusive racial martial doctrine unlocking Minotaur Warriors and Minotaur Crossbowmen.\n"
            "[END]\n"
            "[ADVANCE_MINOTAUR_TRAINING_HISTORICAL]\n"
            "<c:245,240,225><h:0,0,0>In the Chaos-scorched labyrinths of Arcanus, horned minotaur warbands forge heavy crossbows and axes as their answer to Nature's swift centaurs.\n"
            "[END]\n"
            "[ADVANCE_MINOTAUR_TRAINING_PREREQ]\n"
            "<c:245,240,225><h:0,0,0>Requires:\n"
            "<L:DATABASE_ADVANCES,ADVANCE_WARRIOR_CODE>Warrior Code<e>\n"
            "<L:DATABASE_ADVANCES,ADVANCE_CHAOS_MAGIC>Chaos Magic<e>\n"
            "[END]\n"
            "[ADVANCE_MINOTAUR_TRAINING_STATISTICS]\n"
            "<c:245,240,225><h:0,0,0>Cost: 2280\nAge: 1\nBranch: 3\n"
            "[END]\n"
        )

    updated = 0
    for adv_id, arec in advances.items():
        if arec["gl_hidden"]:
            continue
        u = unlocks[adv_id]
        parts = []
        if u["units"]:
            parts.append("Units: " + ", ".join(u["units"]))
        if u["buildings"]:
            parts.append("Buildings: " + ", ".join(u["buildings"]))
        if u["wonders"]:
            parts.append("Wonders: " + ", ".join(u["wonders"]))
        if u["other"]:
            parts.append("Other: " + ", ".join(u["other"]))
        unlock_line = "Unlocks: " + (" | ".join(parts) if parts else "None directly (enables higher research / spells)")

        sec = f"[{adv_id}_GAMEPLAY]"
        idx = text.find(sec)
        if idx == -1:
            continue
        end_idx = text.find("[END]", idx)
        if end_idx == -1:
            continue
        body = text[idx + len(sec) : end_idx]
        # Remove any existing Unlocks: line(s) and append canonical Unlocks: line
        body_lines = [ln for ln in body.splitlines() if not ln.strip().startswith("Unlocks:")]
        # Also clean stale Centaur/Minotaur mentions in Shamanism/Warrior Code gameplay prose
        new_body = "\n".join(body_lines).rstrip() + "\n" + unlock_line + "\n"
        text = text[: idx + len(sec)] + new_body + text[end_idx:]
        updated += 1

    gl_path.write_text(text, encoding="latin-1")
    print(f"Updated {updated} active advance [ADVANCE_*_GAMEPLAY] sections in Great_Library.txt")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Wire description + <g:ICON_UNIT_*.tga> confirmation alertboxes into mom_summon.slc.

Idempotent: safe to re-run after edits or regeneration.
"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SUMMON_SLC = REPO / "scen0000" / "default" / "gamedata" / "mom_summon.slc"
SCEN_STR = REPO / "scen0000" / "english" / "gamedata" / "scen_str.txt"
UNITS_TXT = REPO / "scen0000" / "default" / "gamedata" / "Units.txt"

DESCRIPTIONS = {
    "UNIT_AIR_ELEMENTAL": ("Air Elemental", "Sorcery", "Swift elemental spirit of storm and sky. Ideal scout and flanker."),
    "UNIT_APPRENTICE": ("Apprentice", "Sorcery", "Initiate arcane caster able to project sorcerous bolts and support armies."),
    "UNIT_COCKATRICE": ("Cockatrice", "Nature", "Winged reptile whose petrifying gaze breaks heavy defenders."),
    "UNIT_CRUSADER": ("Crusader", "Life", "Zealous armored champion consecrated against Death and Chaos."),
    "UNIT_FLOATING_ISLAND": ("Floating Island", "Sorcery", "Levitation citadel carrying troops smoothly over sea and mountain."),
    "UNIT_GARGOYLE": ("Gargoyle", "Chaos", "Winged stone terror immune to fear, built to raid fortified borders."),
    "UNIT_GOBLIN": ("Goblin", "Chaos", "Cheap, fast raider summoned in haste for scouting and skirmishing."),
    "UNIT_GUARDIAN_SPIRIT": ("Guardian Spirit", "Life", "Ethereal sentinel of pure light that excels at holding strategic ground."),
    "UNIT_HELL_HOUNDS": ("Hell Hounds", "Chaos", "Fiery pack beasts breathing flame across front-line infantry."),
    "UNIT_ORC": ("Orc", "Chaos", "Ferocious chaos warrior with strong melee grit and savage shock value."),
    "UNIT_PHANTOM_WARRIORS": ("Phantom Warriors", "Sorcery", "Illusory shock legion striking straight through mortal defenses."),
    "UNIT_PRIEST": ("Priest", "Life", "Devoted healer and warder sustaining allied stacks on the march."),
    "UNIT_SKELETONS": ("Skeletons", "Death", "Tireless undead levies immune to morale loss and food scarcity."),
    "UNIT_SPRITES": ("Sprites", "Nature", "Fae skirmishers gliding swiftly across forest and woodland terrain."),
    "UNIT_TEMPLAR": ("Templar", "Life", "Elite holy knight wielding righteous steel against the Abyss."),
    "UNIT_TREANT": ("Treant", "Nature", "Ancient living oak guardian with towering durability in woodland defense."),
    "UNIT_VAMPIRE": ("Vampire", "Death", "Nocturnal blood-lord regenerating in shadow unless struck by Sacred Flame."),
    "UNIT_WARBEARS": ("Warbears", "Nature", "Armored primal beasts shattering enemy lines with raw strength."),
    "UNIT_WRAITH": ("Wraith", "Death", "Spectral reaper draining the living with chilling undead terror."),
    "UNIT_ZOMBIES": ("Zombies", "Death", "Relentless shambling horde absorbing punishment for darker champions."),
}


def parse_unit_stats() -> dict[str, tuple[str, str, str]]:
    txt = UNITS_TXT.read_text(encoding="latin-1")
    out = {}
    for u in DESCRIPTIONS:
        m = re.search(rf"^{u}\s*\{{(.*?)^\}}", txt, re.M | re.S)
        if not m:
            continue
        blk = m.group(1)
        atk = re.search(r"\bAttack\s+(\d+)", blk)
        dfn = re.search(r"\bDefense\s+(\d+)", blk)
        mov = re.search(r"\bMaxMovePoints\s+(\d+)", blk)
        out[u] = (
            atk.group(1) if atk else "?",
            dfn.group(1) if dfn else "?",
            str(int(mov.group(1)) // 100) if mov else "?",
        )
    return out


def main() -> None:
    st = SUMMON_SLC.read_text(encoding="latin-1")
    sc = SCEN_STR.read_text(encoding="latin-1")
    stats = parse_unit_stats()

    # 1. Replace immediate MomSummonChoice assignment inside MomSummonPick_* with confirm modal
    replaced = 0
    def repl(m: re.Match) -> str:
        nonlocal replaced
        u = m.group(1)
        replaced += 1
        return f"Message(player[0], 'MomSummonConfirm_{u}');"

    new_st = re.sub(
        r"MomSummonChoice\[player\[0\]\] = UnitDB\((UNIT_[A-Z0-9_]+)\);",
        repl,
        st,
    )

    # 2. Append alertbox 'MomSummonConfirm_<UNIT>' blocks if missing
    added_boxes = 0
    marker = "// ===== SUMMON DESCRIPTION & ARTWORK CONFIRMATION ====="
    if marker not in new_st:
        blocks = [f"\n{marker}\n"]
        for u in sorted(DESCRIPTIONS):
            key = f"MOM_SUMMON_CONF_{u}"
            blocks.append(
                f"alertbox 'MomSummonConfirm_{u}' {{\n"
                f"    Show();\n"
                f"    Text(ID_{key});\n"
                f"    Button(ID_MOM_SUMMON_BTN_CANCEL_CLOSE) {{\n"
                f"        Kill();\n"
                f"    }}\n"
                f"    Button(ID_MOM_SUMMON_BTN_CONFIRM) {{\n"
                f"        MomSummonChoice[player[0]] = UnitDB({u});\n"
                f"        Kill();\n"
                f"    }}\n"
                f"}}\n"
            )
            added_boxes += 1
        new_st = new_st.rstrip() + "\n" + "\n".join(blocks)

    if new_st != st:
        SUMMON_SLC.write_text(new_st, encoding="latin-1")

    # 3. Append string definitions to scen_str.txt if missing
    add_lines = []
    if "MOM_SUMMON_BTN_CONFIRM\t" not in sc and "MOM_SUMMON_BTN_CONFIRM " not in sc:
        add_lines.append('MOM_SUMMON_BTN_CONFIRM\t\t"Summon"')
    if "MOM_SUMMON_BTN_CANCEL_CLOSE\t" not in sc and "MOM_SUMMON_BTN_CANCEL_CLOSE " not in sc:
        add_lines.append('MOM_SUMMON_BTN_CANCEL_CLOSE\t\t"Cancel"')
    for u in sorted(DESCRIPTIONS):
        key = f"MOM_SUMMON_CONF_{u}"
        if f"{key}\t" in sc or f"{key} " in sc:
            continue
        name, sphere, blurb = DESCRIPTIONS[u]
        atk, dfn, mov = stats.get(u, ("?", "?", "?"))
        add_lines.append(
            f'{key}\t\t"SUMMON {name.upper()} ({sphere})\\nATK {atk} | DEF {dfn} | MOV {mov}\\n{blurb}\\n<g:ICON_{u}.tga>"'
        )
    if add_lines:
        sc_new = sc.rstrip() + "\n\n# Summon confirmation descriptions + unit artwork\n" + "\n".join(add_lines) + "\n"
        SCEN_STR.write_text(sc_new, encoding="latin-1")

    print(f"REWIRED {replaced} summon buttons, ADDED {added_boxes} confirm alertboxes, ADDED {len(add_lines)} strings")


if __name__ == "__main__":
    main()

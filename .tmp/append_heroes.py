import csv
import json
import pathlib

mom = pathlib.Path(r"h:\Program Files(x86)\Activision\Call To Power 2\Scenarios\mom")
heroes_csv = mom / "momjr_csv" / "heroes.csv"
units_csv = mom / "momjr_csv" / "units.csv"
policy_path = mom / "momjr_csv" / "mod_policy.json"

excluded = {
    "HERO_BASILISK", "HERO_CALL_THE_VOID", "HERO_CATEGORY_HERO_ABILITIES",
    "HERO_CATEGORY_HEROES", "HERO_EXPERIENCE_LEVEL", "HERO_HERO",
    "HERO_HERO_ABILITIES", "HERO_HERO_STRATEGY", "HERO_HEROISM",
    "HERO_LIST_OF_HEROES", "HERO_RECALL_HERO", "HERO_SUMMON_HERO",
}


def map_art_and_sphere(htype: str, name: str):
    t = (htype + " " + name).lower()
    if any(k in t for k in ("necromancer", "black knight", "deth", "ravashack", "mortu")):
        return ("ICON_UNIT_DEATH_KNIGHT", "SPRITE_DEATH_KNIGHT", "death")
    if any(k in t for k in ("druid", "ranger", "elven", "beastmaster", "huntress")):
        return ("ICON_UNIT_DRUID", "SPRITE_DRUID", "nature")
    if any(k in t for k in ("paladin", "priestess", "healer", "chosen", "knight")):
        return ("ICON_UNIT_PALADINS", "SPRITE_PALADINS", "life")
    if any(k in t for k in ("chaos", "orc", "barbarian", "warlock", "amazon")):
        return ("ICON_UNIT_WAR_MAGE", "SPRITE_WAR_MAGE", "chaos")
    if "dwarf" in t:
        return ("ICON_UNIT_DWARF_WARRIOR", "SPRITE_DWARF_WARRIOR", "neutral")
    return ("ICON_UNIT_ARCH_MAGE", "SPRITE_ARCH_MAGE", "sorcery")


existing_units = units_csv.read_text(encoding="utf-8-sig")
with heroes_csv.open(encoding="utf-8-sig", newline="") as f:
    hrows = [r for r in csv.DictReader(f) if r["ident"] not in excluded]
assert len(hrows) == 35, f"Expected 35 heroes, got {len(hrows)}"

new_lines = []
new_idents = []
next_id = 99
for r in hrows:
    ident = r["ident"]
    display_name = ident.replace("_", " ").title()
    unit_ident = "UNIT_" + ident
    if f",{display_name}," in existing_units:
        continue
    new_idents.append(unit_ident)
    atk = max(4, int(float(r.get("melee_attack") or r.get("ranged_attack") or 6)))
    dfn = max(3, int(float(r.get("defense") or 4)))
    hp = max(10, int(float(r.get("hit_points") or 10)))
    mv = max(2, int(float(r.get("movement") or 2)))
    cost = max(6, int(float(r.get("hire_cost") or 100)) // 20)
    icon, sprite, sphere = map_art_and_sphere(r.get("type", ""), r.get("name", ""))
    desc = (r.get("description") or f"{display_name}: a summonable hero.").replace('"', "'").replace("\r", " ").replace("\n", " ").strip()
    if len(desc) > 220:
        desc = desc[:217] + "..."
    row = f'21,{next_id},{display_name},0,{mv},{atk}a,{dfn}d,{hp}h,2f,{cost},nil,{icon},{sprite},SOUND_SELECT1_WARRIOR,SOUND_MOVE_WARRIOR,SOUND_ATTACK_WARRIOR,{sphere},,,"{desc}",'
    new_lines.append(row)
    next_id += 1

if new_lines:
    units_csv.write_text(existing_units.rstrip("\r\n") + "\n" + "\n".join(new_lines) + "\n", encoding="utf-8")

policy = json.loads(policy_path.read_text(encoding="utf-8"))
heroes_list = policy["unit_roles"]["heroes"]
for uid in new_idents:
    if uid not in heroes_list:
        heroes_list.append(uid)
policy["unit_roles"]["wave7_heroes"] = new_idents
policy_path.write_text(json.dumps(policy, indent=2) + "\n", encoding="utf-8")
print("Appended", len(new_lines), "heroes; total heroes in policy:", len(heroes_list))

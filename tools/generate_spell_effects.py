"""Generate bounded spell effects over a generated MoM scenario.

Stage | Mechanism | Tag | Requirements
----- | --------- | --- | ------------
READ | Load source spells and policy | [mandatory] | R144-R145
TRANSFORM | Build bounded Stasis and Word of Recall effects | [mandatory] | R144-R145
WRITE | Reconcile the spell dispatchers and player-facing text | [mandatory] | R144-R145

R144. When Stasis targets units, pending runtime flags activate at their next
owner turn and prevent normal movement and direct battles for that turn. A successful
cast charges the scaled source cost once. Text discloses the proxy's limits.
R145. When Word of Recall succeeds, the selected singleton land unit moves to
its owner's first city if that city is empty and costs the policy-scaled spell price once.

CLOSED: Zeroing movement was rejected because the engine permits a first move.
Preconditions: The selected scenario has the generated spellbook and concept DB.
Failure modes: Missing or ambiguous markers stop generation before writing.
"""
import argparse
import csv
import importlib.util
import json
import os
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SHARED_GENERATOR = Path(r"H:\Program Files(x86)\Activision\Call To Power 2\tools\ctp2_generator.py")
DESCRIPTION = ("Click a tile to mark its units. Each loses normal movement and direct battles "
               "for its next owner turn; a mixed army is blocked while grouped. "
               "No upkeep. Pending and active marks vanish on reload. Forced movement "
               "and transported passengers are not covered; bombardment remains possible. The source resistance "
               "rolls and Disenchant True are not supported.")


def spell_cost(ident: str) -> int:
    """Return the policy-scaled cost for one uniquely identified source spell.

    Args:
        ident: Source CSV identifier.

    Returns:
        The cost used in the spellbook.

    Require: The source row and cost policy exist.
    Guarantee: The cost uses the same rarity multiplier and bounds as the shared generator.
    """
    with (ROOT / "momjr_csv/spells.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row["ident"] == ident]
    if len(rows) != 1:
        raise ValueError(f"Expected one source row for {ident}")
    row = rows[0]
    policy = json.loads((ROOT / "momjr_csv/mod_policy.json").read_text(encoding="utf-8-sig"))
    scale = policy["spellbook"]["cost_rescale"]
    factor = scale.get("rarity_factors", {}).get(row["rarity"].lower(), scale["rescale_factor"])
    return max(scale["min_cost"], min(scale["max_cost"], int(int(row["overland_cost"]) * factor)))


def load_surfaces(scenario: Path) -> tuple[dict, dict]:
    """Read the generated spellbook, strings, and library surfaces."""
    paths = {
        "cast": scenario / "default/gamedata/mom_spellbook_cast.slc",
        "menu": scenario / "default/gamedata/mom_spellbook_sorcery.slc",
        "strings": scenario / "english/gamedata/scen_str.txt",
        "concept": scenario / "default/gamedata/concept.txt",
        "library": scenario / "english/gamedata/Great_Library.txt",
        "names": scenario / "english/gamedata/gl_str.txt",
    }
    return paths, {key: path.read_text(encoding="latin-1") for key, path in paths.items()}


def write_surfaces(paths: dict, data: dict) -> None:
    """Publish reconciled spellbook surfaces to the selected scenario."""
    for key, path in paths.items():
        path.write_text(data[key], encoding="latin-1", newline="\n")


def update_library(data: dict, ident: str, name: str, description: str, cost: int) -> None:
    """Reconcile one spell's concept, library article, and display name."""
    concept, removed = re.subn(rf'^{ident}\s*\{{[^\n]*\}}\n', '', data["concept"], flags=re.M)
    first, remainder = concept.split("\n", 1)
    data["concept"] = str(int(first) + 1 - removed) + "\n" + remainder.rstrip() + f"\n{ident} {{ CONCEPT_DEFAULT_ICON ICON_CONCEPT_ADVANCES }}\n"
    library = re.sub(rf'\[{ident}_GAMEPLAY\].*?\[END\]\n', '', data["library"], flags=re.S)
    data["library"] = library.rstrip() + f"\n[{ident}_GAMEPLAY]\n<c:245,240,225><h:0,0,0>{name} costs {cost} mana. {description}\n[END]\n"
    names = re.sub(rf'^{ident}\s+.*\n', '', data["names"], flags=re.M)
    data["names"] = names.rstrip() + f'\n{ident}\t\t"Spell: {name}"\n'


def add_details_button(menu: str, spell_id: int, button: str, concept: str) -> str:
    """Place the spell's library link after the mandatory Close button."""
    line = f"    Button({button}) {{ Kill(); LibraryConcept(ConceptDB({concept})); }}"
    menu = menu.replace("\n" + line, "")
    menu = re.sub(rf"\n    Button\(ID_MOM_SPELL_INFO\) \{{\n        Kill\(\);\n        LibraryConcept\(ConceptDB\({concept}\)\);\n    \}}", "", menu)
    pattern = rf"(alertbox 'MomSpellConfirm_{spell_id}' \{{\n    Show\(\);\n    Text\(ID_MOM_SPELL_DESC_{spell_id}\);\n    Button\(ID_MOM_SPELL_CLOSE\) \{{\n        Kill\(\);\n        Message\(player\[0\], 'MomSpellHub_sorcery'\);\n    \}})"
    result, count = re.subn(pattern, lambda match: match.group() + "\n" + line, menu)
    if count != 1:
        raise ValueError(f"Confirmation {spell_id} Close button is missing")
    return result


def validate_cost_guard(menu: str, spell_id: int, cost: int) -> None:
    """Require one confirmation guard matching the current policy-scaled cost.

    Args:
        menu: Generated Sorcery spellbook source.
        spell_id: Spellbook identifier.
        cost: Current policy-scaled cost.

    Raises:
        ValueError: The confirmation or its cost guard is missing or ambiguous.
    """
    pattern = rf"alertbox 'MomSpellConfirm_{spell_id}' \{{(.*?)(?=\n\}})"
    confirmations = re.findall(pattern, menu, flags=re.S)
    if len(confirmations) != 1:
        raise ValueError(f"Expected one confirmation for spell {spell_id}")
    guards = re.findall(r"if \(MomMagicCur\[player\[0\]\] >= (\d+)\)", confirmations[0])
    if guards != [str(cost)]:
        raise ValueError(f"Spell {spell_id} confirmation cost does not match {cost}")


def generate(scenario: Path, data: dict) -> None:
    """Reconcile Stasis outputs in the selected scenario.

    Args:
        scenario: Generated scenario directory with existing spellbook files.
        data: In-memory spellbook surfaces to reconcile.

    Require: The shared emitter, Stasis row, and unique dispatcher exist.
    Guarantee: The generated Stasis branch and text use the same scaled cost.
    Maintain: All unrelated generated data remains unchanged.
    Assert: Every required replacement matches exactly once.
    """
    cost = spell_cost("SPELL_STASIS")
    os.environ["CTP2_MOD_DIR"] = str(ROOT)
    sys.path.insert(0, str(SHARED_GENERATOR.parent))
    module_spec = importlib.util.spec_from_file_location("ctp2_generator", SHARED_GENERATOR)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    target = "\n".join(module._stasis_target_lines(cost))
    target = target.replace("    int_t cellCount;", "    int_t cellCount;\n    int_t marked;")
    target = target.replace("MomCastCountDisp", "marked")
    target = target.replace("            if (IsHumanPlayer(sp)) { MomMagicCurDisp = MomMagicCur[sp]; }", "")

    validate_cost_guard(data["menu"], 78, cost)

    def replace_one(value: str, pattern: str, replacement: str) -> str:
        """Replace a single required generated region, failing on drift."""
        result, count = re.subn(pattern, lambda _: replacement, value, flags=re.S)
        if count != 1:
            raise ValueError(f"Expected one match for {pattern!r}, found {count}")
        return result

    cast = data["cast"]
    cast = re.sub(r"\n// R144 STASIS BEGIN\n.*?// R144 STASIS END\n", "\n", cast, flags=re.S)
    cast = re.sub(r"\n// Stasis: immobilize units at clicked tile until owner's next turn \(GENERATED\).*?messagebox 'MomStasisEmpty' \{.*?\n\}\n", "\n", cast, flags=re.S)
    cast = cast.replace("            if (UnitHasUserFlag(eu, 9) == 1) {\n                AddMovement(eu, 0 - UnitMovementLeft(eu));\n                ClearUnitUserFlag(eu, 9);\n            }\n", "")
    branch_pattern = r"(?<=    \} elseif \(spellId == 78\) \{\n).*?(?=    \} elseif \(spellId == 79\) \{)"
    branch = re.search(branch_pattern, cast, flags=re.S)
    if not branch or "// Stasis (instant_damage)" not in branch.group():
        raise ValueError("Spellbook ID 78 no longer identifies Stasis")
    cast = replace_one(cast, branch_pattern, f'        // Stasis (instant_damage) - cost {cost}\n        BeginTargetMode("MomStasisTarget");\n')
    handlers = ["// R144 STASIS BEGIN", target,
                "messagebox 'MomStasisDone' {\n    Show();\n    Text(ID_MOM_STASIS_DONE);\n}",
                "messagebox 'MomStasisEmpty' {\n    Show();\n    Text(ID_MOM_STASIS_EMPTY);\n}",
                "HandleEvent(BeginTurnUnit) 'MomStasisTurn' post {",
                "    if (UnitHasUserFlag(unit[0], 8) == 1) { ClearUnitUserFlag(unit[0], 8); }",
                "    if (UnitHasUserFlag(unit[0], 9) == 1) {",
                "        ClearUnitUserFlag(unit[0], 9);",
                "        SetUnitUserFlag(unit[0], 8);",
                "    }", "}"]
    for event in ("MoveOrder", "MoveToOrder", "MoveArmy", "MoveIntoTransport", "Battle"):
        handlers.extend([f"HandleEvent({event}) 'MomStasis{event}' pre {{", "    int_t i;", "    unit_t u;", "    army_t a;", "    a = army[0];", "    for (i = 0; i < a.size; i = i + 1) {", "        GetUnitFromArmy(a, i, u);", "        if (UnitHasUserFlag(u, 8) == 1) { return STOP; }", "    }", "}"])
    handlers.append("// R144 STASIS END\n")
    data["cast"] = cast.rstrip() + "\n\n" + "\n".join(handlers)

    data["menu"] = add_details_button(data["menu"], 78, "ID_MOM_STASIS_INFO", "CONCEPT_SPELL_STASIS")
    strings = data["strings"]
    strings = re.sub(r"^MOM_STASIS_(?:DONE|EMPTY|INFO)\s+.*\n", "", strings, flags=re.M)
    strings = re.sub(r'^MOM_SPELL_DESC_78\s+.*$', lambda _: f'MOM_SPELL_DESC_78\t\t"Stasis\\n{DESCRIPTION}\\nCost: {cost} mana"', strings, flags=re.M)
    data["strings"] = strings.rstrip() + '\nMOM_STASIS_DONE\t\t"Stasis marked the units for their next turn."\nMOM_STASIS_EMPTY\t\t"No unmarked units. No mana spent."\nMOM_STASIS_INFO\t\t"Details"\n'
    data["library"] = data["library"].replace("\nSignature Spell: Stasis (deploys Phantom Warriors at a city within 2 tiles).\n", "\n")
    update_library(data, "CONCEPT_SPELL_STASIS", "Stasis", DESCRIPTION, cost)
    print(f"Stasis generated at {scenario}, cost {cost} mana")


def generate_recall(scenario: Path, data: dict) -> None:
    """Generate the single-unit Word of Recall proxy.

    Args:
        scenario: Scenario generated from the control-plane CSV files.
        data: In-memory spellbook surfaces to reconcile.

    Require: The spellbook dispatcher and land-unit records are present.
    Guarantee: Only an eligible selected unit moves to its owner's empty first
        city, with a single scaled mana charge and matching description.
    Maintain: Invalid selection, destination, or transport costs no mana.
    Assert: Spellbook ID 67 identifies Word of Recall.
    """
    cost = spell_cost("SPELL_WORD_OF_RECALL")
    units = (scenario / "default/gamedata/Units.txt").read_text(encoding="latin-1")
    blocks = re.findall(r"^(UNIT_[A-Z0-9_]+)\s*\{(.*?)^\}", units, flags=re.M | re.S)
    land = [ident for ident, block in blocks
            if re.search(r"^\s*MovementType:\s*Land\s*$", block, re.M)
            and not re.search(r"^\s*CantMove\s*$", block, re.M)]
    if not land:
        raise ValueError("No land-unit records found")
    validate_cost_guard(data["menu"], 67, cost)
    cast = data["cast"]
    branch_pattern = r"(?<=    \} elseif \(spellId == 67\) \{\n).*?(?=    \} elseif \(spellId == 68\) \{)"
    branch = re.search(branch_pattern, cast, flags=re.S)
    if not branch or "// Word of Recall (instant_damage)" not in branch.group():
        raise ValueError("Spellbook ID 67 no longer identifies Word of Recall")
    cast = re.sub(r"\n// R145 RECALL BEGIN\n.*?// R145 RECALL END\n", "\n", cast, flags=re.S)
    cast = re.sub(r"\n{3,}(?=// R144 STASIS BEGIN)", "\n\n", cast)
    declarations = "    army_t recallArmy;\n    int_t recallFound;\n    int_t recallLand;\n    int_t recallOk;\n"
    cast = cast.replace(declarations, "")
    cast = cast.replace("    city_t tmpCity;\n", "    city_t tmpCity;\n" + declarations, 1)
    lines = [f"        // Word of Recall (instant_damage) - cost {cost}",
             "        recallFound = 0;", "        recallLand = 0;", "        recallOk = 0;",
             "        for (uIdx = 0; uIdx < numUnits; uIdx = uIdx + 1) {",
             "            GetUnitByIndex(p, uIdx, scanUnit);",
             "            if (IsUnitSelected(scanUnit)) {", "                killUnit = scanUnit;",
             "                recallFound = 1;", "            }", "        }"]
    lines.append("        if (recallFound == 1) {")
    lines.extend(f"            if (killUnit.type == UnitDB({ident})) {{ recallLand = 1; }}" for ident in land)
    lines.append("        }")
    lines.extend(["        if (recallFound == 1) {", "            if (recallLand == 1) {",
                  "                if (player[0].cities > 0) {", "                    GetCityByIndex(p, 0, tmpCity);",
                  "                    if (CityIsValid(tmpCity)) {", "                        if (GetArmyFromUnit(killUnit, recallArmy)) {",
                  "                            if (recallArmy.size == 1) {", "                                if (MaxCargoSize(killUnit) == 0) {",
                  "                                    if (IsWater(killUnit.location) == 0) {",
                  "                                        if (IsWater(tmpCity.location) == 0) {",
                  "                                            if (Distance(killUnit.location, tmpCity.location) > 0) {",
                  "                                                if (GetUnitsAtLocation(tmpCity.location) == 0) { recallOk = 1; }",
                  "                                            }", "                                        }", "                                    }",
                  "                                }", "                            }", "                        }", "                    }", "                }", "            }", "        }",
                  f"        if (MomMagicCur[p] < {cost}) {{", "            Message(p, 'MomNotEnoughMana');",
                  "        } elseif (recallOk == 1) {", f"            MomMagicCur[p] = MomMagicCur[p] - {cost};",
                  "            Event:Teleport(recallArmy, tmpCity.location);", "            Message(p, 'MomRecallDone');",
                  "        } else {", "            Message(p, 'MomRecallBlocked');", "        }"])
    data["cast"] = re.sub(branch_pattern, lambda _: "\n".join(lines) + "\n", cast, count=1, flags=re.S).rstrip() + "\n\n// R145 RECALL BEGIN\nmessagebox 'MomRecallDone' {\n    Show();\n    Text(ID_MOM_RECALL_DONE);\n}\nmessagebox 'MomRecallBlocked' {\n    Show();\n    Text(ID_MOM_RECALL_BLOCKED);\n}\n// R145 RECALL END\n"
    description = ("Returns your selected single land unit to your first city. The city must be empty and on a different land tile. "
                   "Transport units and transported units are ineligible. The first city is a proxy for the summoning circle. "
                   "No upkeep or combat effect. The instant move persists on save/reload.")
    data["menu"] = add_details_button(data["menu"], 67, "ID_MOM_RECALL_INFO", "CONCEPT_SPELL_WORD_OF_RECALL")
    strings = re.sub(r"^MOM_RECALL_(?:DONE|BLOCKED|INFO)\s+.*\n", "", data["strings"], flags=re.M)
    strings, count = re.subn(r'^MOM_SPELL_DESC_67\s+.*$', lambda _: f'MOM_SPELL_DESC_67\t\t"Word of Recall\\n{description}\\nCost: {cost} mana"', strings, flags=re.M)
    if count != 1:
        raise ValueError("Word of Recall description not found")
    data["strings"] = strings.rstrip() + '\nMOM_RECALL_DONE\t\t"Word of Recall returned your unit to your first city."\nMOM_RECALL_BLOCKED\t\t"No eligible selected unit or empty destination city. No mana spent."\nMOM_RECALL_INFO\t\t"Details"\n'
    update_library(data, "CONCEPT_SPELL_WORD_OF_RECALL", "Word of Recall", description, cost)
    print(f"Word of Recall generated at {scenario}, cost {cost} mana, {len(land)} land units")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", type=Path, default=ROOT / "scen0000")
    parser.add_argument("--effect", choices=("stasis", "recall", "all"), default="all")
    args = parser.parse_args()
    paths, data = load_surfaces(args.scenario)
    if args.effect in ("stasis", "all"):
        generate(args.scenario, data)
    if args.effect in ("recall", "all"):
        generate_recall(args.scenario, data)
    write_surfaces(paths, data)

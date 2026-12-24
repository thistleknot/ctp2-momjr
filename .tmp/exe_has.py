"""exe_has.py - which SLIC builtin / token names does an executable contain?

Scratch probe. NO GOVERNING SPEC. Basis: OQ-ABY-12 in specs/abyss-use-cases.md
("which effect verbs does the shipped ctp2.exe support"), 2026-12-18.
Usage: python -I exe_has.py <exe> <slc_or_txt> [<slc_or_txt> ...]
       python -I exe_has.py <exe> --tokens Name1 Name2 ...
Reads the exe's ASCII strings (len >= 4) and reports each called name
(Identifier followed by '(') from the given SLIC files that is NOT an exact
string in the exe. SLIC keywords and segment syntax are skipped.
Guarantee: read-only; prints one line per missing name and a total.
"""
import re
import sys
from pathlib import Path

SLIC_SYNTAX = {"HandleEvent", "Button", "Text", "Title", "Message", "MessageBox",
               "Kill", "Show", "Abort", "if", "elseif", "while", "for", "return"}

exe_bytes = Path(sys.argv[1]).read_bytes()
exe_strings = set(m.group().decode() for m in re.finditer(rb"[A-Za-z_][A-Za-z0-9_]{3,}", exe_bytes))

if sys.argv[2] == "--tokens":
    for token in sys.argv[3:]:
        print(f"{token:24s} {'present' if token in exe_strings else 'ABSENT'}")
    raise SystemExit(0)

missing = {}
for name in sys.argv[2:]:
    text = Path(name).read_text(encoding="latin-1")
    text = re.sub(r"//[^\n]*", "", text)
    for call in re.finditer(r"\b([A-Z][A-Za-z0-9_]+)\s*\(", text):
        token = call.group(1)
        if token in SLIC_SYNTAX or token in exe_strings:
            continue
        missing.setdefault(token, set()).add(Path(name).name)
for token, files in sorted(missing.items()):
    print(f"NOT IN EXE: {token:28s} used in {', '.join(sorted(files))}")
print(f"TOTAL missing names: {len(missing)}")

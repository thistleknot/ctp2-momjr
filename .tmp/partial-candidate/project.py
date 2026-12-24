from pathlib import Path
import re

base = Path(__file__).parent.parent
candidate = Path(__file__).parent / 'scen0000'
source = base / 'regen/scen0000'

def read(root, rel):
    return (root / rel).read_text(encoding='latin-1')

def write(rel, value):
    (candidate / rel).write_text(value, encoding='latin-1', newline='')

def block(text, ident):
    match = re.search(r'(?m)^' + re.escape(ident) + r'\s*\{', text)
    assert match, ident
    start = match.start()
    depth = 0
    for pos in range(text.index('{', start), len(text)):
        depth += (text[pos] == '{') - (text[pos] == '}')
        if depth == 0:
            return text[start:pos + 1]
    raise ValueError(ident)

rel = 'default/gamedata/Units.txt'
text, generated = read(candidate, rel), read(source, rel)
for ident in ('UNIT_FLOATING_ISLAND', 'UNIT_SPRITES'):
    assert not re.search(r'(?m)^' + ident + r'\s*\{', text)
    text += '\n\n' + block(generated, ident) + '\n'
write(rel, text)

rel = 'default/gamedata/uniticon.txt'
text, generated = read(candidate, rel), read(source, rel)
for ident in ('ICON_UNIT_FLOATING_ISLAND', 'ICON_UNIT_SPRITES'):
    text += '\n' + block(generated, ident) + '\n'
write(rel, text)

rel = 'default/gamedata/Advance.txt'
text = read(candidate, rel)
before = block(text, 'ADVANCE_CHIVALRY')
assert 'Prerequisites ADVANCE_TRADE' not in before
after = before.replace('Prerequisites ADVANCE_FEUDALISM', 'Prerequisites ADVANCE_FEUDALISM\n   Prerequisites ADVANCE_TRADE')
write(rel, text.replace(before, after, 1))

rel = 'english/gamedata/gl_str.txt'
text, generated = read(candidate, rel), read(source, rel)
for ident in ('DESCRIPTION_UNIT_FLOATING_ISLAND', 'DESCRIPTION_UNIT_SPRITES', 'UNIT_FLOATING_ISLAND_SUMMARY', 'UNIT_SPRITES_SUMMARY'):
    match = re.search(r'(?m)^' + ident + r'\s+"[^\r\n]*"', generated)
    assert match, ident
    line = match.group().replace('with Forester; retains the source Flying and forest-guidance roles', 'with flight; its source forest-guidance ability is unavailable')
    text += '\n' + line + '\n'
write(rel, text)

rel = 'english/gamedata/Great_Library.txt'
text, generated = read(candidate, rel), read(source, rel)
for unit in ('UNIT_FLOATING_ISLAND', 'UNIT_SPRITES'):
    for suffix in ('PREREQ', 'STATISTICS', 'GAMEPLAY', 'HISTORICAL', 'SUMMARY'):
        ident = unit + '_' + suffix
        match = re.search(r'(?ms)^\[' + ident + r'\][^\r\n]*\r?\n.*?(?=^\[|\Z)', generated)
        assert match, ident
        text += '\n' + match.group()
write(rel, text)

rel = 'default/gamedata/mom_gating.slc'
text = read(candidate, rel)
text = text.replace('if (theUnit == UnitDB(UNIT_LAMP)\n', 'if (theUnit == UnitDB(UNIT_LAMP)\n    || theUnit == UnitDB(UNIT_FLOATING_ISLAND)\n    || theUnit == UnitDB(UNIT_SPRITES)\n', 1)
assert '|| theUnit == UnitDB(UNIT_SPRITES)' in text
write(rel, text)
print('projected 2 units, icons, strings, library sections, prerequisite and nonbuildable rule')

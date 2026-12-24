import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(r'H:\Program Files(x86)\Activision\Call To Power 2')
SCEN = ROOT / 'Scenarios' / 'mom' / 'scen0000' / 'default' / 'gamedata'
CSV_DIR = ROOT / 'Scenarios' / 'mom' / 'momjr_csv'

print('=== REVISION 1 BALANCE AUDIT ===')

# 1. Government RPS audit
gtext = (SCEN / 'govern.txt').read_text(encoding='latin-1')
print('\n[1] GOVERNMENTS (govern.txt):')
for gov in ['GOVERNMENT_ANARCHY', 'GOVERNMENT_MONARCHY', 'GOVERNMENT_REPUBLIC', 'GOVERNMENT_THEOCRACY']:
    m = re.search(rf'({gov}\s*\{{.*?\n\}})', gtext, re.S)
    b = m.group(1)
    def gval(k):
        mm = re.search(rf'\b{k}\s+([-0-9.]+)', b)
        return mm.group(1) if mm else '?'
    print(f"  {gov:22s} | Cities={gval('TooManyCitiesThreshold'):>2s} | Know={gval('KnowledgeCoef'):>4s} | Prod={gval('ProductionCoef'):>4s} | Gold={gval('GoldCoef'):>4s} | Supp={gval('SupportCoef'):>4s} | Def={gval('DefenseCoef'):>4s} | Crime={gval('CrimeCoef'):>4s}")

# 2. Sphere unit & summon parity audit (sphere mapping from units.csv)
csv_spheres = {}
with open(CSV_DIR / 'units.csv', encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        uid = 'UNIT_' + re.sub(r'[^A-Z0-9]+', '_', row['name'].upper()).strip('_')
        csv_spheres[uid] = row.get('sphere', '').strip().upper()

utext = (SCEN / 'Units.txt').read_text(encoding='latin-1')
spheres = ['LIFE', 'NATURE', 'SORCERY', 'DEATH', 'CHAOS']
sphere_units = defaultdict(list)
for m in re.finditer(r'^(UNIT_[A-Z0-9_]+)\s*\{', utext, re.M):
    uid = m.group(1)
    s = m.end()
    d = 1
    i = s
    while i < len(utext) and d > 0:
        if utext[i] == '{': d += 1
        elif utext[i] == '}': d -= 1
        i += 1
    blk = utext[s:i]
    sp = csv_spheres.get(uid, '')
    if sp in spheres:
        atk = int(re.search(r'\bAttack\s+(\d+)', blk).group(1))
        dfn = int(re.search(r'\bDefense\s+(\d+)', blk).group(1))
        cost = int(re.search(r'\bShieldCost\s+(\d+)', blk).group(1))
        cant_build = bool(re.search(r'\bCantBuild\b', blk))
        sphere_units[sp].append((uid, cant_build, atk, dfn, cost))

print('\n[2] SPHERE UNITS (Units.txt + units.csv):')
for sp in spheres:
    ulist = sphere_units[sp]
    avg_atk = sum(u[2] for u in ulist) / max(1, len(ulist))
    avg_def = sum(u[3] for u in ulist) / max(1, len(ulist))
    print(f"  {sp:8s}: {len(ulist):2d} units | avgAtk={avg_atk:5.1f} | avgDef={avg_def:5.1f} | {[u[0].replace('UNIT_','') + ('*' if u[1] else '') for u in ulist]}")

# 3. Check mom_magic.slc player bounds & school pct
mtext = (SCEN / 'mom_magic.slc').read_text(encoding='latin-1')
pcts = re.findall(r'MomMagicSchoolPct\[p\]\s*=\s*(\d+)', mtext)
p_loops = re.findall(r'for\s*\(\s*\w+\s*=\s*1;\s*\w+\s*<=?\s*(\d+)', mtext)
print('\n[3] MOM_MAGIC.SLC:')
print(f'  MomMagicSchoolPct values: {pcts}')
print(f'  Player loop upper bounds: {p_loops}')

# 4. Check Abyss SLIC pacing
for fn in ['mom_abyss_stage.slc', 'mom_abyss_portal.slc', 'mom_abyss_wardens.slc', 'mom_abyss_queen.slc']:
    st = (SCEN / fn).read_text(encoding='latin-1')
    print(f'  {fn}: lines={len(st.splitlines())}, uses GetPlayerAge={("GetPlayerAge" in st)}, uses GetCurrentRound={("GetCurrentRound" in st)}')

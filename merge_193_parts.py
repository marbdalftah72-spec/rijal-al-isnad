#!/usr/bin/env python3
"""Merge batch 193 parts A-E into data/batch193.json + full archive + trim dropped.
Numbering (final numbers 3151-3167 with 3165 VACANT, precedent 3142/2588/2603/2652):
  part A: 1862->3151 (independent; al-Mizzi tarjama 1834, 'qil huwa Rafi ibn
          Khadij' not decisive, precedent 1858/3148), 1863->3152, 1864->3153,
          1865->3154 (reserve from batch 192 part E, renumbered +1)
  part B: 1869->3155 (reserve), 1870->3156, 1871->3157, 1872->3158
  part C: 1873->3159, 1874->3160, 1875->3161, 1876->3162
  part D: 1877->3163, 1878->3164, [1879 covered <- 613], 1880->3166
          (3165 VACANT: D was already numbered 1880->3166, precedent 3142)
  part E: 1881->3167 (Rubayh ibn Abd al-Rahman ibn Abi Sa'id al-Khudri)
TK tarjama map (from page headers):
  1862 <- 1834/1962; 1863 <- 1835/1963; 1864 <- 1836/1964; 1865 <- 1837/1965;
  [1866 <- 1838/1966 covered <- 417]; [1867 <- 1839/1967 covered <- 456];
  [1868 <- NO tarjama, deferred by name #64]; 1869 <- 1840/1968;
  1870 <- 1841/1969; 1871 <- 1842/1970; 1872 <- 1843/1971; 1873 <- 1844/1972;
  1874 <- 1845/1973; 1875 <- 1846/1974; 1876 <- 1847/1975; 1877 <- 1848/1976;
  1878 <- 1849/1977; [1879 <- 1850/1978 covered <- 613]; 1880 <- 1851/1979;
  1881 <- 1852/1980.
Offset: Islamweb = tarjama +128 throughout, no break. Entry->tarjama:
tarjama = entry - 29 from 1869 onward (unchanged). Shamela 8609/131
(printed 205) covers entries 1869-1882; page 132 starts at entry 1883.
Verifies: 16 narrators, expected numbers (3165 absent); full == trimmed +
dropped per narrator; chain[hi]==name; gauge==0; no forbidden chars in
visible fields; no chain member dropped by trim; every non-thabit relation
in the full lists survives in the trimmed boxes (batch 191 lesson).
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = [3151, 3152, 3153, 3154, 3155, 3156, 3157, 3158, 3159, 3160, 3161,
            3162, 3163, 3164, 3166, 3167]

# part sources: (trimmed file, full file, trim-dropped file)
SOURCES = [
    ('batch193_partA_1862.json', 'batch193_partA_1862_full.json',
     'batch193_partA_1862_trim_dropped.json'),
    ('batch193_partReserve.json', 'batch193_partReserve_full.json',
     'batch193_partReserve_trim_dropped.json'),
    ('batch193_partB_new.json', 'batch193_partB_new_full.json',
     'batch193_partB_new_trim_dropped.json'),
    ('batch193_partC_new.json', 'batch193_partC_new_full.json',
     'batch193_partC_new_trim_dropped.json'),
    ('batch193_partD_new.json', 'batch193_partD_new_full.json',
     'batch193_partD_new_trim_dropped.json'),
    ('batch193_partE_new.json', 'batch193_partE_new_full.json',
     'batch193_partE_new_trim_dropped.json'),
]

trim, full = [], []
dropped = {}
for tf, ff, df in SOURCES:
    t = json.load(open(f'{root}/{tf}'))
    f = json.load(open(f'{root}/{ff}'))
    d = json.load(open(f'{root}/{df}'))
    dd = d['dropped'] if isinstance(d, dict) else d
    for r in t:
        assert r['n'] in EXPECTED, f'{tf}: unexpected n {r["n"]}'
        trim.append(r)
    for r in f:
        assert r['n'] in EXPECTED, f'{ff}: unexpected n {r["n"]}'
        full.append(r)
    for k, v in dd.items():
        assert int(k) in EXPECTED, f'{df}: unexpected n {k}'
        dropped[str(int(k))] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}

trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
got = [r['n'] for r in trim]
assert got == EXPECTED, f'numbers mismatch: {got}'
assert [r['n'] for r in full] == EXPECTED
assert len(trim) == 16 and len(full) == 16
assert 3165 not in got, '3165 must stay vacant'

FORBIDDEN = ['(', ')', ':', 'ﷺ', '/', '+', '\u2014']
VISIBLE = ['name', 'full', 'kunya', 'rank', 'tabaqa', 'death', 'birth', 'age',
           'city', 'jarh', 'hadith', 'chain_title']
errors = []
def scan_text(s, where):
    for ch in FORBIDDEN:
        if ch in s:
            errors.append(f'{where}: forbidden {ch!r} in {s[:60]!r}')
def scan_rec(r, where):
    for f in VISIBLE:
        v = r.get(f)
        if isinstance(v, str):
            scan_text(v, f'{where}.{f}')
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            scan_text(e.get('name', ''), f'{where}.{lst}.name')
            scan_text(e.get('death', ''), f'{where}.{lst}.death')
    for e in r.get('chain', []):
        scan_text(e, f'{where}.chain')
    for a in r.get('alerts', []):
        scan_text(a.get('name', ''), f'{where}.alert.name')
        scan_text(a.get('note', ''), f'{where}.alert.note')
    for p in r.get('places', []):
        scan_text(p, f'{where}.places')

import re
LAT = re.compile(r'[A-Za-z]')
for r in trim:
    scan_rec(r, f"trim {r['n']}")
    if r.get('gauge') != 0:
        errors.append(f"{r['n']}: gauge != 0")
    if not r.get('alerts'):
        errors.append(f"{r['n']}: no alerts")
    ch = r.get('chain', [])
    hi = r.get('hi')
    if not (0 <= hi < len(ch)) or ch[hi] != r['name']:
        errors.append(f"{r['n']}: chain[hi] != name ({ch} hi={hi} name={r['name']})")
    if len(r.get('shuyukh', [])) > 6 or len(r.get('talamid', [])) > 6:
        errors.append(f"{r['n']}: over 6+6")
    for f in VISIBLE:
        v = r.get(f)
        if isinstance(v, str) and LAT.search(v):
            errors.append(f"{r['n']}.{f}: latin chars in {v[:40]!r}")
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e.get('status') not in ('thabit', 'mukhtalaf', 'mursal'):
                errors.append(f"{r['n']}.{lst}.{e.get('name')}: bad status {e.get('status')}")
            if LAT.search(e.get('name', '')):
                errors.append(f"{r['n']}.{lst}: latin in {e.get('name')!r}")
    dr = dropped.get(str(r['n']), {})
    dropnames = set(dr.get('shuyukh', [])) | set(dr.get('talamid', []))
    for c in ch:
        if c in dropnames:
            errors.append(f"{r['n']}: chain member dropped by trim: {c}")
for r in full:
    scan_rec(r, f"full {r['n']}")
    t = next(x for x in trim if x['n'] == r['n'])
    dr = dropped.get(str(r['n']), {})
    for lst in ('shuyukh', 'talamid'):
        fnames = [e['name'] for e in r.get(lst, [])]
        tnames = [e['name'] for e in t.get(lst, [])]
        dnames = dr.get(lst, [])
        if sorted(fnames) != sorted(tnames + dnames):
            errors.append(f"{r['n']}.{lst}: full != trimmed+dropped "
                          f"({len(fnames)} vs {len(tnames)}+{len(dnames)})")
        if len(set(fnames)) != len(fnames):
            errors.append(f"{r['n']}.{lst}: duplicate in full list")
        for e in r.get(lst, []):
            if e.get('status') in ('mukhtalaf', 'mursal') and e['name'] not in tnames:
                errors.append(f"{r['n']}.{lst}: non-thabit {e['name']} "
                              f"({e['status']}) dropped by trim")

if errors:
    print('ERRORS:')
    for e in errors:
        print(' -', e)
    raise SystemExit(1)

json.dump(trim, open(f'{root}/batch193.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 193, 'dropped': dropped},
          open(f'{root}/batch193_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch193_full.json', 'w'),
          ensure_ascii=False, indent=1)

th = mu = mr = 0
for r in full:
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e['status'] == 'thabit': th += 1
            elif e['status'] == 'mukhtalaf': mu += 1
            else: mr += 1
th2 = mu2 = mr2 = 0
for r in trim:
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e['status'] == 'thabit': th2 += 1
            elif e['status'] == 'mukhtalaf': mu2 += 1
            else: mr2 += 1
al = sum(len(r.get('alerts', [])) for r in trim)
ndrop = sum(len(v.get('shuyukh', [])) + len(v.get('talamid', [])) for v in dropped.values())
print(f'MERGED OK: 16 narrators 3151-3167 (3165 VACANT)')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

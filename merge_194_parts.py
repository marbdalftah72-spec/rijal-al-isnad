#!/usr/bin/env python3
"""Merge batch 194 parts A-E into data/batch194.json + full archive + trim dropped.
Numbering (final numbers 3168-3184 with 3175 VACANT, precedent 3142/3165):
  part A: 1883->3168, 1884->3169, 1885->3170, 1886->3171 (tamyiz, independent
          TK tarjama 1857 confirmed, written)
  part B: 1887->3172, 1888->3173, 1889->3174, [1890 DEFERRED BY NAME #65:
          al-Rabi ibn Ziyad al-Harithi has NO independent numbered TK
          tarjama; he appears only in al-Mizzi's 'min al-awham' section at
          the end of Islamweb 1989. Precedent: 1706 Khudayj (named only in
          'min al-awham') and 1868 Rafi ibn Malik (#64). Part B had written
          him as 3175 claiming TK 1861, but the direct header proves TK 1861
          is entry 1891 al-Khuza'i (Islamweb 1990). 3175 is EXCLUDED here and
          stays VACANT; the researcher's 3175 record is kept in the part B
          files only, not in the merged batch.]
  part C: 1891->3176, 1892->3177, 1893->3178, 1894->3179
  part D: [1895 covered <- 1003], 1896->3180, 1897->3181, 1898->3182,
          1899->3183
  part E: 1900->3184
Covered in this batch: 1882 <- 878 (al-Rabi ibn Anas), 1895 <- 1003
(al-Rabi ibn Sabih). Neither consumes a number (precedent batch 192).
TK tarjama map (from direct page headers):
  1883 <- 1854/1982; 1884 <- 1855/1983; 1885 <- 1856/1984; 1886 <- 1857/1985;
  1887 <- 1858/1986; 1888 <- 1859/1987; 1889 <- 1860/1988;
  [1890 <- NO tarjama, deferred by name #65];
  1891 <- 1861/1990; 1892 <- 1862/1991; 1893 <- 1863/1992; 1894 <- 1864/1993;
  [1895 <- 1865/1994 covered <- 1003];
  1896 <- 1866/1995; 1897 <- 1867/1996; 1898 <- 1868/1997; 1899 <- 1869/1998;
  1900 <- 1870/1999.
Offset break: entries 1883-1889: tarjama = entry - 29, Islamweb = tarjama
+ 128. From entry 1891: tarjama = entry - 30, Islamweb = tarjama + 129
(because entry 1890 has no numbered tarjama). Shamela 8609/132 (printed
206) covers entries 1883-1898; page 133 (printed 207) starts at 1899.
Coordinator fix in part A (before merge): 3168's chain talmid Dahir ibn
Nuh was dropped from the talamid boxes by trim but kept in the chain, so
he was swapped back into the boxes in place of Abu Yusuf Ya'qub ibn
Ibrahim al-Kufi (moved to dropped); the alert was rewritten accordingly.
Verifies: 16 narrators, expected numbers (3175 absent); full == trimmed +
dropped per narrator; chain[hi]==name; gauge==0; no forbidden chars in
visible fields; no chain member dropped by trim; every non-thabit relation
in the full lists survives in the trimmed boxes.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = [3168, 3169, 3170, 3171, 3172, 3173, 3174,
            3176, 3177, 3178, 3179, 3180, 3181, 3182, 3183, 3184]
EXCLUDED = {3175}  # entry 1890, deferred by name #65

# part sources: (trimmed file, full file, trim-dropped file)
SOURCES = [
    ('batch194_partA.json', 'batch194_partA_full.json',
     'batch194_partA_trim_dropped.json'),
    ('batch194_partB.json', 'batch194_partB_full.json',
     'batch194_partB_trim_dropped.json'),
    ('batch194_partC.json', 'batch194_partC_full.json',
     'batch194_partC_trim_dropped.json'),
    ('batch194_partD.json', 'batch194_partD_full.json',
     'batch194_partD_trim_dropped.json'),
    ('batch194_partE.json', 'batch194_partE_full.json',
     'batch194_partE_trim_dropped.json'),
]

trim, full = [], []
dropped = {}
for tf, ff, df in SOURCES:
    t = json.load(open(f'{root}/{tf}'))
    f = json.load(open(f'{root}/{ff}'))
    d = json.load(open(f'{root}/{df}'))
    dd = d['dropped'] if isinstance(d, dict) else d
    for r in t:
        if r['n'] in EXCLUDED:
            print(f"EXCLUDED {tf}: n {r['n']} {r['name']} (deferred entry 1890)")
            continue
        assert r['n'] in EXPECTED, f'{tf}: unexpected n {r["n"]}'
        trim.append(r)
    for r in f:
        if r['n'] in EXCLUDED:
            continue
        assert r['n'] in EXPECTED, f'{ff}: unexpected n {r["n"]}'
        full.append(r)
    for k, v in dd.items():
        if int(k) in EXCLUDED:
            continue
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
assert 3175 not in got, '3175 must stay vacant'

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

json.dump(trim, open(f'{root}/batch194.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 194, 'dropped': dropped},
          open(f'{root}/batch194_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch194_full.json', 'w'),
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
print(f'MERGED OK: 16 narrators 3168-3184 (3175 VACANT)')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

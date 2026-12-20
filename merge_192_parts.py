#!/usr/bin/env python3
"""Merge batch 192 parts A-D into data/batch192.json + full archive + trim dropped.
Numbering (final numbers 3135-3150 with 3142 VACANT, precedent 2588/2603/2652):
  part A: 1844->3135, 1845->3136, 1846->3137, 1847->3138
  part B: [1848 Dhu al-Ghurra skipped, no TK tarjama, no number],
          1849->3139, 1850->3140, 1851->3141  (3142 vacant: B shifted numbers
          up to fill the skipped entry, C/D/E were already numbered from 3143)
  part C: 1852->3143, 1853->3144, [1854 covered <- 645], 1855->3145, 1856->3146
  part D: 1857->3147, 1858->3148, 1859->3149, 1860->3150
  part E (NOT merged; contingency for batch 193): 1863->3151, 1864->3152,
          1865->3153, 1869->3154 (1862 unconsumed, 1866/1867 covered,
          1868 deferred by name #64)
TK tarjama map (from page headers):
  1844 <- 1817/1945; 1845 <- 1818/1946; 1846 <- 1819/1947; 1847 <- 1820/1948;
  [1848 <- NO tarjama, skipped]; 1849 <- 1821/1949; 1850 <- 1822/1950;
  1851 <- 1823/1951; 1852 <- 1824/1952; 1853 <- 1825/1953;
  1854 <- 1826/1954 (covered <- 645); 1855 <- 1827/1955; 1856 <- 1828/1956;
  1857 <- 1829/1957; 1858 <- 1830/1958; 1859 <- 1831/1959; 1860 <- 1832/1960;
  1861 <- 1833/1961 (covered <- 353); 1862 <- 1834/1962 (UNCONSUMED);
  1863 <- 1835/1963; 1864 <- 1836/1964; 1865 <- 1837/1965;
  1866 <- 1838/1966 (covered <- 417); 1867 <- 1839/1967 (covered <- 456);
  [1868 <- NO tarjama, deferred by name #64]; 1869 <- 1840/1968.
Offset: Islamweb = tarjama +128 throughout. Entry->tarjama mapping breaks at
1848 (Dhu al-Ghurra has no tarjama): tarjama = entry - 27 for 1844-1847,
tarjama = entry - 28 from 1849 to 1867; breaks again at 1868 (no tarjama):
tarjama = entry - 29 from 1869 onward.
Verifies: 15 narrators, expected numbers (3142 absent); full == trimmed +
dropped per narrator; chain[hi]==name; gauge==0; no forbidden chars in
visible fields; no chain member dropped by trim; every non-thabit relation
in the full lists survives in the trimmed boxes (batch 191 lesson).
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = [3135, 3136, 3137, 3138, 3139, 3140, 3141, 3143, 3144, 3145, 3146,
            3147, 3148, 3149, 3150]

trim, full = [], []
dropped = {}
for p in ['A', 'B', 'C', 'D']:
    t = json.load(open(f'{root}/batch192_part{p}.json'))
    f = json.load(open(f'{root}/batch192_part{p}_full.json'))
    d = json.load(open(f'{root}/batch192_part{p}_trim_dropped.json'))
    dd = d['dropped'] if isinstance(d, dict) else d
    for r in t:
        assert r['n'] in EXPECTED, f'part {p}: unexpected n {r["n"]}'
        trim.append(r)
    for r in f:
        assert r['n'] in EXPECTED, f'part {p} full: unexpected n {r["n"]}'
        full.append(r)
    for k, v in dd.items():
        assert int(k) in EXPECTED, f'part {p} dropped: unexpected n {k}'
        dropped[str(int(k))] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}

# part E sanity check only: contingency 3151-3154 for batch 193, NOT merged.
te = json.load(open(f'{root}/batch192_partE.json'))
assert [r['n'] for r in te] == [3151, 3152, 3153, 3154], 'part E numbers unexpected'
assert all(r['n'] not in EXPECTED for r in te)
print('part E contingency verified (3151-3154), NOT merged')

trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
got = [r['n'] for r in trim]
assert got == EXPECTED, f'numbers mismatch: {got}'
assert [r['n'] for r in full] == EXPECTED
assert len(trim) == 15 and len(full) == 15
assert 3142 not in got, '3142 must stay vacant'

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
    # chain members must not be dropped by trim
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
        # every non-thabit relation must survive in the trimmed boxes
        for e in r.get(lst, []):
            if e.get('status') in ('mukhtalaf', 'mursal') and e['name'] not in tnames:
                errors.append(f"{r['n']}.{lst}: non-thabit {e['name']} "
                              f"({e['status']}) dropped by trim")

if errors:
    print('ERRORS:')
    for e in errors:
        print(' -', e)
    raise SystemExit(1)

json.dump(trim, open(f'{root}/batch192.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 192, 'dropped': dropped},
          open(f'{root}/batch192_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch192_full.json', 'w'),
          ensure_ascii=False, indent=1)

# stats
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
print(f'MERGED OK: 15 narrators 3135-3150 (3142 VACANT)')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

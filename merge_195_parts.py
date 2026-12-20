#!/usr/bin/env python3
"""Merge batch 195 parts A-E into data/batch195.json + full archive + trim dropped.
Numbering (final numbers 3185-3200, NO vacant number):
  part A: 1905->3185, 1906->3186, 1907->3187, 1908->3188
  part B: [1909 covered <- 517], 1910->3189, [1911 covered <- 150],
          1912->3190, 1913->3191
  part C: 1914->3192, 1915->3193, 1916->3194
  part D: 1917->3195, 1918->3196, [1919 covered <- 757],
          [1920 covered <- 666], 1921->3197
  part E: 1922->3198, [1923 DEFERRED BY NAME #66: Raja ibn Abi Raja
          (tamyiz) has NO independent numbered TK tarjama; Islamweb 2022
          opens '1892 - Raja ibn Abi Raja al-Bahili' (1922), 2023 opens
          '1893 - Raja ibn Abi Salama' (1924), 2024 opens '1894 - Raja ibn
          al-Sindi' (1925) -- no tarjama between 1892 and 1893. Precedent:
          1890 (#65).], 1924->3199, 1925->3200 (replacement, so no vacancy)
Covered in this batch (verified by coordinator against rank/tabaqa/death):
  1901 <- 1004 (al-Rabi ibn Muslim), 1902 <- 1384 (al-Rabi ibn Nafi),
  1903 <- 1348 (al-Rabi ibn Yahya), 1904 <- 430 (Rabi'a ibn al-Harith),
  1909 <- 517 (Rabi'a ibn Abd Allah ibn al-Hudayr),
  1911 <- 150 (Rabi'a al-Ra'y), 1919 <- 757 (Rabi'a ibn Yazid),
  1920 <- 666 (Raja ibn Haywa). None consumes a number.
TK tarjama map (from direct page headers):
  [1901 <- 1871/2000 covered]; [1902 <- 1872/2001 covered];
  [1903 <- 1873/2002 covered]; [1904 <- 1874/2003 covered];
  iw 2004 UNNUMBERED (duplicate/referral page after TK 1874);
  1905 <- 1875/2005; 1906 <- 1876/2006; 1907 <- 1877/2007; 1908 <- 1878/2008;
  [1909 <- 1879/2009 covered]; 1910 <- 1880/2010; [1911 <- 1881/2011 covered];
  1912 <- 1882/2012; 1913 <- 1883/2013; 1914 <- 1884/2014; 1915 <- 1885/2015;
  1916 <- 1886/2016; 1917 <- 1887/2017; 1918 <- 1888/2018;
  [1919 <- 1889/2019 covered]; [1920 <- 1890/2020 covered];
  1921 <- 1891/2021; 1922 <- 1892/2022;
  [1923 <- NO tarjama, deferred by name #66];
  1924 <- 1893/2023; 1925 <- 1894/2024.
Offset break: tarjama = entry - 30, Islamweb = tarjama + 129 through TK 1874;
  from TK 1875: Islamweb = tarjama + 130 (break at unnumbered iw 2004).
  From entry 1924: tarjama = entry - 31 (because 1923 has no tarjama).
  Shamela 8609/133 (printed 207) covers entries 1905-1914; page 134
  (printed 208) covers entries 1915-1925.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full lists
survives in the trimmed boxes.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3185, 3201))

SOURCES = [
    ('batch195_partA.json', 'batch195_partA_full.json',
     'batch195_partA_trim_dropped.json'),
    ('batch195_partB.json', 'batch195_partB_full.json',
     'batch195_partB_trim_dropped.json'),
    ('batch195_partC.json', 'batch195_partC_full.json',
     'batch195_partC_trim_dropped.json'),
    ('batch195_partD.json', 'batch195_partD_full.json',
     'batch195_partD_trim_dropped.json'),
    ('batch195_partE.json', 'batch195_partE_full.json',
     'batch195_partE_trim_dropped.json'),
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

json.dump(trim, open(f'{root}/batch195.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 195, 'dropped': dropped},
          open(f'{root}/batch195_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch195_full.json', 'w'),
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
print(f'MERGED OK: 16 narrators 3185-3200 (no vacancy)')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

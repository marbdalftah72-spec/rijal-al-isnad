#!/usr/bin/env python3
"""Merge batch 197: reserve (batch196_partE, 3217-3220) + parts A-C
(3221-3232) into data/batch197.json + full archive + trim dropped.
Expected numbering (final numbers 3217-3232, NO vacant number):
  reserve E: 1943->3217, 1944->3218, 1945->3219, 1946->3220
  part A: 1947->3221, 1948->3222, 1949->3223, 1950->3224
  part B: 1951->3225, 1952->3226, [1953 covered <- 145],
          [1954 covered <- 872], 1955->3227, 1956->3228
  part C: 1957->3229, 1958->3230, [1959 skipped - no TK tarjama],
          1960->3231, 1961->3232
Part D (1963-1966 -> 3233-3236) is RESERVE for batch 198, not merged here.
TK tarjama map (from direct page headers, verified by parts):
  1943 <- 1912/2043; 1944 <- 1913/2044; 1945 <- 1914/2045; 1946 <- 1915/2046;
  1947 <- 1916/2047; 1948 <- 1917/2049; 1949 <- 1918/2050; 1950 <- 1919/2052;
  1951 <- 1920/2053; 1952 <- 1921/2054; [1953 <- 1922/2055 covered];
  [1954 <- 1923/2056 covered]; 1955 <- 1924/2057; 1956 <- 1925/2058;
  1957 <- 1926/2059; 1958 <- 1927/2060; [1959 no tarjama];
  1960 <- 1928/2061; 1961 <- 1929/2062; [1962 <- 1930/2063 covered <- 90].
Offset breaks: TK = entry - 31 through 1958, then - 32 from 1960 (1959
has no TK tarjama, "ahmallahu al-Mizzi"); Islamweb = TK + 131 through
TK 1916, + 132 for TK 1917-1918 (unnumbered page 2048, referral of
Rifa'a ibn Abd al-Mundhir), + 133 from TK 1919 (unnumbered page 2051,
referral of Rifa'a ibn Yathribi).
Shamela 8609/136 (printed 210) covers entries 1944-1957; page 137
(printed 211) covers entries 1958 onward (to be confirmed by part D).
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full lists
survives in the trimmed boxes.
"""
import json, sys, re
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3217, 3233))

SOURCES = [
    ('batch196_partE.json', 'batch196_partE_full.json',
     'batch196_partE_trim_dropped.json'),
    ('batch197_partA.json', 'batch197_partA_full.json',
     'batch197_partA_trim_dropped.json'),
    ('batch197_partB.json', 'batch197_partB_full.json',
     'batch197_partB_trim_dropped.json'),
    ('batch197_partC.json', 'batch197_partC_full.json',
     'batch197_partC_trim_dropped.json'),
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

json.dump(trim, open(f'{root}/batch197.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 197, 'dropped': dropped},
          open(f'{root}/batch197_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch197_full.json', 'w'),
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
print(f'MERGED OK: 16 narrators 3217-3232 (no vacancy)')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

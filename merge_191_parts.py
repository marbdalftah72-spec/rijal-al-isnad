#!/usr/bin/env python3
"""Merge batch 191 parts A-D into data/batch191.json + full archive + trim dropped.
Numbering (final numbers 3119-3134, no vacancies; covered entries take NO number,
batch 188/189/190 precedent):
  part A: 1827->3119, 1828->3120, 1829->3121, 1830->3122
  part B: 1831->3123, 1832->3124, 1833->3125, 1834->3126
  part C: 1835->3127, 1836->3128, 1837->3129, 1838->3130
  part D: 1839->3131, 1840->3132, [1841 covered <- 225], 1842->3133, 1843->3134
  part E (NOT merged; contingency for batch 192): 1844->3135, 1845->3136,
          1846->3137, 1847->3138
Skipped (referrals, no number, no JSON):
  1827-1838 range: "dilm Abu Wahb al-Jayshani" (kunya referral, Shamela 127);
  "Dinar Abu Hazim al-Tammar" and "Dinar, father of Sufyan al-Asfari"
  (kunya referrals, Shamela 128) - these two ALSO appear as unnumbered
  Islamweb pages 1940 and 1939, which is what broke the offset (see below).
  1839-1843 range: "Dhuwayd ibn Nafi تقدم في المهملة" (Shamela 129 referral).
Deferred in this range: none new (1835, 1839, 1845-1847 Sahaba all HAVE
independent numbered TK tarjamas, written; 1841 covered, not deferred).
TK tarjama map (from page headers):
  1827 <- 1800/1926; 1828 <- 1801/1927; 1829 <- 1802/1928; 1830 <- 1803/1929;
  1831 <- 1804/1930; 1832 <- 1805/1931; 1833 <- 1806/1932; 1834 <- 1807/1933;
  1835 <- 1808/1934; 1836 <- 1809/1935; 1837 <- 1810/1936; 1838 <- 1811/1937;
  1839 <- 1812/1938; 1840 <- 1813/1941; 1841 <- 1814/1942 (covered);
  1842 <- 1815/1943; 1843 <- 1816/1944.
Offset: Islamweb = tarjama +126 for TK 1800-1812; break to +128 from TK 1813
by two consecutive unnumbered Islamweb pages: 1939 (referral "Dinar, wa-qil:
Ziyad, father of Sufyan al-Asfari") and 1940 (referral "Dinar, Abu Hazim
al-Tammar, comes in the kunya section"). Offset +128 fixed for batch 192
from TK 1817 onward unless it breaks again.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3119, 3135))

trim, full = [], []
dropped = {}
for p in ['A', 'B', 'C', 'D']:
    t = json.load(open(f'{root}/batch191_part{p}.json'))
    f = json.load(open(f'{root}/batch191_part{p}_full.json'))
    d = json.load(open(f'{root}/batch191_part{p}_trim_dropped.json'))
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

# part E sanity check only: contingency 3135-3138 for batch 192, NOT merged.
te = json.load(open(f'{root}/batch191_partE.json'))
assert [r['n'] for r in te] == [3135, 3136, 3137, 3138], 'part E numbers unexpected'
assert all(r['n'] not in EXPECTED for r in te)
print('part E contingency verified (3135-3138), NOT merged')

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

if errors:
    print('ERRORS:')
    for e in errors:
        print(' -', e)
    raise SystemExit(1)

json.dump(trim, open(f'{root}/batch191.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 191, 'dropped': dropped},
          open(f'{root}/batch191_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch191_full.json', 'w'),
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
print(f'MERGED OK: 16 narrators 3119-3134')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

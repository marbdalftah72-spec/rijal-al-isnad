#!/usr/bin/env python3
"""Merge batch 189 parts A-D into data/batch189.json + full archive + trim dropped.
Numbering (final numbers already assigned):
  part A: 1790->3087, 1791->3088, 1792->3089, 1793->3090
  part B: 1794->3091, 1795->3092, 1796->3093, 1797->3094
  part C: 1798->3095, 1799->3096, 1800->3097, 1801->3098
  part D: 1802->3099, [1803 covered], 1804->3100, 1805->3101, 1806->3102
Covered in this range (no number): 1803 داود بن عمرو بن زهير <- 1434
  (TK 1777 / Islamweb 1899: full name, nisba al-Dabbi al-Musayyabi
  al-Baghdadi, kunya Abu Sulayman, thiqa, 10th tabaqa, died 228 — all
  match record 1434; al-Mizzi himself: Dawud ibn Amr ibn al-Musayyab,
  also called Ibn Zuhayr al-Dabbi).
Deferred in this range: none new (1792 tamyiz HAS an independent numbered
  TK tarjama 1766, so written as 3089; deferred names stay at 63).
TK tarjama map: 1790 <- 1764/1885; 1791 <- 1765/1886; 1792 <- 1766/1887;
  1793 <- 1767/1888; 1794 <- 1767(a)/1889; 1795 <- 1768/1890;
  1796 <- 1769/1891; 1797 <- 1770/1892; 1798 <- 1771/1893;
  1799 <- 1772/1894; 1800 <- 1774/1896; 1801 <- 1775/1897;
  1802 <- 1776/1898; [1803 <- 1777/1899 covered]; 1804 <- 1778/1900;
  1805 <- 1779/1901; 1806 <- 1780/1902.
  (TK 1773 is a tamyiz tarjama: Dawud ibn Ubayd Allah ibn Muslim,
  Islamweb 1895 — no Taqrib entry, outside the Taqrib-entry walk.)
Offset: Islamweb = tarjama +121 for TK 1764-1767; break at the repeated
  tarjama 1767(a) Dawud ibn Amir (Islamweb 1889) -> +122 from TK 1767(a)
  through TK 1780 (1902). Next break: unnumbered page 1903 (referral
  "Dawud ibn Abi al-Furat al-Madani") -> +123 from TK 1781.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3087, 3103))

trim, full = [], []
dropped = {}
for p in ['A', 'B', 'C', 'D']:
    t = json.load(open(f'{root}/batch189_part{p}.json'))
    f = json.load(open(f'{root}/batch189_part{p}_full.json'))
    d = json.load(open(f'{root}/batch189_part{p}_trim_dropped.json'))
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

json.dump(trim, open(f'{root}/batch189.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 189, 'dropped': dropped},
          open(f'{root}/batch189_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch189_full.json', 'w'),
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
print(f'MERGED OK: 16 narrators 3087-3102')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

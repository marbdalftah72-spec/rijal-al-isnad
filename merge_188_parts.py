#!/usr/bin/env python3
"""Merge batch 188 parts A-D into data/batch188.json + full archive + trim dropped.
Numbering (final numbers already assigned):
  part A: 1771->3071, 1772->3072, 1774->3073, 1775->3074
  part B: 1776->3075, 1777->3076, 1778->3077, 1780->3078
  part C: 1781->3079, 1782->3080, 1783->3081, 1785->3082
  part D: 1786->3083, 1787->3084, 1788->3085, 1789->3086
Covered in this range (no number): 1770 خلاس بن عمرو <- 646;
  1773 خيثمة بن عبد الرحمن <- 600; 1779 داود بن الحصين <- 835;
  1784 داود بن رشيد <- 1423.
Deferred in this range: 1769 خلاد بن يزيد بن حبيب التميمي, by name #63
  (no independent numbered TK tarjama: TK 1743 on Islamweb 1862 then
  TK 1744 خلاس بن عمرو on Islamweb 1863 directly).
TK tarjama map: [1769 deferred]; 1770 <- 1744/1863 covered;
  1771 <- 1745/1864; 1772 <- 1746/1865; [1773 <- 1747/1866 covered];
  1774 <- 1748/1867; 1775 <- 1749/1869; 1776 <- 1750/1870; 1777 <- 1751/1871;
  1778 <- 1752/1872; [1779 <- 1753/1873 covered]; 1780 <- 1754/1874;
  1781 <- 1755/1875; 1782 <- 1756/1876; 1783 <- 1757/1877;
  [1784 <- 1758/1878 covered]; 1785 <- 1759/1879; 1786 <- 1760/1880;
  1787 <- 1761/1881; 1788 <- 1762/1883; 1789 <- 1763/1884.
Offset: Islamweb = tarjama +119 for TK 1744-1748; break at unnumbered
  page 1868 (خيوان أبو شيخ الهنائي, referral to the kunya section) -> +120
  from TK 1749 (1869) through TK 1761 (1881); break at unnumbered page
  1882 (داود بن سوار, in "ومن الأوهام" - correct is سوار بن داود) -> +121
  from TK 1762 (1883). Coordinator correction: part A claimed +119 with no
  break, but 1869-1749 = 120, so the 1868 break is real.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3071, 3087))

trim, full = [], []
dropped = {}
for p in ['A', 'B', 'C', 'D']:
    t = json.load(open(f'{root}/batch188_part{p}.json'))
    f = json.load(open(f'{root}/batch188_part{p}_full.json'))
    d = json.load(open(f'{root}/batch188_part{p}_trim_dropped.json'))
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

FORBIDDEN = ['(', ')', ':', '\ufdfa', '/', '+', '\u2014']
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

json.dump(trim, open(f'{root}/batch188.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 188, 'dropped': dropped},
          open(f'{root}/batch188_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch188_full.json', 'w'),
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
print(f'MERGED OK: 16 narrators 3071-3086')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

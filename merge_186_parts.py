#!/usr/bin/env python3
"""Merge batch 186 parts A-D into data/batch186.json + full archive + trim dropped.
Numbering (final numbers already assigned, verified against batch 184 collision):
  part D (spill, renumbered 3005-3009 -> 3039-3043 by coordinator):
    1725->3039, 1728->3040, 1729->3041, 1730->3042, 1733->3043
  part A: 1735->3044, 1736->3045, 1738->3046, 1739->3047
  part B: 1741->3048, 1742->3049, 1745->3050, 1746->3051
  part C: 1747->3052, 1748->3053, 1749->3054
Covered in this range (no number): 1726 خلف بن أيوب <- 1265; 1727 خلف بن تميم <- 1290;
  1731 خلف بن خليفة <- 1109; 1732 خلف بن سالم المخرمي <- 1439;
  1734 خلف بن محمد الخشاب <- 1655; 1737 خلف بن هشام <- 1365;
  1740 خليد بن دعلج <- 994; 1743 خليفة بن خياط شباب <- 1475.
Deferred in this range: 1744 خليفة بن خياط الجد (أبو هبيرة) -> deferral #62 by name.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3039, 3055))

trim, full = [], []
dropped = {}
for p in ['D', 'A', 'B', 'C']:
    t = json.load(open(f'{root}/batch186_part{p}.json'))
    f = json.load(open(f'{root}/batch186_part{p}_full.json'))
    d = json.load(open(f'{root}/batch186_part{p}_trim_dropped.json'))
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

json.dump(trim, open(f'{root}/batch186.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 186, 'dropped': dropped},
          open(f'{root}/batch186_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch186_full.json', 'w'),
          ensure_ascii=False, indent=1)

# stats
th = mu = mr = 0
for r in trim:
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e['status'] == 'thabit': th += 1
            elif e['status'] == 'mukhtalaf': mu += 1
            else: mr += 1
al = sum(len(r.get('alerts', [])) for r in trim)
ndrop = sum(len(v.get('shuyukh', [])) + len(v.get('talamid', [])) for v in dropped.values())
print(f'MERGED OK: 16 narrators 3039-3054')
print(f'relations trimmed: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

#!/usr/bin/env python3
"""Merge batch 185 parts A-E into data/batch185.json + full archive + trim dropped.
Numbering by entry order (deferred entries leave their number vacant in place,
covered entries take no number):
  part E (ready from batch 184 spill): 1704->3023, 1705->3024, 1708->3025,
    1709->3026, 1711->3027, 1712->3028
  part A: 1713->3029, 1714->3030, 1716->3031
  part B: 1717->3032, 1719->3033, 1720->3034
  part C: 1721->3035, 1722->3036, 1723->3037
  part D: 1724->3038
Covered in this range (no number): 1715 خشيش بن أصرم <- 1559; 1718 خصيف بن عبد الرحمن <- 859.
Deferred in this range: none (new deferral #61 خديج 1706 belongs to the spill range, already recorded).
Spill for batch 186 (part D, entries 1725-1733) stays in batch186_partD.* untouched.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

RENUMBER = {
    'E': {3006: 3023, 3007: 3024, 3008: 3025, 3009: 3026, 3010: 3027, 3011: 3028},
    'A': {3005: 3029, 3006: 3030, 3007: 3031},
    'B': {3005: 3032, 3006: 3033, 3007: 3034},
    'C': {3005: 3035, 3006: 3036, 3007: 3037},
    'D': {3005: 3038},
}
EXPECTED = list(range(3023, 3039))

trim, full = [], []
dropped = {}
for p in ['E', 'A', 'B', 'C', 'D']:
    t = json.load(open(f'{root}/batch185_part{p}.json'))
    f = json.load(open(f'{root}/batch185_part{p}_full.json'))
    d = json.load(open(f'{root}/batch185_part{p}_trim_dropped.json'))
    dd = d['dropped'] if isinstance(d, dict) else d
    rn = RENUMBER.get(p, {})
    for r in t:
        if r['n'] in rn:
            r['n'] = rn[r['n']]
            trim.append(r)
        else:
            raise SystemExit(f'part {p}: unexpected provisional n {r["n"]} in trimmed')
    for r in f:
        if r['n'] in rn:
            r['n'] = rn[r['n']]
            full.append(r)
        else:
            raise SystemExit(f'part {p}: unexpected provisional n {r["n"]} in full')
    nd = {}
    for k, v in dd.items():
        k = int(k)
        if k in rn:
            nd[str(rn[k])] = {
                key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
                for key in ('shuyukh', 'talamid')}
        else:
            raise SystemExit(f'part {p}: unexpected provisional n {k} in dropped')
    dropped.update(nd)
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
    for f in ('places', 'chain'):
        for i, v in enumerate(r.get(f, [])):
            scan_text(v, f'{where}.{f}[{i}]')
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            scan_text(e['name'], f'{where}.{lst}')
            scan_text(e.get('death', ''), f'{where}.{lst}.death')
    for a in r.get('alerts', []):
        scan_text(a.get('name', ''), f'{where}.alert.name')
        scan_text(a.get('note', ''), f'{where}.alert.note')
for r in trim:
    scan_rec(r, f"n{r['n']}")
    assert r['gauge'] == 0, f"n{r['n']}: gauge != 0"
    assert r['chain'][r['hi']] == r['name'], f"n{r['n']}: chain[hi] != name"
    assert r.get('alerts'), f"n{r['n']}: no alerts"
    assert len(r['shuyukh']) <= 6 and len(r['talamid']) <= 6, f"n{r['n']}: over 6+6"
for r in full:
    scan_rec(r, f"n{r['n']}")
    assert r['gauge'] == 0, f"n{r['n']}: gauge != 0"
    assert r['chain'][r['hi']] == r['name'], f"n{r['n']}: chain[hi] != name"
for r in full:
    t = next(x for x in trim if x['n'] == r['n'])
    d = dropped.get(str(r['n']), {'shuyukh': [], 'talamid': []})
    for lst in ('shuyukh', 'talamid'):
        full_names = [e['name'] for e in r[lst]]
        got_names = [e['name'] for e in t[lst]] + list(d[lst])
        assert sorted(full_names) == sorted(got_names), \
            f"n{r['n']}.{lst}: full != trimmed+dropped"
        chain_names = set(r['chain'])
        for name in d[lst]:
            assert name not in chain_names, f"n{r['n']}: chain member dropped: {name}"
assert not errors, '\n'.join(errors)

json.dump(trim, open(f'{root}/batch185.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch185_full.json', 'w'),
          ensure_ascii=False, indent=1)
json.dump({'batch': 185, 'dropped': dropped},
          open(f'{root}/batch185_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)

tot_trim = sum(len(r['shuyukh']) + len(r['talamid']) for r in trim)
tot_full = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
st = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
for r in trim:
    for e in r['shuyukh'] + r['talamid']:
        st[e['status']] += 1
stf = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
for r in full:
    for e in r['shuyukh'] + r['talamid']:
        stf[e['status']] += 1
nalerts = sum(len(r['alerts']) for r in trim)
ndropped = sum(len(v['shuyukh']) + len(v['talamid']) for v in dropped.values())
print('batch185 merged OK: 16 narrators', EXPECTED)
print('full relations:', tot_full, stf, '| trimmed:', tot_trim, st)
print('alerts:', nalerts, '| dropped by trim:', ndropped)
print('names:', [(r['n'], r['name']) for r in trim])

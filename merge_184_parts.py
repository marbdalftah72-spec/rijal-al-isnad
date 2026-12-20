#!/usr/bin/env python3
"""Merge batch 184 parts A-F into data/batch184.json + full archive + trim dropped.
Numbering by entry order (deferred entries leave their number vacant in place,
covered entries take no number):
  1672->3005 (A), 1673->3006 (F), 1674->3007 (A), 1675->3008 (A),
  1676 deferred #59 -> 3009 VACANT,
  1681->3010 (B), 1682->3011 (B), 1683->3012 (B), 1685->3013 (B),
  1693 deferred #60 -> 3014 VACANT,
  1695->3015 (C),
  1696->3016 (D), 1697->3017 (D), 1699->3018 (D), 1700->3019 (D),
  1701->3020 (D), 1702->3021 (D),
  1703->3022 (E).
Spill (entries 1704-1712, researched by part E) goes to batch185_partE.* files
with part E's provisional numbers kept for the batch-185 coordinator.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

# (part, provisional n) -> final n for batch 184
RENUMBER = {
    'A': {3005: 3005, 3006: 3007, 3007: 3008},
    'F': {3005: 3006},
    'B': {3005: 3010, 3006: 3011, 3007: 3012, 3008: 3013},
    'C': {3005: 3015},
    'D': {3005: 3016, 3006: 3017, 3007: 3018, 3008: 3019, 3009: 3020, 3010: 3021},
    'E': {3005: 3022},
}
EXPECTED = [3005, 3006, 3007, 3008, 3010, 3011, 3012, 3013,
            3015, 3016, 3017, 3018, 3019, 3020, 3021, 3022]
# part E spill: provisional n -> entry (kept as-is for batch 185)
SPILL_E = {3006: 1704, 3007: 1705, 3008: 1708, 3009: 1709, 3010: 1711, 3011: 1712}

trim, full = [], []
dropped = {}
spill_trim, spill_full, spill_dropped = [], [], {}
for p in ['A', 'B', 'C', 'D', 'E', 'F']:
    t = json.load(open(f'{root}/batch184_part{p}.json'))
    f = json.load(open(f'{root}/batch184_part{p}_full.json'))
    d = json.load(open(f'{root}/batch184_part{p}_trim_dropped.json'))
    dd = d['dropped'] if isinstance(d, dict) else d
    rn = RENUMBER.get(p, {})
    # split part E into batch-184 record (1703) and spill (1704+)
    t184, f184 = [], []
    for r in t:
        if p == 'E' and r['n'] in SPILL_E:
            spill_trim.append(r)
        elif r['n'] in rn:
            r['n'] = rn[r['n']]
            t184.append(r)
        else:
            raise SystemExit(f'part {p}: unexpected provisional n {r["n"]} in trimmed')
    for r in f:
        if p == 'E' and r['n'] in SPILL_E:
            spill_full.append(r)
        elif r['n'] in rn:
            r['n'] = rn[r['n']]
            f184.append(r)
        else:
            raise SystemExit(f'part {p}: unexpected provisional n {r["n"]} in full')
    nd = {}
    for k, v in dd.items():
        k = int(k)
        if p == 'E' and k in SPILL_E:
            spill_dropped[str(k)] = {
                key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
                for key in ('shuyukh', 'talamid')}
        elif k in rn:
            nd[str(rn[k])] = {
                key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
                for key in ('shuyukh', 'talamid')}
        else:
            raise SystemExit(f'part {p}: unexpected provisional n {k} in dropped')
    dropped.update(nd)
    trim += t184
    full += f184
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

json.dump(trim, open(f'{root}/batch184.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch184_full.json', 'w'),
          ensure_ascii=False, indent=1)
json.dump({'batch': 184, 'dropped': dropped},
          open(f'{root}/batch184_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
# spill for batch 185
spill_trim.sort(key=lambda r: r['n'])
spill_full.sort(key=lambda r: r['n'])
json.dump(spill_trim, open(f'{root}/batch185_partE.json', 'w'), ensure_ascii=False, indent=1)
json.dump(spill_full, open(f'{root}/batch185_partE_full.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 185, 'part': 'E', 'dropped': spill_dropped},
          open(f'{root}/batch185_partE_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)

# totals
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
print('batch184 merged OK: 16 narrators', EXPECTED)
print('full relations:', tot_full, stf, '| trimmed:', tot_trim, st)
print('alerts:', nalerts, '| dropped by trim:', ndropped)
print('spill to batch185 (part E):', [(r['n'], r['name']) for r in spill_trim])
print('names:', [(r['n'], r['name']) for r in trim])

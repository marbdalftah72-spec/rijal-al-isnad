#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 218 from parts A-F.
Batch 218 = 16 narrators by entry order (3554-3569):
  A: entries 2374, 2375, 2376 -> 3554-3556
  B: entries 2377, 2378, 2379 -> 3557-3559
  C: entries 2381, 2383, 2384 -> 3560-3562
     (2380 covered #590; 2382 covered #1367)
  D: entries 2385, 2386, 2387 -> 3563-3565
  E: entries 2388, 2389 -> 3566-3567
  F: entries 2390, 2391 -> 3568-3569
Outputs: data/batch218.json, data/full_lists_archive/batch218_full.json,
data/batch218_trim_dropped.json. Does NOT touch part files.
Offset break (16th): Islamweb page 2515 is a referral page with no numbered
tarjama («سعيد بن أبي عمران») — from tarjama 2337 Islamweb = tarjama + 179
(instead of +178). All parts already wrote from the corrected pages and
documented the break in their numbering alerts; no coordinator text fix needed.
"""
import json, glob, copy, os

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
DATA = os.path.join(ROOT, 'data')

# (source, entry, final_n) in entry order
CONSUMED = [
    ('218A', 2374, 3554), ('218A', 2375, 3555), ('218A', 2376, 3556),
    ('218B', 2377, 3557), ('218B', 2378, 3558), ('218B', 2379, 3559),
    ('218C', 2381, 3560), ('218C', 2383, 3561), ('218C', 2384, 3562),
    ('218D', 2385, 3563), ('218D', 2386, 3564), ('218D', 2387, 3565),
    ('218E', 2388, 3566), ('218E', 2389, 3567),
    ('218F', 2390, 3568), ('218F', 2391, 3569),
]
SOURCE_FILES = {
    '218A': ('batch218_partA.json', 'batch218_partA_full.json', [2374, 2375, 2376]),
    '218B': ('batch218_partB.json', 'batch218_partB_full.json', [2377, 2378, 2379]),
    '218C': ('batch218_partC.json', 'batch218_partC_full.json', [2381, 2383, 2384]),
    '218D': ('batch218_partD.json', 'batch218_partD_full.json', [2385, 2386, 2387]),
    '218E': ('batch218_partE.json', 'batch218_partE_full.json', [2388, 2389]),
    '218F': ('batch218_partF.json', 'batch218_partF_full.json', [2390, 2391]),
}

by_entry = {}
by_entry_full = {}
for src, (pf, pff, entries) in SOURCE_FILES.items():
    part = json.load(open(os.path.join(DATA, pf)))
    part_full = json.load(open(os.path.join(DATA, pff)))
    assert len(part) == len(entries), (src, len(part), entries)
    assert len(part_full) == len(entries), (src, len(part_full), entries)
    for r, rf, e in zip(part, part_full, entries):
        assert r['name'] == rf['name'], (src, e)
        assert r['n'] == rf['n'], (src, e)
        by_entry[(src, e)] = r
        by_entry_full[(src, e)] = rf

merged, merged_full, dropped = [], [], []
for src, e, n_final in CONSUMED:
    r = copy.deepcopy(by_entry[(src, e)])
    rf = copy.deepcopy(by_entry_full[(src, e)])
    assert r['n'] == n_final, (src, e, r['n'], n_final)
    assert r['chain'][r['hi']] == r['name'], (n_final, r['name'], r['chain'])
    merged.append(r)
    merged_full.append(rf)
    for lst in ('shuyukh', 'talamid'):
        kept_names = {it['name'] for it in r.get(lst, [])}
        for it in rf.get(lst, []):
            if it['name'] not in kept_names:
                dropped.append({'n': n_final, 'name': r['name'], 'entry': e,
                                'list': lst, 'dropped': it})
    chain_members = set(r.get('chain', [])) - {r['name']}
    kept_all = {it['name'] for it in r.get('shuyukh', [])} | {it['name'] for it in r.get('talamid', [])}
    missing = {m for m in chain_members if m not in kept_all}
    if missing:
        print('CHAIN MEMBER NOT IN BOXES (distant, documented):', n_final, r['name'], sorted(missing))

bad = [d for d in dropped if d['dropped'].get('status') != 'thabit']
assert not bad, bad
print('dropped total (exact-name):', len(dropped), 'all thabit')

prev_keys = set()
for f in sorted(glob.glob(os.path.join(DATA, 'batch*.json'))):
    bn = os.path.basename(f)
    if '_part' in bn or '_trim_dropped' in bn or bn == 'batch218.json':
        continue
    d = json.load(open(f))
    if not isinstance(d, list):
        continue
    for r in d:
        prev_keys.add((r.get('name'), r.get('full'), r.get('kunya')))
for r in merged:
    k = (r.get('name'), r.get('full'), r.get('kunya'))
    assert k not in prev_keys, ('DUPLICATE', k)
    prev_keys.add(k)
print('coverage check OK: no duplicate name+full+kunya')

json.dump(merged, open(os.path.join(DATA, 'batch218.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(merged_full, open(os.path.join(DATA, 'full_lists_archive', 'batch218_full.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
dropped_by_n = {}
for r in merged:
    dropped_by_n[str(r['n'])] = {'shuyukh': [], 'talamid': []}
for d in dropped:
    dropped_by_n[str(d['n'])][d['list']].append(d['dropped']['name'])
json.dump({'batch': 218, 'dropped': dropped_by_n},
          open(os.path.join(DATA, 'batch218_trim_dropped.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_full = sum(len(r.get('shuyukh', [])) + len(r.get('talamid', [])) for r in merged_full)
tot_kept = sum(len(r.get('shuyukh', [])) + len(r.get('talamid', [])) for r in merged)
st_full = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
st_kept = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
for coll, st in ((merged_full, st_full), (merged, st_kept)):
    for r in coll:
        for lst in ('shuyukh', 'talamid'):
            for it in r.get(lst, []):
                st[it['status']] += 1
tot_alerts = sum(len(r.get('alerts', [])) for r in merged)
print(f'entries={len(merged)} n={[r["n"] for r in merged]}')
print(f'full relations={tot_full} {st_full} -> kept={tot_kept} {st_kept} dropped={len(dropped)} alerts={tot_alerts}')
print('DONE merge218')

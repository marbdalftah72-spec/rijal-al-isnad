#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 213 from parts A-E (coordinator).
Batch 213 = first 16 written narrators by entry order (3474-3489):
  A: entries 2277, 2279, 2281 (3)
  B: entries 2282-2287 (6)
  C: entries 2288-2293 (6)
  D: entry 2294 only (1) -- D's 2295/2297/2298/2299 and all of E stay
  as already-written material for batch 214 (renumbered at that merge).
Outputs: data/batch213.json, data/full_lists_archive/batch213_full.json,
data/batch213_trim_dropped.json. Does NOT touch part files.
"""
import json, glob, re, copy, os

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
DATA = os.path.join(ROOT, 'data')

# (part, entry) in entry order for the 16 consumed narrators
CONSUMED = [
    ('A', 2277), ('A', 2279), ('A', 2281),
    ('B', 2282), ('B', 2283), ('B', 2284), ('B', 2285), ('B', 2286), ('B', 2287),
    ('C', 2288), ('C', 2289), ('C', 2290), ('C', 2291), ('C', 2292), ('C', 2293),
    ('D', 2294),
]
# entry order within each part file (file order == entry order)
PART_ENTRIES = {
    'A': [2277, 2279, 2281],
    'B': [2282, 2283, 2284, 2285, 2286, 2287],
    'C': [2288, 2289, 2290, 2291, 2292, 2293],
    'D': [2294, 2295, 2297, 2298, 2299],
    'E': [2300, 2301, 2303, 2304],
}

parts = {}
parts_full = {}
for p in 'ABCDE':
    parts[p] = json.load(open(os.path.join(DATA, f'batch213_part{p}.json')))
    parts_full[p] = json.load(open(os.path.join(DATA, f'batch213_part{p}_full.json')))
    assert len(parts[p]) == len(PART_ENTRIES[p]), (p, len(parts[p]))
    assert len(parts_full[p]) == len(PART_ENTRIES[p]), (p, len(parts_full[p]))

by_entry = {}
by_entry_full = {}
for p, entries in PART_ENTRIES.items():
    for r, rf, e in zip(parts[p], parts_full[p], entries):
        assert r['name'] == rf['name'], (p, e)
        by_entry[e] = r
        by_entry_full[e] = rf

merged = []
merged_full = []
dropped = []
for i, (p, e) in enumerate(CONSUMED):
    n_final = 3474 + i
    r = copy.deepcopy(by_entry[e])
    rf = copy.deepcopy(by_entry_full[e])
    r['n'] = n_final
    rf['n'] = n_final
    merged.append(r)
    merged_full.append(rf)
    # trim diff: full minus kept (match by name within each list)
    for lst in ('shuyukh', 'talamid'):
        kept_names = {it['name'] for it in r.get(lst, [])}
        for it in rf.get(lst, []):
            if it['name'] not in kept_names:
                dropped.append({'n': n_final, 'name': r['name'], 'entry': e,
                                'list': lst, 'dropped': it})
    # chain members must all be kept (or the narrator himself)
    chain_members = set(r.get('chain', [])) - {r['name']}
    kept_all = {it['name'] for it in r.get('shuyukh', [])} | {it['name'] for it in r.get('talamid', [])}
    missing = {m for m in chain_members if m not in kept_all}
    # allow chain members that appear only via a different box spelling? report, don't fail silently
    if missing:
        print('CHAIN MEMBER NOT IN BOXES:', n_final, r['name'], sorted(missing))

# Fix temp-number reference in C's alert: "سابقة 3467 و3485" -> 3487
# (temp 3485 = سعيد بن خالد بن عبد الله بن قارظ, final 3487)
for r in merged:
    for a in r.get('alerts', []):
        if '3485' in a.get('note', ''):
            print('FIX temp ref in', r['n'], r['name'], ':', a['name'])
            a['note'] = a['note'].replace('3485', '3487')

# Unify narrator name inside his own chain (precedent batches 8/9/13):
# 3475 chain has short 'سعيد بن جمهان' but name is 'سعيد بن جمهان الأسلمي'
for r in merged:
    if r['name'] == 'سعيد بن جمهان الأسلمي':
        assert r['chain'][r['hi']] == 'سعيد بن جمهان', r['chain']
        print('FIX chain name in', r['n'], ':', r['chain'][r['hi']], '->', r['name'])
        r['chain'][r['hi']] = r['name']

# Non-thabit must never be dropped
bad = [d for d in dropped if d['dropped'].get('status') != 'thabit']
assert not bad, bad
print('dropped total:', len(dropped), 'all thabit')

# Coverage check: union name+full+kunya vs all previous batches
prev_keys = set()
for f in sorted(glob.glob(os.path.join(DATA, 'batch*.json'))):
    if '_part' in os.path.basename(f) or '_trim_dropped' in os.path.basename(f):
        continue
    if os.path.basename(f) == 'batch213.json':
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

json.dump(merged, open(os.path.join(DATA, 'batch213.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(merged_full, open(os.path.join(DATA, 'full_lists_archive', 'batch213_full.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
# Established trim_dropped format (batches 206-207): dict {batch, dropped: {str(n): {shuyukh: [names], talamid: [names]}}}
# A bare list would be misread as a batch file by validate_batch.py.
dropped_by_n = {}
for r in merged:
    dropped_by_n[str(r['n'])] = {'shuyukh': [], 'talamid': []}
for d in dropped:
    dropped_by_n[str(d['n'])][d['list']].append(d['dropped']['name'])
json.dump({'batch': 213, 'dropped': dropped_by_n},
          open(os.path.join(DATA, 'batch213_trim_dropped.json'), 'w', encoding='utf-8'),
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
print('DONE merge213')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch210 parts A-E into data/batch210.json (renumbered 3426-3441
consecutively in Taqrib entry order) and build
data/full_lists_archive/batch210_full.json for the trim comparison.
Part D's _full is compact name lists; A/B/C/E _full are full objects.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
parts = []
for p in 'ABCDE':
    parts.extend(json.load(open(f'{root}/data/batch210_part{p}.json')))
fulls = {}
for p in 'ABCE':
    for r in json.load(open(f'{root}/data/batch210_part{p}_full.json')):
        fulls[r['n']] = r
compact = {}
for r in json.load(open(f'{root}/data/batch210_partD_full.json')):
    compact[r['n']] = r

# Entry order = part order (A 2208-2211, B 2212-2215, C 2216-2217, D 2220-2223, E 2224-2225)
# Provisional n in part files: A 3426-3429, B 3430-3433, C 3434-3435,
# D 3438-3441 (gap from covered 2218/2219), E 3442-3443.
assert len(parts) == 16, len(parts)
merged = []
archive = []
for i, r in enumerate(parts):
    new_n = 3426 + i
    old_n = r['n']
    r = copy.deepcopy(r)
    r['n'] = new_n
    merged.append(r)
    if old_n in fulls:
        fr = copy.deepcopy(fulls[old_n])
        fr['n'] = new_n
        archive.append(fr)
    elif old_n in compact:
        c = compact[old_n]
        archive.append({'n': new_n, 'name': c['name'],
                        'shuyukh_count': c['shuyukh_count'],
                        'shuyukh_full': c['shuyukh_full'],
                        'talamid_count': c['talamid_count'],
                        'talamid_full': c['talamid_full']})
    else:
        raise SystemExit(f'no full record for provisional n={old_n} {r["name"]}')

json.dump(merged, open(f'{root}/data/batch210.json', 'w'), ensure_ascii=False, indent=1)
json.dump(archive, open(f'{root}/data/full_lists_archive/batch210_full.json', 'w'), ensure_ascii=False, indent=1)
print('merged:', [(r['n'], r['name']) for r in merged])
tot_full = sum(len(a.get('shuyukh', a.get('shuyukh_full', []))) + len(a.get('talamid', a.get('talamid_full', []))) for a in archive)
tot_kept = sum(len(r['shuyukh']) + len(r['talamid']) for r in merged)
print('full relations:', tot_full, 'kept in boxes:', tot_kept, 'dropped by trim:', tot_full - tot_kept)
print('alerts:', sum(len(r['alerts']) for r in merged))

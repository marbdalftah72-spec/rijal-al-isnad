#!/usr/bin/env python3
"""Merge batch 254 parts A-D into data/batch254.json + full lists archive.
Coordinator: no content corrections at merge (parts verified individually);
only structural assertions. Chain members outside trimmed boxes but present
in the full lists are DOCUMENTED DECISIONS (precedent 4109/4113, batch 252):
4135's chain ends at Abu Mushir (full talamid, trimmed out) and 4138's at
Abu Hammam al-Walid ibn Shuja' (full talamid, trimmed out); verify254.py
exempts exactly those two names.
"""
import json

root = '/home/hatch/workspace/rijal_isnad'
trimmed, full = [], []
for p in 'ABCD':
    t = json.load(open(f'{root}/data/batch254_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch254_part{p}_full.json', encoding='utf-8'))
    assert len(t) == 4 and len(f) == 4, p
    trimmed += t
    full += f
assert [r['n'] for r in trimmed] == list(range(4131, 4147)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4131, 4147))
# Sahabis have empty shuyukh boxes; chains start from the narrator
for r in trimmed:
    if r['n'] in (4132, 4133):
        assert r['shuyukh'] == [], (r['n'], r['shuyukh'])
        assert r['chain'][0] == r['name'] and r['hi'] == 0
    assert r['chain'][r['hi']] == r['name'], r['n']
    assert r['gauge'] == 0, r['n']
# trimmed must be a subset of full (by name) for every narrator
for t, f in zip(trimmed, full):
    assert t['n'] == f['n']
    for kind in ('shuyukh', 'talamid'):
        tn = {x['name'] for x in t[kind]}
        fn = {x['name'] for x in f[kind]}
        assert tn <= fn, (t['n'], kind, sorted(tn - fn))
    # chain members present in full boxes must be in trimmed boxes,
    # except the two documented decisions
    full_boxes = {x['name'] for x in f['shuyukh'] + f['talamid']} | {t['name']}
    trim_boxes = {x['name'] for x in t['shuyukh'] + t['talamid']} | {t['name']}
    exempt = {'أبو مسهر عبد الأعلى بن مسهر الغساني', 'أبو همام الوليد بن شجاع بن الوليد السكوني'}
    for c in t['chain']:
        if c in full_boxes and c not in trim_boxes:
            assert c in exempt, (t['n'], 'chain member dropped by trim:', c)
            print(f"  {t['n']}: chain member {c} outside trimmed box (documented decision)")
json.dump(trimmed, open(f'{root}/data/batch254.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
json.dump(full, open(f'{root}/data/full_lists_archive/batch254_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'MERGED batch254: 16 narrators 4131-4146; full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')

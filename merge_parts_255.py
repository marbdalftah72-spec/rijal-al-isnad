#!/usr/bin/env python3
"""Merge batch 255 parts A-D into data/batch255.json + full lists archive.
Coordinator: no content corrections at merge (parts verified individually);
only structural assertions. Chain members outside trimmed boxes but present
in the full lists are DOCUMENTED DECISIONS (precedent 4109/4113, batch 252):
exempt set starts empty — run and let it report.
Sahabi 4154 (عبادة الزرقي): chain starts from the narrator (hi=0), but his
shuyukh box is NOT empty (عبد الله بن سلام is his shaykh) — unlike 4132/4133.
Name pairs by design (distinct Taqrib entries, distinguished by full fields):
4149/4150 both «عباد بن يوسف» (3154 الكندي / 3155 عن أبي بردة) and
4157/4158 both «عباس بن الحسين» (3165 القنطري / 3166 قاضي الري، تمييز).
"""
import json

root = '/home/hatch/workspace/rijal_isnad'
trimmed, full = [], []
for p in 'ABCD':
    t = json.load(open(f'{root}/data/batch255_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch255_part{p}_full.json', encoding='utf-8'))
    assert len(t) == 4 and len(f) == 4, p
    trimmed += t
    full += f
assert [r['n'] for r in trimmed] == list(range(4147, 4163)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4147, 4163))
# Sahabi 4154: chain starts from the narrator, hi=0 (shuyukh box not empty)
r4154 = trimmed[7]
assert r4154['n'] == 4154
assert r4154['chain'][0] == r4154['name'] and r4154['hi'] == 0
for r in trimmed:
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
    # except documented decisions (none known yet for 255)
    full_boxes = {x['name'] for x in f['shuyukh'] + f['talamid']} | {t['name']}
    trim_boxes = {x['name'] for x in t['shuyukh'] + t['talamid']} | {t['name']}
    exempt = set()
    for c in t['chain']:
        if c in full_boxes and c not in trim_boxes:
            assert c in exempt, (t['n'], 'chain member dropped by trim:', c)
            print(f"  {t['n']}: chain member {c} outside trimmed box (documented decision)")
json.dump(trimmed, open(f'{root}/data/batch255.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
json.dump(full, open(f'{root}/data/full_lists_archive/batch255_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'MERGED batch255: 16 narrators 4147-4162; full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')

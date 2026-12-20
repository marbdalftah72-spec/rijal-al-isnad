#!/usr/bin/env python3
"""Merge batch 256 parts A-D into data/batch256.json + full lists archive.
Coordinator: no content corrections at merge (parts verified individually);
only structural assertions. Chain members outside trimmed boxes but present
in the full lists are DOCUMENTED DECISIONS (precedent 4109/4113, batch 252).
Sahabi 4178 (عباس بن مرداس السلمي): chain starts from the narrator (hi=0),
shuyukh box EMPTY (his only shaykh is the Prophet, in no box — precedent
3956/3957/3969); chain member عبد الله بن كنانة بن عباس بن مرداس is the
grandson (talmid of كنانة), outside the narrator's own boxes by design.
4164 rebuilt as entry 3191 (عباس بن الوليد بن صبح الخلال) — entry 3172
(الترقفي) is covered <- 1633.
"""
import json

root = '/home/hatch/workspace/rijal_isnad'
trimmed, full = [], []
for p in 'ABCD':
    t = json.load(open(f'{root}/data/batch256_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch256_part{p}_full.json', encoding='utf-8'))
    assert len(t) == 4 and len(f) == 4, p
    trimmed += t
    full += f
assert [r['n'] for r in trimmed] == list(range(4163, 4179)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4163, 4179))
# Sahabi 4178: chain starts from the narrator, hi=0, shuyukh box empty
r4178 = trimmed[15]
assert r4178['n'] == 4178
assert r4178['chain'][0] == r4178['name'] and r4178['hi'] == 0
assert r4178['shuyukh'] == []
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
    # except documented decisions
    full_boxes = {x['name'] for x in f['shuyukh'] + f['talamid']} | {t['name']}
    trim_boxes = {x['name'] for x in t['shuyukh'] + t['talamid']} | {t['name']}
    exempt = {'عبد الله بن كنانة بن عباس بن مرداس'} if t['n'] == 4178 else set()
    for c in t['chain']:
        if c in full_boxes and c not in trim_boxes:
            assert c in exempt, (t['n'], 'chain member dropped by trim:', c)
            print(f"  {t['n']}: chain member {c} outside trimmed box (documented decision)")
json.dump(trimmed, open(f'{root}/data/batch256.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
json.dump(full, open(f'{root}/data/full_lists_archive/batch256_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'MERGED batch256: 16 narrators 4163-4178; full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')

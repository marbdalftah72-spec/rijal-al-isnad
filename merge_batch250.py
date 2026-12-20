#!/usr/bin/env python3
"""Merge batch 250 parts into data/batch250.json + full-lists archive.
Parts: A (4067), A2 (4068-4070), B (4071-4073), C (4074-4078), D (4079-4082).
Part _full files are dicts keyed by str(n) -> {shuyukh: [names], talamid: [names]}.
Archive format follows batch 249: full narrator objects; trimmed members keep
their death from the trimmed box; dropped members get death None, status
thabit (mursal only for «كتاب ...» wijada entries).
"""
import json, copy

ROOT = '/home/hatch/workspace/rijal_isnad'
PARTS = ['A', 'A2', 'B', 'C', 'D']

def load(p):
    return json.load(open(f'{ROOT}/data/batch250_part{p}.json', encoding='utf-8'))

def load_full(p):
    return json.load(open(f'{ROOT}/data/batch250_part{p}_full.json', encoding='utf-8'))

trimmed, full = [], []
for p in PARTS:
    part = load(p)
    pf = load_full(p)
    assert isinstance(pf, dict), (p, 'part _full is not a dict')
    for r in part:
        n = r['n']
        assert str(n) in pf, (p, n, 'missing from _full file')
        r = copy.deepcopy(r)
        trimmed.append(r)
        fr = copy.deepcopy(r)
        tmap = {}
        for x in r['shuyukh'] + r['talamid']:
            tmap[x['name']] = x
        for kind in ('shuyukh', 'talamid'):
            names = pf[str(n)][kind]
            assert isinstance(names, list), (p, n, kind, 'not a list')
            out = []
            for nm in names:
                if nm in tmap:
                    out.append(copy.deepcopy(tmap[nm]))
                else:
                    status = 'mursal' if nm.startswith('كتاب ') else 'thabit'
                    out.append({'name': nm, 'death': None, 'status': status})
            fr[kind] = out
        full.append(fr)

trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4067, 4083)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4067, 4083))
# chain members / non-thabit must survive in trimmed boxes
for t, f in zip(trimmed, full):
    boxes = {x['name'] for x in t['shuyukh'] + t['talamid']} | {t['name']}
    for x in f['shuyukh'] + f['talamid']:
        if x['status'] != 'thabit' and not x['name'].startswith('كتاب '):
            assert x['name'] in boxes, (t['n'], 'dropped non-thabit', x)
    full_boxes = {x['name'] for x in f['shuyukh'] + f['talamid']} | {t['name']}
    for c in t['chain']:
        if c in full_boxes:
            assert c in boxes, (t['n'], 'chain member dropped', c)
json.dump(trimmed, open(f'{ROOT}/data/batch250.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch250_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'merged 16 narrators 4067-4082; full relations {nf}; trimmed {nt}; dropped {nf-nt}')
for t, f in zip(trimmed, full):
    print(f"  {t['n']} {t['name']}: full {len(f['shuyukh'])}/{len(f['talamid'])} trimmed {len(t['shuyukh'])}/{len(t['talamid'])}")
print('MERGE250 OK')

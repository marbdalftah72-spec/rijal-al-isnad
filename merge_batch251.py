#!/usr/bin/env python3
"""Merge batch 251 parts into data/batch251.json + full-lists archive.
Parts: A (4083-4086), B (4087-4090), C (4091-4094), D (4095-4098).
Part _full files: A/B/D are lists of full narrator objects (same structure,
untrimmed lists); C is a dict keyed by str(n) -> {shuyukh: [names],
talamid: [names]} (batch-250 format).
Archive format follows batch 250: full narrator objects; trimmed members
keep their death from the trimmed box; dropped members (dict format only)
get death None, status thabit (mursal only for «كتاب ...» wijada entries).
"""
import json, copy

ROOT = '/home/hatch/workspace/rijal_isnad'
PARTS = ['A', 'B', 'C', 'D']

def load(p):
    return json.load(open(f'{ROOT}/data/batch251_part{p}.json', encoding='utf-8'))

def load_full(p):
    return json.load(open(f'{ROOT}/data/batch251_part{p}_full.json', encoding='utf-8'))

trimmed, full = [], []
for p in PARTS:
    part = load(p)
    pf = load_full(p)
    for r in part:
        n = r['n']
        r = copy.deepcopy(r)
        trimmed.append(r)
        if isinstance(pf, list):
            fr = [copy.deepcopy(x) for x in pf if x['n'] == n]
            assert len(fr) == 1, (p, n, 'missing/duplicate in _full list')
            fr = fr[0]
            # trimmed lists must be subsets of the full lists by name
            for kind in ('shuyukh', 'talamid'):
                fn = {x['name'] for x in fr[kind]}
                for x in r[kind]:
                    assert x['name'] in fn, (p, n, kind, 'trimmed name not in full:', x['name'])
        elif isinstance(pf, dict):
            assert str(n) in pf, (p, n, 'missing from _full dict')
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
        else:
            raise AssertionError((p, 'unknown _full type', type(pf)))
        full.append(fr)

trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4083, 4099)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4083, 4099))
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
json.dump(trimmed, open(f'{ROOT}/data/batch251.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch251_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'merged 16 narrators 4083-4098; full relations {nf}; trimmed {nt}; dropped {nf-nt}')
for t, f in zip(trimmed, full):
    print(f"  {t['n']} {t['name']}: full {len(f['shuyukh'])}/{len(f['talamid'])} trimmed {len(t['shuyukh'])}/{len(t['talamid'])}")
print('MERGE251 OK')

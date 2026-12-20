#!/usr/bin/env python3
"""Merge batch 265 parts A-E into data/batch265.json + full archive.
Usage: python3 merge_batch265.py
- trimmed: concat parts sorted by n (4307-4322).
- full: deep-copy of trimmed records with shuyukh/talamid replaced by the
  part full-list archives (name/status/death). Where a full entry lacks a
  death, take it from the trimmed box entry of the same name if present,
  else «غير مذكورة» (batch 264 precedent).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
trimmed = []
for p in 'ABCDE':
    trimmed.extend(json.load(open(f'{root}/data/batch265_part{p}.json', encoding='utf-8')))
trimmed.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4307, 4323)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch265.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('batch265.json:', len(trimmed), 'narrators')

full_map = {}
for p in 'ABCDE':
    d = json.load(open(f'{root}/data/full_lists_archive/batch265_part{p}_full.json', encoding='utf-8'))
    if isinstance(d, list):
        # part B: full records (identical to trimmed — no trim in that part)
        for r in d:
            assert str(r['n']) not in full_map, f"duplicate {r['n']}"
            full_map[str(r['n'])] = ('record', r)
        continue
    assert isinstance(d, dict), p
    for k, v in d.items():
        assert k not in full_map, f'duplicate {k}'
        full_map[k] = ('lists', v)
assert set(full_map) == {str(n) for n in range(4307, 4323)}, sorted(full_map)

full = []
for r in trimmed:
    kind, val = full_map[str(r['n'])]
    if kind == 'record':
        fr = val
        assert fr['n'] == r['n'] and fr['name'] == r['name']
        full.append(fr)
        continue
    fr = copy.deepcopy(r)
    fl = val
    for k2 in ('shuyukh', 'talamid'):
        box = {x['name']: x for x in r[k2]}
        new_list = []
        for x in fl.get(k2 + '_full', []):
            e = dict(x)
            if 'death' not in e:
                e['death'] = box.get(x['name'], {}).get('death', 'غير مذكورة')
            new_list.append(e)
        fr[k2] = new_list
    full.append(fr)
json.dump(full, open(f'{root}/data/full_lists_archive/batch265_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf - nt}; alerts {na}')
print('MERGE265 OK')

#!/usr/bin/env python3
"""Merge batch 228 parts A-D into data/batch228.json + full lists + trim-dropped."""
import json, shutil

root = '/home/hatch/workspace/rijal_isnad'
trimmed, full, dropped = [], [], {}
for p in 'ABCD':
    t = json.load(open(f'{root}/data/batch228_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch228_part{p}_full.json', encoding='utf-8'))
    d = json.load(open(f'{root}/data/batch228_part{p}_trim.json', encoding='utf-8'))
    assert len(t) == 4 and len(f) == 4 and len(d) == 4, p
    trimmed += t
    full += f
    for rec in d:
        n = rec['n']
        def names(lst):
            return [x['name'] if isinstance(x, dict) else x for x in lst]
        dropped[str(n)] = {
            'shuyukh': names(rec.get('dropped_shuyukh', [])),
            'talamid': names(rec.get('dropped_talamid', [])),
        }
assert [r['n'] for r in trimmed] == list(range(3714, 3730)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(3714, 3730))
json.dump(trimmed, open(f'{root}/data/batch228.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/batch228_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
shutil.copy(f'{root}/data/batch228_full.json',
            f'{root}/data/full_lists_archive/batch228_full.json')
json.dump({'batch': 228, 'dropped': dropped},
          open(f'{root}/data/batch228_trim_dropped.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 entries 3714-3729')
print('full relations:', sum(len(r['shuyukh'])+len(r['talamid']) for r in full))
print('trimmed relations:', sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed))
print('dropped total:', sum(len(v['shuyukh'])+len(v['talamid']) for v in dropped.values()))
print('alerts:', sum(len(r['alerts']) for r in trimmed))

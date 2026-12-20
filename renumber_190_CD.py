#!/usr/bin/env python3
"""Renumber batch-190 parts C and D to final numbers.

Covered entries take NO number (batch 188/189 precedent), so the written
narrators are numbered sequentially 3103-3118:
  part A: 3103-3106 (as written)
  part B: 3107-3110 (as written)
  part C: 3113->3111, 3114->3112, 3115->3113  (1816, 1817 covered, no numbers)
  part D: 3117->3114, 3118->3115, 3119->3116  (1821 covered, no number)
Part E keeps 3117/3118 (1825/1826); its contingency 3119 is handled at merge.
Rewrites the part trim/full/dropped files in place so part files match the
merged batch file.
"""
import json

root = '/home/hatch/workspace/rijal_isnad/data'
MAPS = {'C': {3113: 3111, 3114: 3112, 3115: 3113},
        'D': {3117: 3114, 3118: 3115, 3119: 3116}}

for part, mp in MAPS.items():
    for suffix in ('', '_full'):
        p = f'{root}/batch190_part{part}{suffix}.json'
        d = json.load(open(p))
        for r in d:
            assert r['n'] in mp, f'{part}{suffix}: unexpected n {r["n"]}'
            r['n'] = mp[r['n']]
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
    p = f'{root}/batch190_part{part}_trim_dropped.json'
    d = json.load(open(p))
    dd = d['dropped'] if isinstance(d, dict) else d
    new = {}
    for k, v in dd.items():
        assert int(k) in mp, f'{part} dropped: unexpected n {k}'
        new[str(mp[int(k)])] = v
    json.dump({'dropped': new}, open(p, 'w'), ensure_ascii=False, indent=1)
    print(f'part {part} renumbered:', sorted(mp.values()))
print('OK')

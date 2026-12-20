#!/usr/bin/env python3
"""Merge batch 229 parts A-D into data/batch229.json + full lists + trim-dropped.
Coordinator correction (1): narrator 3744 (Samura ibn Junada, Sahabi) had
'النبي محمد' as his only shaykh in both trimmed and full lists; per the
batch-225 rule (precedent: 3666, 3678 — shuyukh=[] for Sahabis, Prophet only
in the chain strip as 'رسول الله'), remove him from shuyukh in both files
and set chain[0] to 'رسول الله'. Applied here in the part-D files too so
part files stay consistent with the merged files.
"""
import json, shutil

root = '/home/hatch/workspace/rijal_isnad'
trimmed, full, dropped = [], [], {}
for p in 'ABCD':
    t = json.load(open(f'{root}/data/batch229_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch229_part{p}_full.json', encoding='utf-8'))
    d = json.load(open(f'{root}/data/batch229_part{p}_trim.json', encoding='utf-8'))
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
assert [r['n'] for r in trimmed] == list(range(3730, 3746)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(3730, 3746))

# Coordinator correction: 3744 — remove 'النبي محمد' from shuyukh (trimmed+full)
fixed = False
for lst, label in ((trimmed, 'trimmed'), (full, 'full')):
    for r in lst:
        if r['n'] == 3744:
            before = [x['name'] for x in r['shuyukh']]
            r['shuyukh'] = [x for x in r['shuyukh'] if x['name'] != 'النبي محمد']
            assert before == ['النبي محمد'], before
            assert r['chain'][0] == 'النبي محمد', r['chain']
            r['chain'][0] = 'رسول الله'
            fixed = True
            print(f'3744 {label}: removed النبي محمد from shuyukh; chain head -> رسول الله')
assert fixed
# also fix the part-D source files so they stay consistent with merged output
for suf in ('', '_full'):
    path = f'{root}/data/batch229_partD{suf}.json'
    dd = json.load(open(path, encoding='utf-8'))
    for r in dd:
        if r['n'] == 3744:
            r['shuyukh'] = [x for x in r['shuyukh'] if x['name'] != 'النبي محمد']
            if r['chain'][0] == 'النبي محمد':
                r['chain'][0] = 'رسول الله'
    json.dump(dd, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('fixed part-D file:', path)
# safety: no 'النبي محمد' left in any shaykh box
for r in trimmed + full:
    assert all(x['name'] != 'النبي محمد' for x in r['shuyukh']), r['n']

json.dump(trimmed, open(f'{root}/data/batch229.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/batch229_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
shutil.copy(f'{root}/data/batch229_full.json',
            f'{root}/data/full_lists_archive/batch229_full.json')
json.dump({'batch': 229, 'dropped': dropped},
          open(f'{root}/data/batch229_trim_dropped.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 entries 3730-3745')
print('full relations:', sum(len(r['shuyukh'])+len(r['talamid']) for r in full))
print('trimmed relations:', sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed))
print('dropped total:', sum(len(v['shuyukh'])+len(v['talamid']) for v in dropped.values()))
print('alerts:', sum(len(r['alerts']) for r in trimmed))

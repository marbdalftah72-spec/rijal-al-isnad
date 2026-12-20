#!/usr/bin/env python3
"""Batch 207 merge: combine partA-D trimmed into data/batch207.json,
merge part fulls into data/full_lists_archive/batch207_full.json,
and write data/batch207_trim_dropped.json (dropped relations per narrator).
Verifies: 16 narrators 3377-3392, trimmed == full except shuyukh/talamid,
no non-thabit dropped, part files agree on all other fields.
Usage: python3 merge_parts_207.py
"""
import json, os

root = os.path.expanduser('~/workspace/rijal_isnad')
parts = ['A', 'B', 'C', 'D']
trimmed, full = [], []
for p in parts:
    t = json.load(open(os.path.join(root, 'data', f'batch207_part{p}.json')))
    f = json.load(open(os.path.join(root, 'data', f'batch207_part{p}_full.json')))
    assert len(t) == len(f), (p, len(t), len(f))
    trimmed.extend(t)
    full.extend(f)
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(3377, 3393)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(3377, 3393))

dropped = {}
for t, f in zip(trimmed, full):
    assert t['n'] == f['n']
    for k in t:
        if k in ('shuyukh', 'talamid'):
            continue
        assert t[k] == f[k], (t['n'], k)
    tn = {x['name'] for x in t['shuyukh']}
    fn = {x['name'] for x in f['shuyukh']}
    ttn = {x['name'] for x in t['talamid']}
    ftn = {x['name'] for x in f['talamid']}
    assert tn <= fn and ttn <= ftn, t['n']
    # no non-thabit may be dropped
    for x in f['shuyukh']:
        if x['status'] != 'thabit':
            assert x['name'] in tn, (t['n'], 'dropped non-thabit shaykh', x)
    for x in f['talamid']:
        if x['status'] != 'thabit':
            assert x['name'] in ttn, (t['n'], 'dropped non-thabit talmid', x)
    assert len(t['shuyukh']) <= 6 and len(t['talamid']) <= 6, t['n']
    dropped[str(t['n'])] = {
        'shuyukh': [x['name'] for x in f['shuyukh'] if x['name'] not in tn],
        'talamid': [x['name'] for x in f['talamid'] if x['name'] not in ttn],
    }

json.dump(trimmed, open(os.path.join(root, 'data', 'batch207.json'), 'w'),
          ensure_ascii=False, indent=1)
os.makedirs(os.path.join(root, 'data', 'full_lists_archive'), exist_ok=True)
json.dump(full, open(os.path.join(root, 'data', 'full_lists_archive',
                                  'batch207_full.json'), 'w'),
          ensure_ascii=False, indent=1)
json.dump({'batch': 207, 'dropped': dropped},
          open(os.path.join(root, 'data', 'batch207_trim_dropped.json'), 'w'),
          ensure_ascii=False, indent=1)

nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
nfs = sum(1 for r in full for x in r['shuyukh'] + r['talamid'] if x['status'] == 'thabit')
nfm = sum(1 for r in full for x in r['shuyukh'] + r['talamid'] if x['status'] == 'mukhtalaf')
nfr = sum(1 for r in full for x in r['shuyukh'] + r['talamid'] if x['status'] == 'mursal')
nts = sum(1 for r in trimmed for x in r['shuyukh'] + r['talamid'] if x['status'] == 'thabit')
ntm = sum(1 for r in trimmed for x in r['shuyukh'] + r['talamid'] if x['status'] == 'mukhtalaf')
ntr = sum(1 for r in trimmed for x in r['shuyukh'] + r['talamid'] if x['status'] == 'mursal')
na = sum(len(r['alerts']) for r in trimmed)
print(f'merged 16 narrators 3377-3392')
print(f'full relations: {nf} (thabit {nfs}, mukhtalaf {nfm}, mursal {nfr})')
print(f'trimmed relations: {nt} (thabit {nts}, mukhtalaf {ntm}, mursal {ntr})')
print(f'dropped by trim: {nf - nt}; alerts total: {na}')
print('DONE merge_parts_207')

#!/usr/bin/env python3
"""Automated validation for batch 206 (mirrors batch-205 checks).
Usage: python3 validate_206.py
"""
import json, glob, os, re, sys

root = os.path.expanduser('~/workspace/rijal_isnad')
d = json.load(open(os.path.join(root, 'data', 'batch206.json')))
full = json.load(open(os.path.join(root, 'data', 'full_lists_archive',
                                   'batch206_full.json')))
assert isinstance(d, list) and len(d) == 16, len(d)
assert [r['n'] for r in d] == list(range(3361, 3377))
assert [r['n'] for r in full] == list(range(3361, 3377))

# no duplicate names vs all previous delivered batches
prev = {}
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f) or f.endswith('batch206.json'):
        continue
    dd = json.load(open(f))
    if isinstance(dd, list):
        for r in dd:
            prev.setdefault(r['name'], []).append(r['n'])
bad = []
for r in d:
    if r['name'] in prev:
        bad.append((r['n'], r['name'], prev[r['name']]))
print('duplicate names vs previous:', bad)
assert not bad

KEYS = {'age', 'alerts', 'aqran', 'birth', 'chain', 'chain_title', 'city',
        'death', 'full', 'gauge', 'hadith', 'hi', 'jarh', 'kunya', 'n',
        'name', 'places', 'rank', 'shuyukh', 'tabaqa', 'talamid'}
FORBIDDEN = ['(', ')', ':', 'ﷺ', '/']
nt = ntm = ntr = 0
nf = nfm = nfr = 0
na = 0
for r in d:
    assert set(r.keys()) == KEYS, (r['n'], set(r.keys()) ^ KEYS)
    assert r['gauge'] == 0, r['n']
    assert isinstance(r['hi'], int) and 0 <= r['hi'] < len(r['chain']), r['n']
    assert r['chain'][r['hi']] == r['name'], (r['n'], r['chain'], r['hi'])
    for tok in r['name'].split():
        assert tok in r['full'], (r['n'], tok)
    assert r['rank'] and len(r['rank']) <= 20, (r['n'], r['rank'])
    assert len(r['shuyukh']) <= 6 and len(r['talamid']) <= 6, r['n']
    for lst in (r['shuyukh'], r['talamid']):
        for x in lst:
            assert set(x.keys()) == {'death', 'name', 'status'}, (r['n'], x)
            assert x['status'] in ('thabit', 'mukhtalaf', 'mursal'), (r['n'], x)
            for ch in FORBIDDEN:
                assert ch not in x['name'], (r['n'], 'forbidden in box', x['name'])
    for c in r['chain']:
        for ch in FORBIDDEN:
            assert ch not in c, (r['n'], 'forbidden in chain', c)
    for ch in FORBIDDEN:
        assert ch not in r['chain_title'], (r['n'], 'forbidden in chain_title')
    na += len(r['alerts'])
    for x in r['shuyukh'] + r['talamid']:
        nt += 1
        if x['status'] == 'mukhtalaf':
            ntm += 1
        elif x['status'] == 'mursal':
            ntr += 1
for r in full:
    for x in r['shuyukh'] + r['talamid']:
        nf += 1
        if x['status'] == 'mukhtalaf':
            nfm += 1
        elif x['status'] == 'mursal':
            nfr += 1
# every non-thabit in full must survive in trimmed
fmap = {r['n']: r for r in full}
for r in d:
    f = fmap[r['n']]
    tn = {x['name'] for x in r['shuyukh']}
    ttn = {x['name'] for x in r['talamid']}
    for x in f['shuyukh']:
        if x['status'] != 'thabit':
            assert x['name'] in tn, (r['n'], x)
    for x in f['talamid']:
        if x['status'] != 'thabit':
            assert x['name'] in ttn, (r['n'], x)
print(f'trimmed relations: {nt} (thabit {nt - ntm - ntr}, mukhtalaf {ntm}, mursal {ntr})')
print(f'full relations: {nf} (thabit {nf - nfm - nfr}, mukhtalaf {nfm}, mursal {nfr})')
print(f'alerts total: {na}')
print('VALIDATION OK')

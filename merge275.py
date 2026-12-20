#!/usr/bin/env python3
"""Merge batch 275 parts A-E into data/batch275.json + full archive."""
import json, os
root = '/home/hatch/workspace/rijal_isnad'
merged, full = [], []
for p in 'ABCDE':
    merged += json.load(open(f'{root}/data/batch275_part{p}.json', encoding='utf-8'))
    full += json.load(open(f'{root}/data/full_lists_archive/batch275_part{p}_full.json', encoding='utf-8'))
merged.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in merged] == list(range(4467, 4483)), [r['n'] for r in merged]
assert [r['n'] for r in full] == list(range(4467, 4483))
def norm_name(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    import re as _re
    return _re.sub(r'\s+', ' ', x).strip()

def name_matches(trimmed_name, full_names):
    dn = norm_name(trimmed_name)
    toks = dn.split()
    for fn in full_names:
        f = norm_name(fn)
        if dn == f or dn in f:
            return True
        ft = f.split()
        if len(toks) >= 2 and toks[:2] == ft[:2]:
            return True
        if len(toks) >= 3 and toks[:3] == ft[:3]:
            return True
    return False

# trimmed boxes must correspond to full lists (by name, allowing box abbreviations)
for t, f in zip(merged, full):
    for kind in ('shuyukh', 'talamid'):
        fn = [x['name'] for x in f[kind]]
        for x in t[kind]:
            assert name_matches(x['name'], fn), (t['n'], kind, x['name'])
    assert t['name'] == f['name']
json.dump(merged, open(f'{root}/data/batch275.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch275_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 narrators 4467-4482 OK')
for r in merged:
    print(r['n'], r['name'], '| sh', len(r['shuyukh']), 'tl', len(r['talamid']),
          '| full sh', len(full[r['n']-4467]['shuyukh']), 'tl', len(full[r['n']-4467]['talamid']),
          '| alerts', len(r['alerts']), '| hi', r['hi'], '| chain', len(r['chain']))

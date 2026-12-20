#!/usr/bin/env python3
"""Coordinator merge for batch 292: parts A-F -> data/batch292.json +
data/full_lists_archive/batch292_full.json, with central renumbering.

Provisional -> final (walk order, 16 new narrators 4739-4754):
  A: 4739,4740,4741 unchanged
  B: 4742,4743 unchanged
  C: 4745->4744, 4746->4745, 4747->4746
  D: 4748->4747, 4749->4748
  E: 4751->4749, 4752->4750, 4753->4751
  F: 4754->4752, 4755->4753, 4756->4754
Also remaps provisional-number references inside string fields (alerts).
Parts G/H (3917-3922) are overflow/seed for batch 293 and are NOT merged here.
"""
import json, re, copy

root = '/home/hatch/workspace/rijal_isnad'
REMAP = {4745: 4744, 4746: 4745, 4747: 4746,
         4748: 4747, 4749: 4748,
         4751: 4749, 4752: 4750, 4753: 4751,
         4754: 4752, 4755: 4753, 4756: 4754}
NUMRE = re.compile(r'\b(474[5-9]|475[0-6])\b')

def remap_text(s):
    return NUMRE.sub(lambda m: str(REMAP[int(m.group(0))]), s)

def remap_obj(o):
    if isinstance(o, dict):
        return {k: remap_obj(v) for k, v in o.items()}
    if isinstance(o, list):
        return [remap_obj(v) for v in o]
    if isinstance(o, str):
        return remap_text(o)
    return o

# (coordinator): the full lists use longer name forms (kunya / fuller nasab)
# for six persons who sit in the trimmed boxes in short form; the verify
# dropped-name check compares by exact name, so the full archive must use
# the SAME string as the box for shared persons (the fuller forms are
# recorded in the audit log). Parts' drop counts already treat them as in-box.
FULLNAME_NORM = {
    'أبو خيثمة زهير بن معاوية الجعفي': 'زهير بن معاوية',
    'أبو الأزهر أحمد بن الأزهر': 'أحمد بن الأزهر',
    'أبو مسعود أحمد بن الفرات الرازي': 'أحمد بن الفرات الرازي',
    'أبو غسان محمد بن عمرو زنيج الرازي': 'محمد بن عمرو زنيج الرازي',
    'أبو صالح عبد الله بن صالح كاتب الليث': 'عبد الله بن صالح كاتب الليث',
    'أبو بكر عبد الله بن أبي داود': 'عبد الله بن أبي داود',
}

def norm_full_names(o):
    if isinstance(o, dict):
        return {k: norm_full_names(v) for k, v in o.items()}
    if isinstance(o, list):
        return [norm_full_names(v) for v in o]
    if isinstance(o, str):
        return FULLNAME_NORM.get(o, o)
    return o

trimmed, full = [], []
for L in 'ABCDEF':
    t = json.load(open(f'{root}/data/batch292_part{L}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/full_lists_archive/batch292_part{L}_full.json', encoding='utf-8'))
    assert len(t) == len(f), L
    for rt, rf in zip(t, f):
        assert rt['n'] == rf['n'], (L, rt['n'], rf['n'])
        rt2 = remap_obj(copy.deepcopy(rt))
        rf2 = norm_full_names(remap_obj(copy.deepcopy(rf)))
        rt2['n'] = REMAP.get(rt['n'], rt['n'])
        rf2['n'] = REMAP.get(rf['n'], rf['n'])
        # chain must contain the narrator's own name at hi; name unchanged
        assert rt2['chain'][rt2['hi']] == rt2['name'], (L, rt2['n'])
        trimmed.append(rt2)
        full.append(rf2)

assert [r['n'] for r in trimmed] == list(range(4739, 4755)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4739, 4755))
for r in trimmed + full:
    assert sorted(r.keys()) == sorted(json.load(open(f'{root}/data/batch291.json', encoding='utf-8'))[0].keys())
    assert r['gauge'] == 0

json.dump(trimmed, open(f'{root}/data/batch292.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch292_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 narrators 4739-4754')
for r in trimmed:
    print(r['n'], r['name'], '| shuyukh', len(r['shuyukh']), 'talamid', len(r['talamid']),
          '| chain', len(r['chain']), 'hi', r['hi'], '| rank', r['rank'], '| tabaqa', r['tabaqa'],
          '| death', r['death'], '| city', r['city'])

# scan: dropped relations + their statuses, chain members dropped, bracket/colon hits
print('\n--- dropped (full minus trimmed) ---')
for t, f in zip(trimmed, full):
    for kind in ('shuyukh', 'talamid'):
        tn = {y['name'] for y in t[kind]}
        for y in f[kind]:
            if y['name'] not in tn:
                print(t['n'], kind, y['status'], y['name'])
print('--- chain members in full lists but not trimmed boxes ---')
for t, f in zip(trimmed, full):
    fb = {y['name'] for y in f['shuyukh'] + f['talamid']} | {t['name']}
    tb = {y['name'] for y in t['shuyukh'] + t['talamid']} | {t['name']}
    for c in t['chain']:
        if c in fb and c not in tb:
            print(t['n'], 'chain member dropped:', c)
print('--- non-thabit in boxes ---')
for t in trimmed:
    for kind in ('shuyukh', 'talamid'):
        for y in t[kind]:
            if y['status'] != 'thabit':
                print(t['n'], kind, y['status'], y['name'])
print('DONE merge292')

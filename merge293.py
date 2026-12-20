#!/usr/bin/env python3
"""Coordinator merge for batch 293: parts G,H (seed, batch 292) + A-F
-> data/batch293.json + data/full_lists_archive/batch293_full.json,
with central renumbering.

Walk order (16 new narrators 4755-4770):
  G: 4757->4755 (3917), 4758->4756 (3918)
  H: 4760->4757 (3920), 4762->4759 (3922)
  A: 4761->4758 (3921), 4801->4760 (3923)
  B: 4802->4761 (3924), 4803->4762 (3925)
  C: 4804->4763 (3926), 4805->4764 (3927)
  D: 4806->4765 (3928), 4807->4766 (3929)
  E: 4808->4767 (3930), 4809->4768 (3931)
  F: 4810->4769 (3932), 4811->4770 (3933)
Covered in range: 3919 <- 973 (no number). Also remaps provisional-number
references inside string fields (alerts).
"""
import json, re, copy

root = '/home/hatch/workspace/rijal_isnad'
REMAP = {4757: 4755, 4758: 4756, 4760: 4757, 4761: 4758, 4762: 4759,
         4801: 4760, 4802: 4761, 4803: 4762, 4804: 4763, 4805: 4764,
         4806: 4765, 4807: 4766, 4808: 4767, 4809: 4768, 4810: 4769,
         4811: 4770}
NUMRE = re.compile(r'\b(475[78]|476[012]|480[1-9]|481[01])\b')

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
# recorded in the audit log). Carried from batch 292; extend if batch 293
# parts introduce new long/short pairs (check the merge scan output).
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
for L, src in [('G', 'batch292_partG'), ('H', 'batch292_partH'),
               ('A', 'batch293_partA'), ('B', 'batch293_partB'),
               ('C', 'batch293_partC'), ('D', 'batch293_partD'),
               ('E', 'batch293_partE'), ('F', 'batch293_partF')]:
    t = json.load(open(f'{root}/data/{src}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/full_lists_archive/{src}_full.json', encoding='utf-8'))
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

# Walk order interleaves H and A (3920 H, 3921 A, 3922 H): sort by final n.
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4755, 4771)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4755, 4771))
for r in trimmed + full:
    assert sorted(r.keys()) == sorted(json.load(open(f'{root}/data/batch292.json', encoding='utf-8'))[0].keys())
    assert r['gauge'] == 0

json.dump(trimmed, open(f'{root}/data/batch293.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch293_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 narrators 4755-4770')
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
print('DONE merge293')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 373 from assembler drafts A (5585-5589), B (5590-5594),
C (5595-5599), D-first-2 (5600-5601).
Composition (live-verified): entries 5585-5601 swept (17 entries):
16 new 6036-6051 + 1 covered (5591 قيس بن مسلم الجدلي <- 723, batch 45)
+ 0 deferred by name + 1 new break #356 (IW 6038 قيس بن كثير، صفحة وهم:
«والصواب كثير بن قيس»).
Offsets: TK = entry - 670 throughout; IW = TK + 1122 at 5585 only,
+1123 from 5586 (after break #356). Shamela 383 (5585-5590), 384 (5592-5601).
D's remaining drafts (5602 new, 5603 covered <- 1421 batch 88, 5604 new)
are batch-374 seed material, kept in tmp/373/D/ untouched.
"""
import json, re, copy, sys

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/373/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/373/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/373/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/373/D/draft.json', encoding='utf-8'))
assert len(A) == 5 and len(B) == 4 and len(C) == 5 and len(D) == 4, (len(A), len(B), len(C), len(D))

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5585: (6036, 4915, 6037, 383, 1122),
    5586: (6037, 4916, 6039, 383, 1123),
    5587: (6038, 4917, 6040, 383, 1123),
    5588: (6039, 4918, 6041, 383, 1123),
    5589: (6040, 4919, 6042, 383, 1123),
    5590: (6041, 4920, 6043, 383, 1123),
    5592: (6042, 4922, 6045, 384, 1123),
    5593: (6043, 4923, 6046, 384, 1123),
    5594: (6044, 4924, 6047, 384, 1123),
    5595: (6045, 4925, 6048, 384, 1123),
    5596: (6046, 4926, 6049, 384, 1123),
    5597: (6047, 4927, 6050, 384, 1123),
    5598: (6048, 4928, 6051, 384, 1123),
    5599: (6049, 4929, 6052, 384, 1123),
    5600: (6050, 4930, 6053, 384, 1123),
    5601: (6051, 4931, 6054, 384, 1123),
}
ORDER = [5585, 5586, 5587, 5588, 5589, 5590, 5592, 5593, 5594, 5595,
         5596, 5597, 5598, 5599, 5600, 5601]
drafts = {}
for d in (A, B, C, D):
    for r in d:
        drafts[r['name']] = r
# identify drafts by entry order: A/B/C/D are in entry order; D contributes first 2
seq = A + B + C + D[:2]
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    # normalize companion tabaqa to the batch-372 wording
    if rec['tabaqa'] in ('الأولى', 'الطبقة الأولى ـ الصحابة'):
        rec['tabaqa'] = 'الطبقة الأولى، الصحابة'
    rec['n'] = n
    assert rec['gauge'] == 0
    assert len(rec['shuyukh']) <= 6 and len(rec['talamid']) <= 6, (n, len(rec['shuyukh']), len(rec['talamid']))
    assert 'shuyukh_full' in rec and 'talamid_full' in rec
    # numbering alert must carry the live numbers
    num = rec['alerts'][0]
    assert num['name'] == 'ترقيم تراجم المزي والتقريب', (n, num['name'])
    note = num['note']
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, 'numbering alert missing', tok, note)
    assert 'يساوي' in note or 'تساوي' in note, (n, note)
    # chain endpoints must be in their boxes
    assert rec['chain'][rec['hi']] == rec['name'], n
    assert rec['chain'][0] in [s['name'] for s in rec['shuyukh']] or len(rec['shuyukh']) == 0, (n, 'chain head not in shuyukh box', rec['chain'])
    assert rec['chain'][-1] in [t['name'] for t in rec['talamid']] or len(rec['talamid']) == 0, (n, 'chain tail not in talamid box', rec['chain'])
    # every non-thabit relation must stay in its box
    for s in rec['shuyukh'] + rec['talamid']:
        assert s['status'] in ('thabit', 'mukhtalaf', 'mursal'), (n, s)
    # dropped names (full minus box) must all be thabit and named in the القائمتان alert
    full_sh = [s['name'] for s in rec['shuyukh_full']]
    full_ta = [t['name'] for t in rec['talamid_full']]
    box_sh = [s['name'] for s in rec['shuyukh']]
    box_ta = [t['name'] for t in rec['talamid']]
    drop_sh = [x for x in full_sh if x not in box_sh]
    drop_ta = [x for x in full_ta if x not in box_ta]
    dropped_status = {s['name']: s['status'] for s in rec['shuyukh_full'] + rec['talamid_full']}
    for x in drop_sh + drop_ta:
        assert dropped_status[x] == 'thabit', (n, 'non-thabit dropped:', x, dropped_status[x])
    q = [a for a in rec['alerts'] if a['name'] == 'القائمتان']
    assert q, (n, 'no القائمتان alert')
    qnote = q[0]['note']
    # counts are numeric in the standard form; a 0/1 list may be worded
    # («لم يذكر له شيخا»، «تلميذا واحدا») - verified by hand for 6044
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, 'counts missing in القائمتان alert')
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, 'dropped name not documented:', x)
    # trimmed record: drop the _full keys
    trec = copy.deepcopy(rec)
    del trec['shuyukh_full'], trec['talamid_full']
    trimmed.append(trec)
    # full archive: same keys, but shuyukh/talamid hold the COMPLETE lists
    frec = copy.deepcopy(rec)
    frec['shuyukh'] = frec.pop('shuyukh_full')
    frec['talamid'] = frec.pop('talamid_full')
    full.append(frec)
    print(f"{n} entry {entry} TK {tk} IW {iw} Sh {sh} +{off} :: {rec['name']} | sh {len(box_sh)}/{len(full_sh)} ta {len(box_ta)}/{len(full_ta)} dropped {len(drop_sh)+len(drop_ta)} | alerts {len(rec['alerts'])}")

assert [r['n'] for r in trimmed] == list(range(6036, 6052))
json.dump(trimmed, open(f'{root}/data/batch373.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch373_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# counts for the audit log (coordinator's own reading)
def jarh_kind(r):
    return 'غير مذكور' if r['jarh'].strip() == 'غير مذكور' else 'مذكور'
jk = [jarh_kind(r) for r in trimmed]
print('jarh: مذكور', jk.count('مذكور'), '| غير مذكور', jk.count('غير مذكور'))
print('  مذكور:', [r['n'] for r in trimmed if jarh_kind(r) == 'مذكور'])
print('  غير مذكور:', [r['n'] for r in trimmed if jarh_kind(r) == 'غير مذكور'])
tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE373 OK')

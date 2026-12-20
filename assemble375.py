#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 375 from D-seed (5620-5624), A (5625-5632),
B-first-3 (5633-5635).
Composition (live-verified): entries 5620-5635 swept (16 entries):
16 new 6068-6083 + 0 covered + 0 deferred by name
+ 4 new breaks inside the range: #359 IW 6085 / TK 4961 [تمييز]
«كثير بن أبي كثير التيمي، أبو النضر الكوفي» (numbered tamyiz tarjama with
NO Taqrib entry — Shamela 386 / Taqrib note at 5629 merges him into 5628;
per the break-#358/#345 precedent it consumes TK 4961 and shifts the TK
offset to -668 from entry 5630); #360 IW 6090 «كثير بن وليد» (wahm page:
«وهو وهم فاحش، إنما هو كثير بن فائد»); #361 IW 6092 «كثير الأعرج، هو ابن
قليب، تقدم» (referral); #362 IW 6093 «كثير، أبو الهيثم. يأتي في الكنى»
(referral). Break #363 (IW 6096 «كردوس بن أبي عبد الله الواسطي، تقدم»)
falls between entries 5636/5637, i.e. in batch-376 seed range — identified,
to be recorded in 376.
Offsets: TK = entry - 669 for 5620-5629, - 668 from 5630 (after break #359);
IW = TK + 1124 for 5620-5633, + 1125 for 5634 (after break #360), + 1127
for 5635 (after breaks #361, #362). Shamela 386 (5620-5633), 387 (5634-5635).
B's remaining drafts (5636, 5637, 5639, 5640; 5638 covered <- 638 batch 40,
verified directly in batch40.json) and C's range (5641-5648) are batch-376
seed material, kept in tmp/375/B/ and tmp/375/C/ untouched.
Fix applied here (coordinator): 6076 chain starts with the narrator himself
(no shuyukh at all — «رأى سعدا وعليا» is seeing, not narrating), so hi 1->0.
"""
import json, re, copy, sys

root = '/home/hatch/workspace/rijal_isnad'
Dseed = json.load(open(f'{root}/tmp/374/D/draft.json', encoding='utf-8'))
A = json.load(open(f'{root}/tmp/375/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/375/B/draft.json', encoding='utf-8'))
assert len(Dseed) == 5 and len(A) == 8 and len(B) == 7, (len(Dseed), len(A), len(B))

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5620: (6068, 4951, 6075, 386, 1124),
    5621: (6069, 4952, 6076, 386, 1124),
    5622: (6070, 4953, 6077, 386, 1124),
    5623: (6071, 4954, 6078, 386, 1124),
    5624: (6072, 4955, 6079, 386, 1124),
    5625: (6073, 4956, 6080, 386, 1124),
    5626: (6074, 4957, 6081, 386, 1124),
    5627: (6075, 4958, 6082, 386, 1124),
    5628: (6076, 4959, 6083, 386, 1124),
    5629: (6077, 4960, 6084, 386, 1124),
    5630: (6078, 4962, 6086, 386, 1124),
    5631: (6079, 4963, 6087, 386, 1124),
    5632: (6080, 4964, 6088, 386, 1124),
    5633: (6081, 4965, 6089, 386, 1124),
    5634: (6082, 4966, 6091, 387, 1125),
    5635: (6083, 4967, 6094, 387, 1127),
}
ORDER = [5620, 5621, 5622, 5623, 5624, 5625, 5626, 5627, 5628, 5629,
         5630, 5631, 5632, 5633, 5634, 5635]
seq = Dseed + A + B[:3]
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    # 6076: chain starts with the narrator himself (no shuyukh); hi must be 0
    if n == 6076:
        assert rec['chain'] == ['كثير بن أبي كثير', 'مسعود بن سعد الجعفي الكوفي'], rec['chain']
        assert rec['hi'] == 1 and len(rec['shuyukh']) == 0
        rec['hi'] = 0
    if rec['tabaqa'] in ('الأولى', 'الطبقة الأولى ـ الصحابة'):
        rec['tabaqa'] = 'الطبقة الأولى، الصحابة'
    rec['n'] = n
    assert rec['gauge'] == 0
    assert len(rec['shuyukh']) <= 6 and len(rec['talamid']) <= 6, (n, len(rec['shuyukh']), len(rec['talamid']))
    assert 'shuyukh_full' in rec and 'talamid_full' in rec
    num = rec['alerts'][0]
    assert num['name'] == 'ترقيم تراجم المزي والتقريب', (n, num['name'])
    note = num['note']
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, 'numbering alert missing', tok, note)
    assert 'يساوي' in note or 'تساوي' in note, (n, note)
    assert rec['chain'][rec['hi']] == rec['name'], n
    assert rec['chain'][0] in [s['name'] for s in rec['shuyukh']] or len(rec['shuyukh']) == 0, (n, 'chain head not in shuyukh box', rec['chain'])
    assert rec['chain'][-1] in [t['name'] for t in rec['talamid']] or len(rec['talamid']) == 0, (n, 'chain tail not in talamid box', rec['chain'])
    for s in rec['shuyukh'] + rec['talamid']:
        assert s['status'] in ('thabit', 'mukhtalaf', 'mursal'), (n, s)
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
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, 'counts missing in القائمتان alert')
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, 'dropped name not documented:', x)
    trec = copy.deepcopy(rec)
    del trec['shuyukh_full'], trec['talamid_full']
    trimmed.append(trec)
    frec = copy.deepcopy(rec)
    frec['shuyukh'] = frec.pop('shuyukh_full')
    frec['talamid'] = frec.pop('talamid_full')
    full.append(frec)
    print(f"{n} entry {entry} TK {tk} IW {iw} Sh {sh} +{off} :: {rec['name']} | sh {len(box_sh)}/{len(full_sh)} ta {len(box_ta)}/{len(full_ta)} dropped {len(drop_sh)+len(drop_ta)} | alerts {len(rec['alerts'])}")

assert [r['n'] for r in trimmed] == list(range(6068, 6084))
json.dump(trimmed, open(f'{root}/data/batch375.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch375_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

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
print('ASSEMBLE375 OK')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 377 from assembler drafts A (entries 5658-5663) +
B (5664-5669) + C (5671-5674; 5675 is the first new of batch 378).
Composition (live-verified by the coordinator 2026-12-06):
sweep entries 5658-5674 (17 entries): 16 new 6100-6115 + 1 covered
(5670 كهمس بن الحسن التميمي <- 917 batch 57, verified directly in
batch57.json by the coordinator: same person, ثقة, الطبقة الخامسة)
+ 0 deferred by name + 0 new breaks in range.
Offsets: TK = entry - 669, IW = TK + 1128 throughout (no shift inside
the range). Shamela 388 (5658-5671), 389 (5672-5674).
Boundary (for batch 378, from assembler D, live-verified heads):
entry 5675 كيسان بن جرير (TK 5006, IW 6134, Shamela 389) is the first
new of 378 <- 6116; break #364 IW 6135 / TK 5007 [تمييز] كيسان بن عبد
الله بن طارق (numbered tamyiz tarjama, no Taqrib entry — 5675's entry
distinguishes itself from him); break #365 IW 6139 wahm «لجلاج مولى
عمر بن عبد العزيز ... وهو وهم فاحش، إنما هو الجلاح أبو كثير» (no TK
number); so from 5676 TK = entry - 668 and from 5679 IW = TK + 1129.
Next break 366; next deferral #199; active deferrals 196.
Coordinator notes: the two «كلاب بن علي» records (6114 الحنفي /
6115 العامري الجعفري) share a normalized name BY DESIGN — distinct
Taqrib entries 5673/5674, differing full fields, independent numbered
TK tarjamas 5004/5005 (live IW 6132/6133); tamyiz precedent (batch
256) — see ALLOWED_DUPES in verify377.py. D's 6 records (5676-5681)
are kept as the 378 seed in tmp/377/D/draft.json, NOT assembled here.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/377/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/377/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/377/C/draft.json', encoding='utf-8'))
assert len(A) == 6 and len(B) == 6 and len(C) == 5, (len(A), len(B), len(C))
assert [r['entry'] for r in A] == list(range(5658, 5664))
assert [r['entry'] for r in B] == list(range(5664, 5670))
assert [r['entry'] for r in C] == list(range(5671, 5676))

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5658: (6100, 4989, 6117, 388, 1128),
    5659: (6101, 4990, 6118, 388, 1128),
    5660: (6102, 4991, 6119, 388, 1128),
    5661: (6103, 4992, 6120, 388, 1128),
    5662: (6104, 4993, 6121, 388, 1128),
    5663: (6105, 4994, 6122, 388, 1128),
    5664: (6106, 4995, 6123, 388, 1128),
    5665: (6107, 4996, 6124, 388, 1128),
    5666: (6108, 4997, 6125, 388, 1128),
    5667: (6109, 4998, 6126, 388, 1128),
    5668: (6110, 4999, 6127, 388, 1128),
    5669: (6111, 5000, 6128, 388, 1128),
    5671: (6112, 5002, 6130, 388, 1128),
    5672: (6113, 5003, 6131, 389, 1128),
    5673: (6114, 5004, 6132, 389, 1128),
    5674: (6115, 5005, 6133, 389, 1128),
}
ORDER = [5658, 5659, 5660, 5661, 5662, 5663, 5664, 5665, 5666, 5667,
         5668, 5669, 5671, 5672, 5673, 5674]
seq = A + B + C[:4]
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    assert rec['entry'] == entry, (entry, rec['entry'])
    rec['n'] = n
    del rec['entry']
    if rec['tabaqa'] in ('الأولى', 'الطبقة الأولى ـ الصحابة'):
        rec['tabaqa'] = 'الطبقة الأولى، الصحابة'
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
    # boxes must follow al-Mizzi's tarjama order (the full-list order)
    for kind, fl, bx in (('shuyukh', full_sh, box_sh), ('talamid', full_ta, box_ta)):
        idx = [fl.index(b) for b in bx]
        assert idx == sorted(idx), (n, kind, 'box order violates al-Mizzi order')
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

assert [r['n'] for r in trimmed] == list(range(6100, 6116))
json.dump(trimmed, open(f'{root}/data/batch377.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch377_full.json', 'w', encoding='utf-8'),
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
print('ASSEMBLE377 OK')

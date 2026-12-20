#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 386 from assembler drafts A (5845, 5846, 5847, 5849, 5850, 5851, 5852, 5853) + B (5854, 5855, 5856, 5857, 5858, 5859, 5860, 5861).
Composition (live survey tmp/386/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5844-5861 (18 entries): 16 new 6244-6259 + 2 covered
(5844 <- 1378 batch 86 — audit 86 line 71 ties Taqrib entry 5844;
5848 <- 1264 batch 78 — audit 78 line 132 ties Taqrib entry 5848)
+ 0 deferred by name + 4 breaks #378-#381 (#378 IW 6322 إحالة أبي الرحال بلا TK;
#379 IW 6323/TK 5182 الجهني ترجمة مرقمة بلا مدخل تقريب، على سابقة #369/#370؛
#380 IW 6327/TK 5186 عن الأنصاري ترجمة مرقمة بلا مدخل تقريب، على سابقة #369/#370؛
#381 IW 6333 إحالة أبي خداش بلا TK). No vacant number in 386 (6244-6259 sequential).
TK = entry - 668 (5844-5849), - 667 (5850-5852, after break #379 consumed TK 5182),
- 666 (5853-5861, after break #380 consumed TK 5186); IW = TK + 1140 (5844-5849),
+ 1141 (5850-5857, after break #378), + 1142 (5858-5861, after break #381);
Shamela 402 (5844-5858), 403 (5859-5861). Next break 382; next deferral #199;
active deferrals 196. Boundary (for batch 387): entry 5862 محمد بن خليفة بن صدقة
الديرعاقولي (تمييز، TK 5196, IW 6338; Shamela 403; body live in tmp/386/bodies_6321_6344.json).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/386/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/386/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5845, 5846, 5847, 5849, 5850, 5851, 5852, 5853]
assert [r['entry'] for r in B] == [5854, 5855, 5856, 5857, 5858, 5859, 5860, 5861]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5844<-1378,
# 5848<-1264) take no new number; breaks #378-#381 take no number.
MAP = {
    5845: (6244, 5177, 6317, 402, 1140),
    5846: (6245, 5178, 6318, 402, 1140),
    5847: (6246, 5179, 6319, 402, 1140),
    5849: (6247, 5181, 6321, 402, 1140),
    5850: (6248, 5183, 6324, 402, 1141),
    5851: (6249, 5184, 6325, 402, 1141),
    5852: (6250, 5185, 6326, 402, 1141),
    5853: (6251, 5187, 6328, 402, 1141),
    5854: (6252, 5188, 6329, 402, 1141),
    5855: (6253, 5189, 6330, 402, 1141),
    5856: (6254, 5190, 6331, 402, 1141),
    5857: (6255, 5191, 6332, 402, 1141),
    5858: (6256, 5192, 6334, 402, 1142),
    5859: (6257, 5193, 6335, 403, 1142),
    5860: (6258, 5194, 6336, 403, 1142),
    5861: (6259, 5195, 6337, 403, 1142),
}
ORDER = [5845, 5846, 5847, 5849, 5850, 5851, 5852, 5853,
         5854, 5855, 5856, 5857, 5858, 5859, 5860, 5861]
seq = A + B
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    assert rec['entry'] == entry, (entry, rec['entry'])
    assert rec['n'] == n, (entry, rec['n'], n)
    del rec['entry']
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
    # chain neighbours must be in the boxes; for a Sahabi's long isnad
    # chain (6212, precedent 1738) the head is 'رسول الله' while the box
    # says 'النبي محمد', and the tail is not a direct talmid — so check
    # the neighbours of hi, not the ends.
    _sh = [s['name'] for s in rec['shuyukh']]
    _ta = [t['name'] for t in rec['talamid']]
    if rec['hi'] > 0:
        assert rec['chain'][rec['hi'] - 1] in _sh or (
            rec['chain'][rec['hi'] - 1] == 'رسول الله' and 'النبي محمد' in _sh), (n, 'chain head not in shuyukh box', rec['chain'])
    if rec['hi'] < len(rec['chain']) - 1:
        assert rec['chain'][rec['hi'] + 1] in _ta, (n, 'chain next not in talamid box', rec['chain'])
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

assert [r['n'] for r in trimmed] == list(range(6244, 6260))
json.dump(trimmed, open(f'{root}/data/batch386.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch386_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE386 OK')

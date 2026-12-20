#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 387 from assembler drafts A (5862, 5863, 5864, 5865, 5866, 5867, 5868, 5869) + B (5870, 5871, 5872, 5873, 5874, 5877, 5878, 5879).
Composition (live survey tmp/387/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5862-5879 (18 entries): 16 new 6260-6275 + 2 covered
(5875 <- 1036 batch 64 — audit 64 line 88 ties Taqrib entry 5875;
5876 <- 183 batch 12) + 0 deferred by name + 2 breaks #382-#383 (#382 IW 6346 إحالة أبي داود الأنباري بلا TK;
#383 IW 6355/TK 5211 محمد بن ربيعة/بشير بن ربيعة ترجمة مرقمة بلا مدخل تقريب، على سابقة #369/#370).
No vacant number in 387 (6260-6275 sequential).
TK = entry - 666 (5862-5872), - 667 (5873-5877, after entries 5872+5873 shared TK 5206),
- 666 (5878-5879, after break #383 consumed TK 5211); IW = TK + 1142 (5862-5869),
+ 1143 (5870-5872, after break #382), + 1144 (5873-5879); Shamela 403 (5862-5875),
404 (5876-5879). Next break 384; next deferral #199; active deferrals 196.
Boundary (for batch 388): entry 5880 محمد بن ركانة (new, TK 5214, IW 6358) +
5881 محمد بن رمح (covered <- 1481) + break #384 (IW 6360 إحالة الرومي).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/387/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/387/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5862, 5863, 5864, 5865, 5866, 5867, 5868, 5869]
assert [r['entry'] for r in B] == [5870, 5871, 5872, 5873, 5874, 5877, 5878, 5879]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5875<-1036,
# 5876<-183) take no new number; breaks #382-#383 take no number.
MAP = {
    5862: (6260, 5196, 6338, 403, 1142),
    5863: (6261, 5197, 6339, 403, 1142),
    5864: (6262, 5198, 6340, 403, 1142),
    5865: (6263, 5199, 6341, 403, 1142),
    5866: (6264, 5200, 6342, 403, 1142),
    5867: (6265, 5201, 6343, 403, 1142),
    5868: (6266, 5202, 6344, 403, 1142),
    5869: (6267, 5203, 6345, 403, 1142),
    5870: (6268, 5204, 6347, 403, 1143),
    5871: (6269, 5205, 6348, 403, 1143),
    5872: (6270, 5206, 6349, 403, 1143),
    5873: (6271, 5206, 6350, 403, 1144),
    5874: (6272, 5207, 6351, 403, 1144),
    5877: (6273, 5210, 6354, 404, 1144),
    5878: (6274, 5212, 6356, 404, 1144),
    5879: (6275, 5213, 6357, 404, 1144),
}
ORDER = [5862, 5863, 5864, 5865, 5866, 5867, 5868, 5869,
         5870, 5871, 5872, 5873, 5874, 5877, 5878, 5879]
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

assert [r['n'] for r in trimmed] == list(range(6260, 6276))
json.dump(trimmed, open(f'{root}/data/batch387.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch387_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE387 OK')

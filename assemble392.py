#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 392 from assembler drafts A (5964, 5967, 5968, 5969, 5970, 5971, 5972, 5973) + B (5974, 5975, 5976, 5977, 5978, 5979, 5980, 5983).
Composition (live survey tmp/392/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5964-5983 (20 entries): 16 new 6340-6355 + 3 covered
(5965 <- 1394 batch 87 — audit 87 line 11; 5966 <- 217 batch 14; 5982 <- 1033
batch 64 — audit 64 line 67) + 1 deferred by name #201 (5981 محمد بن طلحة
بن يحيى التيمي — «لا يعرف حاله من السابعة تمييز»، بلا ترجمة في التهذيب وبلا
صفحة IW) + 2 breaks #396-#397 (#396 IW 6454 محمد بن صدران — إحالة بلا TK،
الشخص 6131؛ #397 IW 6458 محمد بن أبي صفوان — إحالة بلا TK، الشخص يأتي).
No vacant number in 392 (6340-6355 sequential). 391's boundary note was
confirmed exactly by the 392 survey (5964 new TK 5296/IW 6451; 5965<-1394;
5966<-217; 5967 new TK 5299/IW 6455) — no correction.
TK = entry - 668 (5964-5980), - 669 (5983, after entry 5981 consumed no TK
number); IW = TK + 1155 (5964), + 1156 (5967-5969, after break #396),
+ 1157 (5970-5983, after break #397); Shamela 410 (5964-5972), 411 (5973-5983).
Next break 398; next deferral #202; active deferrals 199. Boundary for batch
393: 5984 new (TK 5315/IW 6472 محمد بن عاصم بن جعفر المعافري)، 5985-5987
deferral candidates #202-#204 (محمد بن عاصم الرازي / الثقفي / الفقيه — بلا TK
وبلا IW)، 5988 new (TK 5316/IW 6473 محمد بن عامر الأنطاكي).
Note: 6342 and 6346 are Sahaba (محمد بن صفوان الأنصاري / محمد بن صيفي) —
no shuyukh list; chain head is رسول الله and the chain-head assert allows it.
6355 has the batch's only non-thabit box relation (جبير بن مطعم mursal).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/392/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/392/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5964, 5967, 5968, 5969, 5970, 5971, 5972, 5973]
assert [r['entry'] for r in B] == [5974, 5975, 5976, 5977, 5978, 5979, 5980, 5983]

MAP = {
    5964: (6340, 5296, 6451, 410, 1155),
    5967: (6341, 5299, 6455, 410, 1156),
    5968: (6342, 5300, 6456, 410, 1156),
    5969: (6343, 5301, 6457, 410, 1156),
    5970: (6344, 5302, 6459, 410, 1157),
    5971: (6345, 5303, 6460, 410, 1157),
    5972: (6346, 5304, 6461, 410, 1157),
    5973: (6347, 5305, 6462, 411, 1157),
    5974: (6348, 5306, 6463, 411, 1157),
    5975: (6349, 5307, 6464, 411, 1157),
    5976: (6350, 5308, 6465, 411, 1157),
    5977: (6351, 5309, 6466, 411, 1157),
    5978: (6352, 5310, 6467, 411, 1157),
    5979: (6353, 5311, 6468, 411, 1157),
    5980: (6354, 5312, 6469, 411, 1157),
    5983: (6355, 5314, 6471, 411, 1157),
}
ORDER = [5964, 5967, 5968, 5969, 5970, 5971, 5972, 5973,
         5974, 5975, 5976, 5977, 5978, 5979, 5980, 5983]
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
    _sh = [s['name'] for s in rec['shuyukh']]
    _ta = [t['name'] for t in rec['talamid']]
    if rec['hi'] > 0:
        prev = rec['chain'][rec['hi'] - 1]
        # Sahabi: chain head is رسول الله and there is no shuyukh list
        assert prev in _sh or (prev == 'رسول الله' and not _sh), (n, 'chain head not in shuyukh box', rec['chain'])
    if rec['hi'] < len(rec['chain']) - 1:
        assert rec['chain'][rec['hi'] + 1] in _ta, (n, 'chain next not in talamid box', rec['chain'])
    for s in rec['shuyukh'] + rec['talamid']:
        assert s['status'] in ('thabit', 'mukhtalaf', 'mursal'), (n, s)
    full_sh = [s['name'] for s in rec['shuyukh_full']]
    full_ta = [t['name'] for t in rec['talamid_full']]
    box_sh = [s['name'] for s in rec['shuyukh']]
    box_ta = [t['name'] for t in rec['talamid']]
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

assert [r['n'] for r in trimmed] == list(range(6340, 6356))
json.dump(trimmed, open(f'{root}/data/batch392.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch392_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE392 OK')

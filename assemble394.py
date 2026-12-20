#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 394 from assembler drafts A (6005, 6006, 6007, 6008, 6009, 6011, 6012, 6013) + B (6015, 6018, 6019, 6020, 6021, 6022, 6023, 6024).
Composition (live survey tmp/394/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6005-6024 (20 entries): 16 new 6372-6387 + 2 covered
(6010 <- 896 batch 55 — audit 55 line 89; 6017 <- 1260 batch 78 — audit 78
line 104) + 2 deferred by name #205-#206 (6014 محمد بن عبد الله بن خالد
الخراساني أبو لقمان — مقبول، الثانية عشرة، ق، NOT a tamyiz, no TK between
5341 and 5342, no IW between 6502 and 6503; 6016 محمد بن عبد الله بن أبي
رافع مولى علي — مجهول الحال، السادسة، تمييز، no TK between 5342 and 5343,
no IW between 6503 and 6504) + 2 breaks #401-#402 (#401 IW 6497 وهم محمد بن
عبد الله بن حرب الأسدي — صوابه درهم بدل حرب وسيأتي؛ #402 IW 6511 إحالة محمد
بن عبد الله بن أبي صعصعة — هو محمد بن عبد الله بن عبد الرحمن بن أبي صعصعة
يأتي).
No vacant number in 394 (6372-6387 sequential). 393's boundary note was
confirmed exactly by the 394 survey (6005 new TK 5333/IW 6493؛ 6006 new TK
5334/IW 6494 صحابي صغير؛ 6007 new TK 5335/IW 6495؛ 6016 deferral candidate
#206؛ break candidate #401 IW 6497 وهم حرب) — no correction.
TK = entry - 672 (6005-6013), - 673 (6015, after deferral 6014), - 674
(6017-6024, after deferral 6016); IW = TK + 1160 (6005-6008), + 1161
(6009-6023, after break #401), + 1162 (6024, after break #402); Shamela 413
(6005-6018), 414 (6019-6024).
Next break 403; next deferral #207; active deferrals 204. Boundary for batch
395: 6025 covered <- 6361 (al-Mizzi himself: وهو الأشبه in TK 5351 and TK
5322; Taqrib: صوابه محمد بن عباد بن عبد الله وهو ابن الزبير المتقدم), 6026
new (TK 5352/IW 6514 محمد بن عبد الله بن عباس الهاشمي), 6027 covered <- 1255,
6028 covered <- 1612, 6029 new (TK 5355/IW 6517 محمد بن عبد الله بن عبد الحكم
البالسي — تمييز WITH a numbered TK tarjama), 6030 new (TK 5356/IW 6518),
6031 new (TK 5357/IW 6519 — رمز بخ وحده), 6032 covered <- 1637, break
candidate #403 IW 6521 وهم محمد بن عبد الله بن عبد العظيم, 6033 new (TK
5359/IW 6522), 6034 new (TK 5360/IW 6523), 6035 new (TK 5361/IW 6524), 6036
covered <- 1474.
Note: 6373 (6006) is a Sahabi (صحابي صغير) — chain head رسول الله.
6018 is a DIFFERENT man from 1260 (1260 is 6017 ابن عمر بن درهم).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/394/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/394/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [6005, 6006, 6007, 6008, 6009, 6011, 6012, 6013]
assert [r['entry'] for r in B] == [6015, 6018, 6019, 6020, 6021, 6022, 6023, 6024]

MAP = {
    6005: (6372, 5333, 6493, 413, 1160),
    6006: (6373, 5334, 6494, 413, 1160),
    6007: (6374, 5335, 6495, 413, 1160),
    6008: (6375, 5336, 6496, 413, 1160),
    6009: (6376, 5337, 6498, 413, 1161),
    6011: (6377, 5339, 6500, 413, 1161),
    6012: (6378, 5340, 6501, 413, 1161),
    6013: (6379, 5341, 6502, 413, 1161),
    6015: (6380, 5342, 6503, 413, 1161),
    6018: (6381, 5344, 6505, 413, 1161),
    6019: (6382, 5345, 6506, 414, 1161),
    6020: (6383, 5346, 6507, 414, 1161),
    6021: (6384, 5347, 6508, 414, 1161),
    6022: (6385, 5348, 6509, 414, 1161),
    6023: (6386, 5349, 6510, 414, 1161),
    6024: (6387, 5350, 6512, 414, 1162),
}
ORDER = [6005, 6006, 6007, 6008, 6009, 6011, 6012, 6013,
         6015, 6018, 6019, 6020, 6021, 6022, 6023, 6024]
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

assert [r['n'] for r in trimmed] == list(range(6372, 6388))
json.dump(trimmed, open(f'{root}/data/batch394.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch394_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE394 OK')

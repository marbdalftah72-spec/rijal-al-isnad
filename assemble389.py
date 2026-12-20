#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 389 from assembler drafts A (5902, 5905, 5906, 5907, 5909, 5910, 5911, 5913) + B (5914, 5915, 5916, 5917, 5918, 5919, 5920, 5921).
Composition (live survey tmp/389/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5901-5922 (22 entries): 16 new 6292-6307 + 5 covered
(5901 <- 899 batch 56 — audit 56 line 24; 5903 <- 1390 batch 86 — audit 86
line 120 ties it to entry 5903; 5904 <- 603 batch 38 — audit 38 line 37 ties
it to entry 5904; 5912 <- 1590 batch 99 — audit 99 line 22; 5922 <- 1147
batch 71 — audit 71 line 103) + 1 skipped with no number (5908 محمد بن سعيد
بن حسان الحمصي — تمييز, no book code, no TK tarjama) + 0 deferred by name +
4 breaks #386-#389 (#386 IW 6383 محمد بن أبي السري هو ابن المتوكل إحالة بلا
TK, person written as 1446 in batch 90, Taqrib entry 6263 covered <- 1446
when reached; #387 IW 6384/TK 5236 محمد بن سعد بن زرارة — numbered TK
tarjama with NO Taqrib entry; #388 IW 6399 محمد بن سعيد في ترجمة عمر بن
سعيد إحالة بلا TK; #389 IW 6401 محمد بن سفيان عن الأعمش [وهم] بلا TK —
Taqrib says the correct reading is محمد عن سفيان = محمد بن كثير العبدي
1320, while the IW 6401 body says محمد بن عبد الوهاب القناد; conflict
recorded, not resolved).
CORRECTION to batch 388's boundary note (survey 389, live-verified):
388's resume note said 5903 new (TK 5236/IW 6384) and 5904 covered <- 1390.
WRONG: 5903 is ابن منيع كاتب الواقدي (covered <- 1390), 5904 is ابن أبي
وقاص (covered <- 603), and ابن زرارة is break #387. The delivered 388
data itself is sound; only the forward-looking boundary note was wrong.
No vacant number in 389 (6292-6307 sequential).
TK = entry - 667 (5901-5902), - 666 (5903-5908, after ibn Zurara consumed
TK 5236 with no Taqrib entry), - 667 (5909-5922, after entry 5908 consumed
no TK number); IW = TK + 1147 (5901-5902), + 1148 (5903-5917, after breaks
#386-#387), + 1149 (5918, after break #388), + 1150 (5919-5922, after break
#389); Shamela 405 (5901-5902), 406 (5903-5917), 407 (5918-5922). Next break
390 (already recorded: IW 6406 محمد بن سلمة المدني/العدني [وهم], boundary
for 390); next break for 390 is #391; next deferral #199; active deferrals
196. Boundary for batch 390: 5923 new (TK 5256/IW 6407), 5924 محمد بن سليم
المكي — no TK tarjama, Taqrib says «وأهمله المزي» (flagged for 390 to
decide), 5925 new (TK 5257/IW 6408).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/389/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/389/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5902, 5905, 5906, 5907, 5909, 5910, 5911, 5913]
assert [r['entry'] for r in B] == [5914, 5915, 5916, 5917, 5918, 5919, 5920, 5921]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5901<-899,
# 5903<-1390, 5904<-603, 5912<-1590, 5922<-1147) take no new number;
# breaks #386-#389 take no number; 5908 skipped with no number.
MAP = {
    5902: (6292, 5235, 6382, 405, 1147),
    5905: (6293, 5239, 6387, 406, 1148),
    5906: (6294, 5240, 6388, 406, 1148),
    5907: (6295, 5241, 6389, 406, 1148),
    5909: (6296, 5242, 6390, 406, 1148),
    5910: (6297, 5243, 6391, 406, 1148),
    5911: (6298, 5244, 6392, 406, 1148),
    5913: (6299, 5246, 6394, 406, 1148),
    5914: (6300, 5247, 6395, 406, 1148),
    5915: (6301, 5248, 6396, 406, 1148),
    5916: (6302, 5249, 6397, 406, 1148),
    5917: (6303, 5250, 6398, 406, 1148),
    5918: (6304, 5251, 6400, 407, 1149),
    5919: (6305, 5252, 6402, 407, 1150),
    5920: (6306, 5253, 6403, 407, 1150),
    5921: (6307, 5254, 6404, 407, 1150),
}
ORDER = [5902, 5905, 5906, 5907, 5909, 5910, 5911, 5913,
         5914, 5915, 5916, 5917, 5918, 5919, 5920, 5921]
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

assert [r['n'] for r in trimmed] == list(range(6292, 6308))
json.dump(trimmed, open(f'{root}/data/batch389.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch389_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE389 OK')

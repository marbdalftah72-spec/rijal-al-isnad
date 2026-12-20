#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 390 from assembler drafts A (5923, 5926, 5927, 5928, 5929, 5930, 5931, 5932) + B (5933, 5934, 5936, 5937, 5938, 5939, 5940, 5941).
Composition (live survey tmp/390/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5923-5941 (19 entries): 16 new 6308-6323 + 2 covered
(5925 <- 1482 batch 92 — audit 92 line 28 ties it to entry 5925; 5935 <- 1321
batch 82 — audit 82 line 62) + 1 deferred by name #199 (5924 محمد بن سليم
المكي أبو عثمان — ثقة، السادسة، خت، بلا ترجمة في التهذيب، «وأهمله المزي»)
+ 2 breaks #391-#392 (#391 IW 6418 محمد بن أبي سمينة إحالة بلا TK, person
ابن إسماعيل written as 1409 in batch 88, ابن يحيى entry still to come;
#392 TK 5271/IW 6423 محمد بن أبي سهل عن مكحول — numbered TK tarjama with
NO Taqrib entry; Taqrib says he is ابن سعيد المصلوب (6295) «على الصحيح»,
the IW 6423 body says «وقال غيره: هو محمد بن سعيد الشامي»; conflict
recorded, not resolved).
CORRECTIONS to batch 389's boundary note (survey 390, live-verified):
389's resume note said 5925 new (TK 5257/IW 6408) and 5935 new — WRONG:
both are COVERED (5925 <- 1482, 5935 <- 1321). The delivered 389 data
itself is sound; only the forward-looking boundary note was wrong.
No vacant number in 390 (6308-6323 sequential).
TK = entry - 667 (5923), - 668 (5925-5938, after entry 5924 consumed no TK
number), - 667 (5939-5941, after break #392 consumed TK 5271 with no Taqrib
entry); IW = TK + 1151 (5923-5934), + 1152 (5935-5941, after break #391);
Shamela 407 (5923-5930), 408 (5931-5941). Next break 393; next deferral
#200; active deferrals 197. Boundary for batch 391: 5942 new (TK 5275/IW
6427), 5943 new (TK 5276/IW 6428), 5944 new (TK 5277/IW 6429), 5945 new
(TK 5278/IW 6430), 5946 new (TK 5279/IW 6431).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/390/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/390/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5923, 5926, 5927, 5928, 5929, 5930, 5931, 5932]
assert [r['entry'] for r in B] == [5933, 5934, 5936, 5937, 5938, 5939, 5940, 5941]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5925<-1482,
# 5935<-1321) take no new number; breaks #391-#392 take no number; 5924
# deferred by name #199 takes no number.
MAP = {
    5923: (6308, 5256, 6407, 407, 1151),
    5926: (6309, 5258, 6409, 407, 1151),
    5927: (6310, 5259, 6410, 407, 1151),
    5928: (6311, 5260, 6411, 407, 1151),
    5929: (6312, 5261, 6412, 407, 1151),
    5930: (6313, 5262, 6413, 407, 1151),
    5931: (6314, 5263, 6414, 408, 1151),
    5932: (6315, 5264, 6415, 408, 1151),
    5933: (6316, 5265, 6416, 408, 1151),
    5934: (6317, 5266, 6417, 408, 1151),
    5936: (6318, 5268, 6420, 408, 1152),
    5937: (6319, 5269, 6421, 408, 1152),
    5938: (6320, 5270, 6422, 408, 1152),
    5939: (6321, 5272, 6424, 408, 1152),
    5940: (6322, 5273, 6425, 408, 1152),
    5941: (6323, 5274, 6426, 408, 1152),
}
ORDER = [5923, 5926, 5927, 5928, 5929, 5930, 5931, 5932,
         5933, 5934, 5936, 5937, 5938, 5939, 5940, 5941]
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

assert [r['n'] for r in trimmed] == list(range(6308, 6324))
json.dump(trimmed, open(f'{root}/data/batch390.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch390_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE390 OK')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 393 from assembler drafts A (5984, 5988, 5990, 5991, 5993, 5994, 5995, 5996) + B (5997, 5998, 5999, 6000, 6001, 6002, 6003, 6004).
Composition (live survey tmp/393/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5984-6004 (21 entries): 16 new 6356-6371 + 2 covered
(5989 <- 1420 batch 88 — audit 88 lines 82-84; 5992 <- 714 batch 44 —
audit 44 line 100) + 3 deferred by name #202-#204 (5985 محمد بن عاصم
الرازي؛ 5986 محمد بن عاصم الثقفي الأصبهاني؛ 5987 محمد بن عاصم الأصبهاني
الفقيه — تمييزات بلا ترجمة في التهذيب وبلا صفحة IW) + 3 breaks #398-#400
(#398 IW 6480 محمد بن عباد بن معاذ — إحالة بلا TK، الشخص يأتي؛ #399 IW 6483
محمد بن أبي عباد — إحالة بلا TK، الشخص يأتي؛ #400 IW 6487 محمد بن عبد الله
بن أبي الأسود — وهم بلا TK، على سابقة #389/#390).
No vacant number in 393 (6356-6371 sequential). 392's boundary note was
confirmed exactly by the 393 survey (5984 new TK 5315/IW 6472؛ 5985-5987
deferral candidates #202-#204؛ 5988 new TK 5316/IW 6473) — no correction.
TK = entry - 669 (5984), - 672 (5988-6004, after entries 5985-5987 consumed
no TK number); IW = TK + 1157 (5984-5994), + 1158 (5995-5996, after break
#398), + 1159 (5997-5999, after break #399), + 1160 (6000-6004, after break
#400); Shamela 411 (5984-5988), 412 (5989-6003), 413 (6004).
Next break 401; next deferral #205; active deferrals 202. Boundary for batch
394: 6005 new (TK 5333/IW 6493 محمد بن عبد الله بن مهل الصنعاني)، 6006 new
(TK 5334/IW 6494 محمد بن عبد الله بن جحش الأسدي صحابي صغير)، 6007 new
(TK 5335/IW 6495 محمد بن عبد الله بن أبي جعفر الرازي)؛ 6016 deferral
candidate (تمييز بلا TK وبلا IW)؛ break candidate #401 IW 6497 وهم حرب.
Note: no Sahaba in this batch (6006 is a Sahabi but belongs to batch 394).
6371 is a tamyiz WITH a numbered TK tarjama (TK 5332/IW 6492) — written,
unlike the unnumbered tamyiz deferrals 5985-5987.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/393/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/393/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5984, 5988, 5990, 5991, 5993, 5994, 5995, 5996]
assert [r['entry'] for r in B] == [5997, 5998, 5999, 6000, 6001, 6002, 6003, 6004]

MAP = {
    5984: (6356, 5315, 6472, 411, 1157),
    5988: (6357, 5316, 6473, 411, 1157),
    5990: (6358, 5318, 6475, 412, 1157),
    5991: (6359, 5319, 6476, 412, 1157),
    5993: (6360, 5321, 6478, 412, 1157),
    5994: (6361, 5322, 6479, 412, 1157),
    5995: (6362, 5323, 6481, 412, 1158),
    5996: (6363, 5324, 6482, 412, 1158),
    5997: (6364, 5325, 6484, 412, 1159),
    5998: (6365, 5326, 6485, 412, 1159),
    5999: (6366, 5327, 6486, 412, 1159),
    6000: (6367, 5328, 6488, 412, 1160),
    6001: (6368, 5329, 6489, 412, 1160),
    6002: (6369, 5330, 6490, 412, 1160),
    6003: (6370, 5331, 6491, 412, 1160),
    6004: (6371, 5332, 6492, 413, 1160),
}
ORDER = [5984, 5988, 5990, 5991, 5993, 5994, 5995, 5996,
         5997, 5998, 5999, 6000, 6001, 6002, 6003, 6004]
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

assert [r['n'] for r in trimmed] == list(range(6356, 6372))
json.dump(trimmed, open(f'{root}/data/batch393.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch393_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE393 OK')

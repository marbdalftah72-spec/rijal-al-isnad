#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 383 from assembler drafts A (5776, 5778, 5779, 5782,
5783, 5786, 5788, 5789) + B (5790, 5791, 5794, 5796, 5797, 5798, 5799,
5801).
Composition (live survey tmp/383/survey_heads.md, 2026-12-06): sweep
entries 5775-5801 (27 entries): 16 new 6196-6211 + 11 covered
(5775 محمد بن ثور الصنعاني <- 1181 batch 73؛ 5777 محمد بن جابر بن
سيار <- 1093 batch 68؛ 5780 محمد بن جبير بن مطعم <- 665 batch 41؛
5781 محمد بن جحادة الأودي <- 880 batch 54؛ 5784 محمد بن جعفر بن
أبي كثير <- 1023 batch 63؛ 5785 محمد بن جعفر بن الإمام <- 1673
batch 104؛ 5787 محمد بن جعفر غندر <- 92 batch 6؛ 5792 محمد بن
حاتم بن سليمان الزمي <- 1469 batch 91؛ 5793 محمد بن حاتم بن ميمون
السمين <- 1467 batch 91؛ 5795 محمد بن حاتم بن يونس الجرجرائي
(حبي) <- 1468 batch 91؛ 5800 محمد بن حاطب الجمحي <- 496 batch 31
— all directly verified in their batch files) + 0 deferred by name
+ 2 candidate breaks: #371 IW 6262 محمد بن حاتم (عن بشر بن
الحارث) — تمييز بلا رقم ترجمة؛ #372 IW 6263 محمد بن الحارث ابن
البيلماني — وهم صريح («وهو وهم، والصواب محمد بن عبد الرحمن ابن
البيلماني»).
TK = entry - 667 throughout; IW = TK + 1133 through 6261, then
+ 1135 from 6264 (after IW 6262/6263 with no TK); Shamela 397
(5775-5784), 398 (5785-5797), 399 (5798-5801).
Next break 373 (if 6262/6263 counted as breaks); next deferral
#199; active deferrals 196.
Boundary (for batch 384): entry 5802 محمد بن حبيب النصري
(TK 5135, IW 6270, Shamela 399); 5805 covered <- 1150 batch 71.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/383/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/383/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5776, 5778, 5779, 5782, 5783, 5786, 5788, 5789]
assert [r['entry'] for r in B] == [5790, 5791, 5794, 5796, 5797, 5798, 5799, 5801]

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5776: (6196, 5109, 6242, 397, 1133),
    5778: (6197, 5111, 6244, 397, 1133),
    5779: (6198, 5112, 6245, 397, 1133),
    5782: (6199, 5115, 6248, 397, 1133),
    5783: (6200, 5116, 6249, 397, 1133),
    5786: (6201, 5119, 6252, 398, 1133),
    5788: (6202, 5121, 6254, 398, 1133),
    5789: (6203, 5122, 6255, 398, 1133),
    5790: (6204, 5123, 6256, 398, 1133),
    5791: (6205, 5124, 6257, 398, 1133),
    5794: (6206, 5127, 6260, 398, 1133),
    5796: (6207, 5129, 6264, 398, 1135),
    5797: (6208, 5130, 6265, 398, 1135),
    5798: (6209, 5131, 6266, 399, 1135),
    5799: (6210, 5132, 6267, 399, 1135),
    5801: (6211, 5134, 6269, 399, 1135),
}
ORDER = [5776, 5778, 5779, 5782, 5783, 5786, 5788, 5789,
         5790, 5791, 5794, 5796, 5797, 5798, 5799, 5801]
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

assert [r['n'] for r in trimmed] == list(range(6196, 6212))
json.dump(trimmed, open(f'{root}/data/batch383.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch383_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

def jarh_kind(r):
    j = r['jarh'].strip()
    if j == 'غير مذكور':
        return 'غير مذكور'
    if 'ذكره ابن حبان في كتاب الثقات' in j and len(j) < 120:
        return 'مصوغ'
    return 'ملفوظ'
jk = [jarh_kind(r) for r in trimmed]
print('jarh: ملفوظ', jk.count('ملفوظ'), '| مصوغ', jk.count('مصوغ'), '| غير مذكور', jk.count('غير مذكور'))
print('  ملفوظ:', [r['n'] for r in trimmed if jarh_kind(r) == 'ملفوظ'])
print('  مصوغ:', [r['n'] for r in trimmed if jarh_kind(r) == 'مصوغ'])
print('  غير مذكور:', [r['n'] for r in trimmed if jarh_kind(r) == 'غير مذكور'])
tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE383 OK')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 379 from assembler drafts A (5696-5699) + B (5700-5704)
+ C (5705, 5707, 5708, 5709) + D (5710-5712).
Composition (live-verified by the coordinator 2026-12-06):
sweep entries 5696-5712 (17 entries): 16 new 6132-6147 + 1 covered
(5706 محمد بن إبراهيم شيخ يحيى بن أبي كثير <- 6127 محمد بن إبراهيم بن
الحارث التيمي، دفعة 378: التقريب «وصوب النسائي أنه التيمي الماضي قريبا»
وصفحة الوهم IW 6168 تؤكد أن الصواب ابن الحارث — لا ترجمة مستقلة له في
تهذيب الكمال بين TK 5037 و5038) + 0 deferred by name + 2 new breaks:
#367 (IW 6168 وهم «س: محمد بن إبراهيم عن أبي هريرة... وهو الصواب...
محمد بن إبراهيم بن الحارث» بلا رقم ترجمة) و#368 (IW 6170 وهم «محمد بن
أحمد بن أبي الثلج... وهو وهم قبيح، والصواب محمد بن عبد الله بن إسماعيل
بن أبي الثلج» بلا رقم ترجمة — ويقابله مدخل تقريب بلا رقم «[] محمد ابن
أحمد ابن أبي الثلج» بين 5707 و5708).
5704 (محمد بن إبراهيم البزاز): جديد — له ترجمة مستقلة مرقمة TK 5036
(روى عن منصور بن سلمة، روى عنه أبو داود في المراسيل) ومدخل تقريب؛
وتوثق التنبيهات ثلاثية التقريب وقول المزي «وما أخلقه أن يكون أبا أمية
الطرسوسي» و«أبو أمية الطرسوسي أولى بذلك» (حكم المنسق، والمدخل 5706
المغطى هو المقابل لا هذا).
Offsets: TK = entry - 668 for 5696-5705 (5028-5037), then - 669 from
5707 (after covered 5706 with no TK tarjama); IW = TK + 1130 for
5696-5705, + 1131 at 5707 (after break #367), + 1132 from 5708 (after
break #368). Shamela 391 (5696-5697), 392 (5698-5712).
Boundary (for batch 380): entry 5713 محمد بن أحمد بن محمد بن الحجاج
بن ميسرة الكريزي (TK 5044, IW 6176, Shamela 393 — live head read by
the coordinator); entry 5714 محمد بن أحمد القرشي عن الحميدي «لعله
[ابن يزيد...] الجمحي... ويحتمل أن يكون» 5715 — unresolved, for 380's
assembler (TK check: does 5714 have an independent TK tarjama?).
Next break 369; next deferral #199; active deferrals 196.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/379/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/379/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/379/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/379/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 5 and len(C) == 4 and len(D) == 3, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [5696, 5697, 5698, 5699]
assert [r['entry'] for r in B] == [5700, 5701, 5702, 5703, 5704]
assert [r['entry'] for r in C] == [5705, 5707, 5708, 5709]
assert [r['entry'] for r in D] == [5710, 5711, 5712]

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5696: (6132, 5028, 6158, 391, 1130),
    5697: (6133, 5029, 6159, 391, 1130),
    5698: (6134, 5030, 6160, 392, 1130),
    5699: (6135, 5031, 6161, 392, 1130),
    5700: (6136, 5032, 6162, 392, 1130),
    5701: (6137, 5033, 6163, 392, 1130),
    5702: (6138, 5034, 6164, 392, 1130),
    5703: (6139, 5035, 6165, 392, 1130),
    5704: (6140, 5036, 6166, 392, 1130),
    5705: (6141, 5037, 6167, 392, 1130),
    5707: (6142, 5038, 6169, 392, 1131),
    5708: (6143, 5039, 6171, 392, 1132),
    5709: (6144, 5040, 6172, 392, 1132),
    5710: (6145, 5041, 6173, 392, 1132),
    5711: (6146, 5042, 6174, 392, 1132),
    5712: (6147, 5043, 6175, 392, 1132),
}
ORDER = [5696, 5697, 5698, 5699, 5700, 5701, 5702, 5703, 5704, 5705,
         5707, 5708, 5709, 5710, 5711, 5712]
seq = A + B + C + D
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

assert [r['n'] for r in trimmed] == list(range(6132, 6148))
json.dump(trimmed, open(f'{root}/data/batch379.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch379_full.json', 'w', encoding='utf-8'),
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
print('ASSEMBLE379 OK')

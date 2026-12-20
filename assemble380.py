#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 380 from assembler drafts A (5713-5716, 5719-5722)
+ B (5723, 5724, 5726, 5728-5730, 5732, 5734).
Composition (live-verified by the coordinator 2026-12-06, see
tmp/380/survey_final.md): sweep entries 5713-5734 (22 entries):
16 new 6148-6163 + 6 covered (5717 الشافعي <- 12 batch 1; 5718 أبو حاتم
الرازي <- 63 batch 4; 5725 محمد بن إسحاق بن يسار <- 161 batch 11;
5727 البخاري <- 14 batch 1; 5731 الصائغ <- 1650 batch 103; 5733 ابن أبي
سمينة <- 1409 batch 88 — all verified directly in their batch files;
the survey-heads 'غير مغطين' claim for 5717/5718/5727 was WRONG,
caught by coverage.py + name grep on abbreviated record names) + 0
deferred by name + 1 new break #369 (TK 5047 / IW 6179 محمد بن أحمد بن
يزيد الجمحي أبو يونس — numbered tarjama with no Taqrib entry, on the
#364 precedent) + referral IW 6181 (مدويه «وقد تقدم» = 6145, no TK,
shifts IW to +1133 from 5717). Bracket referrals with no IW number:
«[] محمد ابن إسحاق ابن محصن» (between 5720/5721) and «[] محمد ابن أسعد
هو ابن أبي أمامة يأتي» (after 5726).
TK non-monotonic at 5714-5716 (5713->5044, 5714->5046, 5715->5048,
5716->5045), then TK = entry - 668 from 5717; IW = TK + 1132 through
5716, + 1133 from 5717; Shamela 393 (5713-5726), 394 (5727-5734).
Father/son trap documented: 5728 ابن علية is NEW — 81 in batch 6 is
the FATHER إسماعيل بن إبراهيم بن مقسم; likewise 5719 (father آدم 1739)
and 5720 (أسامة بن زيد بن أسلم 1880 is another person) are new.
6149/6150 share the normalized name «محمد بن أحمد القرشي» BY DESIGN
(distinct entries 5714/5715, differing full fields, TK 5046/5048).
Coordinator rulings applied to draft B before assembly: عباد بن يعقوب
الأسدي «غير مذكورة» (main-files tie 1-1, توبة العنبري precedent —
was ت 250 in 6161's box); أبو عامر العقدي «غير مذكورة» in B's full
lists (main files 5x205 vs 6x204, no majority — harmonized with A).
Next break 370; next deferral #199; active deferrals 196.
Boundary (for batch 381): entry 5735 محمد بن إسماعيل بن عياش
(TK 5067, IW 6200, Shamela 394 — live head read by the coordinator).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/380/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/380/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5713, 5714, 5715, 5716, 5719, 5720, 5721, 5722]
assert [r['entry'] for r in B] == [5723, 5724, 5726, 5728, 5729, 5730, 5732, 5734]

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5713: (6148, 5044, 6176, 393, 1132),
    5714: (6149, 5046, 6178, 393, 1132),
    5715: (6150, 5048, 6180, 393, 1132),
    5716: (6151, 5045, 6177, 393, 1132),
    5719: (6152, 5051, 6184, 393, 1133),
    5720: (6153, 5052, 6185, 393, 1133),
    5721: (6154, 5053, 6186, 393, 1133),
    5722: (6155, 5054, 6187, 393, 1133),
    5723: (6156, 5055, 6188, 393, 1133),
    5724: (6157, 5056, 6189, 393, 1133),
    5726: (6158, 5058, 6191, 393, 1133),
    5728: (6159, 5060, 6193, 394, 1133),
    5729: (6160, 5061, 6194, 394, 1133),
    5730: (6161, 5062, 6195, 394, 1133),
    5732: (6162, 5064, 6197, 394, 1133),
    5734: (6163, 5066, 6199, 394, 1133),
}
ORDER = [5713, 5714, 5715, 5716, 5719, 5720, 5721, 5722,
         5723, 5724, 5726, 5728, 5729, 5730, 5732, 5734]
seq = A + B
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

assert [r['n'] for r in trimmed] == list(range(6148, 6164))
json.dump(trimmed, open(f'{root}/data/batch380.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch380_full.json', 'w', encoding='utf-8'),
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
print('ASSEMBLE380 OK')

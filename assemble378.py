#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 378 from assembler drafts C (5675 only; 5671-5674 were
assembled into batch 377) + D (5676-5681) + E (5682, 5683, 5686, 5690-5695).
Composition (live-verified by the coordinator 2026-12-06):
sweep entries 5675-5695 (21 entries): 16 new 6116-6131 + 5 covered
(5684 الليث بن سعد <- 49 batch 4; 5685 الليث بن أبي سليم <- 881 batch 55;
5687 الليث بن عاصم بن العلاء <- 1287 batch 80; 5688 محمد بن أبان بن عمران
<- 1429 batch 89; 5689 محمد بن أبان بن وزير <- 1428 batch 89 — all five
verified directly in their batch files by the coordinator: same persons,
ranks and tabaqas as surveyed) + 0 deferred by name + 1 new break #366
(IW 6157 wahm «محمد بن إبراهيم بن طلحة ... والصواب إبراهيم بن محمد بن
طلحة», no tarjama number — body read directly by the coordinator in
tmp/378/E/body_IW.txt; entry 5695's Taqrib entry itself alerts on it).
Offsets: TK = entry - 669 at 5675 only, then - 668 from 5676 (after
break #364, the numbered tamyiz tarjama TK 5007 with no Taqrib entry);
IW = TK + 1128 at 5675-5678, then + 1129 from 5679 (after break #365,
the wahm page IW 6139); break #366 (IW 6157) shifts IW to + 1130 from
entry 5696 (live head IW 6158 = TK 5028 محمد بن إبراهيم بن عثمان,
read directly by the coordinator). Shamela 389 (5675-5677), 390
(5678-5687), 391 (5688-5695).
Boundary (for batch 379, from assembler E, live heads in tmp/378/E):
entry 5696 محمد بن إبراهيم بن عثمان (TK 5028, IW 6158, Shamela 391);
5697 TK 5029 / IW 6159; 5698 TK 5030 / IW 6160, Shamela 392.
Next break 367; next deferral #199; active deferrals 196.
Coordinator rulings on the surveyor's flagged decisions (all in
tmp/378/E/survey.md): #366 stands as a break; 5690 kunya «أبو عبد الله»
kept (Mim-letter rule, documented in its alert); 5693 name without
«البوشنجي» kept (precedent 5679 in this batch; nisba in full + numbering
alert); 5691's three mursal kept in the box (never drop a non-thabit
relation); 5691 age «غير مذكورة» (74 tied to death 119 vs Taqrib 120);
5693 death 291 (al-Hakim's explicit date); al-Bukhari NOT in 5693's
talamid (attribution uncertain, documented in alert); 5691 «رأى سعد بن
أبي وقاص» not a shaykh (no riwaya, documented); 5692 second Ibn Abd
al-Barr quote kept in jarh; 5683 city «الشام», 5694 city «مصر»;
5695 full verbatim with brackets (Taqrib-verbatim exception); 5690
hadith «لم يرد» (no «روى له» symbol); narrow-majority box deaths
accepted per the established majority-usage method (closest: توبة
العنبري tied 6-6 -> «غير مذكورة», عمر بن محمد بن بجير 9-8 -> 311,
سعد بن سعيد الأنصاري 8-7 -> 141, محمد بن إسحاق بن يسار 111-93 -> 150,
يحيى بن سعيد الأنصاري 181-77 -> 143).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
C = json.load(open(f'{root}/tmp/377/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/377/D/draft.json', encoding='utf-8'))
E = json.load(open(f'{root}/tmp/378/E/draft.json', encoding='utf-8'))
assert len(C) == 5 and len(D) == 6 and len(E) == 9, (len(C), len(D), len(E))
assert [r['entry'] for r in C] == list(range(5671, 5676))
assert [r['entry'] for r in D] == list(range(5676, 5682))
assert [r['entry'] for r in E] == [5682, 5683, 5686, 5690, 5691, 5692, 5693, 5694, 5695]

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5675: (6116, 5006, 6134, 389, 1128),
    5676: (6117, 5008, 6136, 389, 1128),
    5677: (6118, 5009, 6137, 389, 1128),
    5678: (6119, 5010, 6138, 390, 1128),
    5679: (6120, 5011, 6140, 390, 1129),
    5680: (6121, 5012, 6141, 390, 1129),
    5681: (6122, 5013, 6142, 390, 1129),
    5682: (6123, 5014, 6143, 390, 1129),
    5683: (6124, 5015, 6144, 390, 1129),
    5686: (6125, 5018, 6147, 390, 1129),
    5690: (6126, 5022, 6151, 391, 1129),
    5691: (6127, 5023, 6152, 391, 1129),
    5692: (6128, 5024, 6153, 391, 1129),
    5693: (6129, 5025, 6154, 391, 1129),
    5694: (6130, 5026, 6155, 391, 1129),
    5695: (6131, 5027, 6156, 391, 1129),
}
ORDER = [5675, 5676, 5677, 5678, 5679, 5680, 5681, 5682, 5683, 5686,
         5690, 5691, 5692, 5693, 5694, 5695]
seq = C[4:] + D + E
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

assert [r['n'] for r in trimmed] == list(range(6116, 6132))
json.dump(trimmed, open(f'{root}/data/batch378.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch378_full.json', 'w', encoding='utf-8'),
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
print('ASSEMBLE378 OK')

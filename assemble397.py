"""Assemble batch 397 from part drafts A (6071, 6072, 6073, 6075) + B (6076, 6077, 6078, 6079) + C (6080, 6083, 6084, 6087) + D (6088, 6089, 6090, 6092).
Composition (live survey tmp/397/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6071-6092 (22 entries): 16 new 6420-6435 + 6 covered
(6074 <- 802 batch 50 — audit 50 line 19 ties it to entry 6074 explicitly;
6081 <- 916 batch 57 — audit 57 line 29 ties it to entry 6081; 6082 <- 110
batch 7 — record name is laqab-only «ابن أبي ذئب», full carries the full
lineage, audit 7 line 85 identifies him by full name + death 159; 6085 <-
865 batch 54 — audit 54 line 13 ties it to entry 6085; 6086 <- 538 batch 34
— audit 34 line 11 ties it to entry 6086; 6091 <- 1569 batch 98 — audit 98
line 19 ties it to entry 6091) + 0 deferred by name + 6 breaks #416-#421
(#416 IW 6574 إحالة ابن أبي رافع الفهمي؛ #417 IW 6576 إحالة ابن أبي صعصعة؛
#418 IW 6584 ابن ماعز — NUMBERED TK tarjama 5407 with NO Taqrib entry
(ibn Zurara TK 5236 class, batch 388): shifts the TK offset, not numbered;
#419 IW 6592 إحالة المكي هو ابن لبيبة — تقدم إلى 6080؛ #420 IW 6595 وهم
البغدادي — «إنما هو محمد بن عبد الرحيم» إلى 6091؛ #421 IW 6597 إحالة ابن
البرقي — تقدم) + 0 skipped without number. No vacant number in 397
(6420-6435 sequential; 6400 stays vacant from 395).
SURVEY CORRECTION of the 396 boundary note: it claimed 6071-6079 «all new»
and «IW = TK + 1176» — both wrong: 6074 is covered <- 802, and the IW
offset is +1175/+1176/+1177 by range. The note was written from Shamela
text alone without a coverage check. Sixth coverage error of the
6144/6159/6181/6183/6400 class.
INVERSION 6088/6089: in Taqrib, 6088 (ابن أبي ذباب) precedes 6089 (مولى بني
زهرة); in Tahdhib al-Kamal/Islamweb the order is reversed — TK 5414/IW 6591
(مولى بني زهرة) precedes TK 5415/IW 6593 (ابن أبي ذباب). So 6088 <- TK 5415
(entry - 673) and 6089 <- TK 5414 (entry - 675); documented in both
numbering alerts. 6088 is identified from the BODY of IW 6593, not its head
(head: «محمد بن عبد الرحمن، عن أبي هريرة» with no name; body: «وعنه مجاهد
المكي» + «وقال: محمد بن عبد الرحمن بن أبي ذباب»).
TK = entry - 675 (6071-6081), then - 674 (6082-6087 and 6090-6092 after the
ابن ماعز TK 5407 tarjama), with the two inversion exceptions 6088 (- 673)
and 6089 (- 675); IW = TK + 1175 (6071-6073), + 1176 (6074), + 1177
(6075-6087 and 6089), + 1178 (6088 and 6090), + 1179 (6091), + 1180 (6092);
Shamela 418 (6071-6079), 419 (6080-6092).
Next break 422; next deferral #208; active deferrals 205. Boundary for batch
398: 6093 new (TK 5419/IW 6599 العمري الرملي — صدوق يهم وكانت له معرفة،
العاشرة، خ تم س), 6094 new (TK 5420/IW 6600 الجرمي), 6095 new (TK 5421/IW
6601 ابن عبد الكريم الحراني), 6096 new (TK 5422/IW 6602 ابن عبد المجيد
الزهري), 6097 new (TK 5423/IW 6603 ابن زنجويه), 6098 new (TK 5424/IW 6604
ابن أبي الشوارب), 6099 new (TK 5425/IW 6605 ابن جريج), 6100 new (TK 5426/IW
6606 ابن أبي محذورة), 6101 new (TK 5427/IW 6607 ابن مروان الدقيقي), 6102 new
(TK 5428/IW 6608 الواسطي الكبير — تمييز with numbered tarjama), 6103 new (TK
5429/IW 6609 ابن أبي حزم القطعي), 6104 new (TK 5430/IW 6610 الفراء), 6105
new (TK 5431/IW 6611 القناد السكري), 6106 new (TK 5432/IW 6612 ابن أبي رافع
الهاشمي), 6107 new (TK 5433/IW 6613 أبو عون الثقفي), 6108 new (TK 5434/IW
6614 العرزمي).
ASSEMBLE_FIX 1 (coordinator, chain ends must sit in the boxes — 396 rule):
6435's chain shaykh عبد الله بن المبارك is 8th in the full shuyukh list,
outside the first-6 box. He is the most famous shaykh of the narrator, so
on the fame-first trim he belongs in the box: swap him into the shuyukh box
as 6th member (displacing عبد الله بن إدريس, thabit, to the dropped list)
and update the «القائمتان» note by exact string surgery. Box order stays
al-Mizzi order (indices sorted).
Note: 6432's talmid «مجاهد بن جبر» is the book form of the body's «مجاهد
المكي» (594 uses in book data); 6435's «الأربعة» expanded to أبو داود
السجستاني والترمذي والنسائي وابن ماجه per precedents 1615/1829; 6434's head
«عن سليمان بن بريدة» counts as a shaykh alongside the 11-name «يروي عن»
list; 6427's name follows Taqrib «ابن غنج» vs the body's «ابن عنج» (own
alert); 6428's سعد بن أبي وقاص is mursal in the box with a dedicated alert
(precedent 6164).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/397/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/397/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/397/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/397/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6071, 6072, 6073, 6075]
assert [r['entry'] for r in B] == [6076, 6077, 6078, 6079]
assert [r['entry'] for r in C] == [6080, 6083, 6084, 6087]
assert [r['entry'] for r in D] == [6088, 6089, 6090, 6092]

MAP = {
    6071: (6420, 5396, 6571, 418, 1175),
    6072: (6421, 5397, 6572, 418, 1175),
    6073: (6422, 5398, 6573, 418, 1175),
    6075: (6423, 5400, 6577, 418, 1177),
    6076: (6424, 5401, 6578, 418, 1177),
    6077: (6425, 5402, 6579, 418, 1177),
    6078: (6426, 5403, 6580, 418, 1177),
    6079: (6427, 5404, 6581, 418, 1177),
    6080: (6428, 5405, 6582, 419, 1177),
    6083: (6429, 5409, 6586, 419, 1177),
    6084: (6430, 5410, 6587, 419, 1177),
    6087: (6431, 5413, 6590, 419, 1177),
    6088: (6432, 5415, 6593, 419, 1178),
    6089: (6433, 5414, 6591, 419, 1177),
    6090: (6434, 5416, 6594, 419, 1178),
    6092: (6435, 5418, 6598, 419, 1180),
}
ORDER = [6071, 6072, 6073, 6075, 6076, 6077, 6078, 6079,
         6080, 6083, 6084, 6087, 6088, 6089, 6090, 6092]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()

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
    # ASSEMBLE_FIX 1: chain shaykh into the box (fame-first trim)
    if n == 6435:
        assert rec['chain'][0] == 'عبد الله بن المبارك'
        assert rec['shuyukh'][-1]['name'] == 'عبد الله بن إدريس'
        mubarak = [s for s in rec['shuyukh_full'] if s['name'] == 'عبد الله بن المبارك'][0]
        rec['shuyukh'] = rec['shuyukh'][:5] + [copy.deepcopy(mubarak)]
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
        assert dropped_status[x] == 'thabit' or (n, x) in DROPPED_NONTHABIT_OK, (n, 'non-thabit dropped:', x, dropped_status[x])
    q = [a for a in rec['alerts'] if a['name'] == 'القائمتان']
    assert q, (n, 'no القائمتان alert')
    qnote = q[0]['note']
    # ASSEMBLE_FIX 1 (continued): update the القائمتان note for the swap
    if n == 6435:
        old = 'عبد الله بن عثمان المروزي عبدان وعبد الله بن المبارك وعبد العزيز بن خالد الترمذي'
        assert old in qnote, (n, 'swap anchor missing in القائمتان note')
        qnote = qnote.replace(old, 'عبد الله بن إدريس وعبد الله بن عثمان المروزي عبدان وعبد العزيز بن خالد الترمذي')
        q[0]['note'] = qnote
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

assert [r['n'] for r in trimmed] == list(range(6420, 6436))
json.dump(trimmed, open(f'{root}/data/batch397.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch397_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE397 OK')

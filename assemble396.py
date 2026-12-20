"""Assemble batch 396 from part drafts A (6051, 6054, 6055, 6056) + B (6057, 6059, 6060, 6061) + C (6063, 6064, 6065, 6066) + D (6067, 6068, 6069, 6070).
Composition (live survey tmp/396/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6051-6070 (20 entries): 16 new 6404-6419 + 3 covered
(6052 <- 1610 batch 100 — audit 100 line 34; 6053 <- 126 batch 8 — identified
by exact full name + rank + tabaqa + death 234 + TK 5379, audit 8 cites no
entry number; 6062 <- 1444 batch 90 — audit 90 line 18 ties it to entry 6062
explicitly) + 1 deferred by name #207 (6058 العمي — «أغفله المزي», no TK, no
IW) + 10 breaks #406-#415 (#406 IW 6542 وهم ابن المهل؛ #407 IW 6546 إحالة ابن
نوفل — SURVEY CORRECTION (part A, coordinator-verified from the live body):
the body says «هو محمد بن عبد الله بن الحارث بن نوفل تقدم» so the referral
is to entry 6008 covered <- 6375 (batch 394), NOT to 6027 <- 1255 as the
survey wrote — 1255 is ابن عبد الأعلى (ابن كناسة), a different man; #408 IW
6551 بلا TK؛ #409 IW 6552 إحالة الدؤلي — تقدم إلى 6397؛ #410 IW 6553 إحالة
القطان — تقدم؛ #411 IW 6554 إحالة الفهمي — تقدم؛ #412 IW 6555 إحالة الأنصاري
الثلاثة — تقدموا؛ #413 IW 6556 وهم العنبري؛ #414 IW 6558 وهم عمه عبد الله بن
زيد؛ #415 IW 6563 إحالة ابن أسعد بن زرارة) + 0 skipped without number. No
vacant number in 396 (6404-6419 sequential; 6400 stays vacant from 395).
TK = entry - 674 (6051-6057), then - 675 (6059-6070 after deferred 6058 with
no TK); IW = TK + 1166 (6051-6053), + 1167 (6054-6057 after break #407),
+ 1173 (6059 after breaks #408-#413), + 1174 (6060-6063 after break #414),
+ 1175 (6064-6070 after break #415); Shamela 416 (6051-6057), 417 (6058-6066),
418 (6067-6070).
Next break 416; next deferral #208; active deferrals 205. Boundary for batch
397: 6071 new (TK 5396/IW 6571 ابن الحسن بن علي الجعفي — صدوق يحفظ وله
غرائب، الحادية عشرة، مات 260، قد ق), 6072 new (TK 5397/IW 6572 ابن حكيم بن
سهم الأنطاكي), 6073 new (TK 5398/IW 6573 ابن خالد بن ميسرة [القاص]), 6074 new
(TK 5399/IW 6575 ابن سعد بن زرارة), 6075 new (TK 5400/IW 6577 ابن طلحة
العبدري), 6076 new (TK 5401/IW 6578 ابن عبد الصمد العنبري [زيتونة]), 6077 new
(TK 5402/IW 6579 ابن عبيد), 6078 new (TK 5403/IW 6580 ابن عرق اليحصبي), 6079
new (TK 5404/IW 6581 ابن غنج); break candidates IW 6574 (إحالة ابن أبي رافع
الفهمي — تقدم), IW 6576 (إحالة ابن أبي صعصعة — تقدم).
ASSEMBLE_FIX 1 (coordinator, chain ends must sit in the boxes): two chain
talmids fall outside the first-6 boxes — 6417's الزهري (9th of 13 talamid)
and 6419's مالك بن أنس (8th of 12). Both are the most famous talmid of their
narrator, so on the fame-first trim they belong in the box: swap each into
the talamid box as 6th member (displacing عبد الله بن يزيد مولى الأسود بن
سفيان at 6417 and الضحاك بن عثمان الحزامي at 6419, both thabit, to the
dropped list) and update the two «القائمتان» notes by exact string surgery.
ASSEMBLE_FIX 2 (coordinator, dropped-mukhtalaf documentation, 4450/4714
precedent): two mukhtalaf members are dropped by the trim — 6406's أبو نصر
الهلالي and 6417's عبد الرحمن بن ثوبان (the father). Each already has a
dedicated alert stating the dispute and is named in the «القائمتان» dropped
list; the fix appends the 4450 wording «وهو من المسقطين بالقطع وحالته في
القائمة الكاملة مختلف فيها» to those two alerts, and both pairs are listed
in DROPPED_NONTHABIT_OK here and in verify396.py.
Note: 6414 (6065) is ONE entry for TWO men on the face of Taqrib (أبو غرارة
لين الحديث / الجدعاني متروك) — built as one narrator with one number on the
entry text and the single TK 5390 tarjama, dual rank in the rank field, and a
dedicated «ازدواج المدخل رجلان» alert; 6409 (6059) and 6412 (6063) are تمييز
WITH numbered TK tarjamas (5384/5388); 6411 (6061) carries رمز «بخ» alone
(in scope).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/396/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/396/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/396/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/396/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6051, 6054, 6055, 6056]
assert [r['entry'] for r in B] == [6057, 6059, 6060, 6061]
assert [r['entry'] for r in C] == [6063, 6064, 6065, 6066]
assert [r['entry'] for r in D] == [6067, 6068, 6069, 6070]

MAP = {
    6051: (6404, 5377, 6543, 416, 1166),
    6054: (6405, 5380, 6547, 416, 1167),
    6055: (6406, 5381, 6548, 416, 1167),
    6056: (6407, 5382, 6549, 416, 1167),
    6057: (6408, 5383, 6550, 416, 1167),
    6059: (6409, 5384, 6557, 417, 1173),
    6060: (6410, 5385, 6559, 417, 1174),
    6061: (6411, 5386, 6560, 417, 1174),
    6063: (6412, 5388, 6562, 417, 1174),
    6064: (6413, 5389, 6564, 417, 1175),
    6065: (6414, 5390, 6565, 417, 1175),
    6066: (6415, 5391, 6566, 417, 1175),
    6067: (6416, 5392, 6567, 418, 1175),
    6068: (6417, 5393, 6568, 418, 1175),
    6069: (6418, 5394, 6569, 418, 1175),
    6070: (6419, 5395, 6570, 418, 1175),
}
ORDER = [6051, 6054, 6055, 6056, 6057, 6059, 6060, 6061,
         6063, 6064, 6065, 6066, 6067, 6068, 6069, 6070]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = {(6406, 'أبو نصر الهلالي'), (6417, 'عبد الرحمن بن ثوبان')}
DROP_SENTENCE = ' وهو من المسقطين بالقطع وحالته في القائمة الكاملة مختلف فيها'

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
    # ASSEMBLE_FIX 1: chain talmid into the box (fame-first trim)
    if n == 6417:
        assert rec['chain'][-1] == 'محمد بن مسلم بن شهاب الزهري'
        assert rec['talamid'][-1]['name'] == 'عبد الله بن يزيد مولى الأسود بن سفيان'
        zahri = [t for t in rec['talamid_full'] if t['name'] == 'محمد بن مسلم بن شهاب الزهري'][0]
        rec['talamid'] = rec['talamid'][:5] + [copy.deepcopy(zahri)]
    if n == 6419:
        assert rec['chain'][-1] == 'مالك بن أنس'
        assert rec['talamid'][-1]['name'] == 'الضحاك بن عثمان الحزامي'
        malik = [t for t in rec['talamid_full'] if t['name'] == 'مالك بن أنس'][0]
        rec['talamid'] = rec['talamid'][:5] + [copy.deepcopy(malik)]
    # ASSEMBLE_FIX 2: dropped-mukhtalaf drop sentence on the dedicated alert
    if n == 6406:
        al = [a for a in rec['alerts'] if a['name'] == 'الرواية عن أبي نصر الهلالي'][0]
        assert DROP_SENTENCE.strip() not in al['note']
        al['note'] += DROP_SENTENCE
    if n == 6417:
        al = [a for a in rec['alerts'] if a['name'] == 'الرواية عن أبيه من وجه ضعيف'][0]
        assert DROP_SENTENCE.strip() not in al['note']
        al['note'] += DROP_SENTENCE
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
        assert dropped_status[x] == 'thabit' or (n, x) in DROPPED_NONTHABIT_OK, (n, 'non-thabit dropped:', x, dropped_status[x])
    q = [a for a in rec['alerts'] if a['name'] == 'القائمتان']
    assert q, (n, 'no القائمتان alert')
    qnote = q[0]['note']
    # ASSEMBLE_FIX 1 (continued): update the two القائمتان notes for the swap
    if n == 6417:
        assert 'ومحمد بن مسلم بن شهاب الزهري' in qnote
        qnote = qnote.replace('ومحمد بن مسلم بن شهاب الزهري', '')
        assert ' والكامل في الأرشيف قبل القطع' in qnote
        qnote = qnote.replace(' والكامل في الأرشيف قبل القطع', ' وعبد الله بن يزيد مولى الأسود بن سفيان والكامل في الأرشيف قبل القطع')
        q[0]['note'] = qnote
    if n == 6419:
        assert 'ومالك بن أنس' in qnote
        qnote = qnote.replace('ومالك بن أنس', '')
        assert ' والكامل في الأرشيف قبل القطع' in qnote
        qnote = qnote.replace(' والكامل في الأرشيف قبل القطع', ' والضحاك بن عثمان الحزامي والكامل في الأرشيف قبل القطع')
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

assert [r['n'] for r in trimmed] == list(range(6404, 6420))
json.dump(trimmed, open(f'{root}/data/batch396.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch396_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE396 OK')

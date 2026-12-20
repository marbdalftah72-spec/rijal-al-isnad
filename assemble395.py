"""Assemble batch 395 from part drafts A (6026, 6029, 6030, 6031) + B (6033, 6034, 6035, 6039) + C (6041, 6042, 6043, 6044) + D (6046, 6047, 6048, 6050).
Composition (live survey tmp/395/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6025-6050 (26 entries): 16 new 6388-6403 + 9 covered
(6025 <- 6361 batch 393; 6027 <- 1255 batch 78 — audit 78 line 69;
6028 <- 1612 batch 100 — audit 100 line 36; 6032 <- 1637 batch 102;
6036 <- 1474 batch 92 — audit 92 line 20; 6037 <- 726 batch 45 — audit 45
line 67; 6038 <- 897 batch 56 — audit 56 line 14; 6040 <- 1015 batch 63 —
audit 63 line 52; 6045 <- 1564 batch 97 — audit 97 line 29) + 0 deferred by
name + 3 breaks #403-#405 (#403 IW 6521 وهم محمد بن عبد الله بن عبد العظيم —
إنما هو محمد بن عبيد الله بن عبد العظيم وسيأتي؛ #404 IW 6534 إحالة محمد بن
عبد الله بن كناسة بلا TK — تقدم إلى 6027، numbered a break on the #402
precedent: an IW page without TK consumes an IW number and shifts the offset;
#405 IW 6539 وهم محمد بن عبد الله بن محمد بلا TK).
No vacant number in 395 (6388-6403 sequential). The 394 survey's 395 boundary
was CORRECTED by the 395 survey: 6037/6038/6040/6045 are covered (not new) —
726/897/1015/1564, each triple-verified in its main batch file and audit line.
TK = entry - 674 (all); IW = TK + 1162 (6026-6032), + 1163 (6033-6044, after
break #403), + 1164 (6045-6048, after break #404), + 1165 (6049-6050, after
break #405); Shamela 414 (6025-6032), 415 (6033-6044), 416 (6045-6050).
Next break 406; next deferral #207; active deferrals 204. Boundary for batch
396: 6051 new (TK 5377/IW 6543 محمد بن عبد الله بن ميمون بن مسيكة الطائفي —
مقبول، السادسة، د س ق), 6052 covered <- 1610 (batch 100, audit 100 line 34),
6053 covered <- 126 (batch 8 — audit 8 cites no entry number, identification
by exact full+rank+tabaqa+death+TK 5379), 6054 new (TK 5380/IW 6547 ابن يزيد
المقرئ), 6055 new (TK 5381/IW 6548 ابن أبي يعقوب), 6056 new (TK 5382/IW 6549
الرزي), 6057 new (TK 5383/IW 6550 الرملي — entry text cut in sh_416, fetch
full from Shamela 417 in survey 396); break candidates IW 6542 (وهم ابن
المهل), IW 6546 (إحالة ابن نوفل — تقدم), IW 6551 (بلا رقم TK), IW 6556 (وهم
العنبري), IW 6558 (وهم), IW 6563 (إحالة في ترجمة ابن سعد).
Note: 6389 (6029 البالسي) is a تمييز WITH a numbered TK tarjama (TK 5355);
6391 (6031) carries رمز «بخ» alone (in scope); 6399 (6044) carries the
Taqrib note that al-Mizzi found no narration by either Shaykh.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/395/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/395/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/395/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/395/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 3, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6026, 6029, 6030, 6031]
assert [r['entry'] for r in B] == [6033, 6034, 6035, 6039]
assert [r['entry'] for r in C] == [6041, 6042, 6043, 6044]
assert [r['entry'] for r in D] == [6047, 6048, 6050]  # 6046 covered <- 200; 6400 VACANT

MAP = {
    6026: (6388, 5352, 6514, 414, 1162),
    6029: (6389, 5355, 6517, 414, 1162),
    6030: (6390, 5356, 6518, 414, 1162),
    6031: (6391, 5357, 6519, 414, 1162),
    6033: (6392, 5359, 6522, 415, 1163),
    6034: (6393, 5360, 6523, 415, 1163),
    6035: (6394, 5361, 6524, 415, 1163),
    6039: (6395, 5365, 6528, 415, 1163),
    6041: (6396, 5367, 6530, 415, 1163),
    6042: (6397, 5368, 6531, 415, 1163),
    6043: (6398, 5369, 6532, 415, 1163),
    6044: (6399, 5370, 6533, 415, 1163),
    6047: (6401, 5373, 6537, 416, 1164),
    6048: (6402, 5374, 6538, 416, 1164),
    6050: (6403, 5376, 6541, 416, 1165),
}
ORDER = [6026, 6029, 6030, 6031, 6033, 6034, 6035, 6039,
         6041, 6042, 6043, 6044, 6047, 6048, 6050]
seq = A + B + C + D
assert len(seq) == 15, len(seq)  # 6400 VACANT (6046 covered <- 200)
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

assert [r['n'] for r in trimmed] == list(range(6388, 6400)) + [6401, 6402, 6403]  # 6400 VACANT
json.dump(trimmed, open(f'{root}/data/batch395.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch395_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE395 OK')

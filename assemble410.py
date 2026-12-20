"""Assemble batch 410 from part drafts A (6355, 6356, 6358, 6361)
+ B (6362, 6363, 6364, 6365) + C (6366, 6369, 6370, 6371)
+ D (6373, 6374, 6375, 6376).
Composition (live survey tmp/410/survey_heads.md + coverage410.py and
coverage410b.py/coverage410c.py, run by the survey 2026-12-07 on 6,545
deduped records — every hit adjudicated by direct read in the main file
+ its audit line):
sweep entries 6355-6376 (22 entries): 16 new 6629-6644 (sequential, NO
vacant number) + 4 covered (6359 Muhammad ibn Harun ibn Ibrahim al-Rab'i
<- 1584 batch 98 — audit 98 lines 34 and 53 tie it to entry 6359
explicitly; 6367 Muhammad ibn al-Haytham ibn Hammad ibn Waqid <- 1649
batch 103 — audit 103 lines 19 and 40 tie it to entry 6367 explicitly;
6368 Muhammad ibn Wasi' ibn Jabir <- 839 batch 52 — audit 52 line 57
ties it to entry 6368 explicitly; 6372 Muhammad ibn al-Walid ibn Amir
al-Zubaydi <- 909 batch 56 — audit 56 line 74 ties it to entry 6372
explicitly) + 2 deferred by name (6357 Muhammad ibn al-Nu'man ibn Bashir
al-Maqdisi — no TK; deferred #231; 6360 Muhammad ibn Harun Abu Nashit
al-Muqri — no TK; deferred #232) + 4 breaks in range (#445 IW 6864
referral Muhammad ibn Abi Nu'aym al-Wasiti — target entry 6337 itself
(new 6615 in 409), between entries 6358 and 6359; #446 IW 6872 wahm
Muhammad ibn Hilal from Abd Allah ibn Idris — target Abu Kurayb covered
<- 101, between entries 6366 and 6367; #447 IW 6878 referral Muhammad
ibn Abi al-Wazir — target covered <- 6500, between entries 6371 and
6372; #448 IW 6879 referral Muhammad ibn Abi al-Waddah — target covered
<- 6589, between entries 6371 and 6372) + 0 skipped.
BOUNDARY CORRECTION vs audit 409 (three corrections, all live-proved by
the 410 coverage check on the full swept range, rule 403): audit 409's
boundary estimated 6367, 6368 and 6372 as new and the 16th new at 6373 —
all three are covered (1649, 839, 909 above), so the 16th new moves from
6373 to 6376, the swept range extends to 6376, and the breaks in range
are four not two (#447 and #448 between 6371 and 6372).
Offsets (from the live heads): TK = entry - 697 (6355-6356), then
TK = entry - 698 (6358-6359) after deferred 6357, then TK = entry - 699
(6361-6376) after deferred 6360 (breaks do not change the TK offset);
IW = TK + 1203 (6355-6358), then + 1204 (6359-6366) after break #445,
then + 1205 (6367-6371) after break #446, then + 1207 (6372-6376) after
breaks #447 and #448; Shamela 436 (6355-6360), 437 (6361-6374), 438
(6375-6376).
Next break #449 (IW 6885 referral Muhammad ibn al-Walid al-Kindi —
target covered <- 6502, between entries 6376 and 6377); next
deferral #233; active deferrals 230 (228 + #231 + #232).
Boundary for batch 411 (live survey 410, estimated until 411 coverage
check): 6377 covered <- 1393 (audit 87 line 10 ties it to entry 6377
explicitly); 6378 deferred by name #233 (expected — no TK; 0 coverage
hits); 6379 new TK 5679/IW 6887 Muhammad ibn Wahb ibn Umar ibn Abi
Karima; 6380 new TK 5680/IW 6888 Muhammad ibn Yahya ibn Ayyub; 6381
covered <- 729 (audit 45 line 89 ties it to entry 6381 explicitly);
6382 new TK 5682/IW 6891 Muhammad ibn Yahya ibn Abi Hazm; 6383 new
TK 5688/IW 6897 Muhammad ibn Yahya ibn Khalid al-Marwazi (TK 5688
precedes TK 5687 of entry 6388 — the entry-to-TK mapping is
non-monotonic here); 6384 new TK 5683/IW 6892 Muhammad ibn Yahya ibn
Sa'id al-Qattan; 6385 covered <- 1675 (audit 104 line 29 ties it to
entry 6385 explicitly); 6386 new TK 5685/IW 6894 Muhammad ibn Yahya ibn
Abi Sumayna; 6387 covered <- 100 (batch 7: Muhammad ibn Yahya
al-Dhuhli, full name/rank/tabaqa/death identical to entry 6387); 6388
new TK 5687/IW 6896 Muhammad ibn Yahya ibn Abd al-Aziz al-Yashkuri;
6389 new TK 5689/IW 6898 Muhammad ibn Yahya ibn Abd al-Karim (target
of break #450); 6390 new TK 5690/IW 6899 Muhammad ibn Yahya ibn Ali;
6391 covered <- 1516 (batch 94: full name/rank/tabaqa/death identical
to entry 6391); 6392 new TK 5692/IW 6901 Muhammad ibn Yahya ibn Fayyad;
6393 new TK 5693/IW 6902 Muhammad ibn Yahya ibn Qays; 6394 covered
<- 1623 (audit 101 line 28 ties it to entry 6394 explicitly); 6395 new
TK 5696/IW 6905 Muhammad ibn Abi Yahya al-Aslami; 6396 new TK 5698/IW
6907 Muhammad ibn Yazid ibn Khunays; 6397 deferred by name (expected —
no TK; IW 6908 without a number is break #451, target covered <- 6276);
6398 new TK 5699/IW 6909 Muhammad ibn Yazid ibn Abi Ziyad; 6399 new
TK 5700/IW 6910 Muhammad ibn Yazid ibn Sinan. Breaks after 410: #449
(IW 6885 <- 6502) between 6376 and 6377; #450 (IW 6889, target entry
6389 itself) between 6380 and 6381; #451 (IW 6908 <- 6276) between 6396
and 6397. OPEN QUESTIONS for survey 411 (TK-numbered bodies with no
Taqrib entry number — not breaks, not new): IW 6904 (TK 5695 Muhammad
ibn Yahya from Yusuf ibn Abd Allah ibn Salam — he is Muhammad ibn Abi
Yahya 6395) and IW 6906 (TK 5697 Muhammad ibn Yazid ibn Ibrahim
al-Tustari — he is Muhammad ibn Sa'id ibn Yazid, covered <- 6301);
each shifts TK by one entry (6395: TK = entry - 699; 6396: TK =
entry - 698) — survey 411 must rule on their status explicitly from
the live heads before assembling.
COORDINATOR DECISIONS (410):
- 6633 jarh is MALFUZ (not masugh): its field is NOT «ذكره ابن حبان في
كتاب الثقات» alone (rule 399's «وحده» condition) — it carries a second
named critic's statement, Abu Sa'id ibn Yunus «ليس له غير حديث واحد»,
a substantive judgment on the narrator's hadith corpus, on the 407
precedent («وقال ينفرد» counted malfuz). The 406 reading of «يغرب» as
mere description (6571, masugh) does not apply: there a single
description stood with a dream story and no second critic.
- 6639 jarh «توثيق الدارقطني» confirmed verbatim from the raw live
body IW 6876 («وقد ذكرنا توثيق الدارقطني له في ترجمة الذي قبله») —
part C's «garbled» reading was a display artifact; the stored body is
clean.
- 6370 death is 257 («سبع وخمسين»), NOT 277: the live Shamela 437 file
says «مات سنة سبع وخمسين» (verified byte-wise) and the body says «سبع
أو ثمان وخمسين»; the task brief's «سبع وسبعين» was a transcription
slip, corrected by part C and confirmed by the coordinator from the
live file. The survey table already had 257.
- Part B's numbering alerts mention no breaks (6633-6636): stylistic
variance only, within the 409 precedent (6617 mentioned none); all four
breaks are documented in the neighbours' alerts, the survey and the
audit, and every numbering number is arithmetically correct. No
assembly fix applied.
- No display-caveat phrase in any alert note.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see 399/400/
402/403/404/405/406/407/408/409 precedents; notably mere «ذكره ابن حبان
في كتاب الثقات» alone = masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/410/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/410/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/410/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/410/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6355, 6356, 6358, 6361]
assert [r['entry'] for r in B] == [6362, 6363, 6364, 6365]
assert [r['entry'] for r in C] == [6366, 6369, 6370, 6371]
assert [r['entry'] for r in D] == [6373, 6374, 6375, 6376]

MAP = {
    6355: (6629, 5658, 6861, 436, 1203),
    6356: (6630, 5659, 6862, 436, 1203),
    6358: (6631, 5660, 6863, 436, 1203),
    6361: (6632, 5662, 6866, 437, 1204),
    6362: (6633, 5663, 6867, 437, 1204),
    6363: (6634, 5664, 6868, 437, 1204),
    6364: (6635, 5665, 6869, 437, 1204),
    6365: (6636, 5666, 6870, 437, 1204),
    6366: (6637, 5667, 6871, 437, 1204),
    6369: (6638, 5670, 6875, 437, 1205),
    6370: (6639, 5671, 6876, 437, 1205),
    6371: (6640, 5672, 6877, 437, 1205),
    6373: (6641, 5674, 6881, 437, 1207),
    6374: (6642, 5675, 6882, 437, 1207),
    6375: (6643, 5676, 6883, 438, 1207),
    6376: (6644, 5677, 6884, 438, 1207),
}
ORDER = [6355, 6356, 6358, 6361, 6362, 6363, 6364, 6365,
         6366, 6369, 6370, 6371, 6373, 6374, 6375, 6376]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 410): no non-thabit relation exists in the full lists at all (verified by direct scan before assembly) — every dropped relation is thabit.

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

assert [r['n'] for r in trimmed] == list(range(6629, 6645)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch410.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch410_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE410 OK')

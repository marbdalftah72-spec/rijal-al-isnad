"""Assemble batch 413 from part drafts A (6422, 6423, 6427, 6428)
+ B (6430, 6431, 6432, 6433) + C (6434, 6437, 6438, 6439)
+ D (6440, 6441, 6442, 6443).
Composition (live survey tmp/413/survey_heads.md + coverage413.py on
6,593 deduped records, run by the survey 2026-12-08 — every hit
adjudicated by direct read in the main file + its audit line, rule 395):
sweep entries 6422-6443 (22 entries): 16 new 6677-6692 (sequential,
NO vacant number) + 6 covered (6424 Malik ibn Isma'il al-Nahdi <-
215 batch 14 — audit 14 line 71 ties it to entry 6424 explicitly;
6425 Malik ibn Anas <- 11 batch 1 — record «Malik ibn Anas»,
full «Malik ibn Anas ibn Malik al-Asbahi al-Madani», audit 1 lines
76-80 rank «imam dar al-hijra» verbatim; 6426 Malik ibn Aws ibn
al-Hadathan <- 563 batch 35 — audit 35 line 83 ties it to entry
6426 explicitly; 6429 Malik ibn al-Harith al-Ashtar <- 526 batch 33
— audit 33 line 38 ties it to entry 6429 explicitly; 6435 Malik ibn
Dinar <- 797 batch 49 — audit 49 lines 25/106 tie it to entry 6435
explicitly; 6436 Malik ibn Rabi'a ibn al-Badan Abu Usayd <- 386
batch 24 — record named by kunya only «Abu Usayd al-Sa'idi», full
«Malik ibn Rabi'a ibn al-Badan ... Abu Usayd al-Sa'idi mashhur
bi-kunyatihi shahida Badran», audit 24 line 95 ties it to entry
6436 explicitly; kunya-only-name precedent Bandar = 102, Ibn Maja
= 62) + 0 deferred by name + 5 breaks in range (#456 IW 6938 wahm
Muhammad ibn Yunus al-Qattan — target covered <- 6614, in the gap
before 6422; #457 IW 6940 Muhammad mawla al-Mughira — target
covered <- 6658, between entries 6422 and 6423; #458 IW 6948
referral Malik ibn Ja'tham — target Malik ibn Malik ibn Ja'tham
«yati» = entry 6447 (414 range), between entries 6428 and 6429;
#459 IW 6953 referral Malik ibn Abi Hamza Abu 'Atiyya al-Wadi'i —
target «yati fi al-kuna», between entries 6432 and 6433; #460 IW
6964 referral Malik ibn 'Amir Abu 'Atiyya al-Wadi'i — target «yati
fi al-kuna», between entries 6442 and 6443) + 0 skipped.
BOUNDARY CORRECTIONS vs survey 412 (seven corrections, live-proved
by the 413 coverage check): entries 6425, 6426, 6429, 6435, 6436,
6451 are COVERED (6425/6426/6429/6435/6436 above; 6451 Malik ibn
Maghul <- 983 batch 61 — audit 61 line 47 ties it to entry 6451
explicitly, boundary for 414), not new as survey 412 estimated;
the 16th new is 6443, not 6438. Boundary entry 6444 is new (for
414). 6463 Mubarak ibn Sa'id ibn Masruq al-Thawri is COVERED <-
1131 batch 70 — audit 70 line 99 ties it to entry 6463
explicitly (name collision with 6462 Mubarak ibn Sa'id al-Yamami,
a different man).
GAP RULE (precedent #449 in 411): the unnumbered IW bodies IW 6938
and IW 6940 fall in the gap after the 16th new entry 6421 of 412,
so survey 413 numbers them #456 and #457. IW 6967 (wahm Malik ibn
'Urfuta — target covered <- 2993) falls between entries 6444 and
6445, i.e. inside 414's range, so survey 414 numbers it #461.
The referral «Malik ibn 'Awf yati fi Ibn Nadla» (after entry 6446)
has NO IW body at all (verified from the full bodies 6969/6970),
so it is NOT a break — a Taqrib-only cross-reference, target 6453.
The referral «Malik al-Hadrami huwa Ibn Abi al-Sulayk taqaddam»
(after entry 6457) has its body unchecked (IW 6981+); survey 414
checks it.
Offsets (from the live heads): TK = entry - 698 (6422), then
- 697 (6423-6426) after the TK-shift body IW 6941 (TK 5725,
Muhammad ghayr mansub — numbered body with no Taqrib entry, not a
break and not new, but shifts TK by one), then NO NUMBER for entry
6427 (its body IW 6946 carries no TK number in print — it still
shifts TK by one: 6428 is - 698 again), then - 698 (6428-6443);
IW = TK + 1215 (6422), then + 1216 (6423-6426), then IW 6946 for
6427 (no TK), then + 1217 (6428), then + 1218 (6429-6432), then
+ 1219 (6433-6442), then + 1220 (6443); Shamela 441 (6422),
442 (6423-6433), 443 (6434-6443). CORRECTION vs survey table
(caught by part A): entry 6422 sits at the tail of Shamela 441,
not 442 — verified: sh_441.txt holds it, sh_442.html has zero
occurrences of 6422. CORRECTION 2 (part A): Ibn Abi Dhi'b (110)
is 6677's TALMID, not his shaykh — the body says «ruwa 'anhu»
and Taqrib says «shaykh li-Ibn Abi Dhi'b».
DISTANCE-FORMULA RULING (coordinator, batch 413): the «قبل/بعد N
مدخلا» counts entries strictly BETWEEN the break and this
narrator: «قبل» N = this entry - (first entry AFTER the break);
«بعد» N = (last entry BEFORE the break) - this entry; 0 =
«قبل/بعد هذا المدخل مباشرة». Precedent: the 411 coordinator's
correction of part C (6653 «قبل أربعة عشر» -> «قبل ثلاثة عشر» =
6390-6377) and delivered 6676 («قبل تسعة» = 6421-6412, «قبل
مدخلين» = 6421-6419). The near-break notes of delivered 412
(6669-6672, e.g. «قبل مدخل واحد» for a break immediately before
the entry) follow the other count and are NOT the convention —
they were never arithmetic-checked in the 412 audit (which quotes
only a «بعد» formula). Parts A and D of 413 used mixed counts;
the coordinator corrects 10 distance phrases after assembly (7 in
A, 3 in D) in data/batch413.json AND
data/full_lists_archive/batch413_full.json together, by a
documented script with one-occurrence assertions.
Part decisions (in the parts' notes.md): 6679 no city (his son
4467 is Madani — not transferred to the father); 6686 al-Sahabi
with full lists [al-Nabi Muhammad] / [Burayd ibn Abi Maryam]
(body says «ruwa 'an al-Nabi» / «ruwa 'anhu ibnuhu Burayd»);
6689 Muslim as talmid NOT established per al-Mizzi («wa-al-baqun
siwa Muslim») with a reservation alert (precedent 6675); 6691
al-Sahabi, shaykh «al-Nabi Muhammad» (precedent 6524), death
«mata qadiman» (precedent 3749); 6692 trim drops Abu Hurayra and
'A'isha (7th/8th in al-Mizzi order) by name.
Next break #461 (IW 6967, for 414); next deferral #235 (no new
deferral in 413); active deferrals 232.
COORDINATOR DECISIONS (413): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see 399/400/
402/403/404/405/406/407/408/409/410/411/412 precedents; notably
mere «dhakarahu Ibn Hibban fi kitab al-Thiqat» alone = masugh,
coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/413/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/413/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/413/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/413/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6422, 6423, 6427, 6428]
assert [r['entry'] for r in B] == [6430, 6431, 6432, 6433]
assert [r['entry'] for r in C] == [6434, 6437, 6438, 6439]
assert [r['entry'] for r in D] == [6440, 6441, 6442, 6443]

MAP = {
    6422: (6677, 5724, 6939, 441, 1215),
    6423: (6678, 5726, 6942, 442, 1216),
    6427: (6679, None, 6946, 442, None),
    6428: (6680, 5730, 6947, 442, 1217),
    6430: (6681, 5732, 6950, 442, 1218),
    6431: (6682, 5733, 6951, 442, 1218),
    6432: (6683, 5734, 6952, 442, 1218),
    6433: (6684, 5735, 6954, 442, 1219),
    6434: (6685, 5736, 6955, 443, 1219),
    6437: (6686, 5739, 6958, 443, 1219),
    6438: (6687, 5740, 6959, 443, 1219),
    6439: (6688, 5741, 6960, 443, 1219),
    6440: (6689, 5742, 6961, 443, 1219),
    6441: (6690, 5743, 6962, 443, 1219),
    6442: (6691, 5744, 6963, 443, 1219),
    6443: (6692, 5745, 6965, 443, 1220),
}
ORDER = [6422, 6423, 6427, 6428, 6430, 6431, 6432, 6433,
         6434, 6437, 6438, 6439, 6440, 6441, 6442, 6443]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 413): no dropped non-thabit relation is expected — every dropped relation must be thabit; the script will fail loudly otherwise and the case is adjudicated then.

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
    if tk is None:
        # 6427: body IW 6946 carries no TK number in print
        assert 'لا رقم' in note or 'بلا رقم' in note, (n, note)
        for tok in (str(entry), str(iw), str(sh)):
            assert tok in note, (n, 'numbering alert missing', tok, note)
    else:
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

assert [r['n'] for r in trimmed] == list(range(6677, 6693)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch413.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch413_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE413 OK')

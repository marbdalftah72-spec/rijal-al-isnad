#!/usr/bin/env python3
"""Assemble batch 416 from part drafts A (6484, 6485, 6486, 6487)
+ B (6488, 6489, 6490, 6491) + C (6493, 6494, 6495, 6496)
+ D (6497, 6498, 6499, 6500).
Composition (live survey tmp/416/survey_heads.md + coverage416.py on
the deduped universe — every hit adjudicated by direct read in the
main file + its audit line, rule 395): sweep entries 6481-6500
(20 entries): 16 new 6725-6740 (sequential, NO vacant number) +
3 covered (6481 Mujahid ibn Jabr <- 32 batch 2 — audit 2 does NOT cite
entry 6481 explicitly, but the survey proved coverage by full literal
match of name/rank/tabaqa/death/kunya/age against the live entry 6481
text and the live IW 7006 body (TK 5783) against record 32's full;
6483 Mujahid ibn Musa <- 1480 batch 92 — audit 92 line 26; 6492
Muharib ibn Dithar <- 748 batch 46 — audit 46 line 118) + 1 deferred
by name (6482 Mujahid ibn Farqad #235 — no TK body, «لم يذكره المزي»)
+ 2 breaks in range (#464 IW 7018 referral Mahbub ibn al-Hasan ->
Muhammad ibn al-Hasan ibn Hilal covered <- 6228; #465 IW 7019 wahm
Mahbub ibn Salih -> Mahbub ibn Musa = 6495 new) + 0 skipped.
16+3+1 = 20.
BOUNDARY CORRECTIONS vs survey 415 (live-proved by the 416 coverage
check): none — the 415 boundary (6481 covered, 6482 deferred, 6483
covered, 6492 covered, breaks #464/#465) is confirmed as written.
Offsets (from the live heads): TK = entry - 698 (6481) then - 699
(6483-6504) after the body-less 6482; IW = TK + 1223 (6481-6493),
then + 1225 (6494-6504) after the two break bodies 7018/7019;
Shamela 446 (6481-6490), 447 (6491-6502).
DISTANCE-FORMULA RULING (coordinator, batch 413): the «قبل/بعد N
مدخلا» counts entries strictly BETWEEN the break and this narrator:
«قبل» N = this entry - (first entry AFTER the break); «بعد» N =
(last entry BEFORE the break) - this entry; 0 = «قبل/بعد هذا المدخل
مباشرة». Both breaks #464 and #465 sit between entries 6493 and 6494.
Part decisions (in the parts' notes.md): to be filled by the
coordinator after assembly from the parts' own notes.
Next break #466 (IW 7031, for 417); next deferral #236 (6482 was
#235, now active); active deferrals 233.
COORDINATOR DECISIONS (416): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see
399/400/402/403/404/405/406/407/408/409/410/411/412/413/414/415
precedents; notably mere «dhakarahu Ibn Hibban fi kitab al-Thiqat»
alone = masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/416/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/416/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/416/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/416/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6484, 6485, 6486, 6487]
assert [r['entry'] for r in B] == [6488, 6489, 6490, 6491]
assert [r['entry'] for r in C] == [6493, 6494, 6495, 6496]
assert [r['entry'] for r in D] == [6497, 6498, 6499, 6500]

MAP = {
    6484: (6725, 5785, 7008, 446, 1223),
    6485: (6726, 5786, 7009, 446, 1223),
    6486: (6727, 5787, 7010, 446, 1223),
    6487: (6728, 5788, 7011, 446, 1223),
    6488: (6729, 5789, 7012, 446, 1223),
    6489: (6730, 5790, 7013, 446, 1223),
    6490: (6731, 5791, 7014, 446, 1223),
    6491: (6732, 5792, 7015, 447, 1223),
    6493: (6733, 5794, 7017, 447, 1223),
    6494: (6734, 5795, 7020, 447, 1225),
    6495: (6735, 5796, 7021, 447, 1225),
    6496: (6736, 5797, 7022, 447, 1225),
    6497: (6737, 5798, 7023, 447, 1225),
    6498: (6738, 5799, 7024, 447, 1225),
    6499: (6739, 5800, 7025, 447, 1225),
    6500: (6740, 5801, 7026, 447, 1225),
}
ORDER = [6484, 6485, 6486, 6487, 6488, 6489, 6490, 6491,
         6493, 6494, 6495, 6496, 6497, 6498, 6499, 6500]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # filled by the coordinator only if a
# dropped non-thabit relation is found and documented by name in the
# narrator's «القائمتان» alert (precedent batch 291).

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

assert [r['n'] for r in trimmed] == list(range(6725, 6741)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch416.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch416_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE416 OK')

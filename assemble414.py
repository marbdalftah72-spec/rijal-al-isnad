#!/usr/bin/env python3
"""Assemble batch 414 from part drafts A (6444, 6445, 6446, 6447)
+ B (6448, 6449, 6450, 6452) + C (6453, 6454, 6455, 6456)
+ D (6457, 6458, 6459, 6460).
Composition (live survey tmp/414/survey_heads.md + coverage414.py on
6,609 deduped records — every hit adjudicated by direct read in the
main file + its audit line, rule 395): sweep entries 6444-6460
(17 entries): 16 new 6693-6708 (sequential, NO vacant number) +
1 covered (6451 Malik ibn Maghul <- 983 batch 61 — audit 61 line 47
ties it to entry 6451 explicitly) + 0 deferred by name + 2 breaks
in range (#461 IW 6967 wahm Malik ibn 'Urfuta — target Khalid ibn
'Alqama al-Wadi'i covered <- 2993, between entries 6444 and 6445;
#462 IW 6981 referral Malik al-Hadrami — target Malik ibn Abi
al-Sulayk covered <- 6690 (batch 413 itself), between entries 6457
and 6458; the referral has an IW body so it IS a break, unlike the
body-less Malik ibn 'Awf referral after 6446 whose target is 6453
itself) + 0 skipped.
BOUNDARY CORRECTIONS vs survey 413 (live-proved by the 414 coverage
check): entries 6464 (Mubarak ibn Fadala <- 1001 batch 62 — audit 62
line 65 ties it to entry 6464 explicitly) and 6465 (Mubashshir ibn
Isma'il al-Halabi <- 1180 batch 73 — audit 73 line 99 ties it to
entry 6465 explicitly) are COVERED, not new as survey 413 estimated.
Offsets (from the live heads): TK = entry - 698 (6444-6462, no
shift body in range); IW = TK + 1220 (6444), then + 1221 (6445-6457)
after the break 6967, then + 1222 (6458-6460) after the referral
body 6981; Shamela 443 (6444-6446), 444 (6447-6462).
DISTANCE-FORMULA RULING (coordinator, batch 413): the «قبل/بعد N
مدخلا» counts entries strictly BETWEEN the break and this narrator:
«قبل» N = this entry - (first entry AFTER the break); «بعد» N =
(last entry BEFORE the break) - this entry; 0 = «قبل/بعد هذا المدخل
مباشرة».
Part decisions (in the parts' notes.md): to be filled by the
coordinator after assembly from the parts' own notes.
Next break #463 (IW 6992, for 415); next deferral #235 (no new
deferral in 414 — 6482 Mujahid ibn Farqad «لم يذكره المزي» is
deferred by name in the 415 survey); active deferrals 232.
COORDINATOR DECISIONS (414): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see
399/400/402/403/404/405/406/407/408/409/410/411/412/413 precedents;
notably mere «dhakarahu Ibn Hibban fi kitab al-Thiqat» alone =
masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/414/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/414/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/414/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/414/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6444, 6445, 6446, 6447]
assert [r['entry'] for r in B] == [6448, 6449, 6450, 6452]
assert [r['entry'] for r in C] == [6453, 6454, 6455, 6456]
assert [r['entry'] for r in D] == [6457, 6458, 6459, 6460]

MAP = {
    6444: (6693, 5746, 6966, 443, 1220),
    6445: (6694, 5747, 6968, 443, 1221),
    6446: (6695, 5748, 6969, 443, 1221),
    6447: (6696, 5749, 6970, 444, 1221),
    6448: (6697, 5750, 6971, 444, 1221),
    6449: (6698, 5751, 6972, 444, 1221),
    6450: (6699, 5752, 6973, 444, 1221),
    6452: (6700, 5754, 6975, 444, 1221),
    6453: (6701, 5755, 6976, 444, 1221),
    6454: (6702, 5756, 6977, 444, 1221),
    6455: (6703, 5757, 6978, 444, 1221),
    6456: (6704, 5758, 6979, 444, 1221),
    6457: (6705, 5759, 6980, 444, 1221),
    6458: (6706, 5760, 6982, 444, 1222),
    6459: (6707, 5761, 6983, 444, 1222),
    6460: (6708, 5762, 6984, 444, 1222),
}
ORDER = [6444, 6445, 6446, 6447, 6448, 6449, 6450, 6452,
         6453, 6454, 6455, 6456, 6457, 6458, 6459, 6460]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = {(6704, 'عبد الرحمن بن عائش الحضرمي')}  # (coordinator, batch 414): 6704's talmid 'Abd al-Rahman ibn 'A'ish al-Hadrami is mukhtalaf («على خلاف فيه» verbatim in al-Mizzi) and 8th in al-Mizzi order, dropped by the 6+6 trim — precedent batch 291 (4714): a dropped non-thabit relation documented BY NAME in the narrator's «القائمتان» alert and preserved with its status in the full archive; it is NOT a chain member (6704's chain is 'Abd Allah ibn al-Sa'di <- Malik ibn Yakhamir -> Jubayr ibn Nufayr), so no chain-end swap applies.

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

assert [r['n'] for r in trimmed] == list(range(6693, 6709)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch414.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch414_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE414 OK')

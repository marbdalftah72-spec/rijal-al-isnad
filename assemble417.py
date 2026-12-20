#!/usr/bin/env python3
"""Assemble batch 417 from part drafts A (6501-6504) + B (6505, 6506,
6507, 6508a) + C (6508b, 6509, 6510, 6513) + D (6514, 6515, 6518, 6519).
Composition (live survey tmp/417/survey_heads.md + coverage417.py on
the deduped universe — every hit adjudicated by direct read in the
main file + its audit line, rule 395): sweep entries 6501-6519
(20 named entries, 6508 twice): 16 new 6741-6756 (sequential, NO
vacant number) + 4 covered (6511 Mahmud ibn Khidash <- 1537 batch 96
— audit 96 line 12 «المدخل 6511»; 6512 Mahmud ibn al-Rabi' <- 313
batch 20 — full lineage + kunya match, audit 20 does not cite 6512;
6516 Mahmud ibn Ghaylan <- 1547 batch 96 — audit 96 line 22
«المدخل 6516»; 6517 Mahmud ibn Lubayd <- 384 batch 24 — audit 24
line 83 «ترجمة 6517») + 0 deferred by name + 2 breaks in range
(#466 IW 7031 referral Mahriz ghayr mansub -> 6502 Abu Raja';
#467 IW 7042 wahm Mahmud ibn Sulayman al-'Adani -> 6501 Mahriz
ibn Salama). 16+4+0 = 20.
BOUNDARY CORRECTIONS vs survey 416 (live-proved by the 417 coverage
check, verified by the coordinator by direct read): 6516 and 6517
are COVERED, not new (the 416 coverage check swept only to 6513 —
a rule-403 breach); the 16th new is therefore 6519 Muhayyisa, not
6517. The coordinator re-verified all four covered citations
(batch96/1547 + audit96:22, batch24/384 + audit24:83, batch96/1537
+ audit96:12, batch20/313) by direct reads before spawning parts.
Offsets (from the live heads): TK = entry - 699 (6501-6504), then
- 698 (6505-6508 first) after referral tarjama 5806 consumed a TK
number with no Taqrib entry, then - 697 (6508 second-6519) after
the duplicated entry number 6508; IW = TK + 1225 (6501-6513), then
+ 1226 (6514-6519) after the wahm body 7042 with no TK number;
Shamela 447 (6501-6502), 448 (6503-6518), 449 (6519).
DISTANCE-FORMULA RULING (coordinator, batch 413): the «قبل/بعد N
مدخلا» counts entries strictly BETWEEN the break and this narrator:
«قبل» N = this entry - (first entry AFTER the break); «بعد» N =
(last entry BEFORE the break) - this entry; 0 = «قبل/بعد هذا المدخل
مباشرة». Breaks #466/#467 sit between 6504/6505 and 6513/6514.
Part decisions (in the parts' notes.md): to be filled by the
coordinator after assembly from the parts' own notes.
Next break #468 (IW 7055, for 418); next deferral #236; active
deferrals 233 (no new deferral in 417).
COORDINATOR DECISIONS (417): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see
399/400/402/403/404/405/406/407/408/409/410/411/412/413/414/415/416
precedents; notably mere «dhakarahu Ibn Hibban fi kitab al-Thiqat»
alone = masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/417/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/417/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/417/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/417/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['n'] for r in A] == [6741, 6742, 6743, 6744]
assert [r['n'] for r in B] == [6745, 6746, 6747, 6748]
assert [r['n'] for r in C] == [6749, 6750, 6751, 6752]
assert [r['n'] for r in D] == [6753, 6754, 6755, 6756]
assert [r['entry'] for r in A] == [6501, 6502, 6503, 6504]
assert [r['entry'] for r in B] == [6505, 6506, 6507, 6508]
assert [r['entry'] for r in C] == [6508, 6509, 6510, 6513]
assert [r['entry'] for r in D] == [6514, 6515, 6518, 6519]

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6741: (6501, 5802, 7027, 447, 1225),
    6742: (6502, 5803, 7028, 447, 1225),
    6743: (6503, 5804, 7029, 448, 1225),
    6744: (6504, 5805, 7030, 448, 1225),
    6745: (6505, 5807, 7032, 448, 1225),
    6746: (6506, 5808, 7033, 448, 1225),
    6747: (6507, 5809, 7034, 448, 1225),
    6748: (6508, 5810, 7035, 448, 1225),
    6749: (6508, 5811, 7036, 448, 1225),
    6750: (6509, 5812, 7037, 448, 1225),
    6751: (6510, 5813, 7038, 448, 1225),
    6752: (6513, 5816, 7041, 448, 1225),
    6753: (6514, 5817, 7043, 448, 1226),
    6754: (6515, 5818, 7044, 448, 1226),
    6755: (6518, 5821, 7047, 448, 1226),
    6756: (6519, 5822, 7048, 449, 1226),
}
ORDER = list(range(6741, 6757))
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # filled by the coordinator only if a
# dropped non-thabit relation is found and documented by name in the
# narrator's «القائمتان» alert (precedent batch 291).

trimmed, full = [], []
for rec0 in seq:
    rec = copy.deepcopy(rec0)
    n = rec['n']
    entry, tk, iw, sh, off = MAP[n]
    assert rec['entry'] == entry, (n, rec['entry'], entry)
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

assert [r['n'] for r in trimmed] == list(range(6741, 6757)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch417.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch417_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE417 OK')

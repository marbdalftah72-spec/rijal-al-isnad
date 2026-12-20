"""Assemble batch 412 from part drafts A (6401, 6404, 6405, 6406)
+ B (6407, 6408, 6410, 6411) + C (6412, 6413, 6414, 6416)
+ D (6417, 6418, 6420, 6421).
Composition (live survey tmp/412/survey_heads.md + coverage412.py on
6,577 deduped records + coverage412_boundary.py for 6423-6424, run by
the survey 2026-12-08 — every hit adjudicated by direct read in the
main file + its audit line, rule 395):
sweep entries 6401-6422 (22 entries) + boundary 6423-6424: 16 new
6661-6676 (sequential, NO vacant number) + 5 covered (6402 Muhammad
ibn Yazid ibn Muhammad ibn Kathir al-Rifa'i <- 1533 batch 95 — audit
95 line 93 ties it to entry 6402 explicitly; 6403 Muhammad ibn Yazid
al-Kila'i <- 1182 batch 73 — audit 73 line 113 ties it to entry 6403
explicitly; 6409 Muhammad ibn Yazid al-Rab'i Ibn Maja <- 62 batch 4 —
record named «Ibn Maja», full «Muhammad ibn Yazid al-Rab'i ... known
as Ibn Maja», literal match (laqab-only name, precedent Bandar = 102);
6415 Muhammad ibn Yusuf ibn Waqid al-Faryabi <- 1274 batch 79 —
audit 79 line 89 ties it to entry 6415 explicitly; 6419 Muhammad ibn
Yunus ibn Musa al-Kudaymi <- 1657 batch 103 — audit 103 line 27
table ties it to entry 6419 explicitly) + 0 deferred by name + 4
breaks in range (#452 IW 6923 referral Muhammad ibn Abi Ya'qub
al-Dabbi — target covered <- 6406, between entries 6411 and 6412;
#453 IW 6924 referral Muhammad ibn Abi Ya'qub al-Kirmani — target
covered <- 6157, between entries 6411 and 6412; #454 IW 6926
referral Muhammad ibn Yusuf ibn Thabit — target Yusuf ibn Muhammad
ibn Thabit «yati» (a later entry, not yet numbered), between entries
6412 and 6413; #455 IW 6934 wahm Muhammad ibn Yunus ibn Muhammad
al-Mu'addab — target covered <- 1846 (Ibrahim ibn Yunus ibn
Muhammad), between entries 6418 and 6419) + 0 skipped.
BOUNDARY CORRECTIONS vs survey 411 (four corrections, live-proved by
the 412 coverage check): entries 6403, 6409, 6415, 6419 are COVERED
(above), not new as survey 411 estimated; the 16th new is 6421, not
6417. Boundary entry 6422 is new (for 413); 6423 new (0 hits); 6424
covered <- 215 batch 14 — audit 14 line 71 ties it to entry 6424
explicitly (death variance 219 vs 217 noted for survey 413).
GAP RULE (precedent #449 in 411): the unnumbered IW bodies IW 6938
(wahm Muhammad ibn Yunus al-Qattan — target covered <- 6614) and IW
6940 (Muhammad mawla al-Mughira — target covered <- 6658) fall in
the gap after the 16th new entry 6421, so survey 413 numbers them
#456 and #457; survey 411's six-item list was a loose «potential»
list, not a binding assignment.
Offsets (from the live heads): TK = entry - 699 (6401-6417), then
- 698 (6418-6422) after the TK-shift body IW 6932 (TK 5719,
Muhammad ibn Yusuf al-Ziyadi — Taqrib bracket line «wa-huwa huwa»
i.e. he is 6418 himself; numbered body with no Taqrib entry, not a
break and not new, but shifts TK by one), then - 697 for entry 6423
after the TK-shift body IW 6941 (TK 5725, Muhammad ghayr mansub);
IW = TK + 1210 (6401-6411), then + 1212 (6412) after breaks #452/#453,
then + 1213 (6413-6418) after break #454, then + 1214 (6419-6421)
after break #455, then + 1215 (6422) after the gap break IW 6938;
Shamela 440 (6401-6412), 441 (6413-6422), 442 (6423-6424).
Part decisions (in the parts' notes.md): 6663 Hizami is NOT Abu
Hisham al-Rifa'i (al-Bukhari distinguished them; al-Mizzi: «that is
certainly a mistake») — target 6402 covered <- 1533; 6674 lists are
merged from BOTH TK bodies 5719 (al-Ziyadi) and 5720 (al-Zubaydi) —
same man per Taqrib «wa-huwa huwa», shared shaykh Abu Qurra and
shared talmid Muhammad ibn Muslim ibn Wara, and «d» is explained only
by body 5719; 6675 Muslim as talmid stays thabit with a reservation
alert (al-Taqrib: «it is not established that Muslim narrated from
him»).
Next break #456 (IW 6938, for 413); next deferral #235 (no new
deferral in 412); active deferrals 232.
COORDINATOR DECISIONS (412): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see 399/400/
402/403/404/405/406/407/408/409/410/411 precedents; notably mere
«dhakarahu Ibn Hibban fi kitab al-Thiqat» alone = masugh,
coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/412/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/412/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/412/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/412/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6401, 6404, 6405, 6406]
assert [r['entry'] for r in B] == [6407, 6408, 6410, 6411]
assert [r['entry'] for r in C] == [6412, 6413, 6414, 6416]
assert [r['entry'] for r in D] == [6417, 6418, 6420, 6421]

MAP = {
    6401: (6661, 5702, 6912, 440, 1210),
    6404: (6662, 5705, 6915, 440, 1210),
    6405: (6663, 5706, 6916, 440, 1210),
    6406: (6664, 5707, 6917, 440, 1210),
    6407: (6665, 5708, 6918, 440, 1210),
    6408: (6666, 5709, 6919, 440, 1210),
    6410: (6667, 5711, 6921, 440, 1210),
    6411: (6668, 5712, 6922, 440, 1210),
    6412: (6669, 5713, 6925, 440, 1212),
    6413: (6670, 5714, 6927, 441, 1213),
    6414: (6671, 5715, 6928, 441, 1213),
    6416: (6672, 5717, 6930, 441, 1213),
    6417: (6673, 5718, 6931, 441, 1213),
    6418: (6674, 5720, 6933, 441, 1213),
    6420: (6675, 5722, 6936, 441, 1214),
    6421: (6676, 5723, 6937, 441, 1214),
}
ORDER = [6401, 6404, 6405, 6406, 6407, 6408, 6410, 6411,
         6412, 6413, 6414, 6416, 6417, 6418, 6420, 6421]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 412): no dropped non-thabit relation is expected — every dropped relation must be thabit; the script will fail loudly otherwise and the case is adjudicated then.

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

assert [r['n'] for r in trimmed] == list(range(6661, 6677)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch412.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch412_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE412 OK')

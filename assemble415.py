#!/usr/bin/env python3
"""Assemble batch 415 from part drafts A (6461, 6462, 6466, 6467)
+ B (6468, 6469, 6470, 6471) + C (6472, 6473, 6474, 6475)
+ D (6476, 6477, 6479, 6480).
Composition (live survey tmp/415/survey_heads.md + coverage415.py on
the deduped universe — every hit adjudicated by direct read in the
main file + its audit line, rule 395): sweep entries 6461-6480
(20 entries): 16 new 6709-6724 (sequential, NO vacant number) +
4 covered (6463 Mubarak ibn Sa'id al-Thawri <- 1131 batch 70 —
audit 70 line 99 ties it to entry 6463 explicitly; 6464 Mubarak ibn
Fadala <- 1001 batch 62 — audit 62 line 65; 6465 Mubashshir ibn
Isma'il al-Halabi <- 1180 batch 73 — audit 73 line 99; 6478
Mujalid ibn Sa'id <- 910 batch 56 — audit 56 line 79 ties it to
entry 6478 explicitly) + 0 deferred by name + 1 break in range
(#463 IW 6992 wahm al-Muthanna ibn Thumama — target 'Abd Allah ibn
al-Muthanna covered <- 4470, between entries 6467 and 6468; his
uncle Thumama <- 739 is named in the correction, not the target) +
0 skipped. 16+4+0 = 20.
BOUNDARY CORRECTION vs survey 414 (live-proved by the 415 coverage
check): entry 6478 (Mujalid ibn Sa'id) is COVERED <- 910, not new
as survey 414 estimated — so the 16th new is 6480, not 6479.
6475 al-Muthanna ibn Yazid al-Thaqafi (TK 5777/IW 7000) is a NEW
numbered narrator <- 6720: its Taqrib text ends with «تمييز» but it
has an independent numbered TK tarjama (5777) with a shaykh, a
talmid and Abu Hatim's «مجهول» — precedent batch 109 (entry 165
«تمييز» -> 1759: an entry with an independent tarjama is written).
6482 Mujahid ibn Farqad has no TK body («لم يذكره المزي») and is
deferred by name #235 — boundary for 416, outside this sweep.
Offsets (from the live heads): TK = entry - 698 (6461-6480, no
shift body in range); IW = TK + 1222 (6461-6467), then + 1223
(6468-6480) after the break 6992; Shamela 444 (6461-6462), 445
(6463-6475), 446 (6476-6480).
DISTANCE-FORMULA RULING (coordinator, batch 413): the «قبل/بعد N
مدخلا» counts entries strictly BETWEEN the break and this narrator:
«قبل» N = this entry - (first entry AFTER the break); «بعد» N =
(last entry BEFORE the break) - this entry; 0 = «قبل/بعد هذا المدخل
مباشرة».
Part decisions (in the parts' notes.md): to be filled by the
coordinator after assembly from the parts' own notes.
Next break #464 (IW 7018, for 416); next deferral #235 (6482
Mujahid ibn Farqad, deferred by name in the 415 survey); active
deferrals 232.
COORDINATOR DECISIONS (415): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see
399/400/402/403/404/405/406/407/408/409/410/411/412/413/414
precedents; notably mere «dhakarahu Ibn Hibban fi kitab al-Thiqat»
alone = masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/415/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/415/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/415/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/415/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6461, 6462, 6466, 6467]
assert [r['entry'] for r in B] == [6468, 6469, 6470, 6471]
assert [r['entry'] for r in C] == [6472, 6473, 6474, 6475]
assert [r['entry'] for r in D] == [6476, 6477, 6479, 6480]

MAP = {
    6461: (6709, 5763, 6985, 444, 1222),
    6462: (6710, 5764, 6986, 444, 1222),
    6466: (6711, 5768, 6990, 445, 1222),
    6467: (6712, 5769, 6991, 445, 1222),
    6468: (6713, 5770, 6993, 445, 1223),
    6469: (6714, 5771, 6994, 445, 1223),
    6470: (6715, 5772, 6995, 445, 1223),
    6471: (6716, 5773, 6996, 445, 1223),
    6472: (6717, 5774, 6997, 445, 1223),
    6473: (6718, 5775, 6998, 445, 1223),
    6474: (6719, 5776, 6999, 445, 1223),
    6475: (6720, 5777, 7000, 445, 1223),
    6476: (6721, 5778, 7001, 446, 1223),
    6477: (6722, 5779, 7002, 446, 1223),
    6479: (6723, 5781, 7004, 446, 1223),
    6480: (6724, 5782, 7005, 446, 1223),
}
ORDER = [6461, 6462, 6466, 6467, 6468, 6469, 6470, 6471,
         6472, 6473, 6474, 6475, 6476, 6477, 6479, 6480]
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

assert [r['n'] for r in trimmed] == list(range(6709, 6725)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch415.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch415_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE415 OK')

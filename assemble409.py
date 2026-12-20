"""Assemble batch 409 from part drafts A (6334, 6336, 6337, 6338)
+ B (6339, 6340, 6341, 6342) + C (6343, 6344, 6345, 6346)
+ D (6347, 6350, 6351, 6354).
Composition (live survey tmp/409/survey_heads.md + coverage409.py,
run by the survey 2026-12-07 on 6,529 deduped records — every hit
adjudicated by direct read in the main file + its audit line):
sweep entries 6333-6354 (22 entries): 16 new 6613-6628 (sequential, NO
vacant number) + 5 covered (6333 Muhammad ibn Mihran al-Jammal <-
1436 batch 89 — audit 89 line 46 ties it to entry 6333 explicitly;
6335 Muhammad ibn Musa al-Fitri <- 1071 batch 66 — audit 66 line 115
ties it to entry 6335 explicitly; 6348 Muhammad ibn Maymun al-Marwazi
<- 1045 batch 65 — audit 65 line 39 ties it to entry 6348 explicitly;
6349 Muhammad ibn Nujayh al-Sindi <- 1625 batch 101 — audit 101 line
30 ties it to entry 6349 explicitly; 6353 Muhammad ibn al-Nadr ibn
Salama <- 1671 batch 104 — audit 104 lines 25 and 46 tie it to entry
6353 explicitly) + 1 deferred by name (6352 Muhammad ibn Nasr
al-Marwazi — no TK; deferred #230) + 6 breaks in range (#439 IW 6835
referral Muhammad ibn Mihran al-Qurashi — target Muhammad ibn Ibrahim
ibn Muslim ibn Mihran covered <- 6137, between entries 6333 and 6334;
#440 IW 6844 wahm Muhammad ibn Musa from al-Zuhri — targets covered
<- 6401 and <- 235, between entries 6341 and 6342; #441 IW 6845 wahm
Muhammad ibn Musa al-Khurasani — target entry 6340 itself, between
entries 6341 and 6342; #442 IW 6849 referral Muhammad ibn Maysara —
target covered <- 6422, between entries 6344 and 6345; #443 IW 6850
referral Muhammad ibn Maysara is Ibn Abi Hafsa — target covered <-
959, between entries 6344 and 6345; #444 IW 6851 referral Muhammad
ibn Maymun ibn Musayka — target covered <- 6404, between entries
6344 and 6345) + 0 skipped.
Offsets (from the live heads): TK = entry - 696 (6333-6351), then
TK = entry - 697 (6353-6354) after deferred 6352; IW = TK + 1197
(6333), then + 1198 (6334-6341) after break #439, then + 1200
(6342-6344) after breaks #440 and #441, then + 1203 (6345-6354)
after breaks #442, #443 and #444; Shamela 435 (6333-6344), 436
(6345-6354).
Next break #445 (IW 6864 referral Muhammad ibn Abi Nu'aym al-Wasiti —
target entry 6337 itself, between entries 6358 and 6359); next
deferral #231; active deferrals 228 (227 + #230).
Boundary for batch 410 (live survey 409, estimated until 410 coverage
check): 6355 new TK 5658/IW 6861 Muhammad ibn al-Nadr ibn Musawir;
6356 new TK 5659/IW 6862 Muhammad ibn al-Nu'man ibn Bashir; 6357
deferred by name #231 (no TK); 6358 new TK 5660/IW 6863 Muhammad ibn
Nu'aym al-Mujmir; break #445 IW 6864 (between 6358 and 6359); 6359
covered <- 1584; 6360 deferred by name #232 (no TK); 6361 new TK
5662/IW 6866 Muhammad ibn Hashim ibn Sa'id; 6362 new TK 5663/IW 6867
Muhammad ibn Hadiya; 6363 new TK 5664/IW 6868 Muhammad ibn Hisham ibn
Shabib; 6364 new TK 5665/IW 6869 Muhammad ibn Hisham al-Talaqani;
6365 new TK 5666/IW 6870 Muhammad ibn Hammam; 6366 new TK 5667/IW
6871 Muhammad ibn Hilal; break #446 IW 6872 (wahm Muhammad ibn Hilal
from Abd Allah ibn Idris — target Abu Kurayb covered <- 101, between
entries 6366 and 6367); 6367 new TK 5668/IW 6873 Muhammad ibn
al-Haytham ibn Hammad.
COORDINATOR DECISION (409): no display-caveat phrase in any alert
note.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see 399/400/
402/403/404/405/406/407/408 precedents; notably mere «ذكره ابن حبان في
كتاب الثقات» alone = masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/409/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/409/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/409/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/409/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6334, 6336, 6337, 6338]
assert [r['entry'] for r in B] == [6339, 6340, 6341, 6342]
assert [r['entry'] for r in C] == [6343, 6344, 6345, 6346]
assert [r['entry'] for r in D] == [6347, 6350, 6351, 6354]

MAP = {
    6334: (6613, 5638, 6836, 435, 1198),
    6336: (6614, 5640, 6838, 435, 1198),
    6337: (6615, 5641, 6839, 435, 1198),
    6338: (6616, 5642, 6840, 435, 1198),
    6339: (6617, 5643, 6841, 435, 1198),
    6340: (6618, 5644, 6842, 435, 1198),
    6341: (6619, 5645, 6843, 435, 1198),
    6342: (6620, 5646, 6846, 435, 1200),
    6343: (6621, 5647, 6847, 435, 1200),
    6344: (6622, 5648, 6848, 435, 1200),
    6345: (6623, 5649, 6852, 436, 1203),
    6346: (6624, 5650, 6853, 436, 1203),
    6347: (6625, 5651, 6854, 436, 1203),
    6350: (6626, 5654, 6857, 436, 1203),
    6351: (6627, 5655, 6858, 436, 1203),
    6354: (6628, 5657, 6860, 436, 1203),
}
ORDER = [6334, 6336, 6337, 6338, 6339, 6340, 6341, 6342,
         6343, 6344, 6345, 6346, 6347, 6350, 6351, 6354]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 409): to be filled after reading the part reports — no non-thabit dropped unless a part documents one by name.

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

assert [r['n'] for r in trimmed] == list(range(6613, 6629)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch409.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch409_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE409 OK')

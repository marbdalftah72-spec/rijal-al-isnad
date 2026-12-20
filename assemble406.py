"""Assemble batch 406 from part drafts A (6260, 6261, 6266)
+ B (6267, 6268, 6269) + C (6270, 6271, 6272)
+ D (6273, 6274, 6276) + E (6278, 6279, 6280, 6281).
Composition (live survey tmp/405/survey_heads.md + coverage406.py, run by the
coordinator 2026-12-07 on 6,481 deduped records — hits identical to the 405
survey's direct-read adjudications, no new hit from batch 405):
sweep entries 6259-6281 (23 entries): 16 new 6565-6580 (sequential, NO
vacant number) + 4 covered (6262 Muhammad ibn al-Mubarak al-Suri <-
1324 batch 82 — audit 82 line 82 ties it to entry 6262 explicitly;
6263 Muhammad ibn al-Mutawakkil (Ibn Abi al-Sari) <- 1446 batch 90 —
audit 90 line 20 ties it to entry 6263 explicitly; 6264 Muhammad ibn
al-Muthanna Abu Musa al-Zaman <- 103 batch 7 — audit 7 line 42; 6265
Muhammad ibn Muhabbib <- 1346 batch 84 — audit 84 line 18 ties it to
entry 6265 explicitly) + 3 deferred by name (6259 Muhammad al-Akbar the
Sahabi, brother of Ka'b ibn Malik — no TK; deferred #219; 6275 Muhammad
ibn Muhammad ibn al-Nu'man ibn Shibl al-Bahili — no TK; deferred #220;
6277 Muhammad ibn Abi Muhammad al-Madani, shaykh of Abd al-Razzaq — no TK;
deferred #221) + 2 breaks in range (#432 IW 6764 referral Kanasa, target
covered <- 1255; #433 IW 6770 referral Abi al-Majlid, target covered <-
4471) + #434 (IW 6782 referral Madwayh, target covered <- 6145) and #435
(IW 6785 referral Marzuq al-Bahili, target is entry 6271 itself) between
entries + 0 skipped.
CORRECTION TO THE BRIEF (part A, live bodies): break #433 sits BETWEEN
entries 6264 and 6265 — the live IW 6770 (unnumbered) lies between IW 6769
(TK 5579 = entry 6264) and IW 6771 (TK 5580 = entry 6265), and the live
Taqrib text puts the referral between entries 6264 and 6265; the survey's
own offset table already changes (+1190 -> +1191) at 6265. The task brief's
"between 6265 and 6266" is wrong; 6567's numbering alert records the
corrected position. Composition is unchanged.
Offsets (from the live heads): TK = entry - 685 (6260-6274), then
TK = entry - 686 (6276) after deferred 6275, then TK = entry - 687
(6278-6281) after deferred 6277; IW = TK + 1190 (6260-6264) after break
#432, then + 1191 (6265-6276) after break #433, then + 1192 (6278-6279)
after break #434, then + 1193 (6280-6281) after break #435; Shamela 430
(6260-6261), 431 (6266-6278), 432 (6279-6281).
Next break #436 (IW 6791 wahm Muhammad ibn Marwan from Ibn Abi Razma —
target Sa'id ibn Marwan covered <- 3568); next deferral #222; active
deferrals 219 (216 + #219 + #220 + #221).
Boundary for batch 407 (live survey 405): 6282 new TK 5595/IW 6788
Muhammad ibn Marwan ibn Qudama al-Uqayli; 6283 new TK 5596/IW 6789
Muhammad ibn Marwan al-Dhuhli; 6284 new TK 5597/IW 6790 Muhammad ibn
Marwan ibn Abd Allah al-Suddi al-Asghar; 6285 new TK 5598/IW 6792
Muhammad ibn Muzahim al-Amiri.
COORDINATOR DECISION (406): no display-caveat phrase in any alert note.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field reads
after assembly (parts' counts are NOT trusted — see 399/400/402/403/404/405
precedents; notably mere «ذكره ابن حبان في كتاب الثقات» alone = masugh,
coordinator rule 399 — part A's «ملفوظ» for 6565 on Ibn Hibban alone is
wrong and will be corrected, as is part B's «ملفوظ» for 6570).
ASSEMBLE_FIX 1 (6577, documentation only, no data change): the trim
dropped 8+8 and swapped the chain ends in as 6th members (Abd Allah ibn
Isa al-Khazzaz 6th shaykh, Muhammad ibn Harun al-Ruyani 6th talmid) per
rule 396 — documented by name in the «القائمتان» note.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/406/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/406/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/406/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/406/D/draft.json', encoding='utf-8'))
E = json.load(open(f'{root}/tmp/406/E/draft.json', encoding='utf-8'))
assert len(A) == 3 and len(B) == 3 and len(C) == 3 and len(D) == 3 and len(E) == 4, (len(A), len(B), len(C), len(D), len(E))
assert [r['entry'] for r in A] == [6260, 6261, 6266]
assert [r['entry'] for r in B] == [6267, 6268, 6269]
assert [r['entry'] for r in C] == [6270, 6271, 6272]
assert [r['entry'] for r in D] == [6273, 6274, 6276]
assert [r['entry'] for r in E] == [6278, 6279, 6280, 6281]

MAP = {
    6260: (6565, 5575, 6765, 430, 1190),
    6261: (6566, 5576, 6766, 430, 1190),
    6266: (6567, 5581, 6772, 431, 1191),
    6267: (6568, 5582, 6773, 431, 1191),
    6268: (6569, 5583, 6774, 431, 1191),
    6269: (6570, 5584, 6775, 431, 1191),
    6270: (6571, 5585, 6776, 431, 1191),
    6271: (6572, 5586, 6777, 431, 1191),
    6272: (6573, 5587, 6778, 431, 1191),
    6273: (6574, 5588, 6779, 431, 1191),
    6274: (6575, 5589, 6780, 431, 1191),
    6276: (6576, 5590, 6781, 431, 1191),
    6278: (6577, 5591, 6783, 431, 1192),
    6279: (6578, 5592, 6784, 432, 1192),
    6280: (6579, 5593, 6786, 432, 1193),
    6281: (6580, 5594, 6787, 432, 1193),
}
ORDER = [6260, 6261, 6266, 6267, 6268, 6269, 6270, 6271,
         6272, 6273, 6274, 6276, 6278, 6279, 6280, 6281]
seq = A + B + C + D + E
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 406): all dropped relations are thabit; the only non-thabit in the batch (Anas 6565, al-Bara' 6566, both mukhtalaf) sit IN the boxes.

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

assert [r['n'] for r in trimmed] == list(range(6565, 6581)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch406.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch406_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE406 OK')

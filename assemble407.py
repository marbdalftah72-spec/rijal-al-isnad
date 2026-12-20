"""Assemble batch 407 from part drafts A (6282, 6283, 6284, 6285)
+ B (6286, 6290, 6292, 6295) + C (6298, 6299, 6301, 6302)
+ D (6306, 6308, 6309, 6310).
Composition (live survey tmp/407/survey_heads.md + coverage407.py /
coverage407_supp.py, run by the survey 2026-12-07 on 6,497 deduped
records — every hit adjudicated by direct read in the main file +
its audit line):
sweep entries 6282-6310 (29 entries): 16 new 6581-6596 (sequential, NO
vacant number) + 8 covered (6288 Muhammad ibn Mas'ud al-Nisaburi <-
1558 batch 97 — audit 97 line 23 ties it to entry 6288 explicitly;
6291 Muhammad ibn Muslim ibn Tadrus Abu al-Zubayr al-Makki <- 71 batch
5 — audit 5 section 71 ties IW 6796/TK 5602; 6293 Muhammad ibn Muslim
al-Ta'ifi <- 1075 batch 67 — audit 67 line 27 ties it to entry 6293
explicitly; 6296 Muhammad ibn Muslim ibn Shihab al-Zuhri <- 9 batch 1
— audit 1 section 9, death 125 per Taqrib; 6297 Muhammad ibn Muslim
ibn Uthman Ibn Wara <- 1635 batch 102 — audit 102 lines 20 and 41 tie
it to entry 6297 explicitly; 6300 Muhammad ibn Maslama al-Ansari <-
453 batch 28 — audit 28 line 23 ties it to entry 6300 explicitly;
6304 Muhammad ibn Musaffa <- 1515 batch 94 — audit 94 lines 71-72
cite TK 5613 and IW 6808; 6305 Muhammad ibn Mutarrif <- 1008 batch 62
— audit 62 line 113 ties it to entry 6305 explicitly) + 5 deferred by
name (6287 Muhammad ibn Muzahim, brother of al-Dahhak — no TK;
deferred #222; 6289 Muhammad ibn Mas'ud from Abd al-Rahman ibn Mahdi
— no TK; deferred #223; 6294 Muhammad ibn Muslim al-Ta'ifi, the
later one — no TK; deferred #224; 6303 Muhammad ibn Mus'ab
al-San'ani — no TK; deferred #225; 6307 Muhammad ibn Mu'adh ibn
Muhammad ibn Ubayy ibn Ka'b — no TK; deferred #226) + 2 breaks in
range (#436 IW 6791 wahm Muhammad ibn Marwan from Ibn Abi Razma,
target Sa'id ibn Marwan covered <- 3568; #437 IW 6802 Muhammad ibn
Muslim ibn Mihran, referred to Muhammad ibn Ibrahim ibn Muslim,
target covered <- 6137) + 0 skipped.
CORRECTION TO THE BRIEF (part D, live bodies + live Taqrib text):
break #438 (IW 6815, referral Muhammad ibn Abi Ma'shar — target
Muhammad ibn Najih covered <- 1625) sits BETWEEN entries 6311 and
6312 — the live IW 6815 (unnumbered) lies between IW 6814 (TK 5619 =
entry 6311) and IW 6816 (TK 5620 = entry 6312), and the live Taqrib
text puts the referral «[] محمد ابن أبي معشر هو ابن نجيح يأتي»
after 6311 and before 6312. The task brief's «between 6310 and 6311»
is wrong; 6596's numbering alert records the corrected position
(between 6311 and 6312). Composition is unchanged (the break is
outside this batch's range; it is the NEXT break, #438).
Offsets (from the live heads): TK = entry - 687 (6282-6286), then
TK = entry - 688 (6288-6289) after deferred 6287, then TK = entry -
689 (6290-6293) after deferred 6289, then TK = entry - 690 (6295-6302)
after deferred 6294, then TK = entry - 691 (6304-6306) after deferred
6303, then TK = entry - 692 (6308-6310) after deferred 6307; IW = TK
+ 1193 (6282-6284), then + 1194 (6285-6297) after break #436, then +
1195 (6298-6310) after break #437; Shamela 432 (6282-6296), 433
(6297-6310).
Next break #438 (IW 6815 referral Muhammad ibn Abi Ma'shar — target
Muhammad ibn Najih covered <- 1625, between entries 6311 and 6312);
next deferral #227; active deferrals 224 (219 + #222 + #223 + #224 +
#225 + #226).
Boundary for batch 408 (live survey 407, estimated until 408 coverage
check): 6311 new TK 5619/IW 6814 Muhammad ibn Ma'dan al-Harrani;
break #438 IW 6815 (between 6311 and 6312); 6312 new TK 5620/IW 6816
Muhammad ibn al-Mu'alla al-Hamdani; 6313 new TK 5621/IW 6817 Muhammad
ibn Ma'mar al-Qaysi; 6314 new TK 5622/IW 6818 Muhammad ibn Ma'mar
al-Hadrami; 6315 new TK 5623/IW 6819 Muhammad ibn Ma'n al-Ghifari;
6316 new TK 5624/IW 6820 Muhammad ibn al-Mughira al-Makhzumi.
COORDINATOR DECISION (407): no display-caveat phrase in any alert
note.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see 399/400/
402/403/404/405/406 precedents; notably mere «ذكره ابن حبان في كتاب
الثقات» alone = masugh, coordinator rule 399 — part A's «ملفوظ» for
6584 («ذكره ابن حبان في كتاب الثقات وقال مات سنة تسع ومائتين» — a
death year is not a rank judgement) and part D's «ملفوظ» for 6594
(«ذكره ابن حبان في كتاب الثقات وقال كان صاحب حديث» — «صاحب حديث»
is a description, not a rank judgement) are both wrong and will be
corrected; 6585's «وقال ينفرد» counts as malfuz on the «يغرب»
precedent (6462 in 399, 6571 in 406 — a bare descriptive verb from
Ibn Hibban without «ربما»).
ASSEMBLE_FIX 1 (6591, documentation only, no data change): the TK
body names no shaykh at all (114 characters, no «روى عن» list), so
shuyukh 0 and the chain is two-node [narrator, al-Nasa'i] with hi = 0
on the 2711 precedent.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/407/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/407/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/407/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/407/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6282, 6283, 6284, 6285]
assert [r['entry'] for r in B] == [6286, 6290, 6292, 6295]
assert [r['entry'] for r in C] == [6298, 6299, 6301, 6302]
assert [r['entry'] for r in D] == [6306, 6308, 6309, 6310]

MAP = {
    6282: (6581, 5595, 6788, 432, 1193),
    6283: (6582, 5596, 6789, 432, 1193),
    6284: (6583, 5597, 6790, 432, 1193),
    6285: (6584, 5598, 6792, 432, 1194),
    6286: (6585, 5599, 6793, 432, 1194),
    6290: (6586, 5601, 6795, 432, 1194),
    6292: (6587, 5603, 6797, 432, 1194),
    6295: (6588, 5605, 6799, 432, 1194),
    6298: (6589, 5608, 6803, 433, 1195),
    6299: (6590, 5609, 6804, 433, 1195),
    6301: (6591, 5611, 6806, 433, 1195),
    6302: (6592, 5612, 6807, 433, 1195),
    6306: (6593, 5615, 6810, 433, 1195),
    6308: (6594, 5616, 6811, 433, 1195),
    6309: (6595, 5617, 6812, 433, 1195),
    6310: (6596, 5618, 6813, 433, 1195),
}
ORDER = [6282, 6283, 6284, 6285, 6286, 6290, 6292, 6295,
         6298, 6299, 6301, 6302, 6306, 6308, 6309, 6310]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 407): all relations in the batch are thabit, in boxes and dropped alike.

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

assert [r['n'] for r in trimmed] == list(range(6581, 6597)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch407.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch407_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE407 OK')

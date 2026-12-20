"""Assemble batch 411 from part drafts A (6379, 6380, 6382, 6383)
+ B (6384, 6386, 6388, 6389) + C (6390, 6392, 6393, 6395)
+ D (6396, 6398, 6399, 6400).
Composition (live survey tmp/411/survey_heads.md + coverage411.py, run
by the survey 2026-12-07 on 6,561 deduped records — every hit
adjudicated by direct read in the main file + its audit line):
sweep entries 6377-6400 (24 entries): 16 new 6645-6660 (sequential, NO
vacant number) + 6 covered (6377 Muhammad ibn Wahb ibn Sa'id ibn Atiyya
<- 1393 batch 87 — audit 87 line 10 ties it to entry 6377 explicitly;
6381 Muhammad ibn Yahya ibn Hibban <- 729 batch 45 — audit 45 line 89
ties it to entry 6381 explicitly; 6385 Muhammad ibn Yahya ibn Sulayman
al-Marwazi <- 1675 batch 104 — audit 104 line 29 ties it to entry
6385 explicitly; 6387 Muhammad ibn Yahya al-Dhuhli <- 100 batch 7 —
literal identity of name/lineage/kunya/rank/tabaqa; 6391 Muhammad ibn
Yahya ibn Abi Umar al-Adani <- 1516 batch 94 — audit 94 line 79 ties
it to entry 6391 explicitly; 6394 Muhammad ibn Yahya ibn Muhammad ibn
Kathir <- 1623 batch 101 — audit 101 line 28 ties it to entry 6394
explicitly) + 2 deferred by name (6378 Muhammad ibn Wahb ibn Muslim —
no TK; deferred #233; 6397 Muhammad ibn Yazid ibn Rukana — no TK;
deferred #234) + 3 breaks in range (#449 IW 6885 referral Muhammad
ibn al-Walid al-Kindi — target covered <- 6502, between entries 6376
and 6377; #450 IW 6889 referral Muhammad ibn Yahya ibn Abi Hatim —
target entry 6389 itself (new 6652 in this batch), between entries
6380 and 6381; #451 IW 6908 referral Muhammad ibn Yazid ibn Rukana —
target covered <- 6276, between entries 6396 and 6397) + 0 skipped.
BOUNDARY CORRECTION vs audit 410 (one correction, live-proved by the
411 coverage check on the full swept range + boundary entries, rule
403): entry 6402 is COVERED <- 1533 (audit 95 line 93 ties it to entry
6402 explicitly; full «Muhammad ibn Yazid ibn Muhammad ibn Kathir ibn
Rifa'a ibn Sama'a al-Ijli al-Rifa'i al-Kufi Abu Hisham» is a literal
match), not new; 6401 is new TK 5702/IW 6912.
Offsets (from the live heads): TK = entry - 700 (6379-6382), then
- 695 (6383 alone — TK 5688 precedes TK 5687 of entry 6388, the
entry-to-TK mapping is non-monotonic here), then - 701 (6384-6388),
then - 700 (6389-6394), then - 699 (6395), then - 698 (6396), then
- 699 (6398-6400); IW = TK + 1208 (6377-6380), then + 1209 (6381-6397)
after break #450, then + 1210 (6398-6400) after break #451; Shamela
438 (6377-6387), 439 (6388-6399), 440 (6400). RULED in survey 411:
IW 6904 (TK 5695, Muhammad ibn Yahya from Yusuf ibn Abd Allah ibn
Salam) is a NUMBERED TK body with no Taqrib entry — it is Muhammad
ibn Abi Yahya 6395 himself (Taqrib bracket line says so), not a break
and not new, but it shifts TK by one (6395: TK = entry - 699); IW 6906
(TK 5697, Muhammad ibn Yazid ibn Ibrahim al-Tustari, i.e. Muhammad
ibn Sa'id ibn Yazid) is likewise numbered with no Taqrib entry — its
target is covered <- 6301, not a break and not new, but it shifts TK
by one (6396: TK = entry - 698).
SURVEY-TABLE CORRECTION (caught by parts A and B from the live pages,
confirmed by the coordinator from tmp/410/sh_438.txt and
tmp/411/verify/sh_439.txt): the survey table listed entries
6383-6387 on Shamela 439; the live pages show 438 holds entries
6375-6387 and 439 starts at 6388. The drafts already carry 438 for
6648, 6649, 6650 (and the survey's own offset line «438 (6377-6387)»
was correct). The MAP below uses the live pages.
Next break #452; next deferral #235; active deferrals 232 (230 + #233
+ #234).
Boundary for batch 412 (live survey 411, estimated until 412 coverage
check): 6401 new TK 5702/IW 6912 Muhammad ibn Yazid ibn Malik ibn
al-Khalil; 6402 covered <- 1533 (above); 6403 new TK 5704/IW 6914
Muhammad ibn Yazid al-Kila'i; 6404 new TK 5705/IW 6915 Muhammad ibn
Yazid al-Yamami; 6405 new TK 5706/IW 6916 Muhammad ibn Yazid
al-Hizami; 6406 new TK 5707/IW 6917 Muhammad ibn Yazid al-Nakha'i
[tamyiz]; 6407 new TK 5708/IW 6918 Muhammad ibn Yazid al-Hanafi
[tamyiz]; 6408 new TK 5709/IW 6919 Muhammad ibn Yazid al-Adami; 6409
new TK 5710/IW 6920 Muhammad ibn Yazid al-Rab'i (Ibn Maja); 6410 new
TK 5711/IW 6921 Muhammad ibn Yasar al-Khurasani; 6411 new TK 5712/IW
6922 Muhammad ibn Ya'qub ibn Abd al-Wahhab al-Zubayri; unnumbered IW
bodies after 6411 to be numbered as breaks by survey 412 in order:
IW 6923 (Muhammad ibn Abi Ya'qub al-Dabbi <- Muhammad ibn Abd Allah
ibn Abi Ya'qub), IW 6924 (Muhammad ibn Abi Ya'qub al-Kirmani <-
Muhammad ibn Ishaq ibn Mansur), IW 6926 (Muhammad ibn Yusuf ibn
Thabit — «yati»), IW 6934 (wahm Muhammad ibn Yunus al-Mu'addab),
IW 6938 (wahm Muhammad ibn Yunus al-Qattan), IW 6940 (Muhammad mawla
al-Mughira <- 6398 itself, new 6658 in this batch); 6412 new TK
5713/IW 6925 Muhammad ibn Ya'la al-Sulami Zanbur.
COORDINATOR DECISIONS (411): to be filled from my own full-field
reads after assembly (parts' counts are NOT trusted — see 399/400/
402/403/404/405/406/407/408/409/410 precedents; notably mere «ذكره
ابن حبان في كتاب الثقات» alone = masugh, coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/411/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/411/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/411/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/411/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6379, 6380, 6382, 6383]
assert [r['entry'] for r in B] == [6384, 6386, 6388, 6389]
assert [r['entry'] for r in C] == [6390, 6392, 6393, 6395]
assert [r['entry'] for r in D] == [6396, 6398, 6399, 6400]

MAP = {
    6379: (6645, 5679, 6887, 438, 1208),
    6380: (6646, 5680, 6888, 438, 1208),
    6382: (6647, 5682, 6891, 438, 1209),
    6383: (6648, 5688, 6897, 438, 1209),
    6384: (6649, 5683, 6892, 438, 1209),
    6386: (6650, 5685, 6894, 438, 1209),
    6388: (6651, 5687, 6896, 439, 1209),
    6389: (6652, 5689, 6898, 439, 1209),
    6390: (6653, 5690, 6899, 439, 1209),
    6392: (6654, 5692, 6901, 439, 1209),
    6393: (6655, 5693, 6902, 439, 1209),
    6395: (6656, 5696, 6905, 439, 1209),
    6396: (6657, 5698, 6907, 439, 1209),
    6398: (6658, 5699, 6909, 439, 1210),
    6399: (6659, 5700, 6910, 439, 1210),
    6400: (6660, 5701, 6911, 440, 1210),
}
ORDER = [6379, 6380, 6382, 6383, 6384, 6386, 6388, 6389,
         6390, 6392, 6393, 6395, 6396, 6398, 6399, 6400]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 411): the only non-thabit relation in the batch (Ubada ibn Nusayy, mukhtalaf, 6658) is IN the boxes; every dropped relation is thabit (verified by direct scan before assembly).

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

assert [r['n'] for r in trimmed] == list(range(6645, 6661)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch411.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch411_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE411 OK')

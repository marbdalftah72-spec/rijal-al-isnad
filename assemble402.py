"""Assemble batch 402 from part drafts A (6173, 6174, 6176, 6177)
+ B (6178, 6179, 6180, 6182) + C (6183, 6184, 6185, 6186)
+ D (6189, 6190, 6191, 6192).
Composition (live survey tmp/402/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6173-6192 (20 entries): 16 new 6500-6515 + 3 covered
(6175 al-Waqidi <- 1236 batch 77 — audit 77 line 44 ties it to entry 6175
explicitly; 6187 ibn Ata <- 750 batch 46 — audit 46 line 134 ties it to
entry 6187 explicitly; 6188 ibn Alqama <- 255 batch 16 — audit 16 line 107
ties it to entry 6188 explicitly) + 1 deferred by name (6181 Muhammad ibn
Amr ibn al-Hajjaj al-Ghazzi — a live Taqrib entry with NO numbered TK
tarjama: IW 6692 = TK 5506 and IW 6693 = TK 5507 are consecutive with no
page between; coverage check 0 hits; per protocol v3.1 he is deferred by
name #209, not written) + 2 breaks in range (#428 IW 6691 referral
«Muhammad ibn Abi Umar al-Adani huwa ibn Yahya» — target already written
<- 1516, Taqrib entry 6391, audit 94 line 77; #429 IW 6698 referral
«Muhammad ibn Amr ibn al-Abbas al-Qaluri fi al-kuna» — target in the kunya
section, not yet written, coverage 0 hits). Taqrib-only referrals are NOT
breaks («ibn Jabala yati qariban», «ibn Amr al-Ansari an abihi ... sawabuhu
ibn Imran», «ibn Amr an al-Makki ibn Ibrahim qila huwa al-Balkhi...» — no
IW page, no offset shift). No vacant number in 402 (6500-6515 sequential;
6400 stays vacant from 395).
Offsets (from the live heads): TK = entry - 674 (6173-6180), then
TK = entry - 675 (6182-6192) after the deferred 6181; IW = TK + 1185
(6173-6179), then + 1186 (6180-6186) after break #428, then + 1187
(6187-6192) after break #429; Shamela 424 (6173-6177), 425 (6178-6191),
426 (6192).
Next break #430; next deferral #210; active deferrals 207.
Boundary for batch 403: 6193 new TK 5518/IW 6706 al-Sawwaq; 6194 new
TK 5519/IW 6707 Abu Ahmad al-Balkhi (tamyiiz); 6195 new TK 5520/IW 6708
al-Hadathani; 6196 new TK 5521/IW 6709 al-Yafii; 6197 new TK 5522/IW 6710
ibn Imran ibn Abi Layla; 6198 new TK 5523/IW 6711 ibn Imran al-Ansari;
6199 new TK 5524/IW 6712 al-Hajabi; 6200 TK 5525/IW 6713 ibn Umayr
al-Muharibi (Taqrib text cut in Shamela 426 — read live in survey 403);
entries 6201+ from live Shamela 426/427 in survey 403 (IW heads alone do
not prove an entry — rule 389).
ASSEMBLE_FIX 1 (coordinator, part B set hi=1 on 6505's 2-node chain):
6505 has 0 shuyukh and 1 talmid (al-Dawraqi); his chain is [narrator,
al-Dawraqi] and the narrator is at index 0, so hi must be 0, not 1 —
the 101 precedents with hi=0 and a narrator-first chain (e.g. 2519
[Habib ibn Yasar, al-A'mash], hi=0). The chain itself and its title
(«سلسلة رواية أحمد بن إبراهيم الدورقي عن محمد بن عمر الكلابي») are
correct and unchanged.
COORDINATOR DECISION (402): no display-caveat phrase («وذيلها مقصوص...»)
in any alert note — numbering alerts carry only the arithmetic and the
neighbours; the 2-line render cap is a known defect recorded in the audit.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field reads
after assembly (parts' counts are NOT trusted — see 399/400 precedents).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/402/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/402/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/402/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/402/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6173, 6174, 6176, 6177]
assert [r['entry'] for r in B] == [6178, 6179, 6180, 6182]
assert [r['entry'] for r in C] == [6183, 6184, 6185, 6186]
assert [r['entry'] for r in D] == [6189, 6190, 6191, 6192]

MAP = {
    6173: (6500, 5499, 6684, 424, 1185),
    6174: (6501, 5500, 6685, 424, 1185),
    6176: (6502, 5502, 6687, 424, 1185),
    6177: (6503, 5503, 6688, 424, 1185),
    6178: (6504, 5504, 6689, 425, 1185),
    6179: (6505, 5505, 6690, 425, 1185),
    6180: (6506, 5506, 6692, 425, 1186),
    6182: (6507, 5507, 6693, 425, 1186),
    6183: (6508, 5508, 6694, 425, 1186),
    6184: (6509, 5509, 6695, 425, 1186),
    6185: (6510, 5510, 6696, 425, 1186),
    6186: (6511, 5511, 6697, 425, 1186),
    6189: (6512, 5514, 6701, 425, 1187),
    6190: (6513, 5515, 6702, 425, 1187),
    6191: (6514, 5516, 6703, 425, 1187),
    6192: (6515, 5517, 6704, 426, 1187),
}



ORDER = [6173, 6174, 6176, 6177, 6178, 6179, 6180, 6182,
         6183, 6184, 6185, 6186, 6189, 6190, 6191, 6192]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    assert rec['entry'] == entry, (entry, rec['entry'])
    assert rec['n'] == n, (entry, rec['n'], n)
    if n == 6505:
        assert rec['chain'] == ['محمد بن عمر الكلابي', 'أحمد بن إبراهيم الدورقي']
        assert rec['hi'] == 1
        rec['hi'] = 0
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

assert [r['n'] for r in trimmed] == list(range(6500, 6516))
json.dump(trimmed, open(f'{root}/data/batch402.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch402_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE402 OK')

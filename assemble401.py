"""Assemble batch 401 from part drafts A (6154, 6155, 6156, 6158)
+ B (6159, 6160, 6161, 6162) + C (6163, 6164, 6165, 6166)
+ D (6167, 6170, 6171, 6172).
Composition (live survey tmp/401/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6154-6172 (19 entries): 16 new 6484-6499 + 2 covered
(6157 <- 548 batch 34 — audit 34 line 83 ties it to entry 6157 explicitly;
6169 <- 1328 batch 82 — audit 82 line 106 ties it to entry 6169 explicitly)
+ 1 deferred by name (6168 Muhammad ibn Umar ibn Abi Salama — a live Taqrib
entry with NO numbered TK tarjama: IW 6679 = TK 5494 and IW 6680 = TK 5495
are consecutive with no page between, and the local printed TK text has no
tarjama for him; per protocol v3.1 he is deferred by name #208, not written)
+ 1 break in range (#427 IW 6667 referral ibn Rukana — target entry 6160,
new <- 6489 in this batch, proven by the Taqrib bracket «يأتي في محمد ابن علي
ابن يزيد ابن ركانة» + body 6667 «في ترجمة ركانة»).
No vacant number in 401 (6484-6499 sequential; 6400 stays vacant from 395).
Offsets (from the live heads): TK = entry - 673 (6156-6167), with the swap
exception 6154 <- 5482 (- 672) and 6155 <- 5481 (- 674); then TK = entry - 674
(6169-6172) after the deferred 6168; IW = TK + 1184 (6154-6155), then + 1185
(6156+) after break #427; Shamela 423 (6154-6160), 424 (6161-6172).
Next break #428; next deferral #209; active deferrals 206.
Boundary for batch 402: 6173 new TK 5499/IW 6684 ibn Mutarrif; 6174 new
TK 5500/IW 6685 ibn Hayyaj; 6175 new TK 5501/IW 6686 al-Waqidi; 6176 new
TK 5502/IW 6687 ibn al-Walid al-Kindi; 6177 new TK 5503/IW 6688 ibn al-Walid
ibn Lahiq al-Taymi (tamyiiz); entries 6178+ from live Shamela 425 in survey
402 (IW heads alone do not prove an entry — rule 389).
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field reads
after assembly (parts' counts are NOT trusted — see 399/400 precedents).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/401/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/401/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/401/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/401/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
# Part B stored its full lists in a separate file (tmp/401/B/full_lists.json,
# keyed by n) instead of embedding shuyukh_full/talamid_full in the draft —
# merge them in here so the rest of the assembly is uniform.
_Bfull = json.load(open(f'{root}/tmp/401/B/full_lists.json', encoding='utf-8'))
for _r in B:
    _fl = _Bfull[str(_r['n'])]
    _r['shuyukh_full'] = _fl['shuyukh']
    _r['talamid_full'] = _fl['talamid']
assert [r['entry'] for r in A] == [6154, 6155, 6156, 6158]
assert [r['entry'] for r in B] == [6159, 6160, 6161, 6162]
assert [r['entry'] for r in C] == [6163, 6164, 6165, 6166]
assert [r['entry'] for r in D] == [6167, 6170, 6171, 6172]

MAP = {
    6154: (6484, 5482, 6666, 423, 1184),
    6155: (6485, 5481, 6665, 423, 1184),
    6156: (6486, 5483, 6668, 423, 1185),
    6158: (6487, 5485, 6670, 423, 1185),
    6159: (6488, 5486, 6671, 423, 1185),
    6160: (6489, 5487, 6672, 423, 1185),
    6161: (6490, 5488, 6673, 424, 1185),
    6162: (6491, 5489, 6674, 424, 1185),
    6163: (6492, 5490, 6675, 424, 1185),
    6164: (6493, 5491, 6676, 424, 1185),
    6165: (6494, 5492, 6677, 424, 1185),
    6166: (6495, 5493, 6678, 424, 1185),
    6167: (6496, 5494, 6679, 424, 1185),
    6170: (6497, 5496, 6681, 424, 1185),
    6171: (6498, 5497, 6682, 424, 1185),
    6172: (6499, 5498, 6683, 424, 1185),
}


ORDER = [6154, 6155, 6156, 6158, 6159, 6160, 6161, 6162,
         6163, 6164, 6165, 6166, 6167, 6170, 6171, 6172]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    assert rec['entry'] == entry, (entry, rec['entry'])
    assert rec['n'] == n, (entry, rec['n'], n)
    # ASSEMBLE_FIX 1 (coordinator, part A reversed the chain of 6485):
    # body 6665 says he narrates FROM al-Qawariri («يروي عن: العباس بن
    # الوليد ... وعبيد الله بن عمر القواريري»), so al-Qawariri is his shaykh,
    # not his talmid; the chain must run [shaykh, narrator] with hi=1 (the
    # 6468 pattern), not [narrator, shaykh]. Part A cited precedent 2519,
    # where the second element IS a talmid (al-A'mash narrated FROM Habib) —
    # the opposite relation here.
    if n == 6485:
        assert rec['chain'] == ['محمد بن علي بن حمزة الأنصاري', 'عبيد الله بن عمر القواريري']
        assert rec['hi'] == 1
        rec['chain'] = ['عبيد الله بن عمر القواريري', 'محمد بن علي بن حمزة الأنصاري']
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

assert [r['n'] for r in trimmed] == list(range(6484, 6500))
json.dump(trimmed, open(f'{root}/data/batch401.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch401_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE401 OK')

"""Assemble batch 399 from part drafts A (6115, 6116, 6118, 6119) + B (6120-6123)
+ C (6124, 6125, 6127, 6129) + D (6130-6133).
Composition (live survey tmp/399/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6113-6133 (21 entries): 16 new 6452-6467 + 5 covered
(6113 <- 1619 batch 101 — audit 101 line 24 ties it to entry 6113 explicitly;
6114 <- 175 batch 11 — exact match name/rank/tabaqa/death 204;
6117 <- 1496 batch 93 — audit 93 line 62 ties it to entry 6117;
6126 <- 1523 batch 95 — audit 95 line 33 ties it to entry 6126;
6128 <- 1464 batch 91 — audit 91 line 22 ties it to entry 6128)
+ 0 deferred by name + 1 break in range (#422 IW 6633 referral ibn Abi Atiq
-> covered <- 6401, entry 6047, batch 395 — target proven by direct reads of
6401's full + IW 6537 head, NOT by the token-subsequence check, which missed
it because «الصديق» is absent from 6401's full and «عتيق» from the target
name) + 0 skipped without number. No vacant number in 399 (6452-6467
sequential; 6400 stays vacant from 395).
SCOPE RULING for 6124 («مد» alone): IN SCOPE — 48 delivered narrators carry
«مد» alone (2818, 3422, 3454, 3592, 3600, 3702, 3706, 3730, 3788, 3936, 3987,
4055, 4107, 4167, 4198, 4366, 4368, 4434, 4456, 4494, 4504, 4605, 4647, 4649,
4781, 4931, 4998, 5160, 5212, 5254, 5256, 5407, 5488, 5532, 5543, 5565, 5582,
5696, 5710, 5850, 5948, 5958, 6025, 6140, 6221, 6231, 6292, 6316) — so survey
398's «no recorded precedent» was a search miss (the precedent lives in the
data, not in the audit logs). 6124 new <- 6460 on the 2026-11-24 «بخ»/«كن»
ratio + the «فق» precedent (99) + these 48.
TK = entry - 674 (whole range, no deferred in range); IW = TK + 1180
(6115-6126), then + 1181 (6127-6133) after break #422; Shamela 421
(6115-6127), 422 (6129-6133). Breaks after the range: #423 IW 6643 wahm
al-Akhnasi (correct: Uthman ibn Muhammad), #424 IW 6645 referral ibn Abi
Adi -> covered <- 6133 (and <- 1168 — PRE-EXISTING DUPLICATE 1168/6133, same
man Muhammad ibn Ibrahim ibn Abi Adi, flagged for the coordinator, delivered
batches never modified). Next break #425 (IW 6659 wahm Muhammad ibn Ali ibn
Bakkar); next deferral #208; active deferrals 205. Boundary for batch 400:
6134 covered <- 1568, 6135 covered <- 1345, 6136 covered <- 237; then #423,
#424; then 6137+ new (TK 5463/IW 6646, IW = TK + 1183, then + 1184 after #425).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/399/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/399/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/399/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/399/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
# Part B stored its full lists in a separate file (tmp/399/B/full_lists.json,
# keyed by n) instead of embedding shuyukh_full/talamid_full in the draft —
# merge them in here so the rest of the assembly is uniform.
_Bfull = json.load(open(f'{root}/tmp/399/B/full_lists.json', encoding='utf-8'))
for _r in B:
    _fl = _Bfull[str(_r['n'])]
    _r['shuyukh_full'] = _fl['shuyukh']
    _r['talamid_full'] = _fl['talamid']
assert [r['entry'] for r in A] == [6115, 6116, 6118, 6119]
assert [r['entry'] for r in B] == [6120, 6121, 6122, 6123]
assert [r['entry'] for r in C] == [6124, 6125, 6127, 6129]
assert [r['entry'] for r in D] == [6130, 6131, 6132, 6133]

MAP = {
    6115: (6452, 5441, 6621, 421, 1180),
    6116: (6453, 5442, 6622, 421, 1180),
    6118: (6454, 5444, 6624, 421, 1180),
    6119: (6455, 5445, 6625, 421, 1180),
    6120: (6456, 5446, 6626, 421, 1180),
    6121: (6457, 5447, 6627, 421, 1180),
    6122: (6458, 5448, 6628, 421, 1180),
    6123: (6459, 5449, 6629, 421, 1180),
    6124: (6460, 5450, 6630, 421, 1180),
    6125: (6461, 5451, 6631, 421, 1180),
    6127: (6462, 5453, 6634, 421, 1181),
    6129: (6463, 5455, 6636, 422, 1181),
    6130: (6464, 5456, 6637, 422, 1181),
    6131: (6465, 5457, 6638, 422, 1181),
    6132: (6466, 5458, 6639, 422, 1181),
    6133: (6467, 5459, 6640, 422, 1181),
}
ORDER = [6115, 6116, 6118, 6119, 6120, 6121, 6122, 6123,
         6124, 6125, 6127, 6129, 6130, 6131, 6132, 6133]
seq = A + B + C + D
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()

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
    # ASSEMBLE_FIX 1 (coordinator, chain ends must sit in the boxes — 396 rule):
    if n == 6465:
        assert rec['chain'][0] == 'عبد الرحمن بن مهدي'
        assert rec['shuyukh'][-1]['name'] == 'بهز بن أسد العمي'
        mahdi = [s for s in rec['shuyukh_full'] if s['name'] == 'عبد الرحمن بن مهدي'][0]
        rec['shuyukh'] = rec['shuyukh'][:5] + [copy.deepcopy(mahdi)]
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
    # ASSEMBLE_FIX 1 (continued): update the القائمتان note for the swap
    if n == 6465:
        old = 'وأسقطنا من الشيوخ الحسن بن حبيب بن ندبة'
        assert old in qnote, (n, 'swap anchor missing in القائمتان note')
        qnote = qnote.replace(old, 'وأسقطنا من الشيوخ بهز بن أسد العمي والحسن بن حبيب بن ندبة')
        old2 = 'وسلمة بن سعيد بن عطية البصري وعبد الرحمن بن مهدي وعبد السلام بن هاشم البزاز'
        assert old2 in qnote, (n, 'swap anchor 2 missing in القائمتان note')
        qnote = qnote.replace(old2, 'وسلمة بن سعيد بن عطية البصري وعبد السلام بن هاشم البزاز')
        old3 = 'والكامل في الأرشيف قبل القطع'
        assert old3 in qnote, (n, 'swap anchor 3 missing in القائمتان note')
        qnote = qnote.replace(old3, 'وأدخلنا عبد الرحمن بن مهدي طرف السلسلة سادس الشيوخ مكان بهز بن أسد العمي والكامل في الأرشيف قبل القطع')
        q[0]['note'] = qnote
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

assert [r['n'] for r in trimmed] == list(range(6452, 6468))
json.dump(trimmed, open(f'{root}/data/batch399.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch399_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE399 OK')

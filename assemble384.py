#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 384 from assembler drafts A (5802-5804, 5806-5809) + B (5810-5817).
Composition (live survey tmp/384/survey_heads.md, corrected 2026-12-07 by the
coordinator after assembler A's evidence): sweep entries 5802-5818
(17 entries): 15 new 6212-6214, 6216-6227 + 2 covered (5805 محمد بن حرب
الخولاني الأبرش <- 1150 batch 71 — main file batch71.json + audit line 124;
5818 محمد بن الحسن بن عمران <- 1183 batch 73) + 0 deferred by name + 0 breaks.
6215 stays VACANT (no renumbering — the numbers were assigned at briefing
and built into both drafts' records and alert notes; precedent 4901/6144/
6159/6181/6183). The coordinator's first correction (5805 new, 5818 covered
only) was WRONG: it came from a coverage universe built with setdefault over
unsorted glob, so the stale temporary 1150 in batch71_partD.json (الفضل بن
موسى — renumbered to 1156 in batch 72) shadowed the real 1150 in batch71.json.
Lesson: coverage universes must give main batch<N>.json precedence over
_part* files (load parts first, mains overwrite), and every covered-claim
number must be verified in the MAIN batch file + its audit.
TK = entry - 667 throughout; IW = TK + 1135 throughout (after breaks
#371/#372 in 383); Shamela 399 (5802-5812), 400 (5813-5818).
Next break 373; next deferral #199; active deferrals 196.
Boundary (for batch 385): entry 5819 محمد بن الحسن بن هلال
(TK 5152, IW 6287, new candidate, no coverage hits); break candidates
#373 IW 6289 (وهم الزعفراني, no TK) and #374 IW 6292 (إحالة السمناني,
no TK); swap 5824 <-> TK 5158 / IW 6295 and 5825 <-> TK 5157 / IW 6294.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/384/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/384/B/draft.json', encoding='utf-8'))
assert len(A) == 7 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5802, 5803, 5804, 5806, 5807, 5808, 5809]
assert [r['entry'] for r in B] == [5810, 5811, 5812, 5813, 5814, 5815, 5816, 5817]

# entry -> (n, TK, IW, Shamela, IW-offset); 5805 covered <- 1150 (no new
# number); 5818 covered <- 1183 (no new number); 6215 stays VACANT.
MAP = {
    5802: (6212, 5135, 6270, 399, 1135),
    5803: (6213, 5136, 6271, 399, 1135),
    5804: (6214, 5137, 6272, 399, 1135),
    5806: (6216, 5139, 6274, 399, 1135),
    5807: (6217, 5140, 6275, 399, 1135),
    5808: (6218, 5141, 6276, 399, 1135),
    5809: (6219, 5142, 6277, 399, 1135),
    5810: (6220, 5143, 6278, 399, 1135),
    5811: (6221, 5144, 6279, 399, 1135),
    5812: (6222, 5145, 6280, 399, 1135),
    5813: (6223, 5146, 6281, 400, 1135),
    5814: (6224, 5147, 6282, 400, 1135),
    5815: (6225, 5148, 6283, 400, 1135),
    5816: (6226, 5149, 6284, 400, 1135),
    5817: (6227, 5150, 6285, 400, 1135),
}
ORDER = [5802, 5803, 5804, 5806, 5807, 5808, 5809,
         5810, 5811, 5812, 5813, 5814, 5815, 5816, 5817]
seq = A + B
assert len(seq) == 15, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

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
    # chain neighbours must be in the boxes; for a Sahabi's long isnad
    # chain (6212, precedent 1738) the head is 'رسول الله' while the box
    # says 'النبي محمد', and the tail is not a direct talmid — so check
    # the neighbours of hi, not the ends.
    _sh = [s['name'] for s in rec['shuyukh']]
    _ta = [t['name'] for t in rec['talamid']]
    if rec['hi'] > 0:
        assert rec['chain'][rec['hi'] - 1] in _sh or (
            rec['chain'][rec['hi'] - 1] == 'رسول الله' and 'النبي محمد' in _sh), (n, 'chain head not in shuyukh box', rec['chain'])
    if rec['hi'] < len(rec['chain']) - 1:
        assert rec['chain'][rec['hi'] + 1] in _ta, (n, 'chain next not in talamid box', rec['chain'])
    for s in rec['shuyukh'] + rec['talamid']:
        assert s['status'] in ('thabit', 'mukhtalaf', 'mursal'), (n, s)
    full_sh = [s['name'] for s in rec['shuyukh_full']]
    full_ta = [t['name'] for t in rec['talamid_full']]
    box_sh = [s['name'] for s in rec['shuyukh']]
    box_ta = [t['name'] for t in rec['talamid']]
    # boxes must follow al-Mizzi's tarjama order (the full-list order)
    for kind, fl, bx in (('shuyukh', full_sh, box_sh), ('talamid', full_ta, box_ta)):
        idx = [fl.index(b) for b in bx]
        assert idx == sorted(idx), (n, kind, 'box order violates al-Mizzi order')
    drop_sh = [x for x in full_sh if x not in box_sh]
    drop_ta = [x for x in full_ta if x not in box_ta]
    dropped_status = {s['name']: s['status'] for s in rec['shuyukh_full'] + rec['talamid_full']}
    for x in drop_sh + drop_ta:
        assert dropped_status[x] == 'thabit', (n, 'non-thabit dropped:', x, dropped_status[x])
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

assert [r['n'] for r in trimmed] == [6212, 6213, 6214, 6216, 6217, 6218, 6219,
                                     6220, 6221, 6222, 6223, 6224, 6225, 6226, 6227]
json.dump(trimmed, open(f'{root}/data/batch384.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch384_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE384 OK')

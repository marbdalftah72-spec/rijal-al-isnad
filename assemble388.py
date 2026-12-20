#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 388 from assembler drafts A (5880, 5882, 5883, 5884, 5885, 5886, 5890, 5891) + B (5893, 5894, 5895, 5896, 5897, 5898, 5899, 5900).
Composition (live survey tmp/388/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5880-5900 (21 entries): 16 new 6276-6291 + 5 covered
(5881 <- 1481 batch 92 — audit 92 line 27; 5887 <- 1441 batch 90 — audit 90
line 15 ties it to entry 5887; 5888 <- 772 batch 48 — audit 48 lines 40/42;
5889 <- 884 batch 55 — audit 55 line 29; 5892 <- 713 batch 44 — audit 44
lines 93/95) + 0 deferred by name + 2 breaks #384-#385 (#384 IW 6360
محمد بن الرومي هو ابن عمر إحالة بلا TK; #385 IW 6377 محمد بن سابور الرقي
هو ابن عبد الله بن سابور إحالة بلا TK).
No vacant number in 388 (6276-6291 sequential).
TK = entry - 666 (5880-5890), - 667 (5891-5900, after entries 5890+5891
shared TK 5224); IW = TK + 1144 (5880-5881), + 1145 (5882-5890, after
break #384), + 1146 (5891-5897, after the shared TK), + 1147 (5898-5900,
after break #385); Shamela 404 (5880-5886), 405 (5888-5900). Next break
386; next deferral #199; active deferrals 196.
Boundary (for batch 389): entry 5901 محمد بن سعد بن أبي وقاص (covered
<- 899 batch 56 — audit 56 line 24 ties it to entry 5901) + 5902 new
(TK 5235, IW 6382) + break #386 (IW 6383 محمد بن أبي السري هو ابن
المتوكل — person already written as 1446 in batch 90; record 6263
covered <- 1446 when reached; precedent #376 in batch 385) + 5903 new
(TK 5236, IW 6384) + 5904 covered <- 1390 (batch 86, كاتب الواقدي).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/388/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/388/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5880, 5882, 5883, 5884, 5885, 5886, 5890, 5891]
assert [r['entry'] for r in B] == [5893, 5894, 5895, 5896, 5897, 5898, 5899, 5900]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5881<-1481,
# 5887<-1441, 5888<-772, 5889<-884, 5892<-713) take no new number;
# breaks #384-#385 take no number.
MAP = {
    5880: (6276, 5214, 6358, 404, 1144),
    5882: (6277, 5216, 6361, 404, 1145),
    5883: (6278, 5217, 6362, 404, 1145),
    5884: (6279, 5218, 6363, 404, 1145),
    5885: (6280, 5219, 6364, 404, 1145),
    5886: (6281, 5220, 6365, 404, 1145),
    5890: (6282, 5224, 6369, 405, 1145),
    5891: (6283, 5224, 6370, 405, 1146),
    5893: (6284, 5226, 6372, 405, 1146),
    5894: (6285, 5227, 6373, 405, 1146),
    5895: (6286, 5228, 6374, 405, 1146),
    5896: (6287, 5229, 6375, 405, 1146),
    5897: (6288, 5230, 6376, 405, 1146),
    5898: (6289, 5231, 6378, 405, 1147),
    5899: (6290, 5232, 6379, 405, 1147),
    5900: (6291, 5233, 6380, 405, 1147),
}
ORDER = [5880, 5882, 5883, 5884, 5885, 5886, 5890, 5891,
         5893, 5894, 5895, 5896, 5897, 5898, 5899, 5900]
seq = A + B
assert len(seq) == 16, len(seq)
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

assert [r['n'] for r in trimmed] == list(range(6276, 6292))
json.dump(trimmed, open(f'{root}/data/batch388.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch388_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE388 OK')

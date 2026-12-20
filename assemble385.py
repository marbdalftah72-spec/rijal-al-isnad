#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 385 from assembler drafts A (5819, 5822-5825, 5827, 5828, 5830) + B (5831-5833, 5836, 5838, 5840, 5842, 5843).
Composition (live survey tmp/385/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5819-5843 (25 entries): 16 new 6228-6243 + 9 covered
(5820 <- 1184 batch 73; 5821 <- 1592 batch 99; 5826 <- 959 batch 59;
5829 <- 1632 batch 101; 5834 <- 1483 batch 92; 5835 <- 1145 batch 71;
5837 <- 1169 batch 73; 5839 <- 665 batch 41 — wahm page IW 6310, الصواب محمد بن جبير بن مطعم,
precedent 5706<-6127 in 379; 5841 <- 95 batch 6 — أبو معاوية الضرير)
+ 0 deferred by name + 5 breaks #373-#377 (#373 IW 6289 وهم الزعفراني;
#374 IW 6292 إحالة السمناني; #375 IW 6306 وهم المحاربي; #376 IW 6310 وهم حنين;
#377 IW 6313 إحالة جبلة). No vacant number in 385 (6228-6243 sequential).
TK = entry - 667 throughout except the 5824/5825 swap (5824 <-> TK 5158,
5825 <-> TK 5157) and post-#376 (5840-5843: TK = entry - 668, no numbered
tarjama for 5839); IW = TK + 1135 (5819-5820), + 1136 (5821-5822),
+ 1137 (5823-5835), + 1138 (5836-5838), + 1139 (5840-5841), + 1140 (5842-5843);
Shamela 400 (5819-5828), 401 (5829-5843). Next break 378; next deferral #199;
active deferrals 196. Boundary (for batch 386): entry 5844 محمد بن خالد بن خلي
الكلاعي (TK 5176, IW 6316; Shamela 402 to fetch).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/385/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/385/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5819, 5822, 5823, 5824, 5825, 5827, 5828, 5830]
assert [r['entry'] for r in B] == [5831, 5832, 5833, 5836, 5838, 5840, 5842, 5843]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5820<-1184,
# 5821<-1592, 5826<-959, 5829<-1632, 5834<-1483, 5835<-1145, 5837<-1169,
# 5839<-665, 5841<-95) take no new number; breaks #373-#377 take no number.
MAP = {
    5819: (6228, 5152, 6287, 400, 1135),
    5822: (6229, 5155, 6291, 400, 1136),
    5823: (6230, 5156, 6293, 400, 1137),
    5824: (6231, 5158, 6295, 400, 1137),
    5825: (6232, 5157, 6294, 400, 1137),
    5827: (6233, 5160, 6297, 400, 1137),
    5828: (6234, 5161, 6298, 400, 1137),
    5830: (6235, 5163, 6300, 401, 1137),
    5831: (6236, 5164, 6301, 401, 1137),
    5832: (6237, 5165, 6302, 401, 1137),
    5833: (6238, 5166, 6303, 401, 1137),
    5836: (6239, 5169, 6307, 401, 1138),
    5838: (6240, 5171, 6309, 401, 1138),
    5840: (6241, 5172, 6311, 401, 1139),
    5842: (6242, 5174, 6314, 401, 1140),
    5843: (6243, 5175, 6315, 401, 1140),
}
ORDER = [5819, 5822, 5823, 5824, 5825, 5827, 5828, 5830,
         5831, 5832, 5833, 5836, 5838, 5840, 5842, 5843]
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

assert [r['n'] for r in trimmed] == list(range(6228, 6244))
json.dump(trimmed, open(f'{root}/data/batch385.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch385_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE385 OK')

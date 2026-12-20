#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 374 from D-seed (5602, 5604), A (5605-5609),
B (5610-5614), C (5615, 5617-5619).
Composition (live-verified): entries 5602-5619 swept (18 entries):
16 new 6052-6067 + 2 covered (5603 كامل بن طلحة الجحدري <- 1421 batch 88;
5616 كثير بن العباس <- 498 batch 31) + 0 deferred by name
+ 2 new breaks: #357 IW 6060 «كثير بن جريج، أبو اليمان الرحال، يأتي في الكنى»
(referral page, no TK number); #358 IW 6068 / TK 4944 [تمييز] «كثير بن عبد الله
السامي الناجي الأبلي» (numbered tamyiz tarjama with NO Taqrib entry — Shamela
385 jumps 5613 -> 5614; per the break-#345 precedent it consumes TK 4944
and shifts the TK offset to -669 from entry 5614).
Offsets: TK = entry - 670 for 5602-5613, - 669 from 5614; IW = TK + 1123 for
5602-5606, + 1124 from 5607 (after break #357). Shamela 384 (5602), 385
(5604-5615), 386 (5617-5619).
D's remaining drafts (5620-5624) are batch-375 seed material, kept in
tmp/374/D/ untouched.
"""
import json, re, copy, sys

root = '/home/hatch/workspace/rijal_isnad'
Dseed = json.load(open(f'{root}/tmp/373/D/draft.json', encoding='utf-8'))
A = json.load(open(f'{root}/tmp/374/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/374/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/374/C/draft.json', encoding='utf-8'))
assert len(Dseed) == 4 and len(A) == 5 and len(B) == 5 and len(C) == 4, (len(Dseed), len(A), len(B), len(C))

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5602: (6052, 4932, 6055, 384, 1123),
    5604: (6053, 4934, 6057, 385, 1123),
    5605: (6054, 4935, 6058, 385, 1123),
    5606: (6055, 4936, 6059, 385, 1123),
    5607: (6056, 4937, 6061, 385, 1124),
    5608: (6057, 4938, 6062, 385, 1124),
    5609: (6058, 4939, 6063, 385, 1124),
    5610: (6059, 4940, 6064, 385, 1124),
    5611: (6060, 4941, 6065, 385, 1124),
    5612: (6061, 4942, 6066, 385, 1124),
    5613: (6062, 4943, 6067, 385, 1124),
    5614: (6063, 4945, 6069, 385, 1124),
    5615: (6064, 4946, 6070, 385, 1124),
    5617: (6065, 4948, 6072, 386, 1124),
    5618: (6066, 4949, 6073, 386, 1124),
    5619: (6067, 4950, 6074, 386, 1124),
}
ORDER = [5602, 5604, 5605, 5606, 5607, 5608, 5609, 5610, 5611, 5612, 5613,
         5614, 5615, 5617, 5618, 5619]
# D-seed contributes records 3rd and 4th (5602, 5604); A/B/C in entry order
seq = Dseed[2:] + A + B + C
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    # normalize companion tabaqa to the batch-372 wording
    if rec['tabaqa'] in ('الأولى', 'الطبقة الأولى ـ الصحابة'):
        rec['tabaqa'] = 'الطبقة الأولى، الصحابة'
    rec['n'] = n
    assert rec['gauge'] == 0
    assert len(rec['shuyukh']) <= 6 and len(rec['talamid']) <= 6, (n, len(rec['shuyukh']), len(rec['talamid']))
    assert 'shuyukh_full' in rec and 'talamid_full' in rec
    # numbering alert must carry the live numbers
    num = rec['alerts'][0]
    assert num['name'] == 'ترقيم تراجم المزي والتقريب', (n, num['name'])
    note = num['note']
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, 'numbering alert missing', tok, note)
    assert 'يساوي' in note or 'تساوي' in note, (n, note)
    # chain endpoints must be in their boxes
    assert rec['chain'][rec['hi']] == rec['name'], n
    assert rec['chain'][0] in [s['name'] for s in rec['shuyukh']] or len(rec['shuyukh']) == 0, (n, 'chain head not in shuyukh box', rec['chain'])
    assert rec['chain'][-1] in [t['name'] for t in rec['talamid']] or len(rec['talamid']) == 0, (n, 'chain tail not in talamid box', rec['chain'])
    # every non-thabit relation must stay in its box
    for s in rec['shuyukh'] + rec['talamid']:
        assert s['status'] in ('thabit', 'mukhtalaf', 'mursal'), (n, s)
    # dropped names (full minus box) must all be thabit and named in the القائمتان alert
    full_sh = [s['name'] for s in rec['shuyukh_full']]
    full_ta = [t['name'] for t in rec['talamid_full']]
    box_sh = [s['name'] for s in rec['shuyukh']]
    box_ta = [t['name'] for t in rec['talamid']]
    drop_sh = [x for x in full_sh if x not in box_sh]
    drop_ta = [x for x in full_ta if x not in box_ta]
    dropped_status = {s['name']: s['status'] for s in rec['shuyukh_full'] + rec['talamid_full']}
    for x in drop_sh + drop_ta:
        assert dropped_status[x] == 'thabit', (n, 'non-thabit dropped:', x, dropped_status[x])
    q = [a for a in rec['alerts'] if a['name'] == 'القائمتان']
    assert q, (n, 'no القائمتان alert')
    qnote = q[0]['note']
    # counts are numeric in the standard form; a 0/1 list may be worded
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, 'counts missing in القائمتان alert')
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, 'dropped name not documented:', x)
    # trimmed record: drop the _full keys
    trec = copy.deepcopy(rec)
    del trec['shuyukh_full'], trec['talamid_full']
    trimmed.append(trec)
    # full archive: same keys, but shuyukh/talamid hold the COMPLETE lists
    frec = copy.deepcopy(rec)
    frec['shuyukh'] = frec.pop('shuyukh_full')
    frec['talamid'] = frec.pop('talamid_full')
    full.append(frec)
    print(f"{n} entry {entry} TK {tk} IW {iw} Sh {sh} +{off} :: {rec['name']} | sh {len(box_sh)}/{len(full_sh)} ta {len(box_ta)}/{len(full_ta)} dropped {len(drop_sh)+len(drop_ta)} | alerts {len(rec['alerts'])}")

assert [r['n'] for r in trimmed] == list(range(6052, 6068))
json.dump(trimmed, open(f'{root}/data/batch374.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch374_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# counts for the audit log (coordinator's own reading)
def jarh_kind(r):
    return 'غير مذكور' if r['jarh'].strip() == 'غير مذكور' else 'مذكور'
jk = [jarh_kind(r) for r in trimmed]
print('jarh: مذكور', jk.count('مذكور'), '| غير مذكور', jk.count('غير مذكور'))
print('  مذكور:', [r['n'] for r in trimmed if jarh_kind(r) == 'مذكور'])
print('  غير مذكور:', [r['n'] for r in trimmed if jarh_kind(r) == 'غير مذكور'])
tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE374 OK')

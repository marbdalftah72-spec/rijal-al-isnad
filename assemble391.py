#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 391 from assembler drafts A (5943, 5944, 5946, 5948, 5949, 5951, 5952, 5953) + B (5954, 5955, 5956, 5957, 5959, 5960, 5961, 5963).
Composition (live survey tmp/391/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 5942-5963 (22 entries): 16 new 6324-6339 + 5 covered
(5942 <- 849 batch 53 — audit 53 line 14 ties it to entry 5942; 5945 <- 1371
batch 85; 5947 <- 30 batch 2; 5958 <- 1203 batch 75 — audit 75 line 36;
5962 <- 1616 batch 100 — audit 100 line 40) + 1 deferred by name #200
(5950 محمد بن شاذان الجوهري — ثقة، الحادية عشرة، تمييز بلا رمز، بلا ترجمة
في التهذيب وبلا صفحة IW) + 3 breaks #393-#395 (#393 IW 6441 محمد بن شرحبيل
أخو بني عبد الدار — إحالة بلا TK، الشخص 6190؛ #394 IW 6442 وهم محمد بن
شرحبيل — الصواب مصعب بن محمد بن شرحبيل؛ #395 IW 6447 محمد بن أبي شيبة —
إحالة بلا TK، الشخص 6132).
CORRECTIONS to batch 390's boundary note (survey 391, live-verified): 390's
resume note said 5944 new (محمد بن سويد بن سعيد الهروي) — WRONG: the live
Shamela 408 text says 5944 is محمد بن أبي سويد الثقفي الطائفي (matching IW
6429 TK 5277); the الهروي name came from the compacted summary, not a live
source. The delivered 390 data itself is sound; only the forward-looking
boundary note was wrong.
No vacant number in 391 (6324-6339 sequential).
TK = entry - 667 (5942-5949), - 668 (5951-5963, after entry 5950 consumed no TK
number); IW = TK + 1152 (5942-5956), + 1154 (5957-5960, after breaks #393-#394
consumed two IW pages with no TK number), + 1155 (5961-5963, after break #395);
Shamela 408 (5942-5946), 409 (5947-5960), 410 (5961-5963). Next break 396;
next deferral #201; active deferrals 198. Boundary for batch 392: 5964 new
(TK 5296/IW 6451), 5965 covered <- 1394, 5966 covered <- 217, 5967 new
(TK 5299/IW 6455).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/391/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/391/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5943, 5944, 5946, 5948, 5949, 5951, 5952, 5953]
assert [r['entry'] for r in B] == [5954, 5955, 5956, 5957, 5959, 5960, 5961, 5963]

# entry -> (n, TK, IW, Shamela, IW-offset); covered entries (5942<-849,
# 5945<-1371, 5947<-30, 5958<-1203, 5962<-1616) take no new number;
# breaks #393-#395 take no number; 5950 deferred by name #200 takes no number.
MAP = {
    5943: (6324, 5276, 6428, 408, 1152),
    5944: (6325, 5277, 6429, 408, 1152),
    5946: (6326, 5279, 6431, 408, 1152),
    5948: (6327, 5281, 6433, 409, 1152),
    5949: (6328, 5282, 6434, 409, 1152),
    5951: (6329, 5283, 6435, 409, 1152),
    5952: (6330, 5284, 6436, 409, 1152),
    5953: (6331, 5285, 6437, 409, 1152),
    5954: (6332, 5286, 6438, 409, 1152),
    5955: (6333, 5287, 6439, 409, 1152),
    5956: (6334, 5288, 6440, 409, 1152),
    5957: (6335, 5289, 6443, 409, 1154),
    5959: (6336, 5291, 6445, 409, 1154),
    5960: (6337, 5292, 6446, 409, 1154),
    5961: (6338, 5293, 6448, 410, 1155),
    5963: (6339, 5295, 6450, 410, 1155),
}
ORDER = [5943, 5944, 5946, 5948, 5949, 5951, 5952, 5953,
         5954, 5955, 5956, 5957, 5959, 5960, 5961, 5963]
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

assert [r['n'] for r in trimmed] == list(range(6324, 6340))
json.dump(trimmed, open(f'{root}/data/batch391.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch391_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE391 OK')

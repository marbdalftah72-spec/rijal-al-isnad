"""Assemble batch 398 from part drafts A (6093-6096) + B (6099, 6100, 6102, 6103) + C (6105-6108) + D (6109-6112).
Composition (live survey tmp/398/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6093-6112 (20 entries): 16 new 6436-6451 + 4 covered
(6097 <- 1591 batch 99 — audit 99 line 23 ties it to entry 6097 explicitly;
6098 <- 1419 batch 88 — audit 88 line 78 ties it to entry 6098; 6101 <- 1621
batch 101 — audit 101 line 26 ties it to entry 6101; 6104 <- 1624 batch 101
— audit 101 line 29 ties it to entry 6104) + 0 deferred by name + 0 breaks +
0 skipped without number. No vacant number in 398 (6436-6451 sequential;
6400 stays vacant from 395).
SURVEY CORRECTION of the 397 boundary note: it claimed 6093-6108 «all new»
— wrong in four (6097/6098/6101/6104 covered, above). The note was written
from Shamela text + bodies alone without a coverage check. Seventh coverage
error of the 6144/6159/6181/6183/6400/6074 class.
Two bracketed Taqrib referrals are NOT breaks (survey): after 6102 («[]
محمد ابن عبد الملك هو ابن أبي عبيدة يأتي») and after 6105 («[] محمد ابن
عبدة عن الدراوردي صوابه أحمد ق») — no IW body between the numbered
tarjamas (IW 6608<-6609 and 6611<-6612 are consecutive numbered), so they
are Taqrib referrals, not breaks; documented in the numbering alerts.
TK = entry - 674 (whole range); IW = TK + 1180 (whole range, no breaks in
range); Shamela 419 (6093-6095), 420 (6096-6111), 421 (6112).
Breaks after the range (classified in survey 399): #422 IW 6633 referral
ibn Abi Atiq; #423 IW 6643 wahm al-Akhnasi; #424 IW 6645 referral ibn Abi
Adi. Next break 422 (already numbered in survey); next deferral #208;
active deferrals 205. Boundary for batch 399: 6113 covered <- 1619,
6114 covered <- 175, 6115 new (TK 5441/IW 6621), 6116 new (TK 5442/IW
6622); 6124 scope question (code «مد» alone — no recorded precedent;
to be decided in survey 399).
Part C was rebuilt by a replacement agent (the first C agent was cancelled
before writing a draft); part D was completed/verified by a replacement
agent (the first D agent was cancelled after writing draft.json but before
self-check + notes).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/398/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/398/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/398/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/398/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['entry'] for r in A] == [6093, 6094, 6095, 6096]
assert [r['entry'] for r in B] == [6099, 6100, 6102, 6103]
assert [r['entry'] for r in C] == [6105, 6106, 6107, 6108]
assert [r['entry'] for r in D] == [6109, 6110, 6111, 6112]

MAP = {
    6093: (6436, 5419, 6599, 419, 1180),
    6094: (6437, 5420, 6600, 419, 1180),
    6095: (6438, 5421, 6601, 419, 1180),
    6096: (6439, 5422, 6602, 420, 1180),
    6099: (6440, 5425, 6605, 420, 1180),
    6100: (6441, 5426, 6606, 420, 1180),
    6102: (6442, 5428, 6608, 420, 1180),
    6103: (6443, 5429, 6609, 420, 1180),
    6105: (6444, 5431, 6611, 420, 1180),
    6106: (6445, 5432, 6612, 420, 1180),
    6107: (6446, 5433, 6613, 420, 1180),
    6108: (6447, 5434, 6614, 420, 1180),
    6109: (6448, 5435, 6615, 420, 1180),
    6110: (6449, 5436, 6616, 420, 1180),
    6111: (6450, 5437, 6617, 420, 1180),
    6112: (6451, 5438, 6618, 421, 1180),
}
ORDER = [6093, 6094, 6095, 6096, 6099, 6100, 6102, 6103,
         6105, 6106, 6107, 6108, 6109, 6110, 6111, 6112]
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
    # (coordinator, batch 398): no chain-end swap needed unless the
    # assemble asserts below fail — chain ends must sit in the boxes (396 rule).
    # ASSEMBLE_FIX 1 (coordinator, chain ends must sit in the boxes — 396 rule):
    if n == 6449:
        assert rec['chain'][0] == 'مالك بن أنس'
        assert rec['shuyukh'][-1]['name'] == 'صالح بن قدامة بن إبراهيم الجمحي'
        malik = [s for s in rec['shuyukh_full'] if s['name'] == 'مالك بن أنس'][0]
        rec['shuyukh'] = rec['shuyukh'][:5] + [copy.deepcopy(malik)]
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
    if n == 6449:
        old = 'وأسقطنا من الشيوخ عباس بن عبد المهيمن بن عباس بن سهل بن سعد الساعدي'
        assert old in qnote, (n, 'swap anchor missing in القائمتان note')
        qnote = qnote.replace(old, 'وأدخلنا مالك بن أنس طرف السلسلة سادس الشيوخ مكان صالح بن قدامة بن إبراهيم الجمحي وأسقطنا من الشيوخ صالح بن قدامة بن إبراهيم الجمحي وعباس بن عبد المهيمن بن عباس بن سهل بن سعد الساعدي')
        old2 = 'وعمر بن طلحة بن علقمة بن وقاص ومالك بن أنس ومحمد بن صالح بن قيس الأزرق'
        assert old2 in qnote, (n, 'swap anchor 2 missing in القائمتان note')
        qnote = qnote.replace(old2, 'وعمر بن طلحة بن علقمة بن وقاص ومحمد بن صالح بن قيس الأزرق')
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

assert [r['n'] for r in trimmed] == list(range(6436, 6452))
json.dump(trimmed, open(f'{root}/data/batch398.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch398_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE398 OK')

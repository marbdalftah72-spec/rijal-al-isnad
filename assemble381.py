#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 381 from assembler drafts A (5735, 5737, 5739-5744)
+ B (5745-5752).
Composition (live-verified by the coordinator 2026-12-06, see
tmp/381/survey_heads.md): sweep entries 5735-5752 (18 entries):
16 new 6164-6179 + 2 covered (5736 محمد بن إسماعيل بن مسلم بن أبي فديك
<- 196 batch 13 — full «محمد بن إسماعيل بن مسلم بن أبي فديك الديلي
مولاهم المدني أبو إسماعيل»، صدوق، صغار الثامنة، ت 200؛ 5738 محمد بن
إسماعيل بن يوسف السلمي الترمذي <- 1656 batch 103 — rank «ثقة حافظ لم
يتضح كلام أبي حاتم فيه»، الحادية عشرة، ت 280 — both verified directly
in their batch files) + 0 deferred by name + 0 new breaks (IW 6200-6217
consecutive, TK 5067-5084 consecutive except the 5745/5746/5747 trio).
Bracket referral with no IW number: «[] محمد ابن إسماعيل عن حفص ابن
عمر هو البخاري على الصحيح» after 5740.
TK = entry - 668 through most of the range; the تمييز trio is
non-monotonic (5745->5079, 5746->5077, 5747->5078 — take TK from the
live head); IW = TK + 1133 throughout; Shamela 394 (5735-5740),
395 (5741-5752).
5740 is NEW (independent TK 5072 tarjama) despite «يحتمل أن يكون ابن
أبي سمينة» — on the 5714/380 precedent; 5747 is NEW (independent
تمييز TK 5078) despite «يحتمل أن يكون الذي قبله» — same precedent.
5742 coverage hits 4808/6037 are other persons (descendant/relative).
Next break 370; next deferral #199; active deferrals 196.
Boundary (for batch 382): entry 5753 محمد بن أبي أيوب أبو عاصم الثقفي
(TK 5085, IW 6218, Shamela 395 — live head read in this survey);
5754 بندار (TK 5086 / IW 6219) new; 5755 (TK 5087 / IW 6220) new;
5756 <- 173 covered; 5757 <- 1426 covered; 5758 (TK 5090 / IW 6223)
new; 5759 <- 1427 covered; 5760 <- 1218 covered.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/381/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/381/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5735, 5737, 5739, 5740, 5741, 5742, 5743, 5744]
assert [r['entry'] for r in B] == [5745, 5746, 5747, 5748, 5749, 5750, 5751, 5752]

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5735: (6164, 5067, 6200, 394, 1133),
    5737: (6165, 5069, 6202, 394, 1133),
    5739: (6166, 5071, 6204, 394, 1133),
    5740: (6167, 5072, 6205, 394, 1133),
    5741: (6168, 5073, 6206, 395, 1133),
    5742: (6169, 5074, 6207, 395, 1133),
    5743: (6170, 5075, 6208, 395, 1133),
    5744: (6171, 5076, 6209, 395, 1133),
    5745: (6172, 5079, 6212, 395, 1133),
    5746: (6173, 5077, 6210, 395, 1133),
    5747: (6174, 5078, 6211, 395, 1133),
    5748: (6175, 5080, 6213, 395, 1133),
    5749: (6176, 5081, 6214, 395, 1133),
    5750: (6177, 5082, 6215, 395, 1133),
    5751: (6178, 5083, 6216, 395, 1133),
    5752: (6179, 5084, 6217, 395, 1133),
}
ORDER = [5735, 5737, 5739, 5740, 5741, 5742, 5743, 5744,
         5745, 5746, 5747, 5748, 5749, 5750, 5751, 5752]
seq = A + B
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    assert rec['entry'] == entry, (entry, rec['entry'])
    rec['n'] = n
    del rec['entry']
    if rec['tabaqa'] in ('الأولى', 'الطبقة الأولى ـ الصحابة'):
        rec['tabaqa'] = 'الطبقة الأولى، الصحابة'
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
    assert rec['chain'][0] in [s['name'] for s in rec['shuyukh']] or len(rec['shuyukh']) == 0, (n, 'chain head not in shuyukh box', rec['chain'])
    assert rec['chain'][-1] in [t['name'] for t in rec['talamid']] or len(rec['talamid']) == 0, (n, 'chain tail not in talamid box', rec['chain'])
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

assert [r['n'] for r in trimmed] == list(range(6164, 6180))
json.dump(trimmed, open(f'{root}/data/batch381.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch381_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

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
print('ASSEMBLE381 OK')

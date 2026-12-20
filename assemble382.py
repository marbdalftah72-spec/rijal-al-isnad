#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 382 from assembler drafts A (5753-5755, 5758, 5762,
5763, 5765, 5766) + B (5767-5774).
Composition (live-verified by the coordinator 2026-12-06, see
tmp/382/survey_heads.md): sweep entries 5753-5774 (22 entries):
16 new 6180-6195 + 6 covered (5756 محمد بن أبي بكر بن عوف <- 173
batch 11; 5757 محمد بن أبي بكر بن أبي شيبة <- 1426 batch 89;
5759 محمد بن أبي بكر بن محمد بن عمرو بن حزم <- 1427 batch 89;
5760 محمد بن أبي بكر بن عبد الله بن قيس بن مخرمة <- 1218 batch 76;
5761 محمد بن أبي بكر بن عبد الرحمن بن الحارث بن هشام <- 1387
batch 86 — ثقة، العاشرة، ت 234؛ 5764 محمد بن أبي بكر بن عثمان بن
سهل بن حنيف <- 360 batch 23 — «له رؤية»، الطبقة الأولى الصحابة،
ت 38 — all verified directly in their batch files) + 0 deferred
by name + 1 new break #370: TK 5093 / IW 6226 محمد بن أبي بكر
بن أبي شيبة (وهو محمد بن عبد الله) — full numbered tarjama
(روى عن يحيى بن يعلى؛ روى عنه أبو داود حديثًا واحدًا), no Taqrib
entry; Taqrib has only the bracket referral after 5760 («[]
محمد ابن أبي بكر ابن أبي شيبة هو ابن عبد الله يأتي»).
Precedent #369/#364. Also a bracket referral with no IW number
after 5773 («[] محمد ابن أبي الثلج هو ابن عبد الله يأتي»).
TK = entry - 668 through 5760, then - 667 from 5761 (after
break #370); IW = TK + 1133 throughout; Shamela 395 (5753-5757),
396 (5758-5770), 397 (5771-5774).
Next break 371; next deferral #199; active deferrals 196.
Boundary (for batch 383): entry 5775 محمد بن ثور الصنعاني
(TK 5108, IW 6241, Shamela 397); 5776 (TK 5109/IW 6242) new;
5777 (TK 5110/IW 6243) new; 5778 (TK 5111/IW 6244) new;
5779 (TK 5112/IW 6245) new.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/382/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/382/B/draft.json', encoding='utf-8'))
assert len(A) == 8 and len(B) == 8, (len(A), len(B))
assert [r['entry'] for r in A] == [5753, 5754, 5755, 5758, 5762, 5763, 5765, 5766]
assert [r['entry'] for r in B] == [5767, 5768, 5769, 5770, 5771, 5772, 5773, 5774]

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5753: (6180, 5085, 6218, 395, 1133),
    5754: (6181, 5086, 6219, 395, 1133),
    5755: (6182, 5087, 6220, 395, 1133),
    5758: (6183, 5090, 6223, 396, 1133),
    5762: (6184, 5095, 6228, 396, 1133),
    5763: (6185, 5096, 6229, 396, 1133),
    5765: (6186, 5098, 6231, 396, 1133),
    5766: (6187, 5099, 6232, 396, 1133),
    5767: (6188, 5100, 6233, 396, 1133),
    5768: (6189, 5101, 6234, 396, 1133),
    5769: (6190, 5102, 6235, 396, 1133),
    5770: (6191, 5103, 6236, 396, 1133),
    5771: (6192, 5104, 6237, 397, 1133),
    5772: (6193, 5105, 6238, 397, 1133),
    5773: (6194, 5106, 6239, 397, 1133),
    5774: (6195, 5107, 6240, 397, 1133),
}
ORDER = [5753, 5754, 5755, 5758, 5762, 5763, 5765, 5766,
         5767, 5768, 5769, 5770, 5771, 5772, 5773, 5774]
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

assert [r['n'] for r in trimmed] == list(range(6180, 6196))
json.dump(trimmed, open(f'{root}/data/batch382.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch382_full.json', 'w', encoding='utf-8'),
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
print('ASSEMBLE382 OK')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble batch 376 from seed9 (entries 5636-5648, fixed in
tmp/376/fix_seed9.py) + scout draft (entries 5650-5657, tmp/376/scout/).
Composition (live-verified by the coordinator 2026-12-06):
sweep entries 5636-5657 (22 entries): 16 new 6084-6099 + 4 covered
(5638 كريب بن أبي مسلم <- 638 batch 40; 5643 كعب بن عجرة <- 475 batch 30;
5646 كعب بن عمرو بن عباد <- 464 batch 29, as أبو اليسر;
5648 كعب بن ماتع <- 512 batch 32; 5649 كعب بن مالك <- 315 batch 20)
+ 1 deferred by name: #198 كلثوم بن جبر الخزاعي الكوفي (entry 5654,
تمييز, Taqrib entry «مقبول من الثالثة تمييز» on live Shamela 388 but NO
numbered TK tarjama: IW 6113 ends with 4985 complete, IW 6114 head is
4986 directly, raw html has zero «الخزاعي» — verified by the coordinator;
deferred by name per the بخ/كن ruling in PLAN.md, NOT skipped: the entry
HAS a Taqrib entry, so the 2026-11-19 skip rule does not apply)
+ 1 new break in range: #363 IW 6096 «كردوس بن أبي عبد الله الواسطي،
تقدم» (referral page between entries 5636/5637; the المحال إليه خلف بن
محمد بن عيسى is covered <- 1655 batch 103). No new break in the scout
range; next break 364; next deferral #199; active deferrals 196.
Offsets: TK = entry - 668 for 5636-5653, - 669 from 5655 (after the 5654
deferral consumes a Taqrib entry with no TK number); IW = TK + 1128
throughout. Shamela 387 (5636-5649), 388 (5650-5657).
Boundary: IW 6117 = TK 4989 = entry 5658 كلدة بن الحنبل;
IW 6118 = TK 4990 = entry 5659 كليب بن ذهل (both read live, no break).
Coordinator fixes applied to the seed (fix_seed9.py): renumbering of the
B/C drafts; break number 362 -> 363 in كردوس's referral alert; al-Mizzi
order restored in the boxes of 6089 and 6090 (373/374 rebuild ruling);
all 17 dropped names added to 6090's القائمتان alert.
Coordinator rulings on the scout draft (verified from the live bodies in
tmp/376/scout/body_IW.txt, read by the coordinator): 5654 deferred by
name #198 (above); 6099's Prophet relation stays mukhtalaf (disputed
companionship «يقال له صحبة», Ibn Hibban in al-Tabi'in, Taqrib «ثقة من
الثانية ويقال له صحبة» — batch-292 precedent, not mursal); hadith count
corrected to بنصه 2 / بموضوعه 1 / بلا نص 4 for the scout 7 (6098's long
Tabuk hadith is بموضوعه, not بلا نص).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
seed = json.load(open(f'{root}/tmp/376/seed9.json', encoding='utf-8'))
scout = json.load(open(f'{root}/tmp/376/scout/draft.json', encoding='utf-8'))
assert len(seed) == 9 and len(scout) == 7, (len(seed), len(scout))
assert [r['n'] for r in seed] == list(range(6084, 6093))
assert [r['n'] for r in scout] == list(range(6093, 6100))

# entry -> (n, TK, IW, Shamela, IW-offset)
MAP = {
    5636: (6084, 4968, 6095, 387, 1127),
    5637: (6085, 4969, 6097, 387, 1128),
    5639: (6086, 4971, 6099, 387, 1128),
    5640: (6087, 4972, 6100, 387, 1128),
    5641: (6088, 4973, 6101, 387, 1128),
    5642: (6089, 4974, 6102, 387, 1128),
    5644: (6090, 4976, 6104, 387, 1128),
    5645: (6091, 4977, 6105, 387, 1128),
    5647: (6092, 4979, 6107, 387, 1128),
    5650: (6093, 4982, 6110, 388, 1128),
    5651: (6094, 4983, 6111, 388, 1128),
    5652: (6095, 4984, 6112, 388, 1128),
    5653: (6096, 4985, 6113, 388, 1128),
    5655: (6097, 4986, 6114, 388, 1128),
    5656: (6098, 4987, 6115, 388, 1128),
    5657: (6099, 4988, 6116, 388, 1128),
}
ORDER = [5636, 5637, 5639, 5640, 5641, 5642, 5644, 5645, 5647,
         5650, 5651, 5652, 5653, 5655, 5656, 5657]
seq = seed + scout
assert len(seq) == 16, len(seq)
names = [r['name'] for r in seq]
print('sequence:', list(zip(ORDER, names)))

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    if rec['tabaqa'] in ('الأولى', 'الطبقة الأولى ـ الصحابة'):
        rec['tabaqa'] = 'الطبقة الأولى، الصحابة'
    assert rec['n'] == n, (entry, rec['n'], n)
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

assert [r['n'] for r in trimmed] == list(range(6084, 6100))
json.dump(trimmed, open(f'{root}/data/batch376.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch376_full.json', 'w', encoding='utf-8'),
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
print('ASSEMBLE376 OK')

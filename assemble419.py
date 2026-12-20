#!/usr/bin/env python3
"""Assemble batch 419 from part drafts A (6774-6777) + B (6778-6781)
+ C (6782-6785) + D (6786-6789).
Composition (coordinator decision — final, not to be reopened; survey
tmp/419/survey419.md + coverage419.py on the deduped universe, every
hit adjudicated by direct read in the main file + its audit line,
rule 395): sweep entries 6540-6559 (20 named entries): 16 new
6774-6789 sequential, no vacancy + 4 covered (6540 Mukhallad ibn
Yazid <- 1171 batch 73 — audit 73 line 36 «التقريب 6540»; 6545
Marrar ibn Hamawayh <- 1578 batch 98 — audit 98 line 28 «المدخل
6545»; 6547 Marthad ibn Abd Allah al-Yazani <- 594 batch 37 —
audit 37 line 93 «التقريب 6547»; 6552 Marhum ibn Abd al-Aziz <-
1105 batch 69 — audit 69 line 37 «التقريب 6552») + 0 deferred by
name + 0 breaks in range (#469 still not seen — IW 7073-7092 all
numbered tarjamas 5846-5865). 16+4+0 = 20.
CORRECTION vs the 418 estimate: the 418 survey expected the 16th
new at 6556; coverage 419 proved 6545/6547/6552 covered, so the
16th new is 6559 Marzuq Abu Abd Allah al-Madani <- 6789, and 6560/
6561 roll to 420 (6562 is covered <- 534 batch 33 — audit 33 line
88 «التقريب 6562»).
Offsets (from the live heads, survey 419): TK = entry - 697
throughout 6540-6564; IW = TK + 1227 throughout (no referral/wahm
body shifts anything); Shamela 450 (6537-6551), 451 (6552-6567+).
DISTANCE-FORMULA RULING (coordinator, batch 413): the «قبل/بعد N
مدخلا» counts entries strictly BETWEEN the break and this narrator:
«قبل» N = this entry - (first entry AFTER the break); «بعد» N =
(last entry BEFORE the break) - this entry; 0 = «قبل/بعد هذا المدخل
مباشرة». Breaks #456-#468 sit between 6421/6422, 6422/6423,
6428/6429, 6432/6433, 6442/6443, 6444/6445, 6457/6458, 6467/6468,
6493/6494, 6493/6494, 6504/6505, 6513/6514, 6525/6526. Every break
distance in all 16 records is verified arithmetically by the
assembler/auditor from the entry numbers (script-checked) — 0 errors.
MANDATORY COORDINATOR FIXES (applied here in the assemble script —
the part drafts are NOT edited):
FIX 1 (6782): hi 1 -> 0. Its chain is [مرحب أو أبو مرحب, عامر
الشعبي] with no shaykh, so the narrator is chain[0]; hi=1 made
chain[hi] the talmid. Precedent: record 2017 (batch 126), chain
[narrator, talmid], hi=0.
FIX 2 (6782): عامر الشعبي death «ت 103 هـ» -> «104 هـ» to match
the book's own delivered record 29 (batch 2, death «104 هـ»).
FIX 3 (6785): أبو نعيم الفضل بن دكين death «ت 219 هـ» -> «218 هـ»
to match the book's own delivered record 80 (batch 5, death
«218 هـ»; audit 5 line 110: «والوفاة 218 (وقيل 219) ... مطابقة»).
FIX 4 (6788): مكحول الشامي death «ت بضع عشرة ومائة» -> «112 هـ»
to match the book's own delivered record 129 (batch 9, death
«112 هـ»).
FIX 5 (6780): جريز بن عثمان death «ت 163 هـ» -> «غير مذكورة»:
the year is in NEITHER the live body IW 7079 (which gives no
talmid deaths) NOR any delivered record (no corpus hit for the
name) — ungrounded, so it is not asserted (part B flagged this
itself).
NOT FIXED (deliberate): 6788 عبد الله بن عامر stays «غير مذكورة»
although corpus record 780 (عبد الله بن عامر اليحصبي الدمشقي، مات
سنة 118) bears the same name — the live body gives no nisba, so
the identification is not proven; left for the audit to note.
Full lists: drafts carry boxes only (no shuyukh_full/talamid_full
keys). Full lists are taken from: tmp/419/A/full_lists.json
(6774-6777, dicts), data/full_lists_archive/6781_full_lists.json
(6781, name strings — dicts rebuilt from the draft boxes + corpus
death lookup for dropped names, status thabit), 6785/6788 archive
files (full records with full dict lists), and boxes themselves
where no trim occurred (6778, 6779, 6780, 6782, 6783, 6784, 6786,
6787, 6789).
Next break #469 (not yet seen); next deferral #237; active
deferrals 234 (no new deferral in 419).
"""
import json, copy, glob

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/419/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/419/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/419/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/419/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
assert [r['n'] for r in A] == [6774, 6775, 6776, 6777]
assert [r['n'] for r in B] == [6778, 6779, 6780, 6781]
assert [r['n'] for r in C] == [6782, 6783, 6784, 6785]
assert [r['n'] for r in D] == [6786, 6787, 6788, 6789]

# --- Mandatory coordinator fixes (see docstring) ---
for rec in C:
    if rec['n'] == 6782:
        assert rec['hi'] == 1 and rec['chain'][0] == rec['name'], rec['chain']
        rec['hi'] = 0  # FIX 1
        for s in rec['talamid']:
            if s['name'] == 'عامر الشعبي':
                assert s['death'] == 'ت 103 هـ', s
                s['death'] = '104 هـ'  # FIX 2
for rec in C:
    if rec['n'] == 6785:
        for t in rec['talamid']:
            if t['name'] == 'أبو نعيم الفضل بن دكين':
                assert t['death'] == 'ت 219 هـ', t
                t['death'] = '218 هـ'  # FIX 3
for rec in D:
    if rec['n'] == 6788:
        for s in rec['shuyukh']:
            if s['name'] == 'مكحول الشامي':
                assert s['death'] == 'ت بضع عشرة ومائة', s
                s['death'] = '112 هـ'  # FIX 4
for rec in B:
    if rec['n'] == 6780:
        for t in rec['talamid']:
            if t['name'] == 'جريز بن عثمان':
                assert t['death'] == 'ت 163 هـ', t
                t['death'] = 'غير مذكورة'  # FIX 5
# FIX 6 (6786): Latin «HTML» in the «انقطاع جسمه عند المزي» alert note
# («وقد تحقق مسح 419 من HTML الخام») — Latin letters are forbidden in
# visible fields; reworded in Arabic.
for rec in D:
    if rec['n'] == 6786:
        for a in rec['alerts']:
            if 'HTML' in a.get('note', ''):
                assert 'من HTML الخام' in a['note'], a['note']
                a['note'] = a['note'].replace('من HTML الخام', 'من الصفحة الخام')

# --- Full lists ---
A_full = json.load(open(f'{root}/tmp/419/A/full_lists.json', encoding='utf-8'))
full_map = {}
for n in (6774, 6775, 6776, 6777):
    full_map[n] = (A_full[str(n)]['shuyukh'], A_full[str(n)]['talamid'])
# 6781: name-string lists; rebuild dicts (box dicts for kept names,
# corpus death lookup for dropped names, status thabit throughout).
corp = {}
for f in sorted(glob.glob(f'{root}/data/batch*.json')):
    if '_part' in f or '_full' in f:
        continue
    try:
        dd = json.load(open(f))
    except Exception:
        continue
    if not isinstance(dd, list):
        continue
    for x in dd:
        if isinstance(x, dict) and x.get('name'):
            corp.setdefault(x['name'], x.get('death'))
f6781 = json.load(open(f'{root}/data/full_lists_archive/6781_full_lists.json', encoding='utf-8'))
b6781 = [r for r in B if r['n'] == 6781][0]
boxd = {s['name']: s for s in b6781['shuyukh'] + b6781['talamid']}
def dicts_for(names):
    out = []
    for nm in names:
        if nm in boxd:
            out.append(copy.deepcopy(boxd[nm]))
        else:
            out.append({'name': nm, 'death': corp.get(nm) or 'غير مذكورة', 'status': 'thabit'})
    return out
full_map[6781] = (dicts_for(f6781['shuyukh_full']), dicts_for(f6781['talamid_full']))
# 6785 / 6788: full records in the archive files.
r6785 = json.load(open(f'{root}/data/full_lists_archive/6785_full_lists.json', encoding='utf-8'))[0]
full_map[6785] = (r6785['shuyukh'], r6785['talamid'])
r6788 = json.load(open(f'{root}/data/full_lists_archive/6788_full_lists.json', encoding='utf-8'))
full_map[6788] = (r6788['shuyukh'], r6788['talamid'])
# No-trim records: full == box.
for rec in A + B + C + D:
    n = rec['n']
    if n not in full_map:
        full_map[n] = (copy.deepcopy(rec['shuyukh']), copy.deepcopy(rec['talamid']))

# keyed by n: (entry, TK, IW, Shamela, IW-offset)
MAP = {
    6774: (6541, 5844, 7071, 450, 1227),
    6775: (6542, 5845, 7072, 450, 1227),
    6776: (6543, 5846, 7073, 450, 1227),
    6777: (6544, 5847, 7074, 450, 1227),
    6778: (6546, 5849, 7076, 450, 1227),
    6779: (6548, 5851, 7078, 450, 1227),
    6780: (6549, 5852, 7079, 450, 1227),
    6781: (6550, 5853, 7080, 450, 1227),
    6782: (6551, 5854, 7081, 450, 1227),
    6783: (6553, 5856, 7083, 451, 1227),
    6784: (6554, 5857, 7084, 451, 1227),
    6785: (6555, 5858, 7085, 451, 1227),
    6786: (6556, 5859, 7086, 451, 1227),
    6787: (6557, 5860, 7087, 451, 1227),
    6788: (6558, 5861, 7088, 451, 1227),
    6789: (6559, 5862, 7089, 451, 1227),
}
ORDER = [6774, 6775, 6776, 6777, 6778, 6779, 6780, 6781,
         6782, 6783, 6784, 6785, 6786, 6787, 6788, 6789]
seq = A + B + C + D
assert [r['n'] for r in seq] == ORDER, [r['n'] for r in seq]
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()  # filled by the coordinator only if a
# dropped non-thabit relation is found and documented by name in the
# narrator's «القائمتان» alert (precedent batch 291).

trimmed, full = [], []
for rec0 in seq:
    rec = copy.deepcopy(rec0)
    n = rec['n']
    entry, tk, iw, sh, off = MAP[n]
    assert rec['gauge'] == 0
    assert len(rec['shuyukh']) <= 6 and len(rec['talamid']) <= 6, (n, len(rec['shuyukh']), len(rec['talamid']))
    rec['shuyukh_full'], rec['talamid_full'] = full_map[n]
    num = rec['alerts'][0]
    assert num['name'] == 'ترقيم تراجم المزي والتقريب', (n, num['name'])
    note = num['note']
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, 'numbering alert missing', tok, note)
    assert 'يساوي' in note or 'تساوي' in note, (n, note)
    assert len(rec['alerts']) <= 5, (n, len(rec['alerts']))
    assert rec['chain'][rec['hi']] == rec['name'], (n, 'chain[hi] != name', rec['chain'], rec['hi'])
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

assert [r['n'] for r in trimmed] == ORDER, [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch419.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch419_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE419 OK')

"""Assemble batch 403 from part drafts A (6193, 6194, 6195, 6196)
+ B (6197, 6198, 6199, 6200) + C (6201, 6203, 6205, 6207)
+ D (6209, 6210, 6211, 6212).
Composition CORRECTED (live survey tmp/403/survey_heads.md + coordinator
correction 2026-12-07 — verify403 caught 6210 covered, missed by the survey
coverage check which ran only for entries 6193-6209; see AGENTS.md lesson):
sweep entries 6193-6214 (22 entries): 16 new 6516-6528, 6530, 6531, 6532
(6529 VACANT — per the 384/395 rule: number assigned in the survey and built
into the drafts, so no renumbering) + 4 covered (6202 ibn Awf <- 1628 batch
101 — audit 101 line 33 ties it to entry 6202 explicitly; 6204 Abu Kurayb <-
101 batch 7 — audit 7 line 31 «أبو كريب محمد بن العلاء» (death 248 in record
vs 247 in Taqrib — source variant, same man); 6206 al-Tirmidhi <- 60 batch 4
— audit 4 line 13 cites IW 6719; 6210 ibn Najih ibn al-Tabba <- 1322 batch
82 — audit 82 line 68 header ties it: «1322 — محمد بن عيسى بن نجيح، أبو جعفر
ابن الطباع (ثقة فقيه، العاشرة، ت 224 هـ)») + 2 deferred by name (6208 Muhammad
ibn Isa ibn Muhammad al-Hashimi al-Bayadi — a live Taqrib entry with NO
numbered TK tarjama: IW 6720 = TK 5532 and IW 6721 = TK 5533 are consecutive
with no page between; coverage check 0 real hits, 5 hits all ancestors; per
protocol v3.1 he is deferred by name #210, not written; 6213 Muhammad ibn
Uyayna al-Hilali — no numbered TK tarjama: IW 6724 = TK 5536 and IW 6725 =
TK 5537 consecutive; supplemental coverage 0 hits; deferred by name #211) +
0 breaks in range (IW 6706-6725 consecutive numbered, TK 5518-5537 consecutive). Break #430 sits BEFORE the batch: IW 6705 wahm «Muhammad ibn
Amr al-Ansari» — correct is «Muhammad ibn Imran», i.e. entry 6198 (new <-
6521); documented in 6521's numbering alert. Taqrib-only notes are NOT
breaks («ibn Amr an al-Makki ibn Ibrahim qila huwa al-Balkhi...» between
6196/6197; «ibn Isa al-Qurashi an Zayd ibn Waqid huwa alladhi qablahu wahm
al-Bukhari» after 6209 — no IW page, no offset shift). No vacant number in
403 (6516-6531 sequential; 6400 stays vacant from 395).
Offsets (from the live heads): TK = entry - 675 (6193-6207), then
TK = entry - 676 (6209-6212) after the deferred 6208; IW = TK + 1188
throughout (the +1187 in the nightly alignment synthesis is STALE — the
live heads prove +1188: 5518+1188=6706; break #430 at IW 6705 shifted IW
after 6192); Shamela 426 (6193-6206), 427 (6207-6212).
Next break #431 (IW 6741 referral — target Muhammad ibn al-Haytham ibn Hammad,
to classify in survey 404); next deferral #211 (6213); active deferrals 208.
Boundary for batch 404: 6213 deferred #211; 6214 new TK 5537/IW 6725 Abu Ghalib
al-Qawmasi; 6215 new TK 5538/IW 6726 Abu Ghalib al-Baghdadi; 6216 new TK 5539/
IW 6727 Ghurayr; 6217 new TK 5540/IW 6728 al-Furat; 6218 new TK 5541/IW 6729
Firas; 6219 new TK 5542/IW 6730 al-Faraj ibn Abd al-Warith; 6220 deferred #212;
6221 new TK 5543/IW 6731 al-Farkhan al-Rafiqi; 6222 deferred #213; 6223 new TK
5544/IW 6732 Fada'; 6224 new TK 5545/IW 6733 Qada'; 6225 new TK 5546/IW 6734
al-Fadl ibn Atiya; 6226 new TK 5547/IW 6735 al-Fadl al-Sadusi Arim; 6227 new TK
5548/IW 6736 Fudayl ibn Ghazwan; 6228 new TK 5549/IW 6737 Fulayh; 6229 new TK
5550/IW 6738 al-Qasim al-Asadi Kaw; 6230 new TK 5551/IW 6739 al-Qasim al-Asadi
(the other); entry 6231+ from live Shamela 429 in survey 404.
COORDINATOR DECISION (403): no display-caveat phrase in any alert note.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field reads
after assembly (parts' counts are NOT trusted — see 399/400/402 precedents;
notably part B counted 6521's jarh as malfuz on Ibn Hibban's mention alone,
against the coordinator rule 399: mere mention = masugh).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/403/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/403/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/403/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/403/D/draft.json', encoding='utf-8'))
E = json.load(open(f'{root}/tmp/403/E/draft.json', encoding='utf-8'))
assert len(E) == 1 and E[0]['n'] == 6532 and E[0]['entry'] == 6214
# ASSEMBLE_FIX 0: entry 6210 is COVERED <- 1322 (verify403 catch) — drop its
# draft record (6529) from D; the number 6529 stays VACANT (384/395 rule).
D = [r for r in D if r['entry'] != 6210]
assert len(D) == 3 and [r['n'] for r in D] == [6528, 6530, 6531]
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 3, (len(A), len(B), len(C), len(D))  # D is 3 after ASSEMBLE_FIX 0 dropped covered 6210
assert [r['entry'] for r in A] == [6193, 6194, 6195, 6196]
assert [r['entry'] for r in B] == [6197, 6198, 6199, 6200]
assert [r['entry'] for r in C] == [6201, 6203, 6205, 6207]
assert [r['entry'] for r in D] == [6209, 6211, 6212]

MAP = {
    6193: (6516, 5518, 6706, 426, 1188),
    6194: (6517, 5519, 6707, 426, 1188),
    6195: (6518, 5520, 6708, 426, 1188),
    6196: (6519, 5521, 6709, 426, 1188),
    6197: (6520, 5522, 6710, 426, 1188),
    6198: (6521, 5523, 6711, 426, 1188),
    6199: (6522, 5524, 6712, 426, 1188),
    6200: (6523, 5525, 6713, 426, 1188),
    6201: (6524, 5526, 6714, 426, 1188),
    6203: (6525, 5528, 6716, 426, 1188),
    6205: (6526, 5530, 6718, 426, 1188),
    6207: (6527, 5532, 6720, 427, 1188),
    6209: (6528, 5533, 6721, 427, 1188),
    6210: (6529, 5534, 6722, 427, 1188),
    6211: (6530, 5535, 6723, 427, 1188),
    6212: (6531, 5536, 6724, 427, 1188),
    6214: (6532, 5537, 6725, 427, 1188),
}



ORDER = [6193, 6194, 6195, 6196, 6197, 6198, 6199, 6200,
         6201, 6203, 6205, 6207, 6209, 6211, 6212, 6214]
seq = A + B + C + D + E
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = set()

trimmed, full = [], []
for entry, rec in zip(ORDER, seq):
    n, tk, iw, sh, off = MAP[entry]
    rec = copy.deepcopy(rec)
    assert rec['entry'] == entry, (entry, rec['entry'])
    assert rec['n'] == n, (entry, rec['n'], n)
    if n == 6517:
        assert rec['chain'] == ['عبد الله بن منصور الحراني', 'محمد بن عمرو أبو أحمد البلخي', 'أبو بكر بن أبي الدنيا']
        assert rec['hi'] == 0
        rec['hi'] = 1  # ASSEMBLE_FIX 1: narrator is at index 1, not 0 (part A set hi=0)
    if n == 6528:
        old = 'والمدخل بعده 6210 محمد بن عيسى بن نجيح ابن الطباع جديد مكتوب بالراوي 6529 في الجزء د من الدفعة 403'
        new = 'والمدخل بعده 6210 محمد بن عيسى بن نجيح ابن الطباع مغطى بالراوي 1322'
        assert old in rec['alerts'][0]['note'], (n, '6528 neighbour anchor missing')
        rec['alerts'][0]['note'] = rec['alerts'][0]['note'].replace(old, new)  # ASSEMBLE_FIX 2
    if n == 6530:
        old = 'والمدخل قبله 6210 محمد بن عيسى بن نجيح ابن الطباع جديد مكتوب بالراوي 6529 في الجزء د من الدفعة 403'
        new = 'والمدخل قبله 6210 محمد بن عيسى بن نجيح ابن الطباع مغطى بالراوي 1322'
        assert old in rec['alerts'][0]['note'], (n, '6530 neighbour anchor missing')
        rec['alerts'][0]['note'] = rec['alerts'][0]['note'].replace(old, new)  # ASSEMBLE_FIX 3
    if n == 6531:
        old = 'والمدخل بعده 6213 محمد بن عيينة الهلالي أخو سفيان بلا ترجمة مرقمة في حدودية مسح 404'
        new = 'والمدخل بعده 6213 محمد بن عيينة الهلالي أخو سفيان المؤجل 211'
        assert old in rec['alerts'][0]['note'], (n, '6531 neighbour anchor missing')
        rec['alerts'][0]['note'] = rec['alerts'][0]['note'].replace(old, new)  # ASSEMBLE_FIX 4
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

assert [r['n'] for r in trimmed] == list(range(6516, 6529)) + [6530, 6531, 6532], [r['n'] for r in trimmed]  # 6529 vacant
json.dump(trimmed, open(f'{root}/data/batch403.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch403_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE403 OK')

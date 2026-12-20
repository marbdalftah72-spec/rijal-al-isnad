"""Assemble batch 400 from part drafts A (6137-6140) + B (6141-6144)
+ C (6145-6148) + D (6149, 6150, 6152, 6153).
Composition (live survey tmp/400/survey_heads.md, coordinator-verified 2026-12-07):
sweep entries 6137-6153 (17 entries): 16 new 6468-6483 + 1 covered
(6151 <- 245 batch 16 — audit 16 line 50 ties it to entry 6151 explicitly)
+ 0 deferred by name + 2 breaks in range (#426 TK 5472/IW 6655 Muhammad ibn
Uqba al-Hijazi, a numbered TK tarjama with no Taqrib entry — target al-Asadi
6141, new <- 6472 in this batch, proven by the Taqrib bracket «هو الأسدي تقدم»
+ body 6655 «يحتمل أن يكون أخا موسى بن عقبة» + body 6650 «أخو موسى بن عقبة»;
#425 IW 6659 wahm Muhammad ibn Ali ibn Bakkar — correct: Ali ibn Bakkar,
body 6659 «وفي عدة أصول: يوسف بن سعيد بن مسلم، عن علي بن بكار، وهو الصواب»)
+ 0 skipped without number. No vacant number in 400 (6468-6483 sequential;
6400 stays vacant from 395).
CORRECTIONS to the 399 boundary note, all from the live heads (live header
governs): (1) al-Baqir is entry 6151, not 6152 (live Shamela 423 + IW 6662
head TK 5478 «أبو جعفر الباقر»); (2) TK 5481/5482 swap between 6155/6154
(IW 6665 = TK 5481 al-Ansari, IW 6666 = TK 5482 ibn Salih — TK order differs
from Taqrib order here); (3) TK offset changes -674 -> -673 after entry 6145
because of break #426 (live IW 6656 head: TK 5473 Muhammad ibn Aqil ibn
Khuwaylid = 6146 - 673); (4) the batch ends at 6153, not 6155, because the
second covered entry in range (6151 <- 245) makes the 16th new 6153.
TK = entry - 674 (6137-6145), then - 673 (6146-6153) after break #426;
IW = TK + 1183 (6137-6148), then + 1184 (6149-6153) after break #425;
Shamela 422 (6137-6144), 423 (6145-6153). Break after the range: #427 IW 6667
referral ibn Rukana -> target entry 6160 (new in batch 401). Next break #428;
next deferral #208; active deferrals 205. Boundary for batch 401: 6154 new
TK 5482/IW 6666 ibn Hamza ibn Salih (tamyiiz); 6155 new TK 5481/IW 6665
al-Ansari (tamyiiz); then #427; 6156 new TK 5483/IW 6668 ibn Shafi;
6157 covered <- 548; 6158 new TK 5485/IW 6670; 6159 new TK 5486/IW 6671;
6160 new TK 5487/IW 6672 (target of #427); entries 6161+ from live Shamela
424 in survey 401 (IW heads alone do not prove an entry — rule 389).
COORDINATOR JARH/HADITH COUNTS (my own full-field reads — parts' counts
corrected): jarh 11/4/1 (malfuz 11: 6468, 6470, 6472, 6474, 6475, 6477, 6478,
6480, 6481, 6482, 6483; musawwagh 4: 6469, 6471, 6473, 6479 — «ذكره ابن حبان
في كتاب الثقات» alone, on the 399 coordinator ruling that mere mention is
musawwagh, not malfuz; 6473's Ibn Hibban adds only «روى عنه...», a fact not
an evaluation; 6478 stays malfuz on «كان من الصلحاء» per the 6339 precedent;
ghayr madhkur 1: 6476, literal field); hadith 5/0/11 (with text 5: 6470, 6472,
6473, 6478, 6479; none by topic; without text 11).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/400/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/400/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/400/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/400/D/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 4, (len(A), len(B), len(C), len(D))
# Part B stored its full lists in a separate file (tmp/400/B/full_lists.json,
# keyed by n) instead of embedding shuyukh_full/talamid_full in the draft —
# merge them in here so the rest of the assembly is uniform.
_Bfull = json.load(open(f'{root}/tmp/400/B/full_lists.json', encoding='utf-8'))
for _r in B:
    _fl = _Bfull[str(_r['n'])]
    _r['shuyukh_full'] = _fl['shuyukh']
    _r['talamid_full'] = _fl['talamid']
assert [r['entry'] for r in A] == [6137, 6138, 6139, 6140]
assert [r['entry'] for r in B] == [6141, 6142, 6143, 6144]
assert [r['entry'] for r in C] == [6145, 6146, 6147, 6148]
assert [r['entry'] for r in D] == [6149, 6150, 6152, 6153]

MAP = {
    6137: (6468, 5463, 6646, 422, 1183),
    6138: (6469, 5464, 6647, 422, 1183),
    6139: (6470, 5465, 6648, 422, 1183),
    6140: (6471, 5466, 6649, 422, 1183),
    6141: (6472, 5467, 6650, 422, 1183),
    6142: (6473, 5468, 6651, 422, 1183),
    6143: (6474, 5469, 6652, 422, 1183),
    6144: (6475, 5470, 6653, 422, 1183),
    6145: (6476, 5471, 6654, 423, 1183),
    6146: (6477, 5473, 6656, 423, 1183),
    6147: (6478, 5474, 6657, 423, 1183),
    6148: (6479, 5475, 6658, 423, 1183),
    6149: (6480, 5476, 6660, 423, 1184),
    6150: (6481, 5477, 6661, 423, 1184),
    6152: (6482, 5479, 6663, 423, 1184),
    6153: (6483, 5480, 6664, 423, 1184),
}

ORDER = [6137, 6138, 6139, 6140, 6141, 6142, 6143, 6144,
         6145, 6146, 6147, 6148, 6149, 6150, 6152, 6153]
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

assert [r['n'] for r in trimmed] == list(range(6468, 6484))
json.dump(trimmed, open(f'{root}/data/batch400.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch400_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE400 OK')

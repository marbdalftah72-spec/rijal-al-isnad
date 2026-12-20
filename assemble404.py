"""Assemble batch 404 from part drafts A (6215, 6216, 6217, 6218)
+ B (6219, 6221, 6223, 6224) + C (6225, 6228, 6229, 6230)
+ D (6231, 6232, 6233) + E (6234).
Composition (live survey tmp/404/survey_heads.md):
sweep entries 6215-6234 (20 entries): 16 new 6533-6548 (sequential, NO
vacant number) + 2 covered (6226 Muhammad ibn al-Fadl al-Sadusi Arim <-
1303 batch 81 — audit 81 lines 45/47 tie it to entry 6226 explicitly;
6227 Muhammad ibn Fudayl ibn Ghazwan <- 1163 batch 72 — audit 72 line 92
ties it to entry 6227 explicitly) + 2 deferred by name (6220 Muhammad ibn
al-Faraj ibn Mahmud al-Azraq — a live Taqrib entry with NO numbered TK
tarjama: IW 6730 = TK 5542 and IW 6731 = TK 5543 are consecutive with no
page between; coverage 0 real hits, 1 hit a different man; per protocol
v3.1 he is deferred by name #212, not written; 6222 Muhammad ibn
al-Farkhan al-Duri — no numbered TK tarjama: IW 6731 = TK 5543 and IW
6732 = TK 5544 consecutive; coverage 0 hits; deferred by name #213) +
1 break in range (#431: IW 6741 referral «Muhammad ibn Abi al-Qasim, Abu
al-Ahwas, he is: Muhammad ibn al-Haytham ibn Hammad, qadi Ukbara, comes
later» — a referral page with NO TK number; its target is ALREADY covered
<- 1649 batch 103 — audit 103 lines 19/40: Taqrib entry 6367, Shamela 437;
when entry 6367 is reached it is recorded covered <- 1649) + 0 skipped.
Taqrib-only referrals are NOT breaks («Muhammad ibn Fatima... he is Abu
Ja'far al-Baqir, already covered» and «Muhammad ibn Abi Fudayk is Ibn
Isma'il, already covered» between 6216/6217; «Muhammad ibn Abi al-Furat
is Ibn Dinar, already covered» between 6217/6218 — no IW page, no offset
shift).
Offsets (from the live heads): TK = entry - 677 (6215-6219), then
TK = entry - 678 (6221) after deferred 6220, then TK = entry - 679
(6223-6234) after deferred 6222; IW = TK + 1188 (6215-6231), then
IW = TK + 1189 (6232-6234) after break #431; Shamela 427 (6215-6218),
428 (6219-6230), 429 (6231-6234).
Next break #432; next deferral #214 (6246 Muhammad ibn Qays, shaykh of
Abu Ma'shar — no TK between IW 6755 = TK 5566 and IW 6756 = TK 5567);
active deferrals 211 (209 + #212 + #213).
Boundary for batch 405: 6235 new TK 5556/IW 6745 Muhammad ibn Qudama
al-Hanafi; 6236 new TK 5557/IW 6746; 6237 new TK 5558/IW 6747; 6238 new TK
5559/IW 6748; 6239 new TK 5560/IW 6749; 6240 new TK 5561/IW 6750; 6241 new
TK 5562/IW 6751 Muhammad ibn Qaraza; 6242 new TK 5563/IW 6752 Muhammad ibn
Qays ibn Makhrama; 6243 new TK 5564/IW 6753; 6244 new TK 5565/IW 6754;
6245 new TK 5566/IW 6755; 6246 deferred #214; 6247 new TK 5567/IW 6756;
6248 new TK 5568/IW 6757; 6249 new TK 5569/IW 6758; 6250 new TK 5570/IW
6759; 6251 new TK 5571/IW 6760 (entry numbers 6249+ from live Shamela 430
in survey 405).
COORDINATOR DECISION (404): no display-caveat phrase in any alert note.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field reads
after assembly (parts' counts are NOT trusted — see 399/400/402/403
precedents; notably mere «ذكره ابن حبان في كتاب الثقات» alone = masugh,
coordinator rule 399).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/404/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/404/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/404/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/404/D/draft.json', encoding='utf-8'))
E = json.load(open(f'{root}/tmp/404/E/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 3 and len(E) == 1, (len(A), len(B), len(C), len(D), len(E))
assert [r['entry'] for r in A] == [6215, 6216, 6217, 6218]
assert [r['entry'] for r in B] == [6219, 6221, 6223, 6224]
assert [r['entry'] for r in C] == [6225, 6228, 6229, 6230]
assert [r['entry'] for r in D] == [6231, 6232, 6233]
assert [r['entry'] for r in E] == [6234]

MAP = {
    6215: (6533, 5538, 6726, 427, 1188),
    6216: (6534, 5539, 6727, 427, 1188),
    6217: (6535, 5540, 6728, 427, 1188),
    6218: (6536, 5541, 6729, 427, 1188),
    6219: (6537, 5542, 6730, 428, 1188),
    6221: (6538, 5543, 6731, 428, 1188),
    6223: (6539, 5544, 6732, 428, 1188),
    6224: (6540, 5545, 6733, 428, 1188),
    6225: (6541, 5546, 6734, 428, 1188),
    6228: (6542, 5549, 6737, 428, 1188),
    6229: (6543, 5550, 6738, 428, 1188),
    6230: (6544, 5551, 6739, 428, 1188),
    6231: (6545, 5552, 6740, 429, 1188),
    6232: (6546, 5553, 6742, 429, 1189),
    6233: (6547, 5554, 6743, 429, 1189),
    6234: (6548, 5555, 6744, 429, 1189),
}

ORDER = [6215, 6216, 6217, 6218, 6219, 6221, 6223, 6224,
         6225, 6228, 6229, 6230, 6231, 6232, 6233, 6234]
seq = A + B + C + D + E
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

assert [r['n'] for r in trimmed] == list(range(6533, 6549)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch404.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch404_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE404 OK')

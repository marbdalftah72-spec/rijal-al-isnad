"""Assemble batch 405 from part drafts A (6235, 6236, 6237, 6238)
+ B (6239, 6240, 6241, 6242) + C (6243, 6244, 6245, 6247)
+ D (6248, 6249, 6256) + E (6258).
Composition (live survey tmp/405/survey_heads.md):
sweep entries 6235-6258 (24 entries): 16 new 6549-6564 (sequential, NO
vacant number) + 3 covered (6251 Muhammad ibn Kathir ibn Abi Ata <-
1319 batch 82 — audit 82 lines 49/51 tie it to entry 6251 explicitly;
6252 Muhammad ibn Kathir al-Abdi <- 1320 batch 82 — audit 82 lines 56/58
tie it to entry 6252 explicitly; 6257 Muhammad ibn Ka'b al-Qurazi <-
700 batch 43 — audit 43 line 114 ties it to entry 6257 explicitly) +
5 deferred by name (6246 Muhammad ibn Qays, shaykh of Abu Ma'shar — no
numbered TK tarjama: IW 6755 = TK 5566 and IW 6756 = TK 5567 consecutive;
deferred #214; 6250 Muhammad ibn Kamil al-Umani al-Balqawi — no TK: IW
6758 = TK 5569 and IW 6759 = TK 5570 consecutive; deferred #215; 6253
Muhammad ibn Kathir al-Qurashi al-Kufi, 6254 Muhammad ibn Kathir al-Basri
al-Sulami al-Qassab, 6255 Muhammad ibn Kathir ibn Marwan al-Fihri al-Shami
— no TK (same gap: IW 6760 = TK 5571 and IW 6761 = TK 5572 consecutive);
deferred #216/#217/#218) + 0 breaks in range + 0 skipped.
Survey corrections to the 404 boundary estimate (live Shamela 430):
entry 6250 is Muhammad ibn Kamil al-Umani (NOT Kathir ibn Abi Ata);
the 16th new is 6258 (not 6252), because 6251/6252/6257 are covered.
Offsets (from the live heads): TK = entry - 679 (6235-6245), then
TK = entry - 680 (6247-6249) after deferred 6246, then TK = entry - 681
(6251-6252) after deferred 6250, then TK = entry - 684 (6256, 6258)
after deferred 6253-6255; IW = TK + 1189 for all entries 6235-6258
(no break in range); Shamela 429 (6235-6248), 430 (6249-6258).
Next break #432 (IW 6764 referral Kanasa, target covered <- 1255);
next deferral #219 (6259 Muhammad al-Akbar, the Sahabi); active
deferrals 216 (211 + #214 + #215 + #216 + #217 + #218).
Boundary for batch 406 (live survey 405): 6259 deferred #219; 6260 new
TK 5575/IW 6765; 6261 new TK 5576/IW 6766; 6262 covered <- 1324; 6263
covered <- 1446; 6264 covered <- 103; 6265 covered <- 1346; break #433
(IW 6770 referral Abi al-Majlid, target covered <- 4471); 6266 new TK
5581/IW 6772; 6267 new TK 5582/IW 6773; 6268 new TK 5583/IW 6774; 6269
new TK 5584/IW 6775; 6270 new TK 5585/IW 6776; 6271 new TK 5586/IW 6777;
6272 new TK 5587/IW 6778; 6273 new TK 5588/IW 6779; 6274 new TK 5589/IW
6780; 6275 deferred #220; 6276 new TK 5590/IW 6781; 6277 deferred #221;
break #434 (IW 6782 referral Madwayh, target covered <- 6145); 6278 new
TK 5591/IW 6783; 6279 new TK 5592/IW 6784; break #435 (IW 6785 referral
Marzuq al-Bahili, target is entry 6271 itself); 6280 new TK 5593/IW 6786;
6281 new TK 5594/IW 6787.
COORDINATOR DECISION (405): no display-caveat phrase in any alert note.
ASSEMBLE_FIX 1 (6559): part C's irsal alert said Jabir and Abu Hurayra
are both «مرسلين في الصندوقين» — FALSE for Abu Hurayra: he is mursal
AND dropped from the shaykh box (12 shuyukh -> 6), documented by name
in the «القائمتان» note. Fix the alert wording to the accurate form
(Jabir mursal in the box; Abu Hurayra mursal, dropped, documented in
«القائمتان»); the dropped-mursal exception is recorded in
DROPPED_NONTHABIT_OK below.
ASSEMBLE_FIX 2 (6554, documentation only, no data change): part B
abbreviated the chain_title («بن يعقوب الحارثي» for «بن يعقوب بن الحارث
الحارثي البخاري») so it fits the 1460px strip; the full name stays in
the talmid box and the details list. Accepted; the full title measured
1528px.
COORDINATOR JARH/HADITH COUNTS: to be filled from my own full-field reads
after assembly (parts' counts are NOT trusted — see 399/400/402/403/404
precedents; notably mere «ذكره ابن حبان في كتاب الثقات» alone = masugh,
coordinator rule 399 — part B's «ملفوظ» for 6555 on Ibn Hibban alone is
wrong and will be corrected).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
A = json.load(open(f'{root}/tmp/405/A/draft.json', encoding='utf-8'))
B = json.load(open(f'{root}/tmp/405/B/draft.json', encoding='utf-8'))
C = json.load(open(f'{root}/tmp/405/C/draft.json', encoding='utf-8'))
D = json.load(open(f'{root}/tmp/405/D/draft.json', encoding='utf-8'))
E = json.load(open(f'{root}/tmp/405/E/draft.json', encoding='utf-8'))
assert len(A) == 4 and len(B) == 4 and len(C) == 4 and len(D) == 3 and len(E) == 1, (len(A), len(B), len(C), len(D), len(E))
assert [r['entry'] for r in A] == [6235, 6236, 6237, 6238]
assert [r['entry'] for r in B] == [6239, 6240, 6241, 6242]
assert [r['entry'] for r in C] == [6243, 6244, 6245, 6247]
assert [r['entry'] for r in D] == [6248, 6249, 6256]
assert [r['entry'] for r in E] == [6258]

MAP = {
    6235: (6549, 5556, 6745, 429, 1189),
    6236: (6550, 5557, 6746, 429, 1189),
    6237: (6551, 5558, 6747, 429, 1189),
    6238: (6552, 5559, 6748, 429, 1189),
    6239: (6553, 5560, 6749, 429, 1189),
    6240: (6554, 5561, 6750, 429, 1189),
    6241: (6555, 5562, 6751, 429, 1189),
    6242: (6556, 5563, 6752, 429, 1189),
    6243: (6557, 5564, 6753, 429, 1189),
    6244: (6558, 5565, 6754, 429, 1189),
    6245: (6559, 5566, 6755, 429, 1189),
    6247: (6560, 5567, 6756, 429, 1189),
    6248: (6561, 5568, 6757, 429, 1189),
    6249: (6562, 5569, 6758, 430, 1189),
    6256: (6563, 5572, 6761, 430, 1189),
    6258: (6564, 5574, 6763, 430, 1189),
}
ORDER = [6235, 6236, 6237, 6238, 6239, 6240, 6241, 6242,
         6243, 6244, 6245, 6247, 6248, 6249, 6256, 6258]
seq = A + B + C + D + E
assert len(seq) == 16, len(seq)

DROPPED_NONTHABIT_OK = {(6559, 'أبو هريرة')}  # mursal AND dropped; documented by name in the «القائمتان» note (ASSEMBLE_FIX 1)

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
    # ASSEMBLE_FIX 1 (6559): the irsal alert wrongly says Jabir and Abu
    # Hurayra are both mursal «في الصندوقين»; Abu Hurayra is dropped.
    if n == 6559:
        for a in rec['alerts']:
            if a['name'] == 'إرساله عن الصحابة والتمييز':
                old = 'فأثبتنا جابر بن عبد الله وأبو هريرة مرسلين في الصندوقين'
                assert old in a['note'], a['note']
                a['note'] = a['note'].replace(old, 'فأثبتنا جابر بن عبد الله مرسلا في صندوق الشيوخ وأبو هريرة مرسلا مسقطا من الصندوق وموثقا باسمه في تنبيه القائمتان')
                print('ASSEMBLE_FIX 1 applied at 6559')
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

assert [r['n'] for r in trimmed] == list(range(6549, 6565)), [r['n'] for r in trimmed]
json.dump(trimmed, open(f'{root}/data/batch405.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch405_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_sh = sum(len(r['shuyukh']) for r in full)
tot_ta = sum(len(r['talamid']) for r in full)
box_sh = sum(len(r['shuyukh']) for r in trimmed)
box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {tot_sh + tot_ta} (sh {tot_sh} + ta {tot_ta}) <- boxes {box_sh + box_ta} (sh {box_sh} + ta {box_ta}) <- dropped {tot_sh + tot_ta - box_sh - box_ta}')
nt = sum(1 for r in trimmed for s in r['shuyukh'] + r['talamid'] if s['status'] != 'thabit')
print('non-thabit in boxes:', nt)
print('ASSEMBLE405 OK')

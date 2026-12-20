#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 214 from preserved parts D/E of batch 213 + new parts A-D.
Batch 214 = 16 narrators by entry order (3490-3505):
  preserved D (batch213_partD.json): entries 2295, 2297, 2298, 2299 -> 3490-3493
    (first entry 2294 is 3489 of batch 213, excluded)
  preserved E (batch213_partE.json): entries 2300, 2301, 2303, 2304 -> 3494-3497
  new A: entries 2306, 2307 -> 3498, 3499
  new B: entries 2308, 2309 -> 3500, 3501
  new C: entries 2310, 2311 -> 3502, 3503
  new D: entries 2312, 2313 -> 3504, 3505
Outputs: data/batch214.json, data/full_lists_archive/batch214_full.json,
data/batch214_trim_dropped.json. Does NOT touch part files.
Coordinator fixes applied at merge (part files untouched):
  F1: 2301 alert "صناديق 3491" -> final 3495; "مؤجل بالاسم رقم 78" -> #79.
  F2: 3501 numbering alert: Islamweb page 2444 -> 2445 (2444 is the wahm page
      for Sa'id ibn Ziyad ibn Subayh, no numbered tarjama; 2273 opens on 2445,
      verified by coordinator from the page title + header 2273 on 2445);
      offset +171 -> +172 from tarjama 2273 (ninth Islamweb break).
  F3: 3505 alert "سابقة 3467 و3485" -> "3467 و3486" (3485 is Sa'id ibn Khalid
      ibn Abi Tawil; the aqran-in-boxes precedent is 3486 Sa'id ibn Khalid
      ibn Abd Allah ibn Qariz, cf. batch 213 merge fix).
"""
import json, glob, copy, os

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
DATA = os.path.join(ROOT, 'data')

# (source, entry, final_n) in entry order
CONSUMED = [
    ('213D', 2295, 3490), ('213D', 2297, 3491), ('213D', 2298, 3492), ('213D', 2299, 3493),
    ('213E', 2300, 3494), ('213E', 2301, 3495), ('213E', 2303, 3496), ('213E', 2304, 3497),
    ('214A', 2306, 3498), ('214A', 2307, 3499),
    ('214B', 2308, 3500), ('214B', 2309, 3501),
    ('214C', 2310, 3502), ('214C', 2311, 3503),
    ('214D', 2312, 3504), ('214D', 2313, 3505),
]
SOURCE_FILES = {
    '213D': ('batch213_partD.json', 'batch213_partD_full.json', [2294, 2295, 2297, 2298, 2299]),
    '213E': ('batch213_partE.json', 'batch213_partE_full.json', [2300, 2301, 2303, 2304]),
    '214A': ('batch214_partA.json', 'batch214_partA_full.json', [2306, 2307]),
    '214B': ('batch214_partB.json', 'batch214_partB_full.json', [2308, 2309]),
    '214C': ('batch214_partC.json', 'batch214_partC_full.json', [2310, 2311]),
    '214D': ('batch214_partD.json', 'batch214_partD_full.json', [2312, 2313]),
}

by_entry = {}
by_entry_full = {}
for src, (pf, pff, entries) in SOURCE_FILES.items():
    part = json.load(open(os.path.join(DATA, pf)))
    part_full = json.load(open(os.path.join(DATA, pff)))
    assert len(part) == len(entries), (src, len(part), entries)
    assert len(part_full) == len(entries), (src, len(part_full), entries)
    for r, rf, e in zip(part, part_full, entries):
        assert r['name'] == rf['name'], (src, e)
        by_entry[(src, e)] = r
        by_entry_full[(src, e)] = rf

def fix_alerts(r):
    for a in r.get('alerts', []):
        note = a.get('note', '')
        orig = note
        # F1: 2301 temp refs
        if r['name'] == 'سعيد بن أبي راشد':
            note = note.replace('صناديق 3491', 'صناديق 3495')
            note = note.replace('مؤجل بالاسم رقم 78', 'مؤجل بالاسم #79')
        # F2: 3501 wrong Islamweb page + offset
        if r['name'] == 'سعيد بن زياد الأنصاري المدني':
            note = note.replace('صفحة إسلام ويب 2444', 'صفحة إسلام ويب 2445')
            note = note.replace('إسلام ويب تساوي الترجمة زائد 171 بلا انكسار جديد',
                                'إسلام ويب تساوي الترجمة زائد 172 بعد صفحة الأوهام 2444 بلا ترجمة مرقمة')
        # F3: 3505 wrong precedent number
        if r['name'] == 'سعيد بن زيد بن عقبة الفزاري':
            note = note.replace('سابقة 3467 و3485', 'سابقة 3467 و3486')
        if note != orig:
            print('FIX', r['n'], r['name'], ':', a['name'])
            a['note'] = note

merged, merged_full, dropped = [], [], []
for src, e, n_final in CONSUMED:
    r = copy.deepcopy(by_entry[(src, e)])
    rf = copy.deepcopy(by_entry_full[(src, e)])
    r['n'] = n_final
    rf['n'] = n_final
    fix_alerts(r)
    fix_alerts(rf)
    # chain name must equal name field
    assert r['chain'][r['hi']] == r['name'], (n_final, r['name'], r['chain'])
    merged.append(r)
    merged_full.append(rf)
    for lst in ('shuyukh', 'talamid'):
        kept_names = {it['name'] for it in r.get(lst, [])}
        for it in rf.get(lst, []):
            if it['name'] not in kept_names:
                dropped.append({'n': n_final, 'name': r['name'], 'entry': e,
                                'list': lst, 'dropped': it})
    chain_members = set(r.get('chain', [])) - {r['name']}
    kept_all = {it['name'] for it in r.get('shuyukh', [])} | {it['name'] for it in r.get('talamid', [])}
    missing = {m for m in chain_members if m not in kept_all}
    if missing:
        print('CHAIN MEMBER NOT IN BOXES (distant, documented):', n_final, r['name'], sorted(missing))

bad = [d for d in dropped if d['dropped'].get('status') != 'thabit']
assert not bad, bad
print('dropped total:', len(dropped), 'all thabit')

prev_keys = set()
for f in sorted(glob.glob(os.path.join(DATA, 'batch*.json'))):
    bn = os.path.basename(f)
    if '_part' in bn or '_trim_dropped' in bn or bn == 'batch214.json':
        continue
    d = json.load(open(f))
    if not isinstance(d, list):
        continue
    for r in d:
        prev_keys.add((r.get('name'), r.get('full'), r.get('kunya')))
for r in merged:
    k = (r.get('name'), r.get('full'), r.get('kunya'))
    assert k not in prev_keys, ('DUPLICATE', k)
    prev_keys.add(k)
print('coverage check OK: no duplicate name+full+kunya')

json.dump(merged, open(os.path.join(DATA, 'batch214.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(merged_full, open(os.path.join(DATA, 'full_lists_archive', 'batch214_full.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
dropped_by_n = {}
for r in merged:
    dropped_by_n[str(r['n'])] = {'shuyukh': [], 'talamid': []}
for d in dropped:
    dropped_by_n[str(d['n'])][d['list']].append(d['dropped']['name'])
json.dump({'batch': 214, 'dropped': dropped_by_n},
          open(os.path.join(DATA, 'batch214_trim_dropped.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

tot_full = sum(len(r.get('shuyukh', [])) + len(r.get('talamid', [])) for r in merged_full)
tot_kept = sum(len(r.get('shuyukh', [])) + len(r.get('talamid', [])) for r in merged)
st_full = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
st_kept = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
for coll, st in ((merged_full, st_full), (merged, st_kept)):
    for r in coll:
        for lst in ('shuyukh', 'talamid'):
            for it in r.get(lst, []):
                st[it['status']] += 1
tot_alerts = sum(len(r.get('alerts', [])) for r in merged)
print(f'entries={len(merged)} n={[r["n"] for r in merged]}')
print(f'full relations={tot_full} {st_full} -> kept={tot_kept} {st_kept} dropped={len(dropped)} alerts={tot_alerts}')
print('DONE merge214')

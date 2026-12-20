#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 215 from parts A-F.
Batch 215 = 16 narrators by entry order (3506-3521):
  A: entries 2316, 2318, 2319 -> 3506-3508
     (2315 covered #1191; 2317 deferred #81, wahm p.2453)
  B: entries 2320, 2323 -> 3509, 3510
     (2321 covered #228; 2322 deferred #82, tail in 2284)
  C: entries 2324, 2325, 2326, 2327 -> 3511-3514
  D: entries 2328, 2330, 2331 -> 3515-3517
     (2329 covered #1352)
  E: entry 2333 -> 3518
     (2332 covered #942)
  F: entries 2334, 2335, 2336 -> 3519-3521
Outputs: data/batch215.json, data/full_lists_archive/batch215_full.json,
data/batch215_trim_dropped.json. Does NOT touch part files.
Coordinator fixes applied at merge (part files untouched):
  F1: 3515 numbering alert: vague break wording ("بانكسار جديد بزيادة واحد
      عن إزاحة 37 المتوقعة من المدخل 2317") -> names the true breaks:
      tarjama break at entry 2322 (no numbered tarjama), Islamweb break
      at referral page 2457.
"""
import json, glob, copy, os

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
DATA = os.path.join(ROOT, 'data')

# (source, entry, final_n) in entry order
CONSUMED = [
    ('215A', 2316, 3506), ('215A', 2318, 3507), ('215A', 2319, 3508),
    ('215B', 2320, 3509), ('215B', 2323, 3510),
    ('215C', 2324, 3511), ('215C', 2325, 3512), ('215C', 2326, 3513), ('215C', 2327, 3514),
    ('215D', 2328, 3515), ('215D', 2330, 3516), ('215D', 2331, 3517),
    ('215E', 2333, 3518),
    ('215F', 2334, 3519), ('215F', 2335, 3520), ('215F', 2336, 3521),
]
SOURCE_FILES = {
    '215A': ('batch215_partA.json', 'batch215_partA_full.json', [2316, 2318, 2319]),
    '215B': ('batch215_partB.json', 'batch215_partB_full.json', [2320, 2323]),
    '215C': ('batch215_partC.json', 'batch215_partC_full.json', [2324, 2325, 2326, 2327]),
    '215D': ('batch215_partD.json', 'batch215_partD_full.json', [2328, 2330, 2331]),
    '215E': ('batch215_partE.json', 'batch215_partE_full.json', [2333]),
    '215F': ('batch215_partF.json', 'batch215_partF_full.json', [2334, 2335, 2336]),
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
        # F1: 3515 (ex-3518) vague break wording -> name the true breaks
        if r['name'] == 'سعيد بن سليمان بن زيد بن ثابت الأنصاري':
            note = note.replace(
                'بانكسار جديد بزيادة واحد عن إزاحة 37 المتوقعة من المدخل 2317',
                'بانكسار جديد عند المدخل 2322 بلا ترجمة مرقمة فزادت إزاحة الترجمة واحدا من 37 إلى 38، وكسر إسلام ويب عند الصفحة 2457 فزادت إزاحته واحدا من 173 إلى 174')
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
    if '_part' in bn or '_trim_dropped' in bn or bn == 'batch215.json':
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

json.dump(merged, open(os.path.join(DATA, 'batch215.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(merged_full, open(os.path.join(DATA, 'full_lists_archive', 'batch215_full.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
dropped_by_n = {}
for r in merged:
    dropped_by_n[str(r['n'])] = {'shuyukh': [], 'talamid': []}
for d in dropped:
    dropped_by_n[str(d['n'])][d['list']].append(d['dropped']['name'])
json.dump({'batch': 215, 'dropped': dropped_by_n},
          open(os.path.join(DATA, 'batch215_trim_dropped.json'), 'w', encoding='utf-8'),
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
print('DONE merge215')

#!/usr/bin/env python3
"""Merge batch 212 parts A-E into data/batch212.json + full archive.
Renumber by Taqrib entry order (temp numbers had a vacancy at 3461
because part A wrote 3 not 4, and part E's 2263 precedes part D's 2265).
Entry map verified from the five part audit files.
"""
import json, copy

ENTRY = {3458: 2250, 3459: 2251, 3460: 2252,
         3462: 2256, 3463: 2257, 3464: 2258,
         3465: 2260, 3466: 2261, 3467: 2262,
         3468: 2265, 3469: 2266, 3470: 2267,
         3471: 2263, 3472: 2268, 3473: 2271, 3474: 2275}
ROOT = '/home/hatch/workspace/rijal_isnad'

parts = []
for p in 'ABCDE':
    parts.extend(json.load(open(f'{ROOT}/data/batch212_part{p}.json')))
assert len(parts) == 16, len(parts)
for r in parts:
    assert r['n'] in ENTRY, r['n']
ordered = sorted(parts, key=lambda r: ENTRY[r['n']])
final = {}
for i, r in enumerate(ordered):
    final[r['n']] = 3458 + i

merged = []
for r in ordered:
    r2 = copy.deepcopy(r)
    r2['n'] = final[r['n']]
    merged.append(r2)
json.dump(merged, open(f'{ROOT}/data/batch212.json', 'w'), ensure_ascii=False, indent=1)
print('batch212.json:', [(r['n'], r['name'], ENTRY[[k for k, v in final.items() if v == r['n']][0]]) for r in merged])

# Full archive: A/B/C/E from their _full dicts; D expanded from name lists.
fulls = {}
for p in 'ABCE':
    for r in json.load(open(f'{ROOT}/data/batch212_part{p}_full.json')):
        fulls[r['n']] = copy.deepcopy(r)
d_full = {r['n']: r for r in json.load(open(f'{ROOT}/data/batch212_partD_full.json'))}
# Deaths for D's two dropped talamid, as used elsewhere in this book:
DROP_DEATH = {'محمد بن ربيعة الكلابي': 'ت 199 هـ', 'وكيع بن الجراح': 'ت 197 هـ'}
for r in parts:
    if r['n'] in d_full:
        df = d_full[r['n']]
        e = copy.deepcopy(r)
        kept_s = {it['name']: it for it in r['shuyukh']}
        kept_t = {it['name']: it for it in r['talamid']}
        e['shuyukh'] = [kept_s.get(nm, {'death': DROP_DEATH.get(nm, 'غير مذكورة'),
                                         'name': nm, 'status': 'thabit'})
                        for nm in df['shuyukh_full']]
        e['talamid'] = [kept_t.get(nm, {'death': DROP_DEATH.get(nm, 'غير مذكورة'),
                                        'name': nm, 'status': 'thabit'})
                        for nm in df['talamid_full']]
        fulls[r['n']] = e
assert len(fulls) == 16, len(fulls)
archive = []
for r in ordered:
    r2 = copy.deepcopy(fulls[r['n']])
    r2['n'] = final[r['n']]
    archive.append(r2)
json.dump(archive, open(f'{ROOT}/data/full_lists_archive/batch212_full.json', 'w'),
          ensure_ascii=False, indent=1)
tot = sum(len(r['shuyukh']) + len(r['talamid']) for r in archive)
st = {}
for r in archive:
    for lst in ('shuyukh', 'talamid'):
        for it in r[lst]:
            st[it['status']] = st.get(it['status'], 0) + 1
print('archive full relations:', tot, st)
print('DONE merge_batch212')

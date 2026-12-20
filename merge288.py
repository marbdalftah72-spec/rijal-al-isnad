#!/usr/bin/env python3
"""Coordinator merge for batch 288 (4675-4690).
Merges part files A-E, builds the combined full-lists archive.
Run from ~/workspace/rijal_isnad. Coordinator corrections (if any) are
documented in data/audit_batch288.md and applied here before merging.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
PARTS = {'A': 'data/batch288_partA.json', 'B': 'data/batch288_partB.json',
         'C': 'data/batch288_partC.json', 'D': 'data/batch288_partD.json',
         'E': 'data/batch288_partE.json'}
parts = {}
for k, p in PARTS.items():
    parts[k] = json.load(open(f'{root}/{p}', encoding='utf-8'))

# ---- coordinator corrections go here (documented in audit) ----
# (none yet — filled in after part results are reviewed)

# write back corrected part files
for k, p in PARTS.items():
    json.dump(parts[k], open(f'{root}/{p}', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)

# ---- merge ----
merged = sorted([r for v in parts.values() for r in v], key=lambda r: r['n'])
assert [r['n'] for r in merged] == list(range(4675, 4691)), [r['n'] for r in merged]
json.dump(merged, open(f'{root}/data/batch288.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('merged batch288.json:', len(merged), 'narrators')

# ---- build combined full archive ----
def full_lists(n):
    """Return (shuyukh_full, talamid_full) for narrator n."""
    for pk in ('A', 'B', 'C', 'D', 'E'):
        try:
            c = json.load(open(f'{root}/data/full_lists_archive/batch288_part{pk}_full.json', encoding='utf-8'))
        except FileNotFoundError:
            continue
        if isinstance(c, dict):
            c = [c]
        for r in c:
            if isinstance(r, dict) and r.get('n') == n:
                return r['shuyukh'], r['talamid']
    # no trim: full == trimmed
    rec = [r for r in merged if r['n'] == n][0]
    return rec['shuyukh'], rec['talamid']

fullarch = []
for r in merged:
    fr = copy.deepcopy(r)
    s, t = full_lists(r['n'])
    fr['shuyukh'], fr['talamid'] = s, t
    miss_s = {x['name'] for x in r['shuyukh']} - {x['name'] for x in s}
    miss_t = {x['name'] for x in r['talamid']} - {x['name'] for x in t}
    if miss_s or miss_t:
        print('  WARN kept-not-in-full:', r['n'], sorted(miss_s | miss_t))
    fullarch.append(fr)
json.dump(fullarch, open(f'{root}/data/full_lists_archive/batch288_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('built batch288_full.json:', len(fullarch))

# per-part combined full archives (layout parity with batch 286)
part_map = {'A': [4675, 4676, 4677], 'B': [4678, 4679, 4680],
            'C': [4681, 4682, 4683], 'D': [4684, 4685, 4686],
            'E': [4687, 4688, 4689, 4690]}
for pk, ns in part_map.items():
    recs = [r for r in fullarch if r['n'] in ns]
    assert [r['n'] for r in recs] == ns
    json.dump(recs, open(f'{root}/data/full_lists_archive/batch288_part{pk}_full.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)
print('per-part full archives written')

# ---- pre-check: chain members in full lists dropped by trim ----
for r, fr in zip(merged, fullarch):
    full_boxes = {x['name'] for x in fr['shuyukh'] + fr['talamid']} | {r['name']}
    trim_boxes = {x['name'] for x in r['shuyukh'] + r['talamid']} | {r['name']}
    for c in r['chain']:
        if c in full_boxes and c not in trim_boxes:
            print('CHAIN MEMBER DROPPED BY TRIM:', r['n'], c)
print('totals: full relations',
      sum(len(fr['shuyukh']) + len(fr['talamid']) for fr in fullarch),
      'boxes', sum(len(r['shuyukh']) + len(r['talamid']) for r in merged))

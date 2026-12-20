#!/usr/bin/env python3
"""Merge batch 271 parts A-E into data/batch271.json + data/full_lists_archive/batch271_full.json.
Part full archives come in two shapes (precedent: audit_batch266.md note 24):
- full records (parts B, C, E): use as-is.
- {n: {shuyukh_full, talamid_full}} lists without deaths (parts A, D):
  build full records from the trimmed record, completing deaths from the
  trimmed boxes where the name matches, else 'غير مذكورة'.
"""
import json

ROOT = '/home/hatch/workspace/rijal_isnad'

def aslist(d):
    if isinstance(d, dict):
        return [d[k] for k in sorted(d, key=lambda x: int(x))]
    return d

merged, full = [], []
for p in 'ABCDE':
    trimmed = aslist(json.load(open(f'{ROOT}/data/batch271_part{p}.json', encoding='utf-8')))
    fraw = json.load(open(f'{ROOT}/data/full_lists_archive/batch271_part{p}_full.json', encoding='utf-8'))
    if isinstance(fraw, dict) and fraw and isinstance(next(iter(fraw.values())), dict) \
            and 'shuyukh_full' in next(iter(fraw.values())):
        # list-only shape: rebuild full records from trimmed
        by_n = {r['n']: r for r in trimmed}
        for k in sorted(fraw, key=lambda x: int(x)):
            n = int(k)
            rec = dict(by_n[n])
            deaths = {y['name']: y.get('death', 'غير مذكورة')
                      for y in by_n[n]['shuyukh'] + by_n[n]['talamid']}
            rec['shuyukh'] = [{'name': y['name'], 'status': y['status'],
                               'death': deaths.get(y['name'], 'غير مذكورة')}
                              for y in fraw[k]['shuyukh_full']]
            rec['talamid'] = [{'name': y['name'], 'status': y['status'],
                               'death': deaths.get(y['name'], 'غير مذكورة')}
                              for y in fraw[k]['talamid_full']]
            full.append(rec)
    else:
        full += aslist(fraw)
    merged += trimmed

assert [r['n'] for r in merged] == list(range(4403, 4419)), [r['n'] for r in merged]
assert [r['n'] for r in full] == list(range(4403, 4419)), [r['n'] for r in full]
json.dump(merged, open(f'{ROOT}/data/batch271.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch271_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in merged)
na = sum(len(r['alerts']) for r in merged)
print(f'merged {len(merged)} narrators; full relations {nf}; trimmed {nt}; '
      f'dropped {nf - nt}; alerts {na}')
for r in merged:
    print(r['n'], r['name'], '| rank:', r['rank'], '| tabaqa:', r['tabaqa'],
          '| death:', r['death'], '| city:', r['city'],
          '| sh:', len(r['shuyukh']), 'ta:', len(r['talamid']),
          '| chain:', r['chain'], '| hi:', r['hi'])

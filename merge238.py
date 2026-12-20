#!/usr/bin/env python3
"""Merge batch 238 parts A-D into data/batch238.json + full archive + trim_dropped files."""
import json, copy, os
root = os.path.expanduser('~/workspace/rijal_isnad')
parts = {}
full_parts = {}
for p in 'ABCD':
    parts[p] = json.load(open(f'{root}/data/batch238_part{p}.json', encoding='utf-8'))
    full_parts[p] = json.load(open(f'{root}/data/batch238_part{p}_full.json', encoding='utf-8'))
merged = []
for p in 'ABCD':
    merged.extend(parts[p])
merged.sort(key=lambda r: r['n'])
assert [r['n'] for r in merged] == list(range(3874, 3890)), [r['n'] for r in merged]
json.dump(merged, open(f'{root}/data/batch238.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('batch238.json:', len(merged), 'narrators')

# full archive: same entries but shuyukh/talamid replaced by FULL lists ({name,status})
full = []
for r in merged:
    fr = copy.deepcopy(r)
    fp = None
    for p in 'ABCD':
        if str(r['n']) in full_parts[p]:
            fp = full_parts[p][str(r['n'])]
            break
    assert fp is not None, r['n']
    fr['shuyukh'] = [{'name': x['name'], 'status': x['status']} for x in fp['shuyukh_full']]
    fr['talamid'] = [{'name': x['name'], 'status': x['status']} for x in fp['talamid_full']]
    full.append(fr)
json.dump(full, open(f'{root}/data/full_lists_archive/batch238_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('batch238_full.json:', len(full))

# trim_dropped per part
for p in 'ABCD':
    dropped = {}
    for r in parts[p]:
        fp = full_parts[p][str(r['n'])]
        tn_s = {x['name'] for x in r['shuyukh']}
        tn_t = {x['name'] for x in r['talamid']}
        dropped[str(r['n'])] = {
            'shuyukh': [x['name'] for x in fp['shuyukh_full'] if x['name'] not in tn_s],
            'talamid': [x['name'] for x in fp['talamid_full'] if x['name'] not in tn_t],
        }
    json.dump({'batch': 238, 'dropped': dropped},
              open(f'{root}/data/batch238_part{p}_trim_dropped.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    nd = sum(len(v['shuyukh']) + len(v['talamid']) for v in dropped.values())
    print(f'part{p} trim_dropped: {nd} dropped names')
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in merged)
na = sum(len(r['alerts']) for r in merged)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
for r in merged:
    st = sum(1 for x in r['shuyukh'] + r['talamid'] if x['status'] == 'thabit')
    mu = sum(1 for x in r['shuyukh'] + r['talamid'] if x['status'] == 'mukhtalaf')
    me = sum(1 for x in r['shuyukh'] + r['talamid'] if x['status'] == 'mursal')
    print(r['n'], r['name'], '| rank:', r['rank'], '| tabaqa:', r['tabaqa'], '| death:', r['death'],
          f'| sh {len(r["shuyukh"])}/{len(full[merged.index(r)]["shuyukh"])} t {len(r["talamid"])}/{len(full[merged.index(r)]["talamid"])}',
          f'| thabit {st} mukhtalaf {mu} mursal {me}')

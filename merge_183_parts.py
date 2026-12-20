#!/usr/bin/env python3
"""Merge batch 183 parts A-E into data/batch183.json + full archive + trim dropped.
Renumbering by the coordinator (entry order; deferred entries leave their number
vacant in place, covered entries do not):
  part A: 2989 -> 2990 (entry 1656; 2989 stays vacant for deferred entry 1655)
  part C: 2995 -> 2996, 2996 -> 2997, 2997 -> 2998 (2995 stays vacant for
          deferred entry 1661; entry 1662 covered by 801 takes no number)
  parts B, D, E: unchanged.
Verifies: 16 narrators, numbers 2987,2988,2990-2994,2996-3004 (2989, 2995 vacant);
full == trimmed + dropped per narrator; chain[hi]==name; gauge==0;
no forbidden chars in visible fields; no chain member dropped by trim.
"""
import json, hashlib, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'
parts = ['A','B','C','D','E']
RENUMBER = {'A': {2989: 2990},
            'C': {2995: 2996, 2996: 2997, 2997: 2998}}
trim, full = [], []
dropped = {}
for p in parts:
    t = json.load(open(f'{root}/batch183_part{p}.json'))
    f = json.load(open(f'{root}/batch183_part{p}_full.json'))
    d = json.load(open(f'{root}/batch183_part{p}_trim_dropped.json'))
    dd = d['dropped'] if isinstance(d, dict) else d
    rn = RENUMBER.get(p, {})
    for r in t + f:
        if r['n'] in rn:
            r['n'] = rn[r['n']]
    nd = {}
    for k, v in dd.items():
        nd[str(rn.get(int(k), int(k)))] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}
    dropped.update(nd)
    trim += t
    full += f
trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
expected = [2987, 2988, 2990, 2991, 2992, 2993, 2994,
            2996, 2997, 2998, 2999, 3000, 3001, 3002, 3003, 3004]
got = [r['n'] for r in trim]
assert got == expected, f'numbers mismatch: {got}'
assert [r['n'] for r in full] == expected
assert len(trim) == 16 and len(full) == 16

FORBIDDEN = ['(', ')', ':', '\ufdfa', '/', '+', '\u2014']
VISIBLE = ['name','full','kunya','rank','tabaqa','death','birth','age','city','jarh','hadith','chain_title']
errors = []
def scan_text(s, where):
    for ch in FORBIDDEN:
        if ch in s:
            errors.append(f'{where}: forbidden {ch!r} in {s[:60]!r}')
def scan_rec(r, where):
    for f in VISIBLE:
        v = r.get(f)
        if isinstance(v, str): scan_text(v, f'{where}.{f}')
    for f in ('places','chain'):
        for i, v in enumerate(r.get(f, [])):
            scan_text(v, f'{where}.{f}[{i}]')
    for f in ('shuyukh','talamid'):
        for i, e in enumerate(r.get(f, [])):
            scan_text(e['name'], f'{where}.{f}[{i}].name')
            scan_text(e['death'], f'{where}.{f}[{i}].death')
            assert e['status'] in ('thabit','mukhtalaf','mursal'), f'{where}.{f}[{i}] bad status'
    for i, a in enumerate(r.get('alerts', [])):
        scan_text(a['name'], f'{where}.alerts[{i}].name')
        scan_text(a['note'], f'{where}.alerts[{i}].note')

full_by_n = {r['n']: r for r in full}
tot_full = tot_trim = 0
cnt_full = {'thabit':0,'mukhtalaf':0,'mursal':0}
cnt_trim = {'thabit':0,'mukhtalaf':0,'mursal':0}
tot_alerts = 0
tot_dropped = 0
for r in trim:
    n = r['n']
    assert r['gauge'] == 0, f'{n} gauge'
    assert r['chain'][r['hi']] == r['name'], f'{n} chain hi'
    assert len(r['shuyukh']) <= 6 and len(r['talamid']) <= 6, f'{n} over 6+6'
    assert r.get('alerts'), f'{n} no alerts'
    tot_alerts += len(r['alerts'])
    scan_rec(r, str(n))
    f = full_by_n[n]
    assert f['chain'] == r['chain'] and f['hi'] == r['hi'], f'{n} full/trim chain mismatch'
    scan_rec(f, f'full-{n}')
    for key in ('shuyukh','talamid'):
        tn = [e['name'] for e in r[key]]
        fn = [e['name'] for e in f[key]]
        dn_raw = dropped.get(str(n), {}).get(key, [])
        # parts D/E stored dropped entries as full dicts; normalize to names
        dn = [e['name'] if isinstance(e, dict) else e for e in dn_raw]
        assert sorted(tn + dn) == sorted(fn), f'{n}.{key}: trimmed+dropped != full'
        assert not (set(tn) & set(dn)), f'{n}.{key} overlap'
        tot_dropped += len(dn)
        for e in f[key]:
            cnt_full[e['status']] += 1
        for e in r[key]:
            cnt_trim[e['status']] += 1
    tot_full += len(f['shuyukh']) + len(f['talamid'])
    tot_trim += len(r['shuyukh']) + len(r['talamid'])
    chain_names = set(r['chain'])
    for key in ('shuyukh','talamid'):
        for name in dropped.get(str(n), {}).get(key, []):
            assert name not in chain_names, f'{n}: chain member dropped: {name}'
    for key in ('shuyukh','talamid'):
        for name in dropped.get(str(n), {}).get(key, []):
            st = [e['status'] for e in f[key] if e['name'] == name]
            assert st == ['thabit'], f'{n}: dropped non-thabit {name} {st}'

assert not errors, '\n'.join(errors)
json.dump(trim, open(f'{root}/batch183.json','w'), ensure_ascii=False, indent=1)
json.dump(full, open('/home/hatch/workspace/rijal_isnad/data/full_lists_archive/batch183_full.json','w'), ensure_ascii=False, indent=1)
json.dump({'batch':183,'dropped':dropped}, open(f'{root}/batch183_trim_dropped.json','w'), ensure_ascii=False, indent=1)
def md5(p):
    return hashlib.md5(open(p,'rb').read()).hexdigest()
print('narrators:', len(trim), got)
print('full relations:', tot_full, cnt_full)
print('trimmed relations:', tot_trim, cnt_trim)
print('alerts:', tot_alerts, 'dropped:', tot_dropped)
print('batch183.json md5:', md5(f'{root}/batch183.json'))
print('batch183_full.json md5:', md5('/home/hatch/workspace/rijal_isnad/data/full_lists_archive/batch183_full.json'))
print('batch183_trim_dropped.json md5:', md5(f'{root}/batch183_trim_dropped.json'))
print('MERGE OK')

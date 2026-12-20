#!/usr/bin/env python3
"""Merge batch 181 parts A-H into data/batch181.json + full archive + trim dropped.
Verifies: 16 narrators, numbers 2952,2953,2955-2968 (2954 vacant);
full == trimmed + dropped per narrator; chain[hi]==name; gauge==0;
no forbidden chars in visible fields; no chain member dropped by trim.
"""
import json, hashlib, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'
parts = ['A','B','C','D','E','F','G','H']
trim, full = [], []
dropped = {}
for p in parts:
    trim += json.load(open(f'{root}/batch181_part{p}.json'))
    full += json.load(open(f'{root}/batch181_part{p}_full.json'))
    d = json.load(open(f'{root}/batch181_part{p}_trim_dropped.json'))
    dd = d['dropped'] if isinstance(d, dict) else d
    dropped.update(dd)
trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
expected = [2952, 2953] + list(range(2955, 2969))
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
        dn = dropped.get(str(n), {}).get(key, [])
        assert sorted(tn + dn) == sorted(fn), f'{n}.{key}: trimmed+dropped != full'
        assert not (set(tn) & set(dn)), f'{n}.{key} overlap'
        tot_dropped += len(dn)
        for e in f[key]:
            cnt_full[e['status']] += 1
        for e in r[key]:
            cnt_trim[e['status']] += 1
    tot_full += len(f['shuyukh']) + len(f['talamid'])
    tot_trim += len(r['shuyukh']) + len(r['talamid'])
    # no chain member dropped
    chain_names = set(r['chain'])
    for key in ('shuyukh','talamid'):
        for name in dropped.get(str(n), {}).get(key, []):
            assert name not in chain_names, f'{n}: chain member dropped: {name}'
    # dropped must all be thabit (per audit convention check, warn only)
    for key in ('shuyukh','talamid'):
        for name in dropped.get(str(n), {}).get(key, []):
            st = [e['status'] for e in f[key] if e['name'] == name]
            assert st == ['thabit'], f'{n}: dropped non-thabit {name} {st}'

assert not errors, '\n'.join(errors)
json.dump(trim, open(f'{root}/batch181.json','w'), ensure_ascii=False, indent=1)
json.dump(full, open('/home/hatch/workspace/rijal_isnad/data/full_lists_archive/batch181_full.json','w'), ensure_ascii=False, indent=1)
json.dump({'batch':181,'dropped':dropped}, open(f'{root}/batch181_trim_dropped.json','w'), ensure_ascii=False, indent=1)
def md5(p):
    return hashlib.md5(open(p,'rb').read()).hexdigest()
print('narrators:', len(trim), got)
print('full relations:', tot_full, cnt_full)
print('trimmed relations:', tot_trim, cnt_trim)
print('alerts:', tot_alerts, 'dropped:', tot_dropped)
print('batch181.json md5:', md5(f'{root}/batch181.json'))
print('batch181_full.json md5:', md5('/home/hatch/workspace/rijal_isnad/data/full_lists_archive/batch181_full.json'))
print('batch181_trim_dropped.json md5:', md5(f'{root}/batch181_trim_dropped.json'))
print('MERGE OK')

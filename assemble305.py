#!/usr/bin/env python3
"""Assemble batch 305: verify part files (already trimmed 6+6 by the
researchers) against their _full files, write batch305.json (trimmed) +
full archive. Entries 4167-4189; TK = entry - 650 to 4175, - 652 from 4176;
IW = TK + 984 to 3518, + 985 from 3519, + 986 from 3521, + 987 from 3524
(break 228 = IW 4510). Deferred by name (no tarjama): 4187 #125, 4192 #126
(to be confirmed by Parts G/H from live IW headers).
"""
import json, re

root = '/home/hatch/workspace/rijal_isnad'
trimmed = []
full = []
for p in 'ABCDEFGH':
    trimmed += json.load(open(f'{root}/data/batch305_part{p}.json', encoding='utf-8'))
    full += json.load(open(f'{root}/data/batch305_part{p}_full.json', encoding='utf-8'))
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4948, 4964)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4948, 4964))

def norm_drop_name(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    return re.sub(r'\s+', ' ', x).strip()

def toks(x):
    return norm_drop_name(x).split()

def same_person(a, b):
    ta, tb = toks(a), toks(b)
    if ta == tb:
        return True
    def subseq(short, long_):
        it = iter(long_)
        return all(any(t == s for t in it) for s in short)
    return subseq(ta, tb) or subseq(tb, ta)

def find_match(name, names):
    for n in names:
        if same_person(name, n):
            return n
    return None

problems = []
chain_outside = {}
for t, f in zip(trimmed, full):
    assert set(t.keys()) == set(f.keys()), (t['n'], 'key mismatch trimmed/full')
    for kind in ('shuyukh', 'talamid'):
        assert len(t[kind]) <= 6, (t['n'], kind, 'box > 6')
        tn = [x['name'] for x in t[kind]]
        fn = [x['name'] for x in f[kind]]
        for n in tn:
            assert find_match(n, fn), (t['n'], kind, 'trimmed name matches no full name', n)
        dropped = [n for n in fn if not find_match(n, tn)]
        for x in f[kind]:
            if x['status'] != 'thabit' and x['name'] in dropped:
                problems.append((t['n'], 'dropped non-thabit', x['name'], x['status']))
        notes = ' '.join(a.get('note', '') for a in t['alerts'])
        notes_n = norm_drop_name(notes)
        for dname in dropped:
            dn = norm_drop_name(dname)
            tk = dn.split()
            ok = dn in notes_n or ' '.join(tk[:3]) in notes_n or ' '.join(tk[:2]) in notes_n
            if not ok:
                problems.append((t['n'], 'dropped name not in alerts', dname))
    full_names = [y['name'] for y in f['shuyukh'] + f['talamid']] + [t['name']]
    trim_names = [y['name'] for y in t['shuyukh'] + t['talamid']] + [t['name']]
    outside = [c for c in t['chain']
               if find_match(c, full_names) and not find_match(c, trim_names)]
    if outside:
        chain_outside[t['n']] = outside
    notinfull = [c for c in t['chain'] if not find_match(c, full_names)]
    if notinfull:
        print(f"  {t['n']}: chain members outside full lists (ancestors, documented): {notinfull}")
    assert t['chain'][t['hi']] == t['name'], (t['n'], 'hi mismatch')
    assert t['gauge'] == 0

print('PROBLEMS:', problems)
print('CHAIN MEMBERS DROPPED BY TRIM:', chain_outside)
assert not problems, problems
assert not chain_outside, chain_outside

json.dump(trimmed, open(f'{root}/data/batch305.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch305_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('wrote data/batch305.json + data/full_lists_archive/batch305_full.json')

nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
from collections import Counter
c = Counter()
for r in full:
    for x in r['shuyukh'] + r['talamid']:
        c[x['status']] += 1
ct = Counter()
for r in trimmed:
    for x in r['shuyukh'] + r['talamid']:
        ct[x['status']] += 1
print('full statuses:', dict(c), 'trimmed statuses:', dict(ct))
for r in trimmed:
    print(f"--- {r['n']} jarh: {r['jarh'][:160]}")
    print(f"    hadith: {r['hadith'][:160]}")
    print(f"    death: {r['death']} | city: {r['city']} | kunya: {r['kunya']}")
print('ASSEMBLE305 OK')

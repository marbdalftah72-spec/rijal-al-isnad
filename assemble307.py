#!/usr/bin/env python3
"""Assemble batch 307: verify part files (already trimmed 6+6 by the
researchers) against their _full files, write batch307.json (trimmed) +
full archive. Entries 4213-4230 (16 new; 4213 covered <- 581; 4215
deferred by name #127; 4222/4223 tamyiz STOOD, no new deferral).
TK = entry - 654 through 4214, then - 655 from 4216. IW = TK + 990
through 3562, + 991 at 3563-3564, + 992 at 3565-3571, + 993 at 3572-3574,
+ 994 at 3575 (breaks: 231 = IW 4553, 232 = IW 4564, 233 = IW 4568,
234 = IW 4570; reserves 4231 TK 3576 IW 4571, 4232 TK 3577 IW 4572).
Next break 235; next name-deferral #128.
DROPPED-NON-THABIT RULE (batch 291/302 precedent): a dropped non-thabit
is allowed ONLY if documented by full name in the narrator's alerts
(4994: Juwayriya ibn Asma' mursal, dropped, named in two alerts).
"""
import json, re

root = '/home/hatch/workspace/rijal_isnad'
trimmed = []
full = []
for p in 'ABCDEFGH':
    trimmed += json.load(open(f'{root}/data/batch307_part{p}.json', encoding='utf-8'))
    full += json.load(open(f'{root}/data/batch307_part{p}_full.json', encoding='utf-8'))
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4980, 4996)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4980, 4996))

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
allowed_dropped_nonthabit = []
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
        notes = ' '.join(a.get('note', '') for a in t['alerts'])
        notes_n = norm_drop_name(notes)
        for x in f[kind]:
            if x['status'] != 'thabit' and x['name'] in dropped:
                dn = norm_drop_name(x['name'])
                tk = dn.split()
                ok = dn in notes_n or ' '.join(tk[:3]) in notes_n or ' '.join(tk[:2]) in notes_n
                if ok:
                    allowed_dropped_nonthabit.append((t['n'], x['name'], x['status']))
                else:
                    problems.append((t['n'], 'dropped non-thabit NOT documented in alerts',
                                     x['name'], x['status']))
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
print('ALLOWED DROPPED NON-THABIT (documented by name, batch 291/302 precedent):',
      allowed_dropped_nonthabit)
print('CHAIN MEMBERS DROPPED BY TRIM:', chain_outside)
assert not problems, problems
assert not chain_outside, chain_outside

json.dump(trimmed, open(f'{root}/data/batch307.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch307_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('wrote data/batch307.json + data/full_lists_archive/batch307_full.json')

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
print('ASSEMBLE307 OK')

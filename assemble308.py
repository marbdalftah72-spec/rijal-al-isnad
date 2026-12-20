#!/usr/bin/env python3
"""Assemble batch 308: verify part files (already trimmed 6+6 by the
researchers) against their _full files, renumber by entry order, write
batch308.json (trimmed) + full archive. Entries 4231-4248 (16 new;
4240 covered <- 1141; 4245 tamyiz deferred by name #128, substituted
by 4248; reserves 4249-4253 unscanned).
TK = entry - 655 through 4244, then - 656 from 4246 (4245 has no TK
tarjama = break 235). IW = TK + 995 throughout (3576-3592).
Renumber map (temp n -> final n): partI 4980->4996, 4981->4997;
F 5009 (entry 4248) -> 5011; G 5010 (entry 4246) -> 5009,
G 5011 (entry 4247) -> 5010. All others keep temp n.
DROPPED-NON-THABIT RULE (batch 291/302 precedent): a dropped non-thabit
is allowed ONLY if documented by full name in the narrator's alerts.
"""
import json, re

root = '/home/hatch/workspace/rijal_isnad'
trimmed = []
full = []
for p in 'ABCDEFG':
    trimmed += json.load(open(f'{root}/data/batch308_part{p}.json', encoding='utf-8'))
    full += json.load(open(f'{root}/data/batch308_part{p}_full.json', encoding='utf-8'))
# part I (entries 4231/4232, researched in batch 307, temp n 4980/4981)
partI = json.load(open(f'{root}/data/batch307_partI.json', encoding='utf-8'))
partI_full = json.loads(json.dumps(partI))  # no trim: 1+1 each

RENUM = {4980: 4996, 4981: 4997,  # part I
         5009: 5011,              # F second record is entry 4248
         5010: 5009, 5011: 5010}  # G records are entries 4246/4247
# apply renumber: F's 5009 and G's 5010/5011 collide with each other if done
# naively, so renumber by identity (part, old_n)
def apply(recs, part):
    out = []
    for r in recs:
        r = dict(r)
        if part == 'I':
            r['n'] = RENUM[r['n']]
        elif part == 'F' and r['n'] == 5009:
            r['n'] = 5011
        elif part == 'G' and r['n'] == 5010:
            r['n'] = 5009
        elif part == 'G' and r['n'] == 5011:
            r['n'] = 5010
        out.append(r)
    return out

trimmed = apply(trimmed, 'X')  # A-G keep temp n except F/G handled below
full = apply(full, 'X')
# redo properly: reload and apply per-part
trimmed = []
full = []
for p in 'ABCDEFG':
    t = json.load(open(f'{root}/data/batch308_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch308_part{p}_full.json', encoding='utf-8'))
    trimmed += apply(t, p)
    full += apply(f, p)
trimmed += apply(partI, 'I')
full += apply(partI_full, 'I')
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4996, 5012)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4996, 5012))
print('entries order:', [(r['n'], r['name']) for r in trimmed])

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

json.dump(trimmed, open(f'{root}/data/batch308.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch308_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('wrote data/batch308.json + data/full_lists_archive/batch308_full.json')

# also write renumbered partI files for the record
json.dump(apply(partI, 'I'), open(f'{root}/data/batch308_partI.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(apply(partI_full, 'I'), open(f'{root}/data/batch308_partI_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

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
print('ASSEMBLE308 OK')

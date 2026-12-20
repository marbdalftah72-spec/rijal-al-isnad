#!/usr/bin/env python3
"""Merge batch 199: parts A-C (provisional numbers) into data/batch199.json
(first 16 narrators in entry order, final numbers 3249-3264) + reserve
data/batch199_partD.json (remaining 7, final numbers 3265-3271, for batch 200).

Provisional -> final renumbering (entry order):
  part A: 3249-3254 unchanged (entries 1979, 1985, 1986, 1987, 1988, 1990)
  part B: 3257->3255, 3258->3256, 3259->3257, 3260->3258, 3261->3259,
          3262->3260, 3263->3261, 3264->3262, 3265->3263
          (entries 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000)
  part C: 3267->3264, 3268->3265, 3269->3266, 3270->3267, 3271->3268,
          3272->3269, 3273->3270, 3274->3271
          (entries 2002, 2004, 2005, 2006, 2007, 2010, 2011, 2012)
Covered (no number): 1989 <- 782, 1991 <- 1580, 2001 <- 873,
2003 <- 262, 2008 <- 561, 2009 <- 659 (all verified by coordinator from
the cited batch files: rank/tabaqa/death match Taqrib).
No new deferrals, no out-of-scope entries in this batch.
Offsets verified by all three parts from direct page headers:
TK = entry - 32, Islamweb = TK + 134, no break.
Verifies: 23 narrators total; full == trimmed + dropped per narrator;
chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full
lists survives in the trimmed boxes.
"""
import json, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

RENUM = {
    3249: 3249, 3250: 3250, 3251: 3251, 3252: 3252, 3253: 3253, 3254: 3254,
    3257: 3255, 3258: 3256, 3259: 3257, 3260: 3258, 3261: 3259,
    3262: 3260, 3263: 3261, 3264: 3262, 3265: 3263,
    3267: 3264, 3268: 3265, 3269: 3266, 3270: 3267, 3271: 3268,
    3272: 3269, 3273: 3270, 3274: 3271,
}
SOURCES = [
    ('batch199_partA.json', 'batch199_partA_full.json',
     'batch199_partA_trim_dropped.json'),
    ('batch199_partB.json', 'batch199_partB_full.json',
     'batch199_partB_trim_dropped.json'),
    ('batch199_partC.json', 'batch199_partC_full.json',
     'batch199_partC_trim_dropped.json'),
]

def norm_dropped(d):
    if isinstance(d, dict) and 'dropped' in d:
        d = d['dropped']
    if isinstance(d, list):
        out = {}
        for item in d:
            n = item.get('n') or item.get('number')
            out[str(int(n))] = item
        return out
    return d

trim, full = [], []
dropped = {}
for tf, ff, df in SOURCES:
    t = json.load(open(f'{root}/{tf}'))
    f = json.load(open(f'{root}/{ff}'))
    d = json.load(open(f'{root}/{df}'))
    dd = norm_dropped(d)
    for r in t:
        assert r['n'] in RENUM, f'{tf}: unexpected n {r["n"]}'
        r['n'] = RENUM[r['n']]
        trim.append(r)
    for r in f:
        assert r['n'] in RENUM, f'{ff}: unexpected n {r["n"]}'
        r['n'] = RENUM[r['n']]
        full.append(r)
    for k, v in dd.items():
        assert int(k) in RENUM, f'{df}: unexpected n {k}'
        dropped[str(RENUM[int(k)])] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}

trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert len(trim) == 23 and len(full) == 23, (len(trim), len(full))
assert [r['n'] for r in trim] == list(range(3249, 3272))
assert [r['n'] for r in full] == list(range(3249, 3272))

batch_trim = trim[:16]
batch_full = full[:16]
reserve_trim = trim[16:]
reserve_full = full[16:]
assert [r['n'] for r in batch_trim] == list(range(3249, 3265))
assert [r['n'] for r in reserve_trim] == list(range(3265, 3272))
batch_dropped = {str(k): v for k, v in dropped.items() if int(k) < 3265}
reserve_dropped = {str(k): v for k, v in dropped.items() if int(k) >= 3265}

FORBIDDEN = ['(', ')', ':', 'ﷺ', '/', '+', '\u2014']
VISIBLE = ['name', 'full', 'kunya', 'rank', 'tabaqa', 'death', 'birth', 'age',
           'city', 'jarh', 'hadith', 'chain_title']
errors = []
def scan_text(s, where):
    for ch in FORBIDDEN:
        if ch in s:
            errors.append(f'{where}: forbidden {ch!r} in {s[:60]!r}')
def scan_rec(r, where):
    for f in VISIBLE:
        v = r.get(f)
        if isinstance(v, str):
            scan_text(v, f'{where}.{f}')
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            scan_text(e.get('name', ''), f'{where}.{lst}.name')
            scan_text(e.get('death', ''), f'{where}.{lst}.death')
    for e in r.get('chain', []):
        scan_text(e, f'{where}.chain')
    for a in r.get('alerts', []):
        scan_text(a.get('name', ''), f'{where}.alert.name')
        scan_text(a.get('note', ''), f'{where}.alert.note')
    for p in r.get('places', []):
        scan_text(p, f'{where}.places')

LAT = re.compile(r'[A-Za-z]')
for r in trim:
    scan_rec(r, f"trim {r['n']}")
    if r.get('gauge') != 0:
        errors.append(f"{r['n']}: gauge != 0")
    if not r.get('alerts'):
        errors.append(f"{r['n']}: no alerts")
    ch = r.get('chain', [])
    hi = r.get('hi')
    if not (0 <= hi < len(ch)) or ch[hi] != r['name']:
        errors.append(f"{r['n']}: chain[hi] != name ({ch} hi={hi} name={r['name']})")
    if len(r.get('shuyukh', [])) > 6 or len(r.get('talamid', [])) > 6:
        errors.append(f"{r['n']}: over 6+6")
    for f in VISIBLE:
        v = r.get(f)
        if isinstance(v, str) and LAT.search(v):
            errors.append(f"{r['n']}.{f}: latin chars in {v[:40]!r}")
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e.get('status') not in ('thabit', 'mukhtalaf', 'mursal'):
                errors.append(f"{r['n']}.{lst}.{e.get('name')}: bad status {e.get('status')}")
            if LAT.search(e.get('name', '')):
                errors.append(f"{r['n']}.{lst}: latin in {e.get('name')!r}")
    dr = dropped.get(str(r['n']), {})
    dropnames = set(dr.get('shuyukh', [])) | set(dr.get('talamid', []))
    for c in ch:
        if c in dropnames:
            errors.append(f"{r['n']}: chain member dropped by trim: {c}")
for r in full:
    scan_rec(r, f"full {r['n']}")
    t = next(x for x in trim if x['n'] == r['n'])
    dr = dropped.get(str(r['n']), {})
    for lst in ('shuyukh', 'talamid'):
        fnames = [e['name'] for e in r.get(lst, [])]
        tnames = [e['name'] for e in t.get(lst, [])]
        dnames = dr.get(lst, [])
        if sorted(fnames) != sorted(tnames + dnames):
            errors.append(f"{r['n']}.{lst}: full != trimmed+dropped "
                          f"({len(fnames)} vs {len(tnames)}+{len(dnames)})")
        if len(set(fnames)) != len(fnames):
            errors.append(f"{r['n']}.{lst}: duplicate in full list")
        for e in r.get(lst, []):
            if e.get('status') in ('mukhtalaf', 'mursal') and e['name'] not in tnames:
                errors.append(f"{r['n']}.{lst}: non-thabit {e['name']} "
                              f"({e['status']}) dropped by trim")

if errors:
    print('ERRORS:')
    for e in errors:
        print(' -', e)
    raise SystemExit(1)

json.dump(batch_trim, open(f'{root}/batch199.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 199, 'dropped': batch_dropped},
          open(f'{root}/batch199_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(batch_full, open(f'{root}/full_lists_archive/batch199_full.json', 'w'),
          ensure_ascii=False, indent=1)
json.dump(reserve_trim, open(f'{root}/batch199_partD.json', 'w'), ensure_ascii=False, indent=1)
json.dump(reserve_full, open(f'{root}/batch199_partD_full.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'dropped': reserve_dropped},
          open(f'{root}/batch199_partD_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)

def stats(rs, fs, dr):
    th = mu = mr = 0
    for r in fs:
        for lst in ('shuyukh', 'talamid'):
            for e in r.get(lst, []):
                if e['status'] == 'thabit': th += 1
                elif e['status'] == 'mukhtalaf': mu += 1
                else: mr += 1
    th2 = mu2 = mr2 = 0
    for r in rs:
        for lst in ('shuyukh', 'talamid'):
            for e in r.get(lst, []):
                if e['status'] == 'thabit': th2 += 1
                elif e['status'] == 'mukhtalaf': mu2 += 1
                else: mr2 += 1
    al = sum(len(r.get('alerts', [])) for r in rs)
    nd = sum(len(v.get('shuyukh', [])) + len(v.get('talamid', [])) for v in dr.values())
    return th + mu + mr, th, mu, mr, th2 + mu2 + mr2, th2, mu2, mr2, al, nd

print('MERGED OK: batch 199 = 16 narrators 3249-3264; reserve = 7 narrators 3265-3271')
for label, rs, fs, dr in [('batch199', batch_trim, batch_full, batch_dropped),
                          ('reserve', reserve_trim, reserve_full, reserve_dropped)]:
    tf, t, m, mr, t2, t2a, m2, mr2, al, nd = stats(rs, fs, dr)
    print(f'{label}: full {tf} (thabit {t}, mukhtalaf {m}, mursal {mr}); '
          f'trimmed {t2} (thabit {t2a}, mukhtalaf {m2}, mursal {mr2}); '
          f'alerts {al}; dropped {nd}')
for r in batch_trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")
print('reserve:')
for r in reserve_trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

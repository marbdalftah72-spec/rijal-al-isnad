#!/usr/bin/env python3
"""Merge batch 200: reserve part D (3265-3271, written in batch 199) +
parts A-C (3272-3280, final numbers already) into data/batch200.json
(16 narrators, final numbers 3265-3280).

Numbering map (entry order):
  reserve (part D): entries 2004, 2005, 2006, 2007, 2010, 2011, 2012
    -> 3265, 3266, 3267, 3268, 3269, 3270, 3271
  part A: entries 2013, 2014, 2015 -> 3272, 3273, 3274
  part B: entries 2016, 2017, 2018 -> 3275, 3276, 3277
  part C: entries 2019, 2021, 2023 -> 3278, 3279, 3280
Covered (no number): 2020 <- 924 (verified by part C from Islamweb 2127
directly: 7 shuyukh + 10 talamid match file 924 name by name),
2022 <- 159 (verified by part C from Islamweb 2129 directly: file 159's
6+6 all in al-Mizzi's lists of 16+26).
No new deferrals, no out-of-scope entries in this batch.
Offset breaks verified by all three parts from direct page headers:
(1) TK = entry - 30 from entry 2013 (two unnumbered tarjamas TK 1981
Zarara ghayr mansub from Abd al-Rahman ibn Abza and TK 1982 Zarara
ghayr mansub from Aisha, no Taqrib entry, on Islamweb 2115-2116);
(2) Islamweb = TK + 134 until TK 1986, then + 137 from TK 1987
(three unnumbered pages 2121, 2122, 2123: referrals of Zar'a Abu Amr
al-Saybani, «wa-min al-awham», and Zurayq ibn Hayyan + heading).
Coordinator decisions at merge:
- 3269 (Zurara ibn Karim) tabaqa «al-tabaqa al-ula - al-tabi'un» KEPT,
  on precedents 517 and 2200 (both «lahu ru'ya»); 2106 is not a true
  counter-precedent (rank «waththaqahu Abu Dawud», not «lahu ru'ya»).
- 3276 (Zafar ibn Aws) tabaqa same, on 517, 2200, 3269; audit200_partB
  wrongly cited 3272 as a precedent — corrected in the audit file.
- 3280's box death for Ya'qub ibn Ishaq al-Hadrami kept at 205 (famous,
  precedents 137, 139); batch 180's box death 222 for the same name in
  narrator 2939's talamid is a documented conflict, open item, delivered
  batch 180 NOT modified.
- 2024 covered <- 1344 (name/kunya/city/rank/tabaqa/death match); file
  1344's full-name middle segment «ibn Ruzayq ibn Isma'il» differs from
  Taqrib's «ibn al-Salt» — documented open item, delivered batch 83 NOT
  modified.
Verifies: 16 narrators total; full == trimmed + dropped per narrator;
chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full
lists survives in the trimmed boxes.
"""
import json, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

SOURCES = [
    ('batch200_partD.json', 'batch200_partD_full.json',
     'batch200_partD_trim_dropped.json'),
    ('batch200_partA.json', 'batch200_partA_full.json',
     'batch200_partA_trim_dropped.json'),
    ('batch200_partB.json', 'batch200_partB_full.json',
     'batch200_partB_trim_dropped.json'),
    ('batch200_partC.json', 'batch200_partC_full.json',
     'batch200_partC_trim_dropped.json'),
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
        trim.append(r)
    for r in f:
        full.append(r)
    for k, v in dd.items():
        dropped[str(int(k))] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}

trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert len(trim) == 16 and len(full) == 16, (len(trim), len(full))
assert [r['n'] for r in trim] == list(range(3265, 3281))
assert [r['n'] for r in full] == list(range(3265, 3281))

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

json.dump(trim, open(f'{root}/batch200.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 200, 'dropped': dropped},
          open(f'{root}/batch200_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch200_full.json', 'w'),
          ensure_ascii=False, indent=1)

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

print('MERGED OK: batch 200 = 16 narrators 3265-3280')
tf, t, m, mr, t2, t2a, m2, mr2, al, nd = stats(trim, full, dropped)
print(f'batch200: full {tf} (thabit {t}, mukhtalaf {m}, mursal {mr}); '
      f'trimmed {t2} (thabit {t2a}, mukhtalaf {m2}, mursal {mr2}); '
      f'alerts {al}; dropped {nd}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

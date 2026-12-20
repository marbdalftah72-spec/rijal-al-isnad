#!/usr/bin/env python3
"""Merge batch 201: parts A-D (temp numbers 3281-3296, final already) into
data/batch201.json (16 narrators, final numbers 3281-3296).

Numbering map (entry order):
  part A: entries 2025, 2026, 2027, 2031 -> 3281, 3282, 3283, 3284
  part B: entries 2032, 2033, 2034, 2035 -> 3285, 3286, 3287, 3288
  part C: entries 2041, 2043, 2044, 2045 -> 3289, 3290, 3291, 3292
  part D: entries 2046, 2047, 2050, 2052 -> 3293, 3294, 3295, 3296
Covered (no number): 2024 <- 1344 (verified in batch 200 audit),
2028 <- 1667 (part A, direct page 2135: 6+6 of file 1667 all in
al-Mizzi's lists), 2040 <- 861 (part B, direct page 2145),
2042 <- 178 (part C, direct page 2148), 2048 <- 1596 (part C, direct
page 2154), 2049 <- 1078 (part D, direct page 2155), 2051 <- 119
(part D, direct page 2157).
New deferrals by name: #68 entry 2029 Zakariya ibn Yahya al-Saji
al-Basri (tamyiz), #69 entry 2030 Zakariya ibn Yahya ibn Zakariya ibn
Abi Za'ida al-Wadi'i — both with no independent numbered TK tarjama;
deferred list by name becomes 69. No out-of-scope entries.
Unwritten, carried to batch 202 (precedent: entry 1979 -> batch 199):
entries 2036 Zamil ibn Abbas (TK 2004 / Islamweb 2141), 2037 Zanba'
ibn Rawh (TK 2005 / Islamweb 2142), 2038 Zanfal ibn Abd Allah
(TK 2006 / Islamweb 2143), 2039 Zahdam ibn Mudrib (TK 2007 /
Islamweb 2144) — direct pages examined by part B, maps recorded in
data/audit201_partB.md, not consumed by any part (each part stopped
after 4 written). Batch 202 writes them first, then resumes at 2053.
Offset breaks verified by all four parts from direct page headers:
(1) TK = entry - 30 until entry 2028, then - 32 from entry 2031 (the
two deferred entries 2029-2030 have no numbered tarjama);
(2) Islamweb = TK + 137 until TK 2009, then + 138 from TK 2010
(page 2147 «Zuhayr ibn al-Aqmar Abu Kathir, yati fi al-kuna»,
referral with no tarjama number).
(3) For batch 202: TK 2022 «Zuhayr ghayr mansub» (Islamweb 2160) has
no Taqrib entry, so TK = entry - 31 from entry 2054.
Coordinator decisions at merge:
- 3281's city (al-Basra) KEPT on precedents 221 and 2335 (al-Hubti),
  since his tarjama names no city; documented in part A's audit.
- 3284's al-Tirmidhi symbol (Taqrib «kh» alone vs al-Mizzi's header
  «kh t») and the al-Bukhari shaykh dispute (2030 vs 2031) left
  documented without resolution; delivered data unchanged.
- 3293 (Zuhayr ibn Uthman) written with EMPTY boxes on precedent
  3236; identity/sahaba doubt (al-Bukhari: «lam yasih isnaduhu wa la
  yu'raf lahu suhba») documented in alerts without resolution.
- Box deaths: Thawr ibn Yazid 153 in 3290's talamid (part C) vs 150
  in batches 40/41/42/45/49/50/69/73/74/106 — both views transmitted,
  open review item, delivered batches NOT modified. Anas ibn Malik 93
  in 3292's shuyukh (part C) vs 92 in batches 53/59 only — 93 is the
  famous view, kept; delivered batches NOT modified.
Verifies: 16 narrators total; full == trimmed + dropped per narrator;
chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full
lists survives in the trimmed boxes.
"""
import json, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

SOURCES = [
    ('batch201_partA.json', 'batch201_partA_full.json',
     'batch201_partA_trim_dropped.json'),
    ('batch201_partB.json', 'batch201_partB_full.json',
     'batch201_partB_trim_dropped.json'),
    ('batch201_partC.json', 'batch201_partC_full.json',
     'batch201_partC_trim_dropped.json'),
    ('batch201_partD.json', 'batch201_partD_full.json',
     'batch201_partD_trim_dropped.json'),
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
assert [r['n'] for r in trim] == list(range(3281, 3297))
assert [r['n'] for r in full] == list(range(3281, 3297))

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

json.dump(trim, open(f'{root}/batch201.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 201, 'dropped': dropped},
          open(f'{root}/batch201_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch201_full.json', 'w'),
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

print('MERGED OK: batch 201 = 16 narrators 3281-3296')
tf, t, m, mr, t2, t2a, m2, mr2, al, nd = stats(trim, full, dropped)
print(f'batch201: full {tf} (thabit {t}, mukhtalaf {m}, mursal {mr}); '
      f'trimmed {t2} (thabit {t2a}, mukhtalaf {m2}, mursal {mr2}); '
      f'alerts {al}; dropped {nd}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

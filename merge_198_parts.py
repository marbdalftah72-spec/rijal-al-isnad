#!/usr/bin/env python3
"""Merge batch 198: reserve (batch197_partD, 3233-3236) + parts A-C
(3237-3248) into data/batch198.json + full archive + trim dropped.
Expected numbering (final numbers 3233-3248):
  reserve D: 1963->3233, 1964->3234, 1965->3235, 1966->3236
  part A: entries 1967-1972 -> 3237-3240 (4 written)
  part B: entries 1973-1979 -> 3241-3244 (4 written)
  part C: entries 1980-1987 -> 3245-3248 (4 written)
Covered/skipped/deferred inside the parts' ranges are documented in the
part audits; if a part writes fewer than 4, the expected list below must
be adjusted at merge time (vacant numbers documented, never reused).
TK tarjama map (from direct page headers, verified by parts):
  reserve: 1963 <- 1931/2064; 1964 <- 1932/2065; 1965 <- 1933/2066;
  1966 <- 1934/2067 (tamyiz).
Offsets: TK = entry - 32 from entry 1960; Islamweb = TK + 133 from TK 1919
(unless a new break is found from page headers — see part audits).
Shamela 8609/137 (printed 211) covers entries 1958-~1974; page 138
(printed 212) from ~1975; page 139 (printed 213) from ~1980 (to be
confirmed by parts).
Coordinator fix at merge: narrator 3234 (روح بن عنبسة) — its alert
"صفحة إسلام ويب 2065" said the crawler could not extract the tarjama
text in batch 197; the coordinator re-opened the direct page in this run
(Islamweb 2065, header "1932 - (ق) : روح بن عنبسة بن سعيد بن أبي عياش
القرشي الأموي البصري ، والد عبد الكريم بن روح ، مولى عثمان بن عفان"):
روى عن أبيه، روى عنه ابنه عبد الكريم بن روح، وروى له ابن ماجه حديثا
واحدا — all matching the reserve record exactly. The stale alert note is
replaced below by a note recording this direct verification.
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full lists
survives in the trimmed boxes.
"""
import json, sys, re
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3233, 3249))

SOURCES = [
    ('batch197_partD.json', 'batch197_partD_full.json',
     'batch197_partD_trim_dropped.json'),
    ('batch198_partA.json', 'batch198_partA_full.json',
     'batch198_partA_trim_dropped.json'),
    ('batch198_partB.json', 'batch198_partB_full.json',
     'batch198_partB_trim_dropped.json'),
    ('batch198_partC.json', 'batch198_partC_full.json',
     'batch198_partC_trim_dropped.json'),
]

def norm_dropped(d):
    """Accept {'dropped': {n: {shuyukh:[...], talamid:[...]}}},
    plain {n: {...}}, or a list of per-narrator dicts."""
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
        assert r['n'] in EXPECTED, f'{tf}: unexpected n {r["n"]}'
        trim.append(r)
    for r in f:
        assert r['n'] in EXPECTED, f'{ff}: unexpected n {r["n"]}'
        full.append(r)
    for k, v in dd.items():
        assert int(k) in EXPECTED, f'{df}: unexpected n {k}'
        dropped[str(int(k))] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}

trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
got = [r['n'] for r in trim]
assert got == EXPECTED, f'numbers mismatch: {got}'
assert [r['n'] for r in full] == EXPECTED
assert len(trim) == 16 and len(full) == 16

# Coordinator fix: 3234 alert "صفحة إسلام ويب 2065" — direct page verified
# in this run; replace the stale note.
for r in trim:
    if r['n'] == 3234:
        for a in r.get('alerts', []):
            if a.get('name') == 'صفحة إسلام ويب 2065':
                a['note'] = ('أعيد فتح صفحة إسلام ويب 2065 المباشرة عند دمج الدفعة 198 فظهر متن الترجمة كاملًا ـ رأسها روح بن عنبسة بن سعيد بن أبي عياش القرشي الأموي البصري والد عبد الكريم بن روح مولى عثمان بن عفان برقم الترجمة 1932 ـ وروى عن أبيه ـ وروى عنه ابنه عبد الكريم بن روح ـ وروى له ابن ماجه حديثا واحدا ـ وكلها مطابقة لسجل الراوي تمامًا بلا أي تصحيح')
        break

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

json.dump(trim, open(f'{root}/batch198.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 198, 'dropped': dropped},
          open(f'{root}/batch198_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch198_full.json', 'w'),
          ensure_ascii=False, indent=1)

th = mu = mr = 0
for r in full:
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e['status'] == 'thabit': th += 1
            elif e['status'] == 'mukhtalaf': mu += 1
            else: mr += 1
th2 = mu2 = mr2 = 0
for r in trim:
    for lst in ('shuyukh', 'talamid'):
        for e in r.get(lst, []):
            if e['status'] == 'thabit': th2 += 1
            elif e['status'] == 'mukhtalaf': mu2 += 1
            else: mr2 += 1
al = sum(len(r.get('alerts', [])) for r in trim)
ndrop = sum(len(v.get('shuyukh', [])) + len(v.get('talamid', [])) for v in dropped.values())
print(f'MERGED OK: 16 narrators 3233-3248')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

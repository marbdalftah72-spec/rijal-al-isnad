#!/usr/bin/env python3
"""Merge batch 190 parts A-E into data/batch190.json + full archive + trim dropped.
Numbering (final numbers 3103-3118, no vacancies; covered entries take NO number,
batch 188/189 precedent):
  part A: 1808->3103, 1809->3104, 1810->3105, 1811->3106
  part B: 1812->3107, 1813->3108, 1814->3109, 1815->3110
  part C: [1816 covered <- 1058], [1817 covered <- 153],
          1818->3111, 1819->3112, 1820->3113
  part D: [1821 covered <- 467], 1822->3114, 1823->3115, 1824->3116
  part E: 1825->3117, 1826->3118 (1827 contingency 3119 only if 1826 deferred)
Skipped (referrals, no number, no JSON):
  1807 Dawud ibn Abi al-Furat = Ibn Bakr (covered <- 3076);
  Dawud ibn Muawiya (sawabuhu Harun); Dawud al-Tafawi = Ibn Rashid;
  Dawud, a man of the sons of Urwa ibn Masud = Ibn Abi Asim.
Deferred in this range: none new so far (1809 tamyiz HAS an independent numbered
TK tarjama 1782, written as 3104; 1826 tamyiz verdict from part E).
TK tarjama map (from page headers):
  1808 <- 1781/1904; 1809 <- 1782/1905; 1810 <- 1783/1906; 1811 <- 1784/1907;
  1812 <- 1785/1908; 1813 <- 1786/1909; 1814 <- 1787/1910-1911;
  1815 <- 1788/1912; 1818 <- 1791/1915; 1819 <- 1792/1916; 1820 <- 1793/1918;
  1822 <- 1795/1921; 1823 <- 1796/1922; 1824 <- 1797/1923; 1825 <- 1798/?;
  1826 <- 1799/? (part E to confirm).
Offset: Islamweb = tarjama +123 for TK 1781-1787; break to +124 at TK 1788
(TK 1787 spans two Islamweb pages 1910-1911); break to +125 at TK 1793
(unnumbered referral p.1917 Dawud al-Tafawi); break to +126 at TK 1794
(unnumbered referral p.1919 Dawud, man of the sons of Urwa).
Verifies: 16 narrators, expected numbers; full == trimmed + dropped per
narrator; chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim.
"""
import json, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

EXPECTED = list(range(3103, 3119))

trim, full = [], []
dropped = {}
for p in ['A', 'B', 'C', 'D', 'E']:
    t = json.load(open(f'{root}/batch190_part{p}.json'))
    f = json.load(open(f'{root}/batch190_part{p}_full.json'))
    d = json.load(open(f'{root}/batch190_part{p}_trim_dropped.json'))
    dd = d['dropped'] if isinstance(d, dict) else d
    if p == 'E':
        # Contingency: 1827 (3119) stays for batch 191 when 1826 was written,
        # so exclude it from this merge WITHOUT rewriting part E files.
        ens = [r['n'] for r in t]
        if 3118 in ens and 3119 in ens:
            t = [r for r in t if r['n'] != 3119]
            f = [r for r in f if r['n'] != 3119]
            dd = {k: v for k, v in dd.items() if int(k) != 3119}
            print('E contingency excluded: 3119 (1827) stays for batch 191')
        elif 3118 not in ens and 3119 in ens:
            # 1826 deferred: renumber 3119 -> 3118 in memory and rewrite part E files.
            for lst in (t, f):
                for r in lst:
                    if r['n'] == 3119:
                        r['n'] = 3118
            dd = {('3118' if k == '3119' else k): v for k, v in dd.items()}
            json.dump(t, open(f'{root}/batch190_partE.json', 'w'),
                      ensure_ascii=False, indent=1)
            json.dump(f, open(f'{root}/batch190_partE_full.json', 'w'),
                      ensure_ascii=False, indent=1)
            json.dump({'dropped': dd},
                      open(f'{root}/batch190_partE_trim_dropped.json', 'w'),
                      ensure_ascii=False, indent=1)
            print('E contingency applied: 3119 (1827) renumbered to 3118')
    for r in t:
        assert r['n'] in EXPECTED, f'part {p}: unexpected n {r["n"]}'
        trim.append(r)
    for r in f:
        assert r['n'] in EXPECTED, f'part {p} full: unexpected n {r["n"]}'
        full.append(r)
    for k, v in dd.items():
        assert int(k) in EXPECTED, f'part {p} dropped: unexpected n {k}'
        dropped[str(int(k))] = {
            key: [e['name'] if isinstance(e, dict) else e for e in v.get(key, [])]
            for key in ('shuyukh', 'talamid')}
trim.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
got = [r['n'] for r in trim]
assert got == EXPECTED, f'numbers mismatch: {got}'
assert [r['n'] for r in full] == EXPECTED
assert len(trim) == 16 and len(full) == 16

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

import re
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
    # chain members must not be dropped by trim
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

if errors:
    print('ERRORS:')
    for e in errors:
        print(' -', e)
    raise SystemExit(1)

json.dump(trim, open(f'{root}/batch190.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 190, 'dropped': dropped},
          open(f'{root}/batch190_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch190_full.json', 'w'),
          ensure_ascii=False, indent=1)

# stats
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
print(f'MERGED OK: 16 narrators 3103-3118')
print(f'relations full: {th+mu+mr} (thabit {th}, mukhtalaf {mu}, mursal {mr})')
print(f'relations trimmed: {th2+mu2+mr2} (thabit {th2}, mukhtalaf {mu2}, mursal {mr2})')
print(f'alerts: {al}; dropped by trim: {ndrop}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

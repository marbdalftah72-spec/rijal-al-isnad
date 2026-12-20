"""Merge batch 204: parts A-F (final numbers 3329-3344) into
data/batch204.json (16 narrators, final numbers 3329-3344).

Numbering map (entry order):
  part A: entries 2088, 2089, 2090, 2091 -> 3329, 3330, 3331, 3332
  part B: entries 2093, 2094, 2095 -> 3334, 3335, 3336
    (entry 2092 covered <- 747, no number; slot 3333 filled by part E)
  part C: entries 2097, 2098, 2099 -> 3338, 3339, 3340
    (entry 2096 deferred by part C for unread Islamweb page 2204;
     the coordinator read it directly and wrote it as part F -> 3337)
  part D: entries 2100, 2101, 2102, 2103 -> 3341, 3342, 3343, 3344
  part E (coordinator): entry 2104 -> 3333 (fills the vacancy left by
    covered entry 2092; written by the coordinator from the direct
    pages TK 2073 / Islamweb 2213 and Taqrib Shamela 147)
  part F (coordinator): entry 2096 -> 3337 (fills part C's deferral;
    written by the coordinator from the direct pages TK 2065 /
    Islamweb 2204 and Taqrib Shamela 146)
Covered (no number): 2092 Ziyad ibn 'Ilaqa al-Tha'labi Abu Malik <- 747
  (part B, direct page 2199: header "2061 - Ziyad ibn 'Ilaqa ibn Malik
   al-Tha'labi Abu Malik al-Kufi"; Taqrib entry text matches file 747's
   record literally: name, kunya Abu Malik, laqab al-Tha'labi, rank,
   3rd tabaqa, death).
No new deferral by name (part C's 2096 deferral was resolved by the
coordinator in this same run). No out-of-scope entries.
Offset breaks verified from direct page headers:
(1) TK = entry - 32 for entries 2088-2091 (2056-2059), then - 31 from
    entry 2092 (2061) — the break is TK tarjama 2060 "Ziyad ibn 'Amr ibn
    Hind al-Jumali al-Kufi" on Islamweb 2198 with no Taqrib entry.
(2) Islamweb = TK + 138 for TK 2056-2062 (IW 2194-2200), then + 139
    from TK 2063 (IW 2202) — the break is unnumbered referral page
    2201 ("Ziyad ibn Fayruz Abu al-'Aliya al-Barra' comes in al-Kuna"),
    then + 140 from TK 2073 (IW 2213) — the break is unnumbered
    referral page 2212 ("Ziyad ibn Nu'aym al-Hadrami, he is Ziyad ibn
    Rabi'a ibn Nu'aym, already covered").
(3) Taqrib: entries 2088-2098 on Shamela 146 / printed 220;
    entries 2099-2104 on Shamela 147 / printed 221 (Shamela = printed - 74).
Coordinator decisions at merge:
- 3333 (entry 2104, coordinator-written): hadith field documents the
  absence of a quoted text in al-Mizzi's tarjama on the 3321/3322
  precedent; chain is Ibn Khuzayma's route from Ziyad al-Hassani from
  Sufyan ibn 'Uyayna, every link in al-Mizzi's lists; "al-Jama'a" in
  al-Mizzi's "ruwa 'anhu" is the Six Books authors collectively, not a
  named narrator, so it is documented in an alert, not boxed.
- 3337 (entry 2096, coordinator-written): Qatada and Mansur ibn
  al-Mu'tamir are in al-Mizzi's "ruwa 'anhu" with the note that they
  are his peers, so they are in the full talamid list and in aqran
  and dropped by trim (precedent 3325).
- 3338 is a Companion (Badr veteran, d. 41 AH) — rank "sahabi",
  1st tabaqa, on part C's direct-page reading.
- 3342: al-Mizzi's list "wa Abi Ja'far 'Ali ibn Abi Talib" without a
  comma; part D records one shaykh "Abu Ja'far Muhammad ibn 'Ali
  al-Baqir" on al-Bukhari's word, not 'Ali ibn Abi Talib as a separate
  shaykh — documented in part D's audit.
Verifies: 16 narrators total; full == trimmed + dropped per narrator;
chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full
lists survives in the trimmed boxes.
"""
import json, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

SOURCES = [
    ('batch204_partA.json', 'batch204_partA_full.json',
     'batch204_partA_trim_dropped.json'),
    ('batch204_partB.json', 'batch204_partB_full.json',
     'batch204_partB_trim_dropped.json'),
    ('batch204_partC.json', 'batch204_partC_full.json',
     'batch204_partC_trim_dropped.json'),
    ('batch204_partD.json', 'batch204_partD_full.json',
     'batch204_partD_trim_dropped.json'),
    ('batch204_partE.json', 'batch204_partE_full.json',
     'batch204_partE_trim_dropped.json'),
    ('batch204_partF.json', 'batch204_partF_full.json',
     'batch204_partF_trim_dropped.json'),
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
assert [r['n'] for r in trim] == list(range(3329, 3345))
assert [r['n'] for r in full] == list(range(3329, 3345))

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

json.dump(trim, open(f'{root}/batch204.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 204, 'dropped': dropped},
          open(f'{root}/batch204_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch204_full.json', 'w'),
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

print('MERGED OK: batch 204 = 16 narrators 3329-3344')
tf, t, m, mr, t2, t2a, m2, mr2, al, nd = stats(trim, full, dropped)
print(f'batch204: full {tf} (thabit {t}, mukhtalaf {m}, mursal {mr}); '
      f'trimmed {t2} (thabit {t2a}, mukhtalaf {m2}, mursal {mr2}); '
      f'alerts {al}; dropped {nd}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

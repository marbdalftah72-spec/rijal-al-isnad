#!/usr/bin/env python3
"""Merge batch 202: parts A-D (final numbers 3297-3312) into
data/batch202.json (16 narrators, final numbers 3297-3312).

Numbering map (entry order):
  part A: entries 2036, 2037, 2038, 2039 -> 3297, 3298, 3299, 3300
  part B: entries 2053, 2054, 2055, 2057 -> 3301, 3302, 3303, 3304
  part C: entries 2058, 2059, 2061, 2062 -> 3305, 3306, 3307, 3308
  part D: entries 2063, 2064, 2065, 2066 -> 3309, 3310, 3311, 3312
Covered (no number): 2056 <- 1524 (part B, direct page 2163: 6+6 of
file 1524 all in al-Mizzi's lists; al-Mizzi's full lists are wider:
51 shuyukh and 34 talamid), 2060 <- 657 (part C, direct page 2167).
New deferrals by name: none — deferred list by name stays 69.
No out-of-scope entries.
Unwritten, carried to batch 203 (precedent: entry 1979 -> batch 199):
entries 2067 Ziyad ibn al-Hasan ibn Furat al-Qazzaz (TK 2036 /
Islamweb 2174), 2068 Ziyad ibn al-Husayn ibn Aws aw Qays al-Nahshali
(TK 2037 / Islamweb 2175), 2069 Ziyad ibn al-Husayn ibn Qays
al-Hanzali aw al-Riyahi Abu Jahma (TK 2038 / Islamweb 2176),
2070 Ziyad ibn Khaythama al-Ju'fi (TK 2039 / Islamweb 2177) —
wording and coverage checked quickly only, direct pages NOT yet
verified; batch 203 re-checks them fully before writing.
Offset breaks verified by all four parts from direct page headers:
(1) TK = entry - 32 in part A range (2036-2039), then - 31 from
entry 2054 (TK 2022 "Zuhayr ghayr mansub", Islamweb 2160, has no
Taqrib entry; referral "qil huwa Ibn Mu'awiya" covered under 119).
(2) Islamweb = TK + 137 in part A range (2004<-2141, 2005<-2142,
2006<-2143, 2007<-2144), then + 138 from TK 2010 (entry 2042) onward
— CORRECTION to the batch-202 brief, which stated +138 for the whole
range: the rise to +138 starts at tarjama 2010 as batch 201 documented.
No new break in parts B-D: TK = entry - 31 and Islamweb = TK + 138
fixed from entry 2053 to 2066.
Coordinator decisions at merge:
- 3306's rank "sahabi" and first tabaqa KEPT as ijtihad on the book's
  precedent for "qil lahu suhba" (2470, 3151), since Taqrib does not
  assert his companionship and gives no rank wording; Abu Hatim's
  "shaykh majhul" vs al-Nasa'i's and Ibn Hibban's tawthiq left
  documented without resolution.
- 3307: the hadith "ightanim khamsan" is mursal from 'Amr ibn
  Maymun's side, not from Ziyad's; the identity dispute with Ziyad
  ibn Abi Maryam documented without resolution (al-Mizzi: the sound
  view is that he is not him).
- 3310: Ahmad's severe rejection concerns the hadith of Banu Taghlib
  Christians, not the narrator; Abu Malik al-Ashja'i's narration
  "fa-la adri huwa hadha aw ghayruh" not entered in the lists; two
  men are named Ibrahim ibn Muhajir in the book, so the talmid is
  recorded without nisba.
- 3311: his only hadith is written by al-Mizzi in his father
  Hudhaym's tarjama (2554); its text is taken from the father's
  record; the Islamweb 2172 fetch returned a garbled head (book
  index) and the full tarjama text sits at the tail of the same page.
- 3312: the maternal-uncle relation to Yunus ibn Ubayd is in "yuqal"
  form and was not resolved.
- Box deaths: Abu Musa al-Ash'ari 50 AH in 3300's box, on Taqrib's
  own text "mata sana khamsin wa-qil ba'daha", matching narrator 21's
  record. Wabisa ibn Ma'bad's death is disputed inside the book's own
  boxes (87 vs 89 AH), so it is recorded "ghayr madhkur" in 3308.
- OPEN REVIEW ITEM (delivered batches NOT modified): file 657 (the
  covering narrator for entry 2060) has 4 shuyukh and 5 talamid, not
  6+6; it names the 4th talmid "al-Mughira ibn Ubayd Allah ibn
  Jubayr" while the direct page says "al-Mughira ibn Abd Allah ibn
  Jubayr ibn Hayya"; and its jarh carries statements (Abu Hatim and
  Abu Zur'a on irsal, al-Daraqutni) that do not appear in the fetched
  direct-page text.
Verifies: 16 narrators total; full == trimmed + dropped per narrator;
chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full
lists survives in the trimmed boxes.
"""
import json, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

SOURCES = [
    ('batch202_partA.json', 'batch202_partA_full.json',
     'batch202_partA_trim_dropped.json'),
    ('batch202_partB.json', 'batch202_partB_full.json',
     'batch202_partB_trim_dropped.json'),
    ('batch202_partC.json', 'batch202_partC_full.json',
     'batch202_partC_trim_dropped.json'),
    ('batch202_partD.json', 'batch202_partD_full.json',
     'batch202_partD_trim_dropped.json'),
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
assert [r['n'] for r in trim] == list(range(3297, 3313))
assert [r['n'] for r in full] == list(range(3297, 3313))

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

json.dump(trim, open(f'{root}/batch202.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 202, 'dropped': dropped},
          open(f'{root}/batch202_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch202_full.json', 'w'),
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

print('MERGED OK: batch 202 = 16 narrators 3297-3312')
tf, t, m, mr, t2, t2a, m2, mr2, al, nd = stats(trim, full, dropped)
print(f'batch202: full {tf} (thabit {t}, mukhtalaf {m}, mursal {mr}); '
      f'trimmed {t2} (thabit {t2a}, mukhtalaf {m2}, mursal {mr2}); '
      f'alerts {al}; dropped {nd}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

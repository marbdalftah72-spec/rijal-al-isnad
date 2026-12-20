#!/usr/bin/env python3
"""Merge batch 203: parts A-E (final numbers 3313-3328) into
data/batch203.json (16 narrators, final numbers 3313-3328).

Numbering map (entry order):
  part A: entries 2067, 2068, 2069, 2070 -> 3313, 3314, 3315, 3316
  part B: entries 2086, 2072, 2073, 2074 -> 3317, 3318, 3319, 3320
  part C: entries 2075, 2077, 2078, 2079 -> 3321, 3322, 3323, 3324
  part E (coordinator): entry 2087 -> 3325 (fills the vacancy left by
    covered entry 2085; written by the coordinator from the direct
    pages TK 2055 / Islamweb 2193 and Taqrib Shamela 146)
  part D: entries 2082, 2083, 2084 -> 3326, 3327, 3328
Covered (no number): 2076 <- 817 (part C, direct page 2182: al-Mizzi's
full lists 7 shuyukh and 16 talamid; file 817 has the same 7 shuyukh
and 6 talamid, 5 matching verbatim — see open review item below),
2080 <- 918 (part D, direct page 2186: al-Mizzi's full lists 24
shuyukh and 9 talamid; file 918's 22+8 all in al-Mizzi's lists —
see open review item below), 2081 <- 674 (part D: name "Ziyad
al-A'jam", full matches exactly), 2085 <- 1140 (coordinator, direct
page 2191: al-Mizzi's full lists 24 shuyukh and 28 talamid; file
1140's 6+6 all in al-Mizzi's lists — the first coordinator draft
wrote 2085 as 3325 before validate_batch.py caught the duplicate
name, so the draft part-E files were trashed recoverably and 2087
was written in the slot instead).
New deferral by name #70: entry 2071 Ziyad ibn Khaythama from
al-Awza'i and the like, "maqbul from the 8th, tamyiz" — no
independent numbered TK tarjama; al-Mizzi mentions him only in the
tail of tarjama 2039 ("wa huwa shaykh akhar muta'akhkhir 'an hadha").
Written in his slot 3317: reserve entry 2086 (TK 2054 / IW 2192).
No out-of-scope entries.
Offset breaks verified by all five parts from direct page headers:
(1) TK = entry - 31 in part A range (2067-2070: 2036-2039), then
- 32 from entry 2072 (2072 <- 2040 ... 2086 <- 2054) — the break
is entry 2071 with no numbered tarjama. (2) Islamweb = TK + 138
throughout, no break (2036 <- 2174 ... 2054 <- 2192). (3) Taqrib:
entries 2067-2082 on Shamela 145 / printed 219; entries 2083-2086
on Shamela 146 / printed 220 (Shamela = printed - 74). The briefs
stated Shamela 143 / printed 217 and TK = entry - 31 for the whole
range — both corrected by the researchers from the direct pages.
Coordinator decisions at merge:
- 3317's Taqrib link in audit203_partB.md corrected 145 -> 146
  (printed 219 -> 220): the coordinator opened Shamela 146 directly
  and found entries 2085 and 2086 on printed page 220.
- 3325 (entry 2087, coordinator-written): hadith field documents
  the absence of a quoted text in al-Mizzi's tarjama on the 3321/
  3322 precedent; chain is Jabir al-Ju'fi's route from Ziyad
  al-Numayri from Anas, every link in al-Mizzi's lists; his peer
  Sadaqa ibn Yasar is in the full talamid list and in aqran and is
  dropped by trim (precedent 3164 for the aqran treatment).
- 3316's hadith is from outside al-Mizzi's tarjama (Abu Ya'la,
  qiyam al-layl, via his shaykh Abu Yahya al-Qattat and his talmid
  Shuja' ibn al-Walid) — documented in part A, not invented.
- 3319's hadith is the same text as 3309's (al-Mizzi's explicit
  referral "qad katabnahu fi tarjamat Ziyad ibn al-Harith al-Sada'i").
- 3315: Ibn Abbas is mursal as his shaykh on Abu Hatim's word.
- 3326: Ubada ibn al-Samit is mukhtalaf as shaykh (Abu Hatim: "la
  ara sami'a minhu") and Maymuna is mursal (al-Mizzi: the sound
  view is from his brother Uthman from her) — both kept in the boxes.
- Box deaths: Ibn Ishaq 151 AH on his own record 161; al-A'mash
  148 AH on his own record 10; Ziyad ibn Ayyub 252 AH on his own
  record 1524; al-Abbas ibn Yazid al-Bahrani 248 AH (part B full list).
- OPEN REVIEW ITEMS (delivered batches NOT modified): (1) file 817
  (covering entry 2076) has talmid "Sa'id ibn Abi Hind" while
  al-Mizzi's list has "Abd Allah ibn Sa'id ibn Abi Hind" — likely
  confusion between father and son; (2) file 918 (covering entry
  2080) misses 2 shuyukh (Safwan ibn Sulaym, Abu Nuhayk al-Azdi)
  and 1 talmid (Misad ibn Uqba) from al-Mizzi's full lists, and its
  alert that Abu Nuhayk's reading is "mushawwash" contradicts the
  direct page "wa Abi Nuhayk al-Azdi (bukh d)"; (3) file 674's
  record marks its shaykh Abd Allah ibn Amr and its talmid Tawus
  mukhtalaf, on the Mughlatay/Ibn Hajar dispute over Ziyad Simin
  Kush's identity.
Verifies: 16 narrators total; full == trimmed + dropped per narrator;
chain[hi]==name; gauge==0; no forbidden chars in visible fields;
no chain member dropped by trim; every non-thabit relation in the full
lists survives in the trimmed boxes.
"""
import json, re, sys
sys.path.insert(0, '/home/hatch/workspace/rijal_isnad')
root = '/home/hatch/workspace/rijal_isnad/data'

SOURCES = [
    ('batch203_partA.json', 'batch203_partA_full.json',
     'batch203_partA_trim_dropped.json'),
    ('batch203_partB.json', 'batch203_partB_full.json',
     'batch203_partB_trim_dropped.json'),
    ('batch203_partC.json', 'batch203_partC_full.json',
     'batch203_partC_trim_dropped.json'),
    ('batch203_partD.json', 'batch203_partD_full.json',
     'batch203_partD_trim_dropped.json'),
    ('batch203_partE.json', 'batch203_partE_full.json',
     'batch203_partE_trim_dropped.json'),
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
assert [r['n'] for r in trim] == list(range(3313, 3329))
assert [r['n'] for r in full] == list(range(3313, 3329))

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

json.dump(trim, open(f'{root}/batch203.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'batch': 203, 'dropped': dropped},
          open(f'{root}/batch203_trim_dropped.json', 'w'), ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/full_lists_archive/batch203_full.json', 'w'),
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

print('MERGED OK: batch 203 = 16 narrators 3313-3328')
tf, t, m, mr, t2, t2a, m2, mr2, al, nd = stats(trim, full, dropped)
print(f'batch203: full {tf} (thabit {t}, mukhtalaf {m}, mursal {mr}); '
      f'trimmed {t2} (thabit {t2a}, mukhtalaf {m2}, mursal {mr2}); '
      f'alerts {al}; dropped {nd}')
for r in trim:
    print(f"  {r['n']} {r['name']} | {r['rank']} | {r['tabaqa']} | {r['death']}")

#!/usr/bin/env python3
"""Coordinator merge for batch 144: parts A, B, C, D
(Taqrib entries 852-873; narrators 2305-2320). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch144.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json + direct opens by parts):
- covered, NOT written: 853 Thumama ibn Abd Allah ibn Anas <- 739 (batch46);
  858 Thawban al-Hashimi mawla al-Nabi <- 336 (batch21);
  861 Thawr ibn Yazid al-Himsi <- 927 (batch57);
  865 Jabir ibn Zayd Abu al-Sha'tha' <- 641;
  867 Jabir ibn Samura <- 316;
  871 Jabir ibn Abd Allah <- 20 (batch2).
  Each verified by the part writer from the covering batch file + the direct
  TK tarjama page + the Taqrib entry text. No false-positive flags this batch.
- deferred by NAME: none. Deferred list stays 20 numbers + 25 names.
- Walk consumed: entries 852-873 (16 written + 6 covered + 0 deferred +
  0 skipped). Next entry: 874 Jabir ibn Umayr.

TK NUMBERING (verified by direct opens in this run):
- offset +1 from entry 852 to 866 (852<-853 ... 866 referral unnumbered);
  breaks to 0 at entry 867 because the referral of Jabir ibn Salim in the
  names section takes no number (867<-867, 868<-868, 869<-869, 870<-870,
  872<-872, 873<-873).
- islamweb = TK + 46 for TK 853-866 (899-912), then +47 from TK 867
  (867<-914 ... 873<-920). Entry 866 Jabir ibn Salim: full tarjama in the
  Kunya book (vol 33, printed 188, kunya tarjama 10); islamweb referral
  page 913; text read from the printed TK text on archive.org (direct
  source accepted under v3).
- Taqrib pages (shamela 8609): entries 852-857 on /60 (printed 134);
  entries 859-862 on /61 (printed 135); entries 863-873 on /62 (printed 136).

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop mukhtalaf/mursal):
- 2305 talamid 11 -> 6 (keeps: Amr ibn al-Harith [chain], Yazid ibn Abi
  Habib, Muhammad ibn Ishaq, al-Harith ibn Ya'qub, Abd al-Rahman ibn
  Harmala, Bakr ibn Amr al-Ma'afiri).
- 2308 talamid 7 -> 6 (keeps: al-Hasan ibn Abi Ja'far, Sulayman ibn Bilal
  [chain], Abd Allah ibn Abd al-Aziz al-Laythi, Abd al-Rahman ibn Harmala
  [chain], Abd al-Aziz ibn Muhammad al-Darawardi, Yazid ibn Iyad).
- 2309 talamid 10 -> 6 (keeps: Bishr ibn al-Sari, Abu Asim al-Nabil,
  Abd al-Samad ibn Abd al-Warith [chain], Muslim ibn Ibrahim, Abu Dawud
  al-Tayalisi, Abu al-Walid al-Tayalisi).
- 2310 shuyukh 10 -> 6 (keeps: al-Hasan al-Basri, Sa'id al-Maqburi, Abu
  al-Zinad, Abd Allah ibn Abbas [MURSAL -- kept], Ikrima [chain], Muhammad
  ibn Ibrahim al-Taymi); talamid 9 -> 6 (keeps: Isma'il ibn Abi Fudayk,
  Sulayman ibn Bilal, Abd al-Aziz al-Darawardi, Malik ibn Anas [chain],
  Muhammad ibn Ishaq, Muhammad ibn Ajlan).
- 2312 shuyukh 9 -> 6 (keeps: Zayd ibn Arqam, Sa'id ibn Jubayr, Abu
  Fakhita Sa'id ibn Ulaqa [chain], Abd Allah ibn Umar, Mujahid ibn Jabr,
  Abu Ja'far Muhammad ibn Ali); talamid 13 -> 6 (keeps: Isra'il ibn Yunus
  [chain], Hajjaj ibn Artat, Sufyan al-Thawri, Sulayman al-A'mash, Shu'ba
  ibn al-Hajjaj, Abd al-Malik ibn Sa'id ibn Abjar).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
# tk for 2315 is the Kunya-book tarjama number 10 (vol 33, printed 188).
ASSIGN = [
    ("A", 0, 852, 853, 899, 60, 134),
    ("A", 1, 854, 855, 901, 60, 134),
    ("A", 2, 855, 856, 902, 60, 134),
    ("A", 3, 856, 857, 903, 60, 134),
    ("B", 0, 857, 858, 904, 60, 134),
    ("B", 1, 859, 860, 906, 61, 135),
    ("B", 2, 860, 861, 907, 61, 135),
    ("B", 3, 862, 863, 909, 61, 135),
    ("C", 0, 863, 864, 910, 62, 136),
    ("C", 1, 864, 865, 911, 62, 136),
    ("C", 2, 866, 10, 913, 62, 136),
    ("C", 3, 868, 868, 915, 62, 136),
    ("D", 0, 869, 869, 916, 62, 136),
    ("D", 1, 870, 870, 917, 62, 136),
    ("D", 2, 872, 872, 919, 62, 136),
    ("D", 3, 873, 873, 920, 62, 136),
]
COVERED = {853: 739, 858: 336, 861: 927, 865: 641, 867: 316, 871: 20}
DEFERRED_NEW = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(852, 874) if str(n) in ENTRIES}

def norm(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = s.replace('ی', 'ي').replace('ك', 'ك').replace('ک', 'ك').replace('ى', 'ي')
    s = re.sub(r'[ً-ٰٟـ]', '', s)
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ؤ', 'و').replace('ئ', 'ي')
    s = s.replace('ابي', 'ابو').replace('ابا', 'ابو')
    s = re.sub(r'\bبن\b', 'ابن', s)
    s = re.sub(r'ا{2,}', 'ا', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

parts = {}
for p in ("A", "B", "C", "D"):
    parts[p] = json.load(open(f"{ROOT}/data/batch144_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2305 + idx, (part, pos, r["n"], 2305 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2305, 2321)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"].startswith("صحابي") and r["tabaqa"] == "الطبقة الأولى ـ الصحابة":
        tab_ok = True  # Sahaba convention, cf. 294, 426, 1, 2
    if not tab_ok and r["tabaqa"] == "غير مذكورة":
        tab_ok = True  # documented convention, precedent 2097/2102
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2305: {"talamid": ["عمرو بن الحارث",
                     "يزيد بن أبي حبيب",
                     "محمد بن إسحاق بن يسار",
                     "الحارث بن يعقوب الأنصاري",
                     "عبد الرحمن بن حرملة الأسلمي",
                     "بكر بن عمرو المعافري"]},
 2308: {"talamid": ["الحسن بن أبي جعفر",
                     "سليمان بن بلال",
                     "عبد الله بن عبد العزيز الليثي",
                     "عبد الرحمن بن حرملة الأسلمي",
                     "عبد العزيز بن محمد الدراوردي",
                     "يزيد بن عياض بن جعدبة"]},
 2309: {"talamid": ["بشر بن السري",
                     "أبو عاصم الضحاك بن مخلد النبيل",
                     "عبد الصمد بن عبد الوارث",
                     "مسلم بن إبراهيم",
                     "أبو داود الطيالسي",
                     "أبو الوليد الطيالسي"]},
 2310: {"shuyukh": ["الحسن البصري",
                     "سعيد المقبري",
                     "أبو الزناد عبد الله بن ذكوان",
                     "عبد الله بن عباس",
                     "عكرمة مولى ابن عباس",
                     "محمد بن إبراهيم التيمي"],
         "talamid": ["إسماعيل بن أبي فديك",
                     "سليمان بن بلال",
                     "عبد العزيز بن محمد الدراوردي",
                     "مالك بن أنس",
                     "محمد بن إسحاق بن يسار",
                     "محمد بن عجلان"]},
 2312: {"shuyukh": ["زيد بن أرقم",
                     "سعيد بن جبير",
                     "أبو فاختة سعيد بن علاقة",
                     "عبد الله بن عمر بن الخطاب",
                     "مجاهد بن جبر",
                     "أبو جعفر محمد بن علي بن الحسين"],
         "talamid": ["إسرائيل بن يونس",
                     "حجاج بن أرطاة",
                     "سفيان الثوري",
                     "سليمان الأعمش",
                     "شعبة بن الحجاج",
                     "عبد الملك بن سعيد بن أبجر"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in KEEPS:
        continue
    # dedup: part writers may already have written trim alerts; the merge
    # appends the canonical pair once (batch 142 shipped them duplicated).
    # Also drop the part-written "no-cut" claim on trimmed narrators: the
    # part file says the lists are complete, but the coordinator trim below
    # cuts them, so that alert would be false on the rendered page (found
    # and fixed post-merge in batch 144 for 2305/2308/2309/2310/2312).
    r["alerts"] = [a for a in r["alerts"] if a["name"] not in ("القائمتان والقطع", "الأسماء المسقطة بالقطع", "القائمتان كاملتان بلا قطع")]
    for lst, keeps in KEEPS[n].items():
        names = [e["name"] for e in r[lst]]
        assert len(names) == len(set(names)), (n, lst, "duplicate in list")
        for k in keeps:
            assert k in names, (n, lst, "keep not found:", k)
        drops = [e for e in r[lst] if e["name"] not in keeps]
        for e in drops:
            assert e["status"] == "thabit", (n, lst, "dropping non-thabit:", e)
        before = len(r[lst])
        r[lst] = [e for e in r[lst] if e["name"] in keeps]
        assert len(r[lst]) == 6, (n, lst, len(r[lst]))
        assert before - len(r[lst]) == len(drops), (n, lst)
        dropped_report.setdefault(str(n), {})[lst] = [e["name"] for e in drops]
        print(f"TRIMMED {n} {lst}: {before} -> 6, dropped {len(drops)}")
        chain_txt = " ".join(r.get("chain", []))
        for d in dropped_report[str(n)][lst]:
            if norm(d) in norm(chain_txt):
                print(f"  WARNING: dropped {d!r} appears in chain of {n}")
    sh_n = len(next(f for f in full if f["n"] == n)["shuyukh"])
    ta_n = len(next(f for f in full if f["n"] == n)["talamid"])
    r["alerts"].append({"name": "القائمتان والقطع",
        "note": f"{sh_n} شيخا في قائمة روى عن و{ta_n} تلميذا في قائمة روى عنه في تهذيب الكمال فأدرج الأشهر ستة وستة على قاعدة ستة زائد ستة والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"})
    bits = []
    for lst, label in (("shuyukh", "من الشيوخ"), ("talamid", "ومن التلاميذ")):
        if lst in KEEPS[n]:
            bits.append(f"{label} " + "، ".join(dropped_report[str(n)][lst]))
    r["alerts"].append({"name": "الأسماء المسقطة بالقطع",
        "note": "، ".join(bits) + " — والقائمة الكاملة في أرشيف القوائم الكاملة"})

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full)
json.dump(trimmed, open(f"{ROOT}/data/batch144.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch144_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch144_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 144, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch144_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch144_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch144.json + archive + dropped report")

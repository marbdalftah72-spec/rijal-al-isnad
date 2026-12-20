#!/usr/bin/env python3
"""Coordinator merge for batch 142: parts A, B, C, D
(Taqrib entries 815-832; narrators 2273-2288). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch142.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json + part audits):
- covered, NOT written: 825 Thabit ibn Qays ibn Shammas <- 433 (batch27;
  full name, kunya Abu Abd al-Rahman, Madina match); 828 Thabit ibn Qays
  al-Ghifari <- 950 (batch59; kunya Abu al-Ghusn match); 834 Thabit ibn Yazid
  al-Ahwal <- 1013 (batch63); 835 Thabit ibn Yazid al-Awdi <- 1014 (batch63).
- deferred by NAME (new): NONE. Deferred list stays 20 numbers + 24 names.
- Walk consumed: entries 815-832 (16 written + 4 covered + 0 deferred +
  0 skipped). Next entry: 833 Thabit ibn Wadi'a.
- Ruling 820 (tamyiz): WRITTEN as 2278 -- independent numbered TK tarjama
  821 (islamweb 866), marked tamyiz, on the precedent of entries 691, 712,
  758, 814. Its nasab differs between Taqrib (ibn Bishr) and al-Mizzi
  (ibn Umayya); documented in alerts.
- Ruling 830: WRITTEN as 2286 -- independent numbered TK tarjama 831
  (islamweb 876, printed 377). Taqrib's "wa-qila sawabuhu Muhammad ibn
  Thabit wa-sa-ya'ti": Muhammad ibn Thabit is not covered yet in any batch
  file, so no conflict now.

TK NUMBERING (verified by direct opens in this run):
- offset +1 throughout (815 <- 816 ... 832 <- 833); NO break in this range.
- islamweb page = TK tarjama + 45 throughout (816 <- 861 ... 833 <- 878).
- Taqrib pages (shamela 8609): entries 815-824 on /58 (printed 132);
  entries 826-832 on /59 (printed 133). CORRECTION to parts A and C:
  entries 819-824 are on /58 NOT /59 -- part B opened /59 and found it
  starts at entry 825, and /58 holds entries 810-824 verbatim. Printed
  page markers inside the local Taqrib text agree (entry 824: p.132;
  entry 841: p.133).

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop
mukhtalaf/mursal):
- 2276 shuyukh 14 -> 6 (keeps: Amir al-Sha'bi [chain], Anas ibn Malik,
  Sa'id ibn Jubayr, Ikrima, Ali ibn al-Husayn, Abu Ishaq al-Subay'i);
  talamid 27 -> 6 (keeps: Abu Bakr ibn Ayyash [chain], Sufyan al-Thawri,
  Hafs ibn Ghiyath, Abu Usama, Sharik, Waki').
- 2279 shuyukh 11 -> 6 (keeps: al-Qasim ibn Muhammad [chain], Anas ibn
  Malik, Abd Allah ibn Umar, Zayd ibn Thabit, al-Bara' ibn Azib,
  al-Mughira ibn Shu'ba); talamid 11 -> 6 (keeps: al-A'mash [chain],
  Sufyan al-Thawri, Mis'ar ibn Kidam, al-Hajjaj ibn Artah, Muhammad ibn
  Abd al-Rahman ibn Abi Layla, Abd al-Malik ibn Humayd).
- 2280 shuyukh 27 -> 6 (keeps: Sa'id ibn Jubayr [chain], Anas ibn Malik
  [MUKHTALAF -- kept], al-Hasan al-Basri, Amir al-Sha'bi, al-Zuhri, Ata'
  ibn Abi Rabah); talamid 10 -> 6 (keeps: Muhammad ibn Humayr [chain],
  Isma'il ibn Ayyash, Baqiyya ibn al-Walid, Layth ibn Abi Sulaym,
  Muhammad ibn Muhajir, Miskin ibn Bukayr).
- 2281 shuyukh 8 -> 6 (keeps: Ghunaym ibn Qays [chain], Zurara ibn Awfa,
  Abu Tumayma, Abu al-Malih, Khalid ibn Abd Allah, al-Qasim ibn Muslim);
  talamid 16 -> 6 (keeps: Yahya ibn Sa'id [chain], Shu'ba, Ibn
  al-Mubarak, Waki', al-Nadr ibn Shumayl, Marwan ibn Mu'awiya).
- 2282 talamid 8 -> 6 (keeps: Ziyad ibn Sa'd [chain], Malik ibn Anas,
  Yahya ibn Sa'id al-Ansari, Amr ibn Dinar, Ubayd Allah ibn Umar,
  Fulayh ibn Sulayman).
- 2285 shuyukh 16 -> 6 (keeps: Mis'ar ibn Kidam [chain], Sufyan
  al-Thawri, Za'ida ibn Qudama, Fudayl ibn Iyad, Abu Bakr ibn Ayyash,
  Isra'il ibn Yunus); talamid 32 -> 6 (keeps: al-Bukhari [chain], Abu
  Zur'a al-Razi, Abu Hatim al-Razi, Abbas ibn Muhammad al-Duri, Ya'qub
  ibn Sufyan, Ishaq ibn Sayyar).
- 2287 talamid 16 -> 6 (keeps: Isma'il ibn Muhammad al-Talhi [chain],
  Hannad ibn al-Sari, Muhammad ibn Ubayd al-Muharibi, Muhammad ibn
  Uthman ibn Karama, Abd Allah ibn Muhammad al-Musnadi, Ahmad ibn Hazim).
- 2288 shuyukh 9 -> 6 (keeps: Adi ibn Dinar [chain], Sa'id ibn Jubayr,
  Sa'id ibn al-Musayyib, Abu Wa'il, Ali ibn al-Husayn, Zayd ibn Wahb);
  talamid 11 -> 6 (keeps: Sufyan al-Thawri [chain], al-A'mash, Shu'ba,
  Sharik, Mansur ibn al-Mu'tamir, Isra'il ibn Yunus).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 815, 816, 861, 58, 132),
    ("A", 1, 816, 817, 862, 58, 132),
    ("A", 2, 817, 818, 863, 58, 132),
    ("A", 3, 818, 819, 864, 58, 132),
    ("B", 0, 819, 820, 865, 58, 132),
    ("B", 1, 820, 821, 866, 58, 132),
    ("B", 2, 821, 822, 867, 58, 132),
    ("B", 3, 822, 823, 868, 58, 132),
    ("C", 0, 823, 824, 869, 58, 132),
    ("C", 1, 824, 825, 870, 58, 132),
    ("C", 2, 826, 827, 872, 59, 133),
    ("C", 3, 827, 828, 873, 59, 133),
    ("D", 0, 829, 830, 875, 59, 133),
    ("D", 1, 830, 831, 876, 59, 133),
    ("D", 2, 831, 832, 877, 59, 133),
    ("D", 3, 832, 833, 878, 59, 133),
]
COVERED = {825: 433, 828: 950, 834: 1013, 835: 1014}
DEFERRED_NEW = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(815, 833) if str(n) in ENTRIES}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch142_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2273 + idx, (part, pos, r["n"], 2273 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2273, 2289)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"] in ("صحابي", "له رؤية") and r["tabaqa"] == "الطبقة الأولى ـ الصحابة":
        tab_ok = True  # Sahaba / ru'ya convention, cf. 294, 426, 1, 2
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2276: {"shuyukh": ["عامر الشعبي",
                     "أنس بن مالك",
                     "سعيد بن جبير",
                     "عكرمة مولى ابن عباس",
                     "علي بن الحسين زين العابدين",
                     "أبو إسحاق السبيعي"],
         "talamid": ["أبو بكر بن عياش",
                     "سفيان الثوري",
                     "حفص بن غياث",
                     "أبو أسامة حماد بن أسامة",
                     "شريك بن عبد الله النخعي",
                     "وكيع بن الجراح"]},
 2279: {"shuyukh": ["القاسم بن محمد بن أبي بكر الصديق",
                     "أنس بن مالك",
                     "عبد الله بن عمر",
                     "زيد بن ثابت",
                     "البراء بن عازب",
                     "المغيرة بن شعبة"],
         "talamid": ["سليمان الأعمش",
                     "سفيان الثوري",
                     "مسعر بن كدام",
                     "الحجاج بن أرطاة",
                     "محمد بن عبد الرحمن بن أبي ليلى",
                     "عبد الملك بن حميد بن أبي غنية"]},
 2280: {"shuyukh": ["سعيد بن جبير",
                     "أنس بن مالك",
                     "الحسن البصري",
                     "عامر الشعبي",
                     "محمد بن مسلم بن شهاب الزهري",
                     "عطاء بن أبي رباح"],
         "talamid": ["محمد بن حمير",
                     "إسماعيل بن عياش",
                     "بقية بن الوليد",
                     "ليث بن أبي سليم",
                     "محمد بن مهاجر الأنصاري",
                     "مسكين بن بكير الحراني"]},
 2281: {"shuyukh": ["غنيم بن قيس",
                     "زرارة بن أوفى",
                     "أبو تميمة الهجيمي",
                     "أبو المليح الهذلي",
                     "خالد بن عبد الله بن محرز الأثبج",
                     "القاسم بن مسلم اليشكري"],
         "talamid": ["يحيى بن سعيد",
                     "شعبة بن الحجاج",
                     "عبد الله بن المبارك",
                     "وكيع بن الجراح",
                     "النضر بن شميل",
                     "مروان بن معاوية الفزاري"]},
 2282: {"talamid": ["زياد بن سعد",
                     "مالك بن أنس",
                     "يحيى بن سعيد الأنصاري",
                     "عمرو بن دينار",
                     "عبيد الله بن عمر",
                     "فليح بن سليمان"]},
 2285: {"shuyukh": ["مسعر بن كدام",
                     "سفيان الثوري",
                     "زائدة بن قدامة",
                     "فضيل بن عياض",
                     "أبو بكر بن عياش",
                     "إسرائيل بن يونس"],
         "talamid": ["البخاري",
                     "أبو زرعة الرازي",
                     "أبو حاتم الرازي",
                     "عباس بن محمد الدوري",
                     "يعقوب بن سفيان الفسوي",
                     "إسحاق بن سيار النصيبي"]},
 2287: {"talamid": ["إسماعيل بن محمد الطلحي",
                     "هناد بن السري",
                     "محمد بن عبيد المحاربي",
                     "محمد بن عثمان بن كرامة",
                     "عبد الله بن محمد المسندي",
                     "أحمد بن حازم بن أبي غرزة"]},
 2288: {"shuyukh": ["عدي بن دينار",
                     "سعيد بن جبير",
                     "سعيد بن المسيب",
                     "أبو وائل شقيق بن سلمة",
                     "علي بن الحسين بن علي بن أبي طالب",
                     "زيد بن وهب الجهني"],
         "talamid": ["سفيان الثوري",
                     "سليمان الأعمش",
                     "شعبة بن الحجاج",
                     "شريك بن عبد الله النخعي",
                     "منصور بن المعتمر",
                     "إسرائيل بن يونس"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in KEEPS:
        continue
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
json.dump(trimmed, open(f"{ROOT}/data/batch142.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch142_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch142_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 142, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch142_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch142_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch142.json + archive + dropped report")

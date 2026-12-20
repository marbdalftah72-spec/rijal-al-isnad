#!/usr/bin/env python3
"""Coordinator merge for batch 147: parts A, B, C, D
(Taqrib entries 914-934; narrators 2353-2368). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch147.py

WALK (coordinator 2026-11-26, coverage pre-check + direct opens by parts):
- consumed: entries 914-934 (21 entries: 16 written + 4 covered + 1 tamyiz).
- written: 914, 917, 919, 920, 921, 922, 923, 924, 925, 926, 927, 929, 931, 932, 933, 934.
- covered, NOT written: 915 Jarir ibn Abd Allah al-Bajali <- 287 (batch18);
  916 Jarir ibn Abd al-Hamid <- 96 (batch6); 918 Jarir ibn Yazid an Mundhir
  al-Thawri <- 2354 (this batch: Taqrib "huwa indi alladhi qablahu"; TK 920
  has no lineage/kunya/death contradicting identity; Ibn Majah 551 takhrij
  calls him al-Bajali. Reservation documented: Tahdhib al-Tahdhib says
  "yuhtamal an yakun alladhi qablahu" and al-Dhahabi "la yu'tamad alayhi";
  per the PLAN precedent (entry 35 Ahmad ibn Khallad) a "yuhtamal" entry with
  no contradicting TK tarjama is recorded covered under the probable number
  with the probability documented); 930 Jafar ibn Iyas <- 157 (batch10).
  Each verified by the part writer from the covering batch file + the direct
  TK tarjama page + the Taqrib entry text.
- tamyiz (no number, not written): 928 Jada ibn Hubayra al-Ashjai (TK
  "930 - tamyiz" at the foot of islamweb 978; Taqrib: "wa-huwa al-rajih
  indi tamyiz") — no independent TK tarjama, no book code.
- deferred by NAME: none. Deferred list stays 20 numbers + 25 names.
- GAP REPAIR (coordinator): part B wrote its 4 narrators from entries
  921-924 only and stopped; part C started at 927; entries 925 and 926 were
  left unwritten. Part D was redirected (before it wrote any file) to write
  925 and 926 first as 2365-2366, then 933 and 934 as 2367-2368. So numbers
  2365-2366 (entries 925-926) follow 2361-2364 (entries 927-932) in the batch:
  a documented 2-entry inversion, kept so the batch stays 16 narrators with
  no gap and batch 148 starts cleanly at 935.
- Next entry: 935 Jafar ibn Hayyan (covered <- 1002, verified by part D's
  pre-research: TK 937, islamweb 986). Entry 936 Jafar ibn al-Harith is a
  tamyiz with no independent numbered TK tarjama (mentioned inside TK 937)
  and will be judged when reached in batch 148 (defer-by-name candidate).
  Entry 938 covered <- 864 (TK 939, islamweb 988, verified by part D);
  entry 939 read fully by part D (TK 940, islamweb 989, matruk, Ibn Majah 484).
- TK NUMBERING (verified by direct opens in this run):
- offset +2 for the whole range (914<-916 ... 934<-936); no new break.
- islamweb = TK + 48 throughout (964-983), except 936 (entry 934):
  islamweb 984 returned the volume index first, tarjama read from 985,
  so its recorded page is 985 (+49).
- Taqrib pages (shamela 8609): entry 914 on /64 (printed 138);
  entries 915-930 on /65 (printed 139); entries 931-934 on /66 (printed 140).
- Entries 920, 922, 923 are missing from tmp/taqrib_entries.json (mangled
  lines); their texts are taken from the direct Shamela page 8609/65 as quoted
  in the part audits (MANUAL below).

CHAIN CORRECTION (coordinator; the part chain jumped from a narrator who
died in 203 straight to a compiler born in 209 — impossible link; the fix
restores the book's own isnad from the cited source):
- 2363: Zayd ibn al-Hubab (d. 203) -> Ibn Majah impossible. Ibn Majah 3321
  (al-Arna'ut numbering): "haddathana Abu Kurayb, haddathana Zayd ibn
  al-Hubab, an Jafar ibn Burd al-Rasibi, haddathatni mawlati Umm Salim
  al-Rasibiyya, qalat: sami'tu Aisha taqul...". Insert Abu Kurayb Muhammad
  ibn al-Ala (d. 248) between Zayd and Ibn Majah.
- 2364's chain (Umar -> Maymun ibn Mihran -> Jafar ibn Barqan -> ...) is
  KEPT as printed: it reproduces Ibn Majah 1441's own isnad verbatim, and
  the inqita' (Maymun did not meet Umar) is documented in the part alerts.
  2358's chain (Prophet -> al-Hasan -> Jisr ...) is likewise the book's own
  isnad (Marasil Abi Dawud 323) with Abu Dawud's own "azunnu" on the
  identification of Abu Uthman as Jisr documented in the alerts.

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop mukhtalaf/mursal):
- 2358 shuyukh 7 -> 6 (keeps: al-Hasan [chain], Ata ibn Abi Rabah, Nafi
  mawla Ibn Umar, Raja ibn Haywa, Umar ibn Abd al-Aziz, Awn ibn Abd Allah
  ibn Utba; drops Yala ibn Shaddad ibn Aws); talamid 7 -> 6 (keeps:
  al-Awzai [chain], Ikrima ibn Ammar, Yahya ibn Hamza, Ibrahim ibn Muhammad
  al-Fazari, Ali ibn al-Jad, Abd al-Samad ibn Abd al-Ala; drops Khalid ibn
  Abd al-Rahman al-Khurasani).
- 2360 talamid 13 -> 6 (keeps: Jafar ibn Sulayman [chain], Shuba, Hammad
  ibn Salama, Hammad ibn Zayd, Ismail ibn Ulayya, Mamar ibn Rashid; drops
  Ibrahim ibn Tahman, Said ibn Zayd, Abd al-Warith ibn Said, Uqba ibn Abd
  Allah al-Rifai, Abu Awana, Wuhayb ibn Khalid, Yunus ibn Ubayd).
- 2364 shuyukh 21 -> 6 (keeps: Maymun ibn Mihran [chain], al-Zuhri, Ata ibn
  Abi Rabah, Ikrima mawla Ibn Abbas, Nafi mawla Ibn Umar, Abd Allah ibn
  Muhammad ibn Aqil); talamid 26 -> 6 (keeps: Kathir ibn Hisham [chain],
  Sufyan al-Thawri, Sufyan ibn Uyayna, Abd Allah ibn al-Mubarak, Waki ibn
  al-Jarrah, Zuhayr ibn Muawiya).
- 2365 shuyukh 8 -> 6 (keeps: al-Saib ibn Yazid [chain], Nafi mawla Ibn
  Umar, Aisha bint Sad ibn Abi Waqqas, Yazid ibn Khusayfa, Abd al-Malik ibn
  Marwan ibn al-Harith ibn Abi Dhubab, Musa ibn Abd al-Rahman al-Khatmi;
  drops al-Ahnaf rajul min Al Abi Yala, Abd al-Rahman ibn Maiz); talamid
  10 -> 6 (keeps: Hatim ibn Ismail [chain], Sulayman ibn Bilal, Abd
  al-Aziz ibn Muhammad al-Darawardi, Yahya ibn Said al-Qattan, Makki ibn
  Ibrahim, al-Mughira ibn Abd al-Rahman al-Makhzumi; drops Ibrahim ibn
  Suwayd, al-Hakam ibn Said, al-Fadl ibn Musa, al-Qasim ibn Malik).
- 2368 shuyukh 14 -> 6 (keeps: Ubayd Allah ibn Iyad [chain], Abd Allah ibn
  al-Mubarak, Sharik ibn Abd Allah, Abu al-Ahwas, Abd al-Rahman ibn Abi
  al-Zinad, Ismail ibn Ayyash; drops Hudayj ibn Muawiya, Hafs ibn Sulayman,
  Abd Allah ibn Bukayr, Ali ibn Zabyan, Musa ibn Umayr, al-Walid ibn Abi
  Thawr, Yaqub ibn Abd Allah al-Qummi, Yunus ibn Abi Yafur); talamid 18 ->
  6 (keeps: Muslim ibn al-Hajjaj [chain], Abu Zura al-Razi, Baqi ibn
  Makhlad, Muhammad ibn Ishaq al-Saghani, al-Hasan ibn Sufyan, Abu Yala
  al-Mawsili; drops Ibrahim ibn Yusuf, Ahmad ibn Ali al-Kharraz, Ahmad ibn
  Muhammad ibn Asim, al-Hasan ibn al-Tayyib, al-Husayn ibn Jafar al-Qattat,
  al-Husayn ibn Jafar al-Qurashi, Abd Allah ibn Ahmad ibn Abi Dara, Abd
  Allah ibn Ahmad ibn Musa Abdan, Abd Allah ibn Zakariyya al-Tamimi,
  Muhammad ibn Abd Allah ibn Sulayman al-Hadrami, Muhammad ibn Uthman ibn
  Abi Shayba, Musa ibn Ishaq ibn Musa).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 914, 916, 964, 64, 138),
    ("A", 1, 917, 919, 967, 65, 139),
    ("A", 2, 919, 921, 969, 65, 139),
    ("A", 3, 920, 922, 970, 65, 139),
    ("B", 0, 921, 923, 971, 65, 139),
    ("B", 1, 922, 924, 972, 65, 139),
    ("B", 2, 923, 925, 973, 65, 139),
    ("B", 3, 924, 926, 974, 65, 139),
    ("C", 0, 927, 929, 977, 65, 139),
    ("C", 1, 929, 931, 979, 65, 139),
    ("C", 2, 931, 933, 981, 66, 140),
    ("C", 3, 932, 934, 982, 66, 140),
    ("D", 0, 925, 927, 975, 65, 139),
    ("D", 1, 926, 928, 976, 65, 139),
    ("D", 2, 933, 935, 983, 66, 140),
    ("D", 3, 934, 936, 985, 66, 140),
]
COVERED = {915: 287, 916: 96, 918: 2354, 930: 157}
TAMYIZ = {928: "جعدة بن هبيرة الأشجعي"}
DEFERRED_NEW = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(914, 935) if str(n) in ENTRIES}
MANUAL = {
    920: "جري تصغير جرو ابن كليب السدوسي البصري عن علي ابن أبي طالب مقبول من الثالثة 4",
    922: "جسر بفتح الجيم بعدها مهملة ابن الحسن اليمامي أبو عثمان مقبول من السابعة مد",
    923: "جعثل بضم الجيم والمثلثة بينهما مهملة ساكنة ابن هاعان بتقديم الهاء الرعيني براء مضمومة وعين مهملة مصغرا القتباني بكسر القاف وسكون المثناة بعدها موحدة أبو سعيد المصري صدوق فقيه من الرابعة مات قريبا من سنة خمس عشرة ومائة 4",
}
TAQRIB.update(MANUAL)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch147_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2353 + idx, (part, pos, r["n"], 2353 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2353, 2369)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    if not rank_ok and r["rank"] == "صحابي" and "صحبة" in norm(t):
        rank_ok = True
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"].startswith("صحابي") and r["tabaqa"] == "الطبقة الأولى ـ الصحابة":
        tab_ok = True  # Sahaba convention, cf. 294, 426, 1, 2
    if not tab_ok and r["tabaqa"] == "غير مذكورة":
        tab_ok = True  # documented convention, precedent 2097/2102
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- coordinator chain correction (see docstring) ---
CHAIN_FIXES = {
    2363: (["رسول الله", "عائشة", "أم سالم الراسبية", "جعفر بن برد",
            "زيد بن الحباب", "أبو كريب محمد بن العلاء", "ابن ماجه"],
           "ابن ماجه 3321 حدثنا أبو كريب حدثنا زيد بن الحباب عن جعفر بن برد الراسبي حدثتني مولاتي أم سالم الراسبية قالت سمعت عائشة تقول كان رسول الله صلى الله عليه وسلم إذا أتي بلبن قال بركة أو بركتان فأدرج أبو كريب محمد بن العلاء ت 248 بين زيد بن الحباب ت 203 وابن ماجه لأن زيدا مات قبل مولد ابن ماجه سنة 209"),
}
for r in merged:
    n = r["n"]
    if n in CHAIN_FIXES:
        new_chain, note = CHAIN_FIXES[n]
        old_hi = r.get("hi")
        r["chain"] = new_chain
        r["alerts"].append({"name": "تصحيح المنسق للسلسلة", "note": note})
        print(f"CHAIN-FIXED {n}: hi {old_hi} -> {new_chain.index(r['name'])}")
    # hi is always the chain index of the narrator's name
    assert r["name"] in r["chain"], (n, "name not in chain")
    r["hi"] = r["chain"].index(r["name"])

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2358: {"shuyukh": ["الحسن البصري",
                     "عطاء بن أبي رباح",
                     "نافع مولى ابن عمر",
                     "رجاء بن حيوة",
                     "عمر بن عبد العزيز",
                     "عون بن عبد الله بن عتبة"],
         "talamid": ["عبد الرحمن بن عمرو الأوزاعي",
                     "عكرمة بن عمار اليمامي",
                     "يحيى بن حمزة الحضرمي",
                     "إبراهيم بن محمد الفزاري",
                     "علي بن الجعد الجوهري",
                     "عبد الصمد بن عبد الأعلى السامي"]},
 2360: {"talamid": ["جعفر بن سليمان الضبعي",
                     "شعبة بن الحجاج",
                     "حماد بن سلمة",
                     "حماد بن زيد",
                     "إسماعيل ابن علية",
                     "معمر بن راشد"]},
 2364: {"shuyukh": ["ميمون بن مهران",
                     "محمد بن مسلم بن شهاب الزهري",
                     "عطاء بن أبي رباح",
                     "عكرمة مولى ابن عباس",
                     "نافع مولى ابن عمر",
                     "عبد الله بن محمد بن عقيل بن أبي طالب"],
         "talamid": ["كثير بن هشام",
                     "سفيان الثوري",
                     "سفيان بن عيينة",
                     "عبد الله بن المبارك",
                     "وكيع بن الجراح",
                     "زهير بن معاوية"]},
 2365: {"shuyukh": ["السائب بن يزيد",
                     "نافع مولى ابن عمر",
                     "عائشة بنت سعد بن أبي وقاص",
                     "يزيد بن خصيفة",
                     "عبد الملك بن مروان بن الحارث بن أبي ذباب",
                     "موسى بن عبد الرحمن الخطمي"],
         "talamid": ["حاتم بن إسماعيل",
                     "سليمان بن بلال",
                     "عبد العزيز بن محمد الدراوردي",
                     "يحيى بن سعيد القطان",
                     "مكي بن إبراهيم البلخي",
                     "المغيرة بن عبد الرحمن المخزومي"]},
 2368: {"shuyukh": ["عبيد الله بن إياد بن لقيط",
                     "عبد الله بن المبارك",
                     "شريك بن عبد الله النخعي",
                     "أبو الأحوص سلام بن سليم",
                     "عبد الرحمن بن أبي الزناد",
                     "إسماعيل بن عياش"],
         "talamid": ["مسلم بن الحجاج",
                     "أبو زرعة عبيد الله بن عبد الكريم الرازي",
                     "بقي بن مخلد الأندلسي",
                     "محمد بن إسحاق الصاغاني",
                     "الحسن بن سفيان الشيباني",
                     "أبو يعلى أحمد بن علي بن المثنى الموصلي"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch147.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch147_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch147_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 147, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch147_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch147_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch147.json + archive + dropped report")

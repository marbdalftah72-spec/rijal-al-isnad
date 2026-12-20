#!/usr/bin/env python3
"""Coordinator merge for batch 143: parts A, B, C, D + substitute E
(Taqrib entries 833-851; narrators 2289-2304). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch143.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json + direct opens):
- covered, NOT written: 834 Thabit ibn Yazid al-Ahwal <- 1013 (batch63);
  835 Thabit ibn Yazid al-Awdi <- 1014 (batch63).
- FALSE-POSITIVE walk flags, verified NOT covered and WRITTEN:
  836 Thabit al-Ansari (flag matched 'Amr ibn Akhtab' #380, a different man);
  842 Tha'laba ibn Su'ayr (flag matched his SON Abd Allah ibn Tha'laba #397;
  TK 843 is the father's own tarjama, islamweb 888, printed 394-395);
  844 Tha'laba ibn Amr ibn Ubayd (flag matched 'Amr ibn Ubayd' #834, the
  Mu'tazili; TK 845, islamweb 891, independent tarjama);
  850 Thumama ibn Hazn (flag matched 'Umar ibn al-Khattab' #258, whom he
  visited and narrated from; TK 851, islamweb 897).
- deferred by NAME (new, 25th): 849 Tha'laba al-Anbari -- NO independent
  numbered TK tarjama (sequence 848 <- 849 <- 850 <- 851 has no place for
  him; Ibn Hajar himself in Tahdhib al-Tahdhib: "will come under the
  ambiguous ones"). Substitute written by the coordinator: 851 Thumama ibn
  Sharahil al-Yamani as 2304. Deferred list becomes 20 numbers + 25 names.
- Walk consumed: entries 833-851 (16 written + 2 covered + 1 deferred +
  0 skipped). Next entry: 852 Thumama ibn Shufi.
- RENUMBERING: part D wrote Thumama ibn Hazn as 2304 assuming 2303 was
  reserved for the deferred entry; deferred entries take NO number, so
  Hazn becomes 2303 and the substitute Sharahil takes 2304.
- NAME FIX: 2292 is "Thabat ibn Maymun" (with shadda, "wa-yuqal Thabit")
  in both Taqrib and TK, kept as written by part A.
- TABAQA FIX: part C wrote 2299 tabaqa "al-Ula"; the Taqrib entry states
  NO tabaqa ("mukhtalaf fi suhbatihi"), so corrected to "ghayr
  madhkurah" on the precedent of 2097 and 2102.

TK NUMBERING (verified by direct opens in this run):
- offset +1 throughout 833-845 (833<-834 ... 845<-846); breaks to +2 at
  846 because of wahm tarjama 847 (Tha'laba ibn Abi Malik al-Tamimi,
  islamweb 893, "wa-min al-awham... wa'l-sawab Tha'laba ibn Suhayl Abu
  Malik"); offset +2 for 847-848, then +1 again for 850-851 because
  entry 849 has no TK tarjama at all.
- islamweb = TK + 45 for TK 834-846 (879-891), then +46 from TK 847
  (wahm page 893 shifts it: 847<-893, 848<-894, 849<-895, 850<-896,
  851<-897, 852<-898).
- Page 889 is an UNNUMBERED cross-reference: "Tha'laba ibn Dubay'a,
  fi tarjamat Dubay'a ibn Husayn" -- no numbered tarjama, breaks nothing.
- Taqrib pages (shamela 8609): entries 833-841 on /59 (printed 133);
  entries 842-851 on /60 (printed 134).

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop
mukhtalaf/mursal):
- 2295 shuyukh 7 -> 6 (keeps: al-Zuhri [chain], Sufyan al-Thawri,
  Layth ibn Abi Sulaym, Muqatil ibn Hayyan, Ja'far ibn Abi al-Mughira,
  Abd Allah ibn Abd al-Rahman ibn Abza); talamid 8 -> 6 (keeps: Jarir
  ibn Abd al-Hamid [chain], Abu Usama, Hammad ibn Mas'ada, Muhammad ibn
  Yusuf al-Faryabi, Ishaq ibn Sulayman, Ya'qub ibn Abd Allah al-Qummi).
- 2299 shuyukh 8 -> 6 (keeps: al-Nabi Muhammad [MURSAL -- kept],
  Jabir ibn Abd Allah, Haritha ibn al-Nu'man, Umar ibn al-Khattab,
  Uthman ibn Affan, Abd al-Malik ibn Marwan); talamid 10 -> 6 (keeps:
  Abu Malik ibn Tha'laba [chain], al-Zuhri, Yahya ibn Sa'id al-Ansari,
  Yazid ibn Abd Allah ibn al-Had, Safwan ibn Sulaym, Muhammad ibn
  Uqba ibn Abi Malik).
- 2300 shuyukh 11 -> 6 (keeps: Abu Ka'b mawla Ibn Abbas [chain],
  Nafi' mawla Ibn Umar, Shahr ibn Hawshab, Ali ibn Abi Talha
  al-Qurashi, al-Muharrar ibn Abi Hurayra, Rawh ibn Zanba' al-Judhami).
- 2303 shuyukh 8 -> 6 (keeps: A'isha [chain], Umar ibn al-Khattab,
  Uthman ibn Affan, Abd Allah ibn Umar, Abd Allah ibn Amr ibn al-As,
  Abu Hurayra); drops Abu al-Darda' and Habashiyya (fame-first; both
  thabit, documented in the audit).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 833, 834, 879, 59, 133),
    ("A", 1, 836, 837, 882, 59, 133),
    ("A", 2, 837, 838, 883, 59, 133),
    ("A", 3, 838, 839, 884, 59, 133),
    ("B", 0, 839, 840, 885, 59, 133),
    ("B", 1, 840, 841, 886, 59, 133),
    ("B", 2, 841, 842, 887, 59, 133),
    ("B", 3, 842, 843, 888, 60, 134),
    ("C", 0, 843, 844, 890, 60, 134),
    ("C", 1, 844, 845, 891, 60, 134),
    ("C", 2, 845, 846, 892, 60, 134),
    ("C", 3, 846, 848, 894, 60, 134),
    ("D", 0, 847, 849, 895, 60, 134),
    ("D", 1, 848, 850, 896, 60, 134),
    ("D", 2, 850, 851, 897, 60, 134),
    ("E", 0, 851, 852, 898, 60, 134),
]
COVERED = {834: 1013, 835: 1014}
DEFERRED_NEW = {849: "ثعلبة العنبري"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(833, 852) if str(n) in ENTRIES}
# Entry 838 is missing from the parsed entries (its line is mangled in the
# extracted text: "-838ث بات بفتح المثلثة..."); its text is verified from the
# raw file and from the direct Shamela open by part A.
TAQRIB[838] = "ثابت بن ميمون مقبول من السابعة قد"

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
for p in ("A", "B", "C", "D", "E"):
    parts[p] = json.load(open(f"{ROOT}/data/batch143_part{p}.json"))

# RENUMBER: part D wrote Hazn as 2304; deferred entries take no number.
assert parts["D"][2]["n"] == 2304 and parts["D"][2]["name"].startswith("ثمامة بن حزن")
parts["D"][2]["n"] = 2303
print("RENUMBERED part D[2] Thumama ibn Hazn 2304 -> 2303")

# TABAQA FIX: 2299 "al-Ula" -> "ghayr madhkurah" (precedent 2097/2102).
assert parts["C"][2]["n"] == 2299
assert parts["C"][2]["tabaqa"] == "الأولى"
parts["C"][2]["tabaqa"] = "غير مذكورة"
parts["C"][2]["alerts"].append({"name": "تصحيح المنسق في الطبقة",
    "note": "كتب الجزء الطبقة الأولى وصححها المنسق إلى غير مذكورة لأن نص التقريب لا يذكر طبقة له إذ قال مختلف في صحبته فقط وذلك على سابقة الراويين 2097 و2102"})
print("TABAQA FIXED 2299 al-Ula -> ghayr madhkurah")

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2289 + idx, (part, pos, r["n"], 2289 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2289, 2305)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"] in ("صحابي", "له رؤية") and r["tabaqa"] == "الطبقة الأولى ـ الصحابة":
        tab_ok = True  # Sahaba / ru'ya convention, cf. 294, 426, 1, 2
    if not tab_ok and r["tabaqa"] == "غير مذكورة":
        tab_ok = True  # documented convention, precedent 2097/2102
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2295: {"shuyukh": ["محمد بن مسلم بن شهاب الزهري",
                     "سفيان الثوري",
                     "ليث بن أبي سليم",
                     "مقاتل بن حيان",
                     "جعفر بن أبي المغيرة",
                     "عبد الله بن عبد الرحمن بن أبزى"],
         "talamid": ["جرير بن عبد الحميد",
                     "أبو أسامة حماد بن أسامة",
                     "حماد بن مسعدة",
                     "محمد بن يوسف الفريابي",
                     "إسحاق بن سليمان",
                     "يعقوب بن عبد الله القمي"]},
 2299: {"shuyukh": ["النبي محمد",
                     "جابر بن عبد الله",
                     "حارثة بن النعمان",
                     "عمر بن الخطاب",
                     "عثمان بن عفان",
                     "عبد الملك بن مروان"],
         "talamid": ["أبو مالك بن ثعلبة",
                     "الزهري",
                     "يحيى بن سعيد الأنصاري",
                     "يزيد بن عبد الله بن الهاد",
                     "صفوان بن سليم",
                     "محمد بن عقبة بن أبي مالك"]},
 2300: {"shuyukh": ["أبو كعب مولى ابن عباس",
                     "نافع مولى ابن عمر",
                     "شهر بن حوشب",
                     "علي بن أبي طلحة القرشي",
                     "المحرر بن أبي هريرة",
                     "روح بن زنباع الجذامي"]},
 2303: {"shuyukh": ["عائشة أم المؤمنين",
                     "عمر بن الخطاب",
                     "عثمان بن عفان",
                     "عبد الله بن عمر",
                     "عبد الله بن عمرو بن العاص",
                     "أبو هريرة"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in KEEPS:
        continue
    # dedup: part writers may already have written trim alerts; the merge
    # appends the canonical pair once (batch 142 shipped them duplicated).
    r["alerts"] = [a for a in r["alerts"] if a["name"] not in ("القائمتان والقطع", "الأسماء المسقطة بالقطع")]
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
json.dump(trimmed, open(f"{ROOT}/data/batch143.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch143_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch143_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 143, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch143_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch143_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch143.json + archive + dropped report")

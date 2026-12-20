#!/usr/bin/env python3
"""Coordinator merge for batch 141: parts A, B, C, D + coordinator part E
(Taqrib entries 795-814; narrators 2257-2272). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch141.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json with
ibn/bn-normalized matching + human verification in the parts):
- covered, NOT written: 795 Tubay' ibn Amir al-Kula'i <- 628 (no independent
  numbered TK tarjama: islamweb 839 is 795 Tubay' ibn Sulayman, then 840 is
  796 al-Himyari directly; the Kula'i note -- Abu Ghutif, died Alexandria
  101 -- is inside al-Himyari's own tarjama per Ibn Yunus; Taqrib: "wa-qila
  huwa alladhi qablahu"); 799 Tamim ibn Aws al-Dari <- 454 (TK 800,
  islamweb 845; full name, kunya Abu Ruqayya, Bayt al-Maqdis, death "qila
  40" all match batch28 record 454); 810 Thabit ibn Aslam al-Bunani <- 72
  (TK 811, islamweb 856; Taqrib 810 on shamela 8609/58).
- deferred by NAME (new, 24th): 807 Tamim, father of Abbad ibn Tamim
  (sahabi, "waqa'a fi Ibn Maja fi ba'd al-nusakh") -- NO independent
  numbered TK tarjama: islamweb 853 is TK 808 (Tamim Abu Salama) then 854
  is TK 809 (Tawba al-Anbari) directly, no tarjama between. TK 802
  ("Tamim ibn Zayd, father of Abbad ibn Tamim") is under the heading
  "wa-min al-awham": al-Mizzi says the isnad "sami'tu Abbad ibn Tamim
  yuhaddithu, 'an abihi, 'an 'ammihi" is a wahm; the correct version is
  "'an 'ammihi" directly. So there is no real narrator to write.
- deferred list: 20 numbers + 24 names.
- Walk consumed: entries 795-814 (16 written + 3 covered + 1 deferred +
  0 skipped). Next entry: 815 Thabit ibn Sa'id ibn Abyad al-Ma'ribi.
  NOTE: entry 807 is deferred, entry 814 is the substitute (2267).

TK NUMBERING (verified by direct opens in this run):
- offset +1 from entry 796 (796 <- 797) through entry 800 (800 <- 801).
- offset breaks to +2 from entry 801 (801 <- 803) because TK 802 is the
  wahm tarjama "Tamim ibn Zayd, father of Abbad ibn Tamim" with NO Taqrib
  entry (under "wa-min al-awham", islamweb 847); offset stays +2 through
  entry 806 (806 <- 808).
- offset breaks back to +1 from entry 808 (808 <- 809) because entry 807
  has no TK tarjama; stays +1 through entry 814 (814 <- 815).
- islamweb page = TK tarjama + 44 for TK 797-799 (841/842/843), then +45
  from TK 800 (845) onward -- one unnumbered islamweb page between 843
  and 845; verified by direct opens of every page in this run.
- Taqrib pages (shamela 8609): entries 796-806 on /56 (printed 130);
  entries 808-809 on /57 (printed 131); entries 810-814 on /58
  (printed 132).

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop
mukhtalaf/mursal):
- 2258 talamid 19 -> 6 (keeps: Ahmad ibn Hanbal, Ishaq ibn Musa
  al-Ansari, Abd Allah ibn Sa'id al-Ashajj [chain], Muhammad ibn Abd
  Allah ibn Numayr, Nu'aym ibn Hammad, Yahya ibn Yahya al-Naysaburi;
  the 13 dropped are named in part A's alert).
- 2259 shuyukh 7 -> 6 (drops Ka'b ibn Dhuhl al-Iyadi), talamid 7 -> 6
  (drops Muhammad ibn Jabir al-Halabi; Sufyan al-Thawri mukhtalaf kept).
- 2261 shuyukh 7 -> 6 (drops Arfaja, no nasab), talamid 7 -> 6 (drops
  Hawt ibn Rafi' al-Abdi; Mansur ibn al-Mu'tamir [chain] kept).
- 2265 shuyukh 12 -> 6, talamid 16 -> 6 (keeps Ishaq ibn Yusuf
  al-Azraq [chain] + the three imams Abu Dawud, al-Nasa'i, Ibn Maja).
- 2268 shuyukh 14 -> 6 (keeps Mawraq al-Ijli [chain]), talamid 15 -> 6
  (keeps Shu'ba ibn al-Hajjaj [chain]).
- 2270 shuyukh 11 -> 6 (keeps Makhul al-Shami [chain]), talamid 7 -> 6
  (drops Ibrahim ibn Jidar al-Udhri; Abd al-Rahman ibn Thabit [chain]
  kept).
- 2271 shuyukh 7 -> 6 (drops Abd Allah ibn Saydan al-Sulami; Zayd ibn
  Thabit [chain] kept).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 796, 797, 841, 56, 130),
    ("A", 1, 797, 798, 842, 56, 130),
    ("A", 2, 798, 799, 843, 56, 130),
    ("A", 3, 800, 801, 846, 56, 130),
    ("B", 0, 801, 803, 848, 56, 130),
    ("B", 1, 802, 804, 849, 56, 130),
    ("B", 2, 803, 805, 850, 56, 130),
    ("B", 3, 804, 806, 851, 56, 130),
    ("C", 0, 805, 807, 852, 56, 130),
    ("C", 1, 806, 808, 853, 56, 130),
    ("E", 0, 814, 815, 860, 58, 132),
    ("C", 2, 808, 809, 854, 57, 131),
    ("D", 0, 809, 810, 855, 57, 131),
    ("D", 1, 811, 812, 857, 58, 132),
    ("D", 2, 812, 813, 858, 58, 132),
    ("D", 3, 813, 814, 859, 58, 132),
]
COVERED = {795: 628, 799: 454, 810: 72}
DEFERRED_NEW = {807: "تميم والد عباد بن تميم"}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(796, 815) if str(n) in ENTRIES}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch141_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2257 + idx, (part, pos, r["n"], 2257 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2257, 2273)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"] == "صحابي" and r["tabaqa"] == "الطبقة الأولى ـ الصحابة":
        tab_ok = True  # Sahaba convention, cf. 294, 426, 1, 2
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2258: {"talamid": ["أحمد بن حنبل",
                    "إسحاق بن موسى الأنصاري",
                    "عبد الله بن سعيد الأشج",
                    "محمد بن عبد الله بن نمير",
                    "نعيم بن حماد",
                    "يحيى بن يحيى النيسابوري"]},
 2259: {"shuyukh": ["الحسن البصري",
                     "سليمان بن موسى",
                     "عطاء بن أبي رباح",
                     "عمر بن عبد العزيز",
                     "عون بن عبد الله بن عتبة",
                     "محمد بن سيرين"],
         "talamid": ["إبراهيم بن المبارك",
                     "إسماعيل بن عياش",
                     "بقية بن الوليد",
                     "سفيان الثوري",
                     "مبشر بن إسماعيل الحلبي",
                     "يحيى بن سلام الأفريقي"]},
 2261: {"shuyukh": ["سليمان بن صرد الخزاعي",
                     "شريح بن الحارث القاضي",
                     "عبد الله بن سخبرة أبو معمر",
                     "عبد الرحمن بن هلال العبسي",
                     "عروة بن الزبير",
                     "أبو عبيدة بن عبد الله بن مسعود"],
         "talamid": ["جامع بن شداد أبو صخرة",
                     "زياد بن فياض",
                     "سليمان الأعمش",
                     "طلحة بن مصرف",
                     "القاسم بن عبد الرحمن بن عبد الله بن مسعود",
                     "منصور بن المعتمر"]},
 2265: {"shuyukh": ["إسحاق بن يوسف الأزرق",
                     "سفيان بن عيينة",
                     "علي بن عاصم الواسطي",
                     "محمد بن يزيد الواسطي",
                     "يزيد بن هارون",
                     "المنتصر بن تميم"],
         "talamid": ["أبو داود",
                     "النسائي",
                     "ابن ماجه",
                     "أسلم بن سهل الواسطي",
                     "بقي بن مخلد الأندلسي",
                     "عبد الله بن أحمد بن حنبل"]},
 2268: {"shuyukh": ["أنس بن مالك",
                     "سالم بن عبد الله بن عمر",
                     "عامر الشعبي",
                     "عطاء بن يسار",
                     "عمر بن عبد العزيز",
                     "مورق العجلي"],
         "talamid": ["حماد بن سلمة",
                     "سفيان الثوري",
                     "شعبة بن الحجاج",
                     "هشام بن حسان",
                     "جعفر بن حيان أبو الأشهب",
                     "محمد بن سليم أبو هلال"]},
 2270: {"shuyukh": ["خالد بن معدان",
                     "سعيد بن المسيب",
                     "محمد بن سيرين",
                     "محمد بن شهاب الزهري",
                     "مكحول الشامي",
                     "أبو كبشة الأنماري"],
         "talamid": ["عبد الرحمن بن ثابت بن ثوبان",
                     "عبد الرحمن بن عمرو الأوزاعي",
                     "يحيى بن حمزة الحضرمي",
                     "محمد بن عبد الله بن المهاجر الشعيثي",
                     "يزيد بن يوسف الصنعاني",
                     "عثمان بن حصين بن عبيدة بن علاق"]},
 2271: {"shuyukh": ["زفر بن الحارث",
                     "زيد بن ثابت",
                     "عوف بن مالك الأشجعي",
                     "أبو هريرة",
                     "أبو بردة بن أبي موسى",
                     "أبو موسى عبد الله الهمداني"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch141.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch141_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch141_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 141, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch141_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch141_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch141.json + archive + dropped report")

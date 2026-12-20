#!/usr/bin/env python3
"""Coordinator merge for batch 145: parts A, B, C, D
(Taqrib entries 874-891; narrators 2321-2336). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch145.py

COVERAGE (coordinator 2026-11-26, rebuilt cov index + direct opens by parts):
- covered, NOT written: 888 Jami' ibn Shaddad <- 741 (batch46);
  890 Jabara ibn al-Mughallis <- 1440 (batch89).
  Each verified by the part writer from the covering batch file + the direct
  TK tarjama page + the Taqrib entry text. No false-positive flags this batch.
- deferred by NAME: none. Deferred list stays 20 numbers + 25 names.
- Walk consumed: entries 874-891 (16 written + 2 covered + 0 deferred +
  0 skipped). Next entry: 892 Jabr ibn Abida.
- WAHM tarjama (no Taqrib entry, not numbered, not written): TK 877
  Jabir ibn Wahb al-Khaywani (islamweb 924, printed 464) — al-Mizzi:
  "from the awham", the correct one is Wahb ibn Jabir. It sits between
  TK 876 and 878 and breaks the offset from 0 to +1 at entry 877.
  Part C's guess that the break came from entry 876 is superseded by
  part A's direct open of islamweb 924.

TK NUMBERING (verified by direct opens in this run):
- offset 0 for entries 874-876 (874<-874 ... 876<-876); breaks to +1 at
  entry 877 (877<-878) because of the wahm tarjama 877; stays +1 through
  891 (891<-892).
- islamweb = TK + 47 for the whole range (921-939).
- Taqrib pages (shamela 8609): entries 874-876 on /62 (printed 136);
  entries 877-891 on /63 (printed 137).
- Entry 890 is missing from tmp/taqrib_entries.json (its line merged into
  889); its Taqrib text was read from the direct Shamela page 8609/63 by
  part D: "جبارة بالضم ثم موحدة ابن المغلس ... ضعيف من العاشرة مات سنة
  احدى واربعين ق".

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop mukhtalaf/mursal):
- 2322 shuyukh 11 -> 6 (keeps: Yazid ibn Harun [chain], Isma'il ibn Abi
  Uways, Shababa ibn Sawwar, Sa'id ibn Amir, Wahb ibn Jarir, Musa ibn
  Dawud); talamid 14 -> 6 (keeps: Ibrahim ibn Ahmad ibn Abd al-Jabbar
  [chain], al-Nasa'i, Abu Zur'a al-Razi, Abu Hatim al-Razi, Muhammad ibn
  Jarir al-Tabari, Yahya ibn Muhammad ibn Sa'id).
- 2323 shuyukh 13 -> 6 (keeps: Sulayman al-A'mash [chain], Isma'il ibn Abi
  Khalid, Ubayd Allah ibn Umar, Muhammad ibn Abd al-Rahman ibn Abi Layla,
  Abd al-Malik ibn Abi Sulayman, Muhammad ibn Amr ibn Alqama); talamid
  13 -> 6 (keeps: Muhammad ibn Tarif [chain], Ahmad ibn Hanbal, Abu Kurayb
  Muhammad ibn al-Ala', Ishaq ibn Mansur, al-Husayn ibn Ali al-Ju'fi,
  Ibrahim ibn Musa al-Razi).
- 2325 shuyukh 21 -> 6 (keeps: al-Mughira ibn Shubayl [chain], Amir
  al-Sha'bi, Tawus ibn Kaysan, Ata' ibn Abi Rabah, Ikrima mawla Ibn Abbas,
  Mujahid ibn Jabr); talamid 18 -> 6 (keeps: Sufyan al-Thawri [chain],
  Shu'ba ibn al-Hajjaj, Sufyan ibn Uyayna, Zuhayr ibn Mu'awiya, Sharik ibn
  Abd Allah, Mis'ar ibn Kidam).
- 2326 shuyukh 8 -> 6 (keeps: Zayd ibn Abi Sulayman [chain -- chain spells
  it Yazid, same man, cf. part B alert], Amir al-Sha'bi, Mujahid ibn Jabr,
  Hammad ibn Abi Sulayman, Abu Ja'far Muhammad ibn Ali, Muharib ibn
  Dithar); talamid 9 -> 6 (keeps: Abd al-Rahman ibn Mahdi [chain], Affan
  ibn Muslim, Abu Dawud al-Tayalisi, Abu Asim al-Dahhak ibn Makhlad,
  Ahmad ibn Abd Allah ibn Yunus, Yahya ibn Yaman).
- 2329 shuyukh 26 -> 6 (keeps: al-Fadl ibn Musa [chain], Sufyan ibn
  Uyayna, Waki' ibn al-Jarrah, Jarir ibn Abd al-Hamid, al-Nadr ibn
  Shumayl, Muhammad ibn Khazim Abu Mu'awiya); talamid 18 -> 6 (keeps:
  al-Tirmidhi [chain], al-Nasa'i, Muhammad ibn al-Jarud ibn Mu'adh,
  Ahmad ibn Ali al-Abbar, Muhammad ibn Ali al-Hakim al-Tirmidhi,
  al-Fath ibn Shakhraf).
- 2334 talamid 7 -> 6 (keeps: Sufyan ibn Uyayna [chain], Sufyan al-Thawri,
  Sulayman al-A'mash, Sharik ibn Abd Allah al-Nakha'i, Zubayd al-Yami,
  Muhammad ibn Talha ibn Musarrif; drops Anis ibn Khalid).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 874, 874, 921, 62, 136),
    ("A", 1, 875, 875, 922, 62, 136),
    ("A", 2, 876, 876, 923, 62, 136),
    ("A", 3, 877, 878, 925, 63, 137),
    ("B", 0, 878, 879, 926, 63, 137),
    ("B", 1, 879, 880, 927, 63, 137),
    ("B", 2, 880, 881, 928, 63, 137),
    ("B", 3, 881, 882, 929, 63, 137),
    ("C", 0, 882, 883, 930, 63, 137),
    ("C", 1, 883, 884, 931, 63, 137),
    ("C", 2, 884, 885, 932, 63, 137),
    ("C", 3, 885, 886, 933, 63, 137),
    ("D", 0, 886, 887, 934, 63, 137),
    ("D", 1, 887, 888, 935, 63, 137),
    ("D", 2, 889, 890, 937, 63, 137),
    ("D", 3, 891, 892, 939, 63, 137),
]
COVERED = {888: 741, 890: 1440}
DEFERRED_NEW = {}

ENTRIES = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))
TAQRIB = {n: ENTRIES[str(n)][0]["text"] for n in range(874, 892) if str(n) in ENTRIES}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch145_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2321 + idx, (part, pos, r["n"], 2321 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2321, 2337)), [r["n"] for r in merged]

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
 2322: {"shuyukh": ["يزيد بن هارون",
                     "إسماعيل بن أبي أويس",
                     "شبابة بن سوار",
                     "سعيد بن عامر",
                     "وهب بن جرير",
                     "موسى بن داود"],
         "talamid": ["إبراهيم بن أحمد بن عبد الجبار",
                     "النسائي",
                     "أبو زرعة الرازي",
                     "أبو حاتم الرازي",
                     "محمد بن جرير الطبري",
                     "يحيى بن محمد بن صاعد"]},
 2323: {"shuyukh": ["سليمان الأعمش",
                     "إسماعيل بن أبي خالد",
                     "عبيد الله بن عمر",
                     "محمد بن عبد الرحمن بن أبي ليلى",
                     "عبد الملك بن أبي سليمان",
                     "محمد بن عمرو بن علقمة"],
         "talamid": ["محمد بن طريف البجلي",
                     "أحمد بن حنبل",
                     "أبو كريب محمد بن العلاء",
                     "إسحاق بن منصور",
                     "الحسين بن علي الجعفي",
                     "إبراهيم بن موسى الرازي"]},
 2325: {"shuyukh": ["المغيرة بن شبيل",
                     "عامر بن شراحيل الشعبي",
                     "طاوس بن كيسان",
                     "عطاء بن أبي رباح",
                     "عكرمة مولى ابن عباس",
                     "مجاهد بن جبر"],
         "talamid": ["سفيان الثوري",
                     "شعبة بن الحجاج",
                     "سفيان بن عيينة",
                     "زهير بن معاوية",
                     "شريك بن عبد الله",
                     "مسعر بن كدام"]},
 2326: {"shuyukh": ["زيد بن أبي سليمان",
                     "عامر الشعبي",
                     "مجاهد بن جبر",
                     "حماد بن أبي سليمان",
                     "أبو جعفر محمد بن علي بن الحسين",
                     "محارب بن دثار"],
         "talamid": ["عبد الرحمن بن مهدي",
                     "عفان بن مسلم",
                     "أبو داود سليمان بن داود الطيالسي",
                     "أبو عاصم الضحاك بن مخلد",
                     "أحمد بن عبد الله بن يونس",
                     "يحيى بن يمان"]},
 2329: {"shuyukh": ["الفضل بن موسى السيناني",
                     "سفيان بن عيينة",
                     "وكيع بن الجراح",
                     "جرير بن عبد الحميد",
                     "النضر بن شميل",
                     "محمد بن خازم أبو معاوية"],
         "talamid": ["الترمذي",
                     "النسائي",
                     "محمد بن الجارود بن معاذ",
                     "أحمد بن علي الأبار",
                     "محمد بن علي الحكيم الترمذي",
                     "الفتح بن شخرف"]},
 2334: {"talamid": ["سفيان بن عيينة",
                     "سفيان الثوري",
                     "سليمان الأعمش",
                     "شريك بن عبد الله النخعي",
                     "زبيد اليامي",
                     "محمد بن طلحة بن مصرف"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch145.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch145_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch145_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 145, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch145_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch145_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch145.json + archive + dropped report")

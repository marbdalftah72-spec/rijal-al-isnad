#!/usr/bin/env python3
"""Coordinator merge for batch 138: parts A, B, C, D (Taqrib entries
731-750; narrators 2209-2224). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch138.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json with
ibn/bn-normalized matching + human verification in the parts):
- covered, NOT written: 734 Baqiyya ibn al-Walid <- 141 (batch9);
  742 Bakr ibn Sawada <- 767 (batch47); 743 Bakr ibn Abd Allah
  al-Muzani <- 663 (batch41); 746 Bakr ibn Amr al-Maafiri <- 889.
- 747 Bakr ibn Amr Abu al-Siddiq al-Naji is a DIFFERENT man from 889
  (Basran, d.108; 889 is the Egyptian imam of the mosque) -- verified by
  part D; written as 2221.
- deferred by NAME: none new. Deferred list stays 20 numbers + 20 names.
- Walk consumed: entries 731-750 (16 written + 4 covered + 0 deferred +
  0 skipped). Next entry: 751 Bakr ibn Mudar <- 1084 (covered, verified
  by coordinator); batch 139 resumes at entry 752 (Bakr ibn Wail).

TK NUMBERING (verified by direct opens in this run):
- offset +4 throughout entries 731-748 (731 <- TK 735 ... 748 <- TK 752);
  then a BREAK to +5 from entry 749: the printed edition numbers a
  section "wa-min al-awham" as 753 (the wahm of attributing the rabbit
  hadith to Bakr ibn Isa; correctly Bakr ibn Abd al-Rahman from Isa ibn
  al-Mukhtar -- the Taqrib hashiya on entry 748), so 749 <- TK 754 and
  750 <- TK 755.
- islamweb page = TK tarjama + 43 in this range (no unnumbered cross-ref
  between 778 and 798). Part C honesty note: its four islamweb pages
  (787, 788, 791, 792) were NOT opened live (the viewer returned the
  homepage); they are computed on the +43 rule, verified in this range
  by parts A, B, D, and its TK tarjama heads were matched against the
  printed edition (alsunniah book 9072/32) vs the archive.org scan.
- TK printed pages (vol 4): 735 -> pp.189-190, 736 -> p.190, 737 -> p.191,
  738 -> pp.192-200 (covered, opened for number check only), 739 -> pp.201-202,
  740 -> p.203, 741 -> p.204, 742 -> pp.205-208, 743 -> pp.209-211,
  744 -> pp.210-211, 745 -> pp.211-213, 748 -> pp.218-219, 749 -> pp.219-220,
  751 -> p.224, 752 -> p.225, 754 -> p.226, 755 -> p.227.
- Shamela Taqrib: entries 731-741 on 8609/52 (printed 126); entries
  744-750 on 8609/53 (printed 127). Entry 736's text ends with the
  section header "dhikr man ismuhu Bakr mukabbar".

TRIM 6+6 (coordinator, fame-first; all 264 relations thabit, so no
mukhtalaf/mursal could be dropped -- asserted in the script):
- 2212 talamid 11 -> 6; 2215 shuyukh 48 -> 6, talamid 24 -> 6;
  2216 shuyukh 23 -> 6, talamid 31 -> 6; 2218 shuyukh 8 -> 6;
  2219 talamid 14 -> 6; 2220 shuyukh 19 -> 6, talamid 16 -> 6;
  2221 talamid 11 -> 6. Total dropped 145, trimmed relations 119.

COORDINATOR CORRECTIONS:
- None to narrator data. Part A's two corrections (Safwan ibn Sulaym not
  a direct talmid of 2209; the "ma min dhanb ajdar" hadith is NOT from
  2212's chain) and part C's corrections (2217 jarh lines belong to 739;
  2218 kunya "Abu Sulayman" not "Abu Sulaym"; 2219 "Ahmad ibn Hazim ibn
  Abi Gharza"; 2220 Ibn Majah as talmid) are already documented in the
  part audits and alerts.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 731, 735, 778, 52, 126),
    ("A", 1, 732, 736, 779, 52, 126),
    ("A", 2, 733, 737, 780, 52, 126),
    ("A", 3, 735, 739, 782, 52, 126),
    ("B", 0, 736, 740, 783, 52, 126),
    ("B", 1, 737, 741, 784, 52, 126),
    ("B", 2, 738, 742, 785, 52, 126),
    ("B", 3, 739, 743, 786, 52, 126),
    ("C", 0, 740, 744, 787, 52, 126),
    ("C", 1, 741, 745, 788, 52, 126),
    ("C", 2, 744, 748, 791, 53, 127),
    ("C", 3, 745, 749, 792, 53, 127),
    ("D", 0, 747, 751, 794, 53, 127),
    ("D", 1, 748, 752, 795, 53, 127),
    ("D", 2, 749, 754, 797, 53, 127),
    ("D", 3, 750, 755, 798, 53, 127),
]
COVERED = {734: 141, 742: 767, 743: 663, 746: 889}

TAQRIB = {
 731: "بصرة بفتح أوله وسكون المهملة ابن أكثم بالمثلثة ويقال بسرة بضم أوله وبالسين ويقال نضرة بالنون والضاد ويقال نضلة بنون مفتوحة ومعجمة صحابي من الأنصار د",
 732: "بصرة ابن أبي بصرة الغفاري صحابي ابن صحابي والمحفوظ أن الحديث لوالده أبي بصرة د ت",
 733: "بعجة ابن عبد الله ابن بدر الجهني ثقة من الثالثة مات على رأس المائة خ م قد ت س ق",
 735: "بكار ابن عبد العزيز ابن أبي بكرة بصري يكنى أبا بكرة صدوق يهم من السابعة خت د ت ق",
 736: "بكار ابن يحيى مجهول من الثامنة د",
 737: "بكر ابن الحكم التميمي أبو بشر المزلق بالزاي والقاف وتشديد اللام جار حماد ابن زيد البصري صدوق فيه لين من السابعة س",
 738: "بكر ابن خلف البصري ختن المقرىء أبو بشر صدوق من العاشرة مات بعد سنة أربعين خت د ق",
 739: "بكر ابن خنيس بالمعجمة والنون وآخره سين مهملة مصغر كوفي عابد سكن بغداد صدوق له أغلاط أفرط فيه ابن حبان من السابعة ت ق",
 740: "بكر ابن زرعة الخولاني الشامي مقبول من الخامسة ق",
 741: "بكر ابن سليم مصغر الصواف أبو سليمان الطائفي سكن المدينة مقبول من الثامنة بخ ق",
 744: "بكر ابن عبد الرحمن ابن عبد الله ابن عيسى ابن عبد الرحمن ابن أبي ليلى الأنصاري أبو عبد الرحمن الكوفي القاضي ويقال له بكر ابن عبيد ثقة من التاسعة مات سنة إحدى أو اثنتي عشرة وقيل سنة تسع عشرة د س ق",
 745: "بكر ابن عبد الوهاب ابن محمد ابن الوليد ابن نجيح المدني ابن أخت الواقدي صدوق من الحادية عشرة مات سنة بضع وخمسين ق",
 747: "بكر ابن عمرو وقيل ابن قيس أبو الصديق الناجي بالنون والجيم بصري ثقة من الثالثة مات سنة ثمان ومائة ع",
 748: "بكر ابن عيسى الراسبي بمهملة ثم موحدة أو بشر البصري ثقة من التاسعة مات سنة أربع ومائتين س",
 749: "بكر ابن ماعز ابن مالك أبو حمزة الكوفي ثقة عابد من الرابعة س",
 750: "بكر ابن مبشر بالموحدة ثم المعجمة الأنصاري صحابي د",
}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch138_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2209 + idx, (part, pos, r["n"], 2209 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2209, 2225)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    if not rank_ok and r["rank"] == "صحابي جليل":
        rank_ok = norm("صحابي") in norm(t)
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"] == "صحابي جليل" and r["tabaqa"] in (
            "الأولى", "الطبقة الأولى ـ الصحابة", "الطبقة الأولى ـ التابعون"):
        tab_ok = True
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; KEEPS named, drops derived ---
KEEPS = {
 2212: {"talamid": ["أحمد بن عبد الملك بن واقد الحراني",
                    "خالد بن خداش المهلبي",
                    "أبو عاصم الضحاك بن مخلد النبيل",
                    "عبد الملك بن قريب الأصمعي",
                    "محمد بن عيسى بن الطباع",
                    "أبو سلمة موسى بن إسماعيل"]},
 2215: {"shuyukh": ["سفيان بن عيينة", "يحيى بن سعيد القطان",
                    "عبد الرزاق بن همام", "عبد الرحمن بن مهدي",
                    "روح بن عبادة", "يزيد بن زريع"],
        "talamid": ["البخاري", "أبو داود", "ابن ماجه",
                    "عبد الله بن أحمد بن حنبل",
                    "حنبل بن إسحاق بن حنبل",
                    "زكريا بن يحيى السجزي"]},
 2216: {"shuyukh": ["عطاء بن أبي رباح", "ثابت البناني",
                    "سلمة بن كهيل", "إسماعيل بن أبي خالد",
                    "يونس بن عبيد", "ليث بن أبي سليم"],
        "talamid": ["وكيع بن الجراح", "آدم بن أبي إياس",
                    "علي بن الجعد الجوهري", "إبراهيم بن طهمان",
                    "أسد بن موسى", "أبو النضر هاشم بن القاسم"]},
 2218: {"shuyukh": ["زيد بن أسلم", "محمد بن المنكدر",
                    "ربيعة بن أبي عبد الرحمن",
                    "أبو حازم سلمة بن دينار المدني",
                    "سهيل بن أبي صالح",
                    "أبو صخر حميد بن زياد الخراط"]},
 2219: {"talamid": ["أبو بكر عبد الله بن محمد بن أبي شيبة",
                    "عثمان بن محمد بن أبي شيبة",
                    "محمد بن عبد الله بن نمير",
                    "أبو كريب محمد بن العلاء الهمداني",
                    "أحمد بن إبراهيم الدورقي",
                    "يعقوب بن سفيان الفارسي"]},
 2220: {"shuyukh": ["محمد بن عمر الواقدي",
                    "عبد الله بن نافع الصائغ",
                    "إسماعيل بن أبي أويس",
                    "محمد بن فليح بن سليمان",
                    "عبد العزيز بن عبد الله الأويسي",
                    "محمد بن مسلمة المخزومي المدني"],
        "talamid": ["ابن ماجه",
                    "أبو حاتم محمد بن إدريس الرازي",
                    "عبد الرحمن بن أبي حاتم الرازي",
                    "أبو بكر أحمد بن عمرو بن أبي عاصم النبيل",
                    "يحيى بن محمد بن صاعد",
                    "محمد بن محمد بن سليمان الباغندي"]},
 2221: {"talamid": ["قتادة بن دعامة", "عاصم الأحول",
                    "أبان بن أبي عياش", "زيد بن الحواري العمي",
                    "مقاتل بن حيان", "عامر الأحول"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in KEEPS:
        continue
    for lst, keeps in KEEPS[n].items():
        # safety: every kept name must exist exactly once; never drop a
        # mukhtalaf/mursal relation (all relations here are thabit, asserted)
        names = [e["name"] for e in r[lst]]
        assert len(names) == len(set(names)), (n, lst, "duplicate in list")
        for k in keeps:
            assert k in names, (n, lst, "keep not found:", k)
        for e in r[lst]:
            assert e["status"] == "thabit", (n, lst, e)
        drops = [e["name"] for e in r[lst] if e["name"] not in keeps]
        before = len(r[lst])
        r[lst] = [e for e in r[lst] if e["name"] in keeps]
        assert len(r[lst]) == 6, (n, lst, len(r[lst]))
        assert before - len(r[lst]) == len(drops), (n, lst)
        dropped_report.setdefault(str(n), {})[lst] = drops
        print(f"TRIMMED {n} {lst}: {before} -> 6, dropped {len(drops)}")
        # warn (do not fail) if a dropped name appears in the hadith chain
        chain_txt = " ".join(r.get("chain", []))
        for d in drops:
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
json.dump(trimmed, open(f"{ROOT}/data/batch138.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch138_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch138_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 138, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch138_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch138_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch138.json + archive + dropped report")

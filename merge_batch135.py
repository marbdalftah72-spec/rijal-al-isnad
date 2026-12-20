#!/usr/bin/env python3
"""Coordinator merge for batch 135: parts A, B, C, D (Taqrib entries
672-692; narrators 2161-2176). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch135.py

COVERAGE (verified by direct reads of data/batch*.json with ibn/bn-normalized
matching, coordinator 2026-11-25):
- covered, NOT written: 674 <- 1366 (Bashshar ibn Musa), 677 <- 1254
  (Bishr ibn Bakr), 680 <- 1350 (Bishr ibn al-Harith), 683 <- 1589
  (Bishr ibn al-Hakam al-Abdi, name "بشر بن الحكم العبدي"), 687 <- 1197
  (Bishr ibn al-Sari).
- deferred by NAME: none new (691 Bishr ibn Asim al-Ta'ifi HAS an
  independent numbered TK tarjama 694, marked "tamyyiz" -- see audit).
- Walk consumed: entries 672-692 (16 written + 5 covered + 0 deferred +
  0 skipped). Next entry: 693 (Bishr ibn A'idh).

TK NUMBERING (verified by direct opens in this run):
- offset +2 from entry 672 through 686 (672 <- TK 674 ... 686 <- TK 688),
  then Bishr ibn Salam (TK 690, marked "wahm") has no Taqrib entry, so
  offset becomes +3 from entry 688: 688 <- TK 691, 689 <- TK 692,
  690 <- TK 693, 691 <- TK 694, 692 <- TK 695.
- islamweb page = TK tarjama + 41 throughout.
- The +2 offset breaks only at the wahm tarjama 690 between entries
  687 and 688; entry 687 itself <- TK 689 (islamweb 730), covered.

TRIM 6+6 (coordinator, fame-first; no mukhtalaf/mursal dropped):
- 2163 shuyukh 33 -> 6, talamid 37 -> 6.
- 2164 shuyukh 23 -> 6, talamid 22 -> 6 (al-Bukhari mukhtalaf KEPT).
- 2165 shuyukh 7 -> 6 (Nasr ibn al-Qasim mukhtalaf KEPT), talamid 10 -> 6.
- 2166 shuyukh 7 -> 6.
- 2167 talamid 13 -> 6.
- 2169 shuyukh 10 -> 6, talamid 17 -> 6.
- 2172 talamid 19 -> 6 (Shu'ayb mukhtalaf is a shaykh, unaffected).
- 2174 talamid 8 -> 6.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 672, 674, 715, 48, 122),
    ("A", 1, 673, 675, 716, 48, 122),
    ("A", 2, 675, 677, 718, 48, 122),
    ("A", 3, 676, 678, 719, 48, 122),
    ("B", 0, 678, 680, 721, 48, 122),
    ("B", 1, 679, 681, 722, 48, 122),
    ("B", 2, 681, 683, 724, 48, 122),
    ("B", 3, 682, 684, 725, 49, 123),
    ("C", 0, 684, 686, 727, 49, 123),
    ("C", 1, 685, 687, 728, 49, 123),
    ("C", 2, 686, 688, 729, 49, 123),
    ("C", 3, 688, 691, 732, 49, 123),
    ("D", 0, 689, 692, 733, 49, 123),
    ("D", 1, 690, 693, 734, 49, 123),
    ("D", 2, 692, 695, 736, 49, 123),
    ("D", 3, 691, 694, 735, 49, 123),
]
COVERED = {674: 1366, 677: 1254, 680: 1350, 683: 1589, 687: 1197}

TAQRIB = {
 672: "بشار بن عيسى الضبعي أبو علي الأزرق البصري مقبول من التاسعة س",
 673: "بشار بن كدام السلمي الكوفي قيل هو أخو مسعر ورد ذلك الدارقطني ضعيف من السادسة ق",
 675: "بشر بن آدم بن يزيد البصري أبو عبد الرحمن ابن بنت أزهر السمان صدوق فيه لين من العاشرة مات سنة 254 د ت عس ق",
 676: "بشر بن آدم الضرير أبو عبد الله البغدادي بصري الأصل صدوق من العاشرة مات سنة 218 وله 68 سنة خ ق",
 678: "بشر بن ثابت البصري أبو محمد البزار صدوق من التاسعة خت ق",
 679: "بشر بن جبلة مجهول من شيوخ بقية من الثامنة مد",
 681: "بشر بن حرب الأزدي أبو عمرو الندبي بصري صدوق فيه لين من الثالثة مات بعد 120 س ق",
 682: "بشر بن الحسن بن بشر بن مالك بن يسار البصري أبو مالك الصفي ثقة فاضل من التاسعة س",
 684: "بشر بن خالد العسكري أبو محمد الفرائضي نزل البصرة ثقة يغرب من العاشرة مات سنة 253 أو 255 خ م د س",
 685: "بشر بن رافع الحارثي أبو الأسباط النجراني فقيه ضعيف الحديث من السابعة بخ د ت ق",
 686: "بشر بن سحيم الغفاري صحابي وله رواية عن علي س ق",
 688: "بشر بن شعيب بن أبي حمزة دينار القرشي أبو القاسم الحمصي ثقة من كبار العاشرة مات سنة 213 خ ت س",
 689: "بشر بن شغاف الضبي بصري ثقة من الثالثة د ت س",
 690: "بشر بن عاصم بن سفيان بن عبد الله بن ربيعة الثقفي الطائفي ثقة من السادسة د ت ق",
 691: "بشر بن عاصم الطائفي آخر مقبول من الثالثة تمييز",
 692: "بشر بن عاصم الليثي صدوق يخطئ من الثالثة د س",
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
    parts[p] = json.load(open(f"{ROOT}/data/batch135_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2161 + idx, (part, pos, r["n"], 2161 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2161, 2177)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    # companions: Taqrib states no tabaqa; "الأولى" is the standing precedent
    if not tab_ok and r["rank"] in ("صحابي", "من صغار الصحابة") and r["tabaqa"] == "الأولى":
        tab_ok = True
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; no mukhtalaf/mursal dropped ---
DROPS = {
 2163: {"shuyukh": ["إسماعيل بن سعيد بن عبيد الله بن جبير بن حية الثقفي",
                    "أشعث بن أشعث الأزدي السعداني البصري",
                    "أمية بن خالد الأزدي", "بشر بن ثابت البزار",
                    "بشر بن عمر الزهراني", "جعفر بن سلمة الوراق",
                    "جعفر بن عون", "حبان بن هلال", "حفص بن عمر العدني",
                    "زكريا بن يحيى", "زيد بن الحباب", "سالم بن نوح",
                    "صفوان بن عيسى", "عبد الله بن بكر السهمي",
                    "عبد الصمد بن عبد الوارث",
                    "عبيد الله بن عبد المجيد الحنفي أبو علي",
                    "عثمان بن عمر بن فارس", "عمرو بن عاصم الكلابي",
                    "فضيل بن عبد الوهاب",
                    "محمد بن عبد الله بن الزبيري أبو أحمد",
                    "محمد بن عبيد الله العتبي", "محمد بن عون الزيادي أبو عون",
                    "معاذ بن هشام", "منصور بن زيد الموصلي",
                    "وهب بن جرير بن حازم", "يحيى بن كثير العبدي",
                    "يعقوب بن إسحاق المقرئ"],
        "talamid": ["أحمد بن الصقر بن ثوبان", "أحمد بن علي الخزاز",
                    "أحمد بن علي المروزي",
                    "أحمد بن عمرو بن أبي عاصم النبيل أبو بكر",
                    "أحمد بن عمرو بن عبد الخالق البزار أبو بكر",
                    "أحمد بن محمد الوساوسي", "أحمد بن يوسف بن الضحاك الفقيه",
                    "بركة بن نشيط الفرغاني عثكل",
                    "جعفر بن أبي عثمان الطيالسي",
                    "الحسن بن علي بن شبيب المعمري",
                    "الحسين بن محمد الحراني أبو عروبة",
                    "زيد بن نشيط الهمذاني", "سلم بن عصام الأصبهاني",
                    "عبد الله بن أبي داود السجستاني",
                    "عبد الله بن محمد بن أبي الدنيا",
                    "عبد الله بن محمد بن ناجية",
                    "عبد الله بن مسلم بن قتيبة الدينوري",
                    "علي بن العباس البجلي المقانعي",
                    "عمر بن محمد بن بجير", "القاسم بن الليث الرسعني أبو صالح",
                    "محمد بن أحمد بن سهل الرازي",
                    "محمد بن إدريس الرازي أبو حاتم",
                    "محمد بن إسحاق بن خزيمة أبو بكر",
                    "محمد بن بشر بن مطر", "محمد بن الحسين بن مكرم",
                    "محمد بن عبد الله بن سليمان الحضرمي",
                    "محمد بن علي بن إسماعيل",
                    "محمد بن هارون الحضرمي أبو حامد",
                    "يحيى بن محمد بن صاعد", "يعقوب بن خليفة الأبلي",
                    "يوسف بن خالد بن عبدة البصري الضرير"]},
 2164: {"shuyukh": ["إسماعيل بن جعفر", "حبان بن علي العنزي",
                    "خالد بن عبد الله الواسطي",
                    "سلام بن سليم الحنفي أبو الأحوص",
                    "شريك بن عبد الله النخعي", "صالح بن موسى الطلحي",
                    "عباد بن عباد", "عباد بن العوام",
                    "عبثر بن القاسم أبو زبيد",
                    "عبد الله بن جعفر بن نجيح",
                    "علي بن عبد الله بن جعفر السعدي",
                    "عبد العزيز بن المختار", "عبد الواحد بن زياد",
                    "علي بن مسهر", "عيسى بن يونس",
                    "القاسم بن معن المسعودي", "قزعة بن سويد"],
        "talamid": ["إبراهيم بن إسحاق الحربي",
                    "إبراهيم بن عبد الله بن الجنيد",
                    "أحمد بن الفرات الرازي أبو مسعود",
                    "أحمد بن محمد الأصفر", "أحمد بن موسى البزاز",
                    "إسماعيل بن أبي مريم أبو إسحاق",
                    "حامد بن سهل الثغري", "الحسن بن إبراهيم البياضي",
                    "العباس بن أبي طالب", "العباس بن الفضل بن رشيد",
                    "القاسم بن هاشم بن سعيد السمسار",
                    "محمد بن إبراهيم بن مسلم الطرسوسي أبو أمية",
                    "محمد بن أحمد بن أبي العوام الرياحي",
                    "محمد بن الحسن بن العباس البغدادي",
                    "مسعود بن سهل التنيسي",
                    "يحيى بن معلى بن منصور الرازي"]},
 2165: {"shuyukh": ["موسى بن علي بن رباح"],
        "talamid": ["أحمد بن عبد الله بن أبي السفر الهمداني",
                    "محمد بن عبد الله بن عبيد بن عقيل",
                    "محمد بن نعيم", "يحيى بن محمد بن السكن"]},
 2166: {"shuyukh": ["أبو عبد الرحمن الشامي"]},
 2167: {"talamid": ["حرب بن سريج المنقري", "خالد بن يزيد الهدادي",
                    "داود بن يزيد الثقفي البصري", "سعيد بن زيد",
                    "سلام بن مسكين", "الفضل بن معروف القطعي البصري",
                    "مرثد بن عامر الهنائي"]},
 2169: {"shuyukh": ["حسين بن علي الجعفي", "سعيد بن مسلمة الأموي",
                    "معاوية بن هشام", "الوليد بن عقبة الشيباني"],
        "talamid": ["إبراهيم بن فهد بن حكيم الساجي",
                    "إبراهيم بن محمد بن إبراهيم الكندي الصيرفي",
                    "إبراهيم بن محمد بن عباد الغزال",
                    "أحمد بن محمد بن عمر التاجر",
                    "أحمد بن يحيى بن زهير التستري",
                    "أبو بكر عبد الله بن أبي داود", "عبدان الأهوازي",
                    "القاسم بن زكريا المطرز",
                    "أبو العباس محمد بن أحمد بن سليمان الهروي",
                    "محمد بن يحيى بن منده الأصبهاني",
                    "يحيى بن محمد بن صاعد"]},
 2172: {"talamid": ["أبو حميد أحمد بن محمد بن سيار العوهي الحمصي",
                    "إسحاق بن إبراهيم بن العلاء الزبيدي",
                    "الحسين بن أبي السري العسقلاني",
                    "صفوان بن عمرو الحمصي الصغير",
                    "عبد الرحمن بن جابر بن البختري الطائي",
                    "عبد السلام بن محمد الحضرمي",
                    "عمرو بن عثمان بن سعيد بن كثير بن دينار القرشي",
                    "عمران بن بكار البراد",
                    "محمد بن خالد بن خلي الحمصي",
                    "محمد بن أبي خالد الصومعي",
                    "أبو بكر محمد بن عبد الملك بن زنجويه البغدادي",
                    "يزيد بن عبد ربه الجرجسي",
                    "أبو خالد يزيد بن قرة الحضرمي الحمصي"]},
 2174: {"talamid": ["عثمان بن بشر الثقفي", "عمر بن سعيد بن أبي حسين"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in DROPS:
        continue
    # safety: never drop a mukhtalaf/mursal relation
    for lst, names in DROPS[n].items():
        for e in r[lst]:
            if e["name"] in names:
                assert e["status"] == "thabit", (n, lst, e)
    for lst, names in DROPS[n].items():
        before = len(r[lst])
        r[lst] = [e for e in r[lst] if e["name"] not in names]
        assert len(r[lst]) == before - len(names), (n, lst, before, len(r[lst]))
        assert len(r[lst]) <= 6, (n, lst, len(r[lst]))
        dropped_report.setdefault(str(n), {})[lst] = names
        print(f"TRIMMED {n} {lst}: {before} -> {len(r[lst])}, dropped {len(names)}")
    sh_n = len(next(f for f in full if f["n"] == n)["shuyukh"])
    ta_n = len(next(f for f in full if f["n"] == n)["talamid"])
    r["alerts"].append({"name": "القائمتان والقطع",
        "note": f"{sh_n} شيخا في قائمة روى عن و{ta_n} تلميذا في قائمة روى عنه في تهذيب الكمال فأدرج الأشهر ستة وستة على قاعدة ستة زائد ستة والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"})
    bits = []
    for lst, label in (("shuyukh", "من الشيوخ"), ("talamid", "ومن التلاميذ")):
        if lst in DROPS[n]:
            bits.append(f"{label} " + "، ".join(DROPS[n][lst]))
    r["alerts"].append({"name": "الأسماء المسقطة بالقطع",
        "note": "، ".join(bits) + " — والقائمة الكاملة في أرشيف القوائم الكاملة"})

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full)
json.dump(trimmed, open(f"{ROOT}/data/batch135.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch135_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch135_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 135, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch135_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch135_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("dropped:", json.dumps(dropped_report, ensure_ascii=False))
print("WROTE data/batch135.json + archive + dropped report")

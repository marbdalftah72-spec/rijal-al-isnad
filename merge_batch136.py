#!/usr/bin/env python3
"""Coordinator merge for batch 136: parts A, B, C, D (Taqrib entries
693-712; narrators 2177-2192). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch136.py

COVERAGE (coordinator 2026-11-25, direct reads of data/batch*.json with
ibn/bn-normalized matching + human verification in the parts):
- covered, NOT written: 698 Bishr ibn Umar al-Zahrani <- 1216,
  703 Bishr ibn al-Mufaddal <- 94, 704 Bishr ibn Mansur al-Sulaymi <- 1118,
  705 Bishr ibn Mansur al-Hannat <- 1118 (Taqrib: "wa-qila huwa alladhi qablah").
- deferred by NAME: none new. 712 Bashir ibn Thabit al-Ansari al-akhar HAS
  an independent numbered TK tarjama 716, marked "tamyyiz" (verified by
  direct open of islamweb 1001/758 by the coordinator) -- written as 2192
  on the precedent of entry 691 (batch 135).
- Bishr ibn al-Muhtafiz (TK tarjama 704, islamweb 745) has NO Taqrib entry
  (Taqrib cross-ref: "qila huwa Ibn A'idh al-mutaqaddim"); he is the same
  person as narrator 2177, so no number and no deferral.
- Walk consumed: entries 693-712 (16 written + 5 covered + 0 deferred +
  0 skipped). Next entry: 713 (Bashir ibn Rabi'a al-Bajali).

TK NUMBERING (verified by direct opens in this run):
- offset +3 from entry 693 through 700 (693 <- TK 696 ... 700 <- TK 703);
  islamweb page = TK tarjama + 41 in that range.
- break at TK 704 Bishr ibn al-Muhtafiz (no Taqrib entry): offset becomes
  +4 from entry 701 (701 <- TK 705, 702 <- TK 706, 706 <- TK 710,
  707 <- TK 711, 708 <- TK 712, 709 <- TK 713, 710 <- TK 714,
  711 <- TK 715, 712 <- TK 716).
- islamweb page = TK tarjama + 42 from TK 706 onward (page 747 is the
  unnumbered cross-ref "Bishr ibn Marhum").
- TK printed pages (vol 4): 713 -> p.162, 714 -> p.163, 715 -> pp.164-165,
  716 -> p.166 (coordinator direct opens; part D estimated 163 for 713 --
  corrected here).
- Shamela Taqrib: entries 693-700 on 8609/49 (printed 123); entries
  701-712 on 8609/50 (printed 124).

TRIM 6+6 (coordinator, fame-first; no mukhtalaf/mursal dropped):
- 2178 shuyukh 10 -> 6.
- 2179 shuyukh 9 -> 6, talamid 9 -> 6.
- 2181 talamid 14 -> 6.
- 2185 shuyukh 31 -> 6, talamid 16 -> 6.
- 2186 talamid 20 -> 6.
- 2187 shuyukh 10 -> 6, talamid 18 -> 6.
- 2188 talamid 9 -> 6.

COORDINATOR CORRECTIONS:
- 2177 chain: "Abd al-Rahman" in al-Kubra 9591 is NOT named in the quoted
  text; identified as Ibn Mahdi because he is Amr ibn Ali al-Fallas's
  famous shaykh from Hammam. Kept, with an explicit alert documenting the
  inference (the middle links cannot be dropped: Hammam -> al-Nasa'i
  without them would be impossible).
- Part D printed-page correction above (713 -> p.162).
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 693, 696, 737, 49, 123),
    ("A", 1, 694, 697, 738, 49, 123),
    ("A", 2, 695, 698, 739, 49, 123),
    ("A", 3, 696, 699, 740, 49, 123),
    ("B", 0, 697, 700, 741, 49, 123),
    ("B", 1, 699, 702, 743, 49, 123),
    ("B", 2, 700, 703, 744, 49, 123),
    ("B", 3, 701, 705, 746, 50, 124),
    ("C", 0, 702, 706, 748, 50, 124),
    ("C", 1, 706, 710, 752, 50, 124),
    ("C", 2, 707, 711, 753, 50, 124),
    ("C", 3, 708, 712, 754, 50, 124),
    ("D", 0, 709, 713, 755, 50, 124),
    ("D", 1, 710, 714, 756, 50, 124),
    ("D", 2, 711, 715, 757, 50, 124),
    ("D", 3, 712, 716, 758, 50, 124),
]
COVERED = {698: 1216, 703: 94, 704: 1118, 705: 1118}

TAQRIB = {
 693: "بشر بن عائذ بالتحتانية بعدها ذال معجمة المنقري البصري صدوق من الثالثة يقال اسم جده المحتفز وربما نسب إليه وسيأتي س",
 694: "بشر بن عبد الله بن يسار السلمي الحمصي صدوق كان من حرس عمر بن عبد العزيز من الخامسة د",
 695: "بشر بن عبيس بالموحدة والمهملتين مصغر بن مرحوم بن عبد العزيز العطار البصري نزل الحجاز وقد ينسب إلى جده صدوق يخطئ من العاشرة خ",
 696: "بشر بن عمار القهستاني بضم القاف والهاء وسكون المهملة بعدها مثناة صدوق من العاشرة",
 697: "بشر بن عمارة الخثعمي المكتب الكوفي ضعيف من السابعة فق",
 699: "بشر بن قرة وقيل قرة بن بشر الكلبي الكوفي صدوق من السادسة د",
 700: "بشر بن قيس التغلبي بمثناة ومعجمة من أهل قنسرين صدوق من الثانية د",
 701: "بشر بن محمد السختياني أبو محمد المروزي صدوق رمي بالإرجاء من العاشرة مات سنة أربع وعشرين خ",
 702: "بشر بن معاذ العقدي بفتح المهملة والقاف أبو سهل البصري الضرير صدوق من العاشرة مات سنة بضع وأربعين ت س ق",
 706: "بشر بن نمير القشيري بصري متروك متهم من السابعة مات بعد الأربعين ومائة ق",
 707: "بشر بن هلال الصواف أبو محمد النميري بضم النون ثقة من العاشرة مات سنة سبع وأربعين تم",
 708: "بشر بن الوضاح البصري أبو الهيثم صدوق من العاشرة مات سنة إحدى وعشرين تم",
 709: "بشر الكندي أبو عبد الله مجهول من الثامنة د",
 710: "بشر عن أنس قيل هو ابن دينار مجهول من الخامسة ت",
 711: "بشير بن ثابت الأنصاري مولاهم بصري ثقة من السادسة وقال ابن حبان وهم من قال فيه بغير ياء د ت س",
 712: "بشير بن ثابت الأنصاري آخر مجهول من السادسة والصواب فيه حسين بن ثابت تمييز",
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
    parts[p] = json.load(open(f"{ROOT}/data/batch136_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2177 + idx, (part, pos, r["n"], 2177 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2177, 2193)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"] in ("صحابي", "من صغار الصحابة") and r["tabaqa"] == "الأولى":
        tab_ok = True
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- coordinator alert for 2177 chain identification ---
for r in merged:
    if r["n"] == 2177:
        r["alerts"].append({"name": "تعيين عبد الرحمن في السلسلة",
            "note": "عبد الرحمن في سلسلة الكبرى برقم 9591 لم يسم في النص المنقول فعين عبد الرحمن بن مهدي لأنه شيخ عمرو بن علي الفلاس المشهور عن همام، والتعيين موثق هنا لا مخفي، ولا تحذف الحلقتان الوسطيان لأن همام إلى النسائي بدونهما مستحيل زمنيا"})

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; no mukhtalaf/mursal dropped ---
DROPS = {
 2178: {"shuyukh": ["عباس بن دينار", "عبد الله بن أبي قيس",
                    "الوليد بن هشام المعيطي", "أبو عبيد المذحجي"]},
 2179: {"shuyukh": ["عبيس بن مرحوم", "نافع بن خارجة المدني",
                    "أبو المنذر الهذيل بن الحكم"],
        "talamid": ["أحمد بن محمد بن موسى ابن شبابان",
                    "أبو يونس محمد بن أحمد بن يزيد المدني",
                    "محمد بن علي بن زيد الصائغ المكي"]},
 2181: {"talamid": ["أحمد بن موسى",
                    "الحسن بن عبد الرحمن بن أبي ليلى",
                    "سعيد بن شرحبيل الكندي", "سفيان بن بشر",
                    "عثمان بن سعيد الزيات", "عون بن سلام القرشي",
                    "محمد بن عمران بن أبي ليلى",
                    "يحيى بن أبي بكير الكرماني"]},
 2185: {"shuyukh": ["إبراهيم بن عبد العزيز بن عبد الملك بن أبي محذورة الجمحي",
                    "أبو أمية إسماعيل بن يعلى الثقفي", "أيوب بن واقد",
                    "ثابت بن زهير البصري", "الحسن بن أبي عزة الدباغ",
                    "حماد بن واقد", "حماد بن يحيى الأبح",
                    "خلف بن خليفة", "زهير بن إسحاق",
                    "أبو داود سليمان بن داود الطيالسي", "عامر بن يساف",
                    "عباد بن عباد المهلبي", "عبد الله بن جعفر بن نجيح",
                    "عبد الله بن داود الخريبي", "عبد الواحد بن زياد",
                    "عمر بن علي المقدمي", "عمران بن خالد الخزاعي",
                    "فضيل بن سليمان", "أبو معاوية محمد بن خازم الضرير",
                    "محمد بن عاصم العبدي", "محمد بن أبي عدي",
                    "مرحوم بن عبد العزيز العطار", "مسلمة بن علقمة",
                    "معتمر بن سليمان", "ناصح بن العلاء البصري"],
        "talamid": ["أحمد بن الصقر بن ثوبان البصري",
                    "أبو بكر أحمد بن عمرو بن عبد الخالق البزار",
                    "حرب بن إسماعيل الكرماني",
                    "الحسين بن عبد الله بن شاكر",
                    "زكريا بن يحيى الساجي",
                    "عبد الله بن محمد بن شيرويه",
                    "أبو بكر عبد الله بن محمد بن عبيد بن أبي الدنيا",
                    "علي بن سعيد بن بشير الرازي",
                    "عمر بن محمد بن بجير البجيري",
                    "محمد بن خالد بن يزيد الراسبي"]},
 2186: {"talamid": ["أبو إسحاق إبراهيم بن محمد الفزاري",
                    "الأبيض بن الأغر بن الصياح المنقري",
                    "الحسن بن محمد الأعمش", "سهيل بن أبي صالح",
                    "شعيب بن إسحاق الدمشقي", "عبد الله بن بكر السهمي",
                    "عبيد الله بن أبي حميد", "عمر بن علي المقدمي",
                    "محمد بن حمران", "مروان بن معاوية الفزاري",
                    "أبو المهلب مطرح بن يزيد",
                    "أبو عوانة الوضاح بن عبد الله اليشكري",
                    "يحيى بن العلاء الرازي", "يزيد بن زريع"]},
 2187: {"shuyukh": ["جعفر بن سليمان الضبعي", "داود بن الزبرقان",
                    "صالح بن موسى الطلحي",
                    "عبد العزيز بن عبد الصمد العمي"],
        "talamid": ["إسحاق بن إبراهيم بن إسماعيل القاضي",
                    "إسحاق بن إبراهيم بن يونس المنجنيقي",
                    "إسحاق بن منصور الكوسج", "حرب بن إسماعيل الكرماني",
                    "العباس بن أبي طالب", "عبد الله بن أحمد بن أبي دارة",
                    "أبو بكر عبد الله بن محمد بن أبي الدنيا",
                    "عبدان الأهوازي", "أبو حاتم محمد بن إدريس الرازي",
                    "أبو بكر محمد بن إسحاق بن خزيمة",
                    "محمد بن عبد الله بن رسته الأصبهاني",
                    "محمد بن علي بن الحسن المعروف بالحكيم الترمذي"]},
 2188: {"talamid": ["عبد العزيز بن معاوية القرشي",
                    "محمد بن إبراهيم الأنماطي مربع",
                    "هلال بن بشر البصري"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch136.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch136_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch136_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 136, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch136_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch136_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch136.json + archive + dropped report")

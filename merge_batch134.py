#!/usr/bin/env python3
"""Coordinator merge for batch 134: parts A, B, C, D + Repl (Taqrib entries
648-671; narrators 2145-2160). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch134.py

COVERAGE (verified by direct reads of data/batch*.json with ibn/bn-normalized
matching, coordinator 2026-11-25):
- covered, NOT written: 648 <- 278 (al-Bara' ibn Azib), 653 <- 867 (Burd ibn
  Sinan al-Dimashqi), 658 <- 901 (Burayd ibn Abd Allah ibn Abi Burda),
  660 <- 455 (Burayda ibn al-Husayb), 663 <- 404 (Busr ibn Artat),
  666 <- 672 (Busr ibn Sa'id), 667 <- 670 (Busr ibn Ubayd Allah).
- deferred by NAME (new #20): 654 Burd ibn Sinan al-Samarqandi -- no
  independent numbered TK tarjama (istidrak footnote only).
- The parts' duplicate rewrites are DROPPED at merge: B's 2150 (entry 653),
  D's 2157 (entry 660) and D's 2160 (entry 663). Delivered batches are NOT
  modified; any material difference vs 867/455/404 is an open re-review item.
- Walk consumed: entries 648-671 (16 written + 7 covered + 1 deferred).
  Next entry: 672 (Bashshar ibn Isa).

TK NUMBERING (verified by direct opens in this run):
- offset +2 from entry 648 through 661 (entry 648 <- TK 650 ... 661 <- TK 662),
  then Burayh ibn Umar ibn Safina has independent TK tarjama 663 (islamweb
  704) although his Taqrib entry is bracketed under 661, so offset returns
  to +2 from 662: 662 <- TK 664, 663 <- TK 665, 664 <- TK 666 ... 671 <- TK 673.
- islamweb page = TK tarjama + 41 throughout.
- The +2 offset breaks at entry 654 only in the sense that 654 has NO TK
  tarjama; 655 <- TK 656 (offset +1 across that single gap).

TRIM 6+6 (coordinator, fame-first; all dropped relations are thabit):
- 2146 talamid 13 -> 6: drop al-Hajjaj ibn Nusayr, al-Husayn ibn al-Walid,
  Sa'id ibn Sulayman, Shayban ibn Farrukh, Abd al-Ghaffar ibn Dawud,
  Qurra ibn Habib, Yunus ibn Bukayr.
- 2156 shuyukh 10 -> 6: drop Abu al-Hawra' Rabi'a ibn Shayban, Adi ibn Artat,
  Umar ibn Sa'd ibn Abi Waqqas, Abu Maryam Malik ibn Rabi'a.
- 2156 talamid 24 -> 6: keep Shu'ba, Ma'mar, al-Hakam ibn Utayba,
  Abu Ishaq al-Sabi'i, Ata' ibn al-Sa'ib, Muhammad ibn Abd al-Rahman
  ibn Abi Layla; drop the other 18 (listed in the dropped report).
- 2157 shuyukh 10 -> 6: drop Abd Allah ibn Khalifa, Matar al-Warraq,
  Yazid ibn Humayd al-Dab'i, Abu Jamra al-Dab'i.
- 2157 talamid 10 -> 6: drop Ja'far ibn Sulayman al-Dab'i,
  Sahl ibn Hashim ibn Bilal, Safwan ibn Isa, Mu'adh ibn Mu'adh.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("Repl", 0, 664, 666, 707, 47, 121),
    ("A", 0, 649, 651, 692, 47, 121),
    ("A", 1, 650, 652, 693, 47, 121),
    ("A", 2, 651, 653, 694, 47, 121),
    ("B", 0, 652, 654, 695, 47, 121),
    ("Repl", 1, 668, 670, 711, 48, 122),
    ("Repl", 2, 665, 667, 708, 48, 122),
    ("B", 2, 655, 656, 697, 47, 121),
    ("C", 0, 656, 657, 698, 47, 121),
    ("C", 1, 657, 658, 699, 47, 121),
    ("Repl", 3, 669, 671, 712, 48, 122),
    ("C", 2, 659, 660, 701, 47, 121),
    ("Repl", 4, 670, 672, 713, 48, 122),
    ("D", 1, 661, 662, 703, 47, 121),
    ("D", 2, 662, 664, 705, 47, 121),
    ("Repl", 5, 671, 673, 714, 48, 122),
]
COVERED = {648: 278, 653: 867, 658: 901, 660: 455, 663: 404, 666: 672, 667: 670}
DEFERRED_NAMES = ["برد بن سنان السمرقندي"]

TAQRIB = {
 649: "البراء ابن عبد الله ابن يزيد الغنوي البصري وربما نسب الي جده وقيل هما اثنان ضعيف من السابعة بخ",
 650: "البراء ابن ناجية الكاهلي ويقال المحاربي الكوفي ثقة من الثالثة د",
 651: "البراء السليطي بفتح المهملة مقبول من الثالثة ق",
 652: "برد بضم اوله وسكون الراء ابن ابي زياد الهاشمي ]مولاهم[ اخو يزيد ثقة من الخامسة س",
 655: "بركة المجاشعي ابو الوليد البصري ثقة من الرابعة د ق",
 656: "برمة بضم اوله وسكون الراء الاسدي اسم ابيه ليث مقبول من السادسة بخ",
 657: "بريد تصغير برد ابن اصرم وذكره ابن حبان بالتحتانية المفتوحة والزاي وقيل بالمثناة الفوقانية بدل التحتانية والاول الصواب مجهول من الثالثة عس",
 659: "بريد ابن ابي مريم مالك ابن ربيعة السلولي بفتح المهملة البصري ثقة من الرابعة مات سنة اربع واربعين بخ 4",
 661: "بريدة ابن سفيان الاسلمي المدني ليس بالقوي وفيه رفض من السادسة س",
 662: "بسام ابن عبد الله الصيرفي الكوفي ابو الحسن صدوق من الخامسة س",
 664: "بسر ابن ابي بسر المازني والد عبد الله صحابي له ذكر في مسلم بلا رواية س الحديث",
 665: "بسر ابن جحاش بفتح الجيم بعدها مهملة ثقيلة واخره معجمة ويقال فيه بشر بكسراوله والمعجمة صحابي نزل الشام ق",
 668: "بسر ابن محجن الديلي وقيل بكسر اوله والمعجمة صدوق من الرابعة س",
 669: "بسطام ابن حريث الاصفر ابو يحيي البصري ثقة من السابعة د",
 670: "بسطام ابن مسلم ابن نمير العوذي بفتح المهملة وسكون الواو بصري ثقة من السابعة بخ س ق",
 671: "بشار ابن ابي سيف الجرمي بفتح الجيم الشامي نزل البصرة مقبول من السادسة س",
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
for p in ("A", "B", "C", "D", "Repl"):
    parts[p] = json.load(open(f"{ROOT}/data/batch134_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2145 + idx, (part, pos, r["n"], 2145 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2145, 2161)), [r["n"] for r in merged]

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

# --- coordinator trim 6+6, fame-first; all dropped are thabit ---
DROPS = {
 2146: {"talamid": ["الحجاج بن نصير", "الحسين بن الوليد النيسابوري",
                    "سعيد بن سليمان الواسطي", "شيبان بن فروخ",
                    "عبد الغفار بن داود الحراني", "قرة بن حبيب",
                    "يونس بن بكير الشيباني"]},
 2156: {"shuyukh": ["أبو الحوراء ربيعة بن شيبان", "عدي بن أرطاة",
                    "عمر بن سعد بن أبي وقاص", "أبو مريم مالك بن ربيعة"],
        "talamid": ["أوس بن عبيد الله السلولي", "جامع بن مطر الحبطي",
                    "حبان بن يسار", "حرب بن سريج", "الحسن بن عبيد الله النخعي",
                    "الحسن بن عمارة", "خلف بن حوشب", "الخليل بن مرة",
                    "رقبة بن مصقلة", "سلم بن زرير", "عبد الرحمن بن هرمز",
                    "أبو مريم عبد الغفار بن القاسم", "العلاء بن صالح",
                    "غيلان بن جامع المحاربي", "محمد بن عتاب بن ورقاء التميمي",
                    "محمد بن أبي النوار", "يحيى بن يزيد بن أبي مريم",
                    "يونس بن أبي إسحاق السبيعي"]},
 2157: {"shuyukh": ["عبد الله بن خليفة", "مطر الوراق",
                    "يزيد بن حميد الضبعي", "أبو جمرة الضبعي"],
        "talamid": ["جعفر بن سليمان الضبعي", "سهل بن هاشم بن بلال",
                    "صفوان بن عيسى", "معاذ بن معاذ"]},
}
dropped_report = {}
for r in merged:
    n = r["n"]
    if n not in DROPS:
        continue
    for lst, names in DROPS[n].items():
        before = len(r[lst])
        r[lst] = [e for e in r[lst] if e["name"] not in names]
        assert len(r[lst]) == before - len(names), (n, lst, before, len(r[lst]))
        assert len(r[lst]) <= 6, (n, lst, len(r[lst]))
        dropped_report.setdefault(str(n), {})[lst] = names
        print(f"TRIMMED {n} {lst}: {before} -> {len(r[lst])}, dropped {len(names)}")
    # fix the "complete lists" alert wording is kept per precedent (it
    # describes the full lists in the archive); add trim alerts.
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
json.dump(trimmed, open(f"{ROOT}/data/batch134.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch134_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch134_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 134, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch134_full.json (md5: %s)؛ وفيات المسقطين غير مذكورة في الأرشيف لأن كاتبي الأجزاء لم يسجلوها، وتُستعاد من صفحات تهذيب الكمال المباشرة المذكورة في سجل التدقيق." % h1},
          open(f"{ROOT}/data/batch134_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch134.json + archive + dropped report")

#!/usr/bin/env python3
"""Coordinator merge for batch 137: parts A, B, C, D (Taqrib entries
713-729; narrators 2193-2208). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch137.py

COVERAGE (coordinator 2026-11-25, direct reads of data/batch*.json with
ibn/bn-normalized matching + human verification in the parts):
- covered, NOT written: 726 Bashir ibn Nuhayk <- 639 (batch40).
- deferred by NAME: none new. 727 Bashir al-Harithi and 728 Bashir an
  Ibn al-Zubayr HAVE independent numbered TK tarjamas (731, 732),
  verified by direct open (part D) -- written as 2206/2207.
- Walk consumed: entries 713-729 (16 written + 1 covered + 0 deferred +
  0 skipped). Next entry: 730 Bashir ibn Yasar -- ALREADY covered <- 669
  (batch41, verified by the coordinator); batch 138 resumes at entry 731
  (Basra ibn Aktham).

TK NUMBERING (verified by direct opens in this run):
- offset +4 throughout (713 <- TK 717 ... 729 <- TK 733); no break.
- islamweb page = TK tarjama + 43 in this range (page 759 is the
  unnumbered cross-ref "Bashir ibn al-Khisasiyya"; page 773 is TK 730
  Bashir ibn Yasar, covered).
- TK printed pages (vol 4): 717 -> p.166, 718 -> p.167, 719 -> pp.168-169,
  720 -> p.169, 721 -> pp.170-171, 722 -> pp.171-172, 723 -> p.172,
  724 -> pp.172-173, 725 -> pp.174-175, 726 -> pp.175-176,
  727 -> pp.177-178, 728 -> p.178, 729 -> pp.179-181, 731 -> p.183,
  732 -> p.183, 733 -> pp.184-187.
- Shamela Taqrib: entry 713 on 8609/50 (printed 124); entries 714-728 on
  8609/51 (printed 125); entry 729 on 8609/52 (printed 126).

TRIM 6+6 (coordinator, fame-first; no mukhtalaf/mursal dropped):
- 2195 shuyukh 7 -> 6, talamid 14 -> 6.
- 2197 shuyukh 8 -> 6, talamid 14 -> 6.
- 2202 talamid 7 -> 6.
- 2203 talamid 14 -> 6.
- 2205 shuyukh 11 -> 6, talamid 17 -> 6.
- 2208 talamid 7 -> 6.

COORDINATOR CORRECTIONS:
- None to narrator data. Part C's correction (2203 talmid "Abd Allah ibn
  Numayr" not "ibn Umayr" per Muslim 1695 and Ibn Hajar's summary) and
  part A's Siyar Abu al-Hakam / Abu Hamza note are already documented in
  the part audits and alerts.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 713, 717, 760, 50, 124),
    ("A", 1, 714, 718, 761, 51, 125),
    ("A", 2, 715, 719, 762, 51, 125),
    ("A", 3, 716, 720, 763, 51, 125),
    ("B", 0, 717, 721, 764, 51, 125),
    ("B", 1, 718, 722, 765, 51, 125),
    ("B", 2, 719, 723, 766, 51, 125),
    ("B", 3, 720, 724, 767, 51, 125),
    ("C", 0, 721, 725, 768, 51, 125),
    ("C", 1, 722, 726, 769, 51, 125),
    ("C", 2, 723, 727, 770, 51, 125),
    ("C", 3, 724, 728, 771, 51, 125),
    ("D", 0, 725, 729, 772, 51, 125),
    ("D", 1, 727, 731, 774, 51, 125),
    ("D", 2, 728, 732, 775, 51, 125),
    ("D", 3, 729, 733, 776, 52, 126),
]
COVERED = {726: 639}

TAQRIB = {
 713: "بشير بن ربيعة البجلي بالموحدة والجيم كوفي وقيل فيه محمد بن ربيعة مقبول من السادسة عس",
 714: "بشير بن سعد بن ثعلبة بن الجلاس بضم الجيم وتخفيف اللام الأنصاري الخزرجي صحابي جليل بدري استشهد بعين التمر سنة اثنتي عشرة س",
 715: "بشير بن سلمان الكندي الأسلمي أبو إسماعيل الكوفي والد الحكم ثقة يغرب من السادسة بخ م 4",
 716: "بشير بن سلام أو سلمان ويقال بشر الأنصاري المدني والد الحسين مولى صفية صدوق من الثالثة س",
 717: "بشير بن عقبة الناجي السامي بالمهملة ويقال فيه الأزدي أبو عقيل بفتح العين الدورقي البصري ثقة من السابعة خ م مد تم",
 718: "بشير بن أبي عمرو الخولاني أو الفتح المصري ثقة من السابعة عخ",
 719: "بشير بن المحرر بالمهملات حجازي مقبول من السابعة د",
 720: "بشير بن أبي مسعود عقبة بن عمرو الأنصاري المدني له رؤية وقال العجلي تابعي ثقة خ م د س ق",
 721: "بشير بن مسلم الكندي أبو عبد الله الكوفي مجهول من الثالثة د",
 722: "بشير بن معبد وقيل ابن زيد بن معبد السدوسي المعروف بابن الخصاصية بمعجمة مفتوحة صحابي جليل كان اسمه في الجاهلية زحما فسماه النبي بشيرا بخ د س ق",
 723: "بشير بن المهاجر الكوفي الغنوي بالمعجمة والنون صدوق لين الحديث رمي بالإرجاء من الخامسة م4",
 724: "بشير بن ميمون الشقري بفتح المعجمة والقاف بصري صدوق من الرابعة د",
 725: "بشير بن ميمون أبو صيفي الواسطي أصله خراساني ثم سكن مكة متروك متهم من الثامنة مات سنة بضع وثمانين ق",
 727: "بشير الحارثي والد عصام صحابي كان اسمه أكبر فغيره النبي",
 728: "بشير عن ابن الزبير مجهول من الرابعة",
 729: "بشير بن كعب بن أبي الحميري العدوي أبو أيوب البصري ثقة مخضرم من الثانية خ 4",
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
    parts[p] = json.load(open(f"{ROOT}/data/batch137_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2193 + idx, (part, pos, r["n"], 2193 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2193, 2209)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
SAHABA_RANKS = ("صحابي", "صحابي جليل", "من صغار الصحابة", "له رؤية")
for r in merged:
    t = TAQRIB[r["_entry"]]
    assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    if not tab_ok and r["rank"] in SAHABA_RANKS and r["tabaqa"] in (
            "الأولى", "الطبقة الأولى ـ الصحابة", "الطبقة الأولى ـ التابعون"):
        tab_ok = True
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; no mukhtalaf/mursal dropped ---
DROPS = {
 2195: {"shuyukh": ["يحيى بن عبد الرحمن أبو بسطام"],
        "talamid": ["الحكم بن بشير", "خلف بن تميم",
                    "عمرو بن محمد العنقزي",
                    "أبو أحمد محمد بن عبد الله بن الزبير الزبيري",
                    "محمد بن فضيل بن غزوان", "محمد بن يوسف الفريابي",
                    "مخلد بن يزيد الحراني", "مروان بن معاوية الفزاري"]},
 2197: {"shuyukh": ["النضر بن شيبان", "أبو نضرة العبدي"],
        "talamid": ["بشر بن الوضاح", "عبد الملك بن قريب الأصمعي",
                    "عثمان بن عمر بن فارس", "عمرو بن عثمان الإيادي",
                    "أبو نعيم الفضل بن دكين", "مسلم بن إبراهيم",
                    "أبو الوليد هشام بن عبد الملك الطيالسي",
                    "يعقوب بن إسحاق الحضرمي"]},
 2202: {"talamid": ["زياد مولى لقيط"]},
 2203: {"talamid": ["جعفر بن عون", "حاتم بن إسماعيل", "خلاد بن يحيى",
                    "عبد الله بن أبان العجلي",
                    "عبد العزيز بن أبان القرشي",
                    "القاسم بن مالك المزني",
                    "أبو أحمد محمد بن عبد الله بن الزبير الزبيري",
                    "محمد بن فضيل"]},
 2205: {"shuyukh": ["أشعث بن سوار الكوفي",
                    "عبد الله بن حسن بن حسن بن علي بن أبي طالب",
                    "عبد الله بن يوسف صاحب نافع", "عبيد بن همام",
                    "منذر الثوري"],
        "talamid": ["أحمد بن عاصم العباداني",
                    "إسحاق بن كعب البغدادي",
                    "الحسن بن علي بن راشد الواسطي",
                    "حمدون بن سعد المؤذن", "خلاد بن أسلم",
                    "صالح بن عبد الله الترمذي",
                    "عبد الحميد بن صبيح العنزي",
                    "علي بن هاشم بن مرزوق الرازي",
                    "عمار بن خالد الواسطي",
                    "غسان بن الفضل السجستاني",
                    "محمد بن إبراهيم بن عدي الأنباري"]},
 2208: {"talamid": ["بشير بن حلبس"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch137.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch137_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch137_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 137, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch137_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch137_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch137.json + archive + dropped report")

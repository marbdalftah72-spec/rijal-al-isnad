#!/usr/bin/env python3
"""Coordinator merge for batch 139: parts A, B, C, D + substitute E
(Taqrib entries 752-769; narrators 2225-2240). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch139.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json with
ibn/bn-normalized matching + human verification in the parts):
- covered, NOT written: 760 Bukayr ibn Abd Allah ibn al-Ashajj <- 242 (batch16).
- entry 751 Bakr ibn Mudar <- 1084 (covered, verified in batch 138).
- deferred by NAME (new, 21st): 767 Bukayr ibn Missmar al-akhar (yurwi an
  al-Zuhri, daif min al-sabia) -- NO independent numbered TK tarjama: the
  directly opened sequence runs 770, 771, 772, then the unnumbered cross-ref
  "Bukayr ibn Musa", then 773; a full-print search for "Bukayr ibn Missmar"
  finds him only in the editor's hashiya on 771 (Ibn Hibban: "laysa hadha
  bi-Bukayr ibn Missmar alladhi yurwi an al-Zuhri, dhaka daif").
  Substituted by entry 769 Bukayr ibn Wahb al-Jazari (TK 773), written by
  the coordinator as part E from the direct islamweb page 1001/817.
- deferred list: 20 numbers + 21 names.
- Walk consumed: entries 752-769 (16 written + 1 covered + 1 deferred +
  0 skipped). Next entry: 770 Banna al-Juhani (sahabi, Taqrib 770).

TK NUMBERING (verified by direct opens in this run):
- offset +5 from entry 749 through entry 768 (752 <- 757 ... 768 <- 772);
  then a BREAK to +4 from entry 769 (769 <- 773), because entry 767 has
  no TK tarjama at all.
- islamweb page = TK tarjama + 43 through 772 (770 -> 813, 771 -> 814,
  772 -> 815, all opened directly and matched); then a BREAK to +44 for
  773 -> 817, because viewer page 816 carries the tail of 772 plus the
  unnumbered cross-ref "Bukayr ibn Musa" (printed p. 255). Verified by
  the coordinator: 815 title = Bukayr ibn Maruf (772, printed 253-254,
  full text read); 816 title = Bukayr ibn Maruf, tail + cross-ref;
  817 title = Bukayr ibn Wahb al-Jazari (773, printed 255, full text
  read: "773 - (s): Bukayr ibn Wahb al-Jazari, an Anas ibn Malik...").
- TK printed pages (vol 4): 757 -> pp.230-231, 758 -> pp.231-232,
  759 -> pp.232-234, 760 -> pp.235-236, 761 -> pp.237-238, 762 -> p.239,
  763 -> p.239, 764 -> pp.240-241, 766 -> p.247, 767 -> p.248,
  768 -> pp.249-250, 769 -> pp.250-251,
- Shamela Taqrib: entries 752-759 on 8609/53 (printed 127); entries
  760-774 on 8609/54 (printed 128). Entry 769 verified by the
  coordinator on 8609/54: "769- Bukayr ibn Wahb al-Jazari maqbul min
  al-khamisa s".

TRIM 6+6 (coordinator, fame-first; chain-consistent):
- 2225 shuyukh 15 -> 6, talamid 13 -> 6; 2226 talamid 8 -> 6;
  2227 talamid 12 -> 6; 2228 shuyukh 8 -> 6, talamid 13 -> 6;
  2229 talamid 11 -> 6; 2232 shuyukh 7 -> 6 (KEEPS the mukhtalaf
  Abd al-Rahman ibn al-Aswad -- never drop mukhtalaf/mursal);
  2236 talamid 9 -> 6; 2238 talamid 9 -> 6; 2240 shuyukh 8 -> 6,
  talamid 13 -> 6. Chain-consistency: 2226 keeps Muhammad ibn al-Muammal
  (his hadith chain passes through him); 2232 keeps Abu Zura ibn Amr
  ibn Jarir (chain); 2236 keeps Abu Farwa Yazid ibn Sinan (chain);
  2238 keeps Abu Bakr Abd al-Kabir (chain); 2240 keeps Muqatil ibn
  Hayyan and al-Walid ibn Muslim (chain). Total dropped 54.

COORDINATOR CORRECTIONS:
- 2239 written by the coordinator (part E) as the substitute for the
  deferred 767, from islamweb 1001/817 + Shamela 8609/54, with the
  critics' statements from Tahdhib al-Tahdhib 1/496 and Mughaltay's ikmal.
- Part C's note that "tarjama 770 is a tamyiz with no independent
  tarjama" is superseded by part D's direct opening: 770 IS an
  independent numbered tamyiz tarjama, written as 2237.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 752, 757, 800, 53, 127),
    ("A", 1, 753, 758, 801, 53, 127),
    ("A", 2, 754, 759, 802, 53, 127),
    ("A", 3, 755, 760, 803, 53, 127),
    ("B", 0, 756, 761, 804, 53, 127),
    ("B", 1, 757, 762, 805, 53, 127),
    ("B", 2, 758, 763, 806, 53, 127),
    ("B", 3, 759, 764, 807, 53, 127),
    ("C", 0, 761, 766, 809, 54, 128),
    ("C", 1, 762, 767, 810, 54, 128),
    ("C", 2, 763, 768, 811, 54, 128),
    ("C", 3, 764, 769, 812, 54, 128),
    ("D", 0, 765, 770, 813, 54, 128),
    ("D", 1, 766, 771, 814, 54, 128),
    ("E", 0, 769, 773, 817, 54, 128),
    ("D", 2, 768, 772, 815, 54, 128),
]
COVERED = {760: 242}
DEFERRED_NEW = {767: "بكير بن مسمار آخر يروي عن الزهري"}

TAQRIB = {
 752: "بكر ابن وائل ابن داود التيمي الكوفي صدوق من الثامنة مات قديما فروى أبوه عنه م 4",
 753: "بكر ابن يحيى ابن زبان بزاي مفتوحة وموحدة ثقيلة عبدي ويقال عنزي بنون وزاى ويقال عمري بصري يكنى أبا علي مقبول من التاسعة ق",
 754: "بكر ابن يونس ابن بكير الشيباني الكوفي ضعيف من التاسعة ت ق",
 755: "بكير ابن الأخنس ويقال ابن فيروز السدوسي ويقال الليثي كوفي ثقة من الرابعة ر م د س ق",
 756: "بكير ابن أبي السميط بفتح المهملة ويقال بالضم المسمعي بكسر الميم وسكون المهملة وفتح الميم المكفوف بصري صدوق من السابعة س",
 757: "بكير ابن شهاب الكوفي مقبول من السادسة ت س",
 758: "بكير ابن شهاب الدامغاني منكر الحديث من الثامنة تمييز",
 759: "بكير ابن عامر البجلي أبو إسماعيل الكوفي ضعيف من السادسة د",
 761: "بكير ابن عبد الله أو ابن أبي عبد الله الطائي الكوفي الطويل المعروف بالضخم مقبول رمي بالرفض من السادسة م ق",
 762: "بكير ابن عتيق بضم أوله عامري وقيل محاربي كوفي صدوق من السادسة عخ",
 763: "بكير ابن عطاء الليثي الكوفي ثقة من الرابعة 4",
 764: "بكير ابن فيروز الرهاوي مقبول من الثالثة ت",
 765: "بكير ابن فيروز آخر لكن من السادسة وعند البخاري أنه بكير ابن الأخنس الذي تقدم تمييز",
 766: "بكير ابن مسمار الزهري المدني أبو محمد أخو مهاجر صدوق من الرابعة مات سنة ثلاث وخمسين متس",
 768: "بكير ابن معروف الأسدي أبو معاذ أو أبو الحسن الدامغاني قاضي نيسابور ثم نزيل دمشق صدوق فيه لين من السابعة مات سنة ثلاث وستين مد",
 769: "بكير ابن وهب الجزري مقبول من الخامسة س",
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
for p in ("A", "B", "C", "D", "E"):
    parts[p] = json.load(open(f"{ROOT}/data/batch139_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2225 + idx, (part, pos, r["n"], 2225 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2225, 2241)), [r["n"] for r in merged]

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    rk = norm(r["rank"])
    rank_ok = rk in norm(t)
    if not rank_ok and r["n"] == 2237 and r["rank"] == "مجهول":
        # no rank word in Taqrib 765; "majhul" is Ibn Hajar's sense in
        # Tahdhib al-Tahdhib 1/494 ("lam yuaraf al-shaykh bi-halihi")
        rank_ok = True
    assert rank_ok, (r["n"], r["rank"], t)
    tab_ok = norm(r["tabaqa"]) in norm(t)
    assert tab_ok, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- full archive (before trim) ---
full = copy.deepcopy(merged)

# --- coordinator trim 6+6, fame-first; NEVER drop mukhtalaf/mursal ---
KEEPS = {
 2225: {"shuyukh": ["محمد بن مسلم بن شهاب الزهري", "نافع مولى ابن عمر",
                    "سعيد بن أبي عروبة", "محمد بن عجلان",
                    "موسى بن عقبة", "عبد الله بن دينار"],
        "talamid": ["شعبة بن الحجاج", "سفيان بن عيينة",
                    "هشام بن عروة", "همام بن يحيى",
                    "قيس بن الربيع", "وائل بن داود"]},
 2226: {"talamid": ["رجاء بن محمد السقطي",
                    "أبو قلابة عبد الملك بن محمد الرقاشي",
                    "أبو أمية محمد بن إبراهيم الطرسوسي",
                    "محمد بن عبد الرحمن العنبري",
                    "محمد بن المؤمل بن الصباح القيسي",
                    "أبو يوسف يعقوب بن إسحاق الفلوسي البصري"]},
 2227: {"talamid": ["أبو كريب محمد بن العلاء",
                    "محمد بن عبد الله بن نمير",
                    "حجاج بن الشاعر",
                    "أبو عمرو أحمد بن حازم بن أبي غرزة الغفاري",
                    "عبيد بن يعيش",
                    "إسحاق بن موسى الأنصاري"]},
 2228: {"shuyukh": ["أنس بن مالك", "عبد الله بن عباس",
                    "عبد الله بن عمر بن الخطاب", "عطاء بن أبي رباح",
                    "مجاهد بن جبر", "حنش بن المعتمر"],
        "talamid": ["سليمان الأعمش", "مسعر بن كدام",
                    "أبو عوانة الوضاح بن عبد الله",
                    "حمزة بن حبيب الزيات", "زيد بن أبي أنيسة",
                    "أشعث بن سوار"]},
 2229: {"talamid": ["بهز بن أسد", "عفان بن مسلم الصفار",
                    "مسلم بن إبراهيم", "موسى بن إسماعيل التبوذكي",
                    "حبان بن هلال", "معاذ بن هشام"]},
 2232: {"shuyukh": ["إبراهيم النخعي", "عامر الشعبي",
                    "عبد الرحمن بن الأسود",
                    "عبد الرحمن بن أبي نعم البجلي",
                    "قيس بن أبي حازم", "أبو زرعة بن عمرو بن جرير"]},
 2236: {"talamid": ["نافع مولى ابن عمر",
                    "أبو عبيدة بن عبد الله بن مسعود",
                    "زيد بن أبي أنيسة", "برد بن سنان",
                    "أبو فروة يزيد بن سنان الرهاوي",
                    "يحيى بن أبي أنيسة"]},
 2238: {"talamid": ["حاتم بن إسماعيل",
                    "محمد بن عمر الواقدي",
                    "أبو ضمرة أنس بن عياض",
                    "عبد السلام بن حفص المدني",
                    "أبو بكر عبد الكبير بن عبد المجيد الحنفي",
                    "علي بن ثابت الجزري"]},
 2240: {"shuyukh": ["مالك بن مغول",
                    "أبو الزبير محمد بن مسلم المكي",
                    "مقاتل بن حيان", "أبو حنيفة النعمان بن ثابت",
                    "يحيى بن سعيد الأنصاري",
                    "أبو أمية عبد الكريم بن أبي المخارق البصري"],
        "talamid": ["رواد بن الجراح العسقلاني",
                    "سلم بن سالم البلخي",
                    "مروان بن محمد الطاطري",
                    "الوليد بن مسلم",
                    "عبد الله بن عثمان عبدان المروزي",
                    "حفص بن عبد الله السلمي"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch139.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch139_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch139_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 139, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch139_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch139_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch139.json + archive + dropped report")

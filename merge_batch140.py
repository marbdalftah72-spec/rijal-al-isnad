#!/usr/bin/env python3
"""Coordinator merge for batch 140: parts A, B, C, D + coordinator part E
(Taqrib entries 770-793; narrators 2241-2256). Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch140.py

COVERAGE (coordinator 2026-11-26, direct reads of data/batch*.json with
ibn/bn-normalized matching + human verification in the parts):
- covered, NOT written: 771 Bahz ibn Asad <- 198; 772 Bahz ibn Hakim <- 902;
  778 Bilal ibn Abi al-Darda <- 595 (batch 37; lists match al-Mizzi 781
  exactly: 3 shuyukh + 10 talamid); 779 Bilal ibn Rabah <- 294;
  780 Bilal ibn Sa'd <- 706; 789 Bayan ibn Bishr al-Ahmasi <- 842;
  794 Tubay' ibn Amir <- 628.
- deferred by NAME (new, 22nd): 770 Banna al-Juhani (sahabi, Tirmidhi
  ta'liq only) -- NO independent numbered TK tarjama: directly opened
  sequence runs 773 Bukayr ibn Wahb then 774 Bahz ibn Asad, no room for
  Banna between them.
- deferred by NAME (new, 23rd): 790 Bayan ibn Bishr al-Mu'allim al-Ta'i
  (majhul, tamyiz) -- NO independent numbered TK tarjama: islamweb 836
  is 792 al-Ahmasi then 837 is 793 Bayan ibn Amr directly, no tarjama
  between; Mughaltay's Ikmal 829 lists him as a mustadrak.
- deferred list: 20 numbers + 23 names.
- Walk consumed: entries 770-793 (16 written + 7 covered + 2 deferred +
  0 skipped). Next entry: 795 Tubay' ibn Amir al-Kula'i (tamyiz).
  NOTE: entry 794 Tubay' ibn Amir al-Himyari is covered <- 628.

TK NUMBERING (verified by direct opens in this run):
- offset +3 from entry 771 (771 <- 774) through entry 789 (789 <- 792);
  the break from +4 (769 <- 773) happens at 770, which has no TK tarjama.
- offset breaks to +2 from entry 791 (791 <- 793) because 790 has no
  TK tarjama. islamweb page = TK tarjama + 44 throughout (818/819 for
  774/775 opened by part A; 829-832 for 785-788 per part C; 833-837 for
  789-793 per part D; 837 is Bayan ibn Amr, printed p. 306).
- COORDINATOR CORRECTION of part B: B read the garbled archive.org OCR
  numbers and recorded TK 780/781/785 + islamweb 824/825/829 (offset +4).
  WRONG by +1: batch 37's audit records Bilal ibn Abi al-Darda (778) as
  TK 781 with Bilal ibn Rabah (779) as 782 immediately after; and parts
  A/C/D independently opened islamweb pages consistent with +3. Correct:
  2245 (776) TK 779 / islamweb 823; 2246 (777) TK 780 / islamweb 824;
  2247 (781) TK 784 / islamweb 828. B's narrator DATA (lists) is right --
  it read the correct tarjama texts, only the recorded numbers were +1.
  The three "tarqim" alert notes in part B are fixed here.
- Also normalized 2246's death to the Sahaba convention "60 هـ" (was
  "مات سنة 60 هـ"; cf. 294 "20 هـ", 426 "34 هـ").
- Cross-check for batch 141: Talid ibn Sulayman (797) is TK 798 on
  islamweb 842 (798+44), so a further break to +1 must occur between
  793 and 797 -- presumably entry 795 (Tubay' al-Kula'i, tamyiz) has no
  TK tarjama; to be verified in batch 141.

TRIM 6+6 (coordinator, fame-first; chain-consistent; NEVER drop
mukhtalaf/mursal):
- 2241 talamid 12 -> 6 (keeps: Ishaq ibn Mansur al-Kawsaj [chain],
  Abu Khaythama Zuhayr ibn Harb, Muhammad ibn Bashshar Bundar,
  Abu Musa Muhammad ibn al-Muthanna, Abu Qilaba Abd al-Malik ibn
  Muhammad al-Raqqashi, Amr ibn Ali).
- 2245 talamid 13 -> 6 (keeps: Thabit al-Bunani, Qatada ibn Di'ama
  [chain], Sahl ibn Atiyya [mukhtalaf -- never dropped], Ali ibn Zayd
  ibn Jad'an, Mu'awiya ibn Abd al-Karim al-Dall, Uqba ibn Abi Thabit).
  Total dropped 13.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 773, 776, 820, 54, 128),
    ("A", 1, 774, 777, 821, 54, 128),
    ("A", 2, 775, 778, 822, 55, 129),
    ("E", 0, 791, 793, 837, 55, 129),
    ("B", 0, 776, 779, 823, 55, 129),
    ("B", 1, 777, 780, 824, 55, 129),
    ("B", 2, 781, 784, 828, 55, 129),
    ("E", 1, 792, 794, 838, 55, 129),
    ("C", 0, 782, 785, 829, 55, 129),
    ("C", 1, 783, 786, 830, 55, 129),
    ("C", 2, 784, 787, 831, 55, 129),
    ("C", 3, 785, 788, 832, 55, 129),
    ("D", 0, 786, 789, 833, 55, 129),
    ("D", 1, 787, 790, 834, 55, 129),
    ("D", 2, 788, 791, 835, 55, 129),
    ("E", 2, 793, 795, 839, 55, 129),
]
COVERED = {771: 198, 772: 902, 778: 595, 779: 294, 780: 706, 789: 842, 794: 628}
DEFERRED_NEW = {770: "بنة الجهني", 790: "بيان بن بشر المعلم الطائي"}

TAQRIB = {
 773: "بهلول ابن مورق بضم الميم وفتح الواو وكسر الراء الثقيلة أبو غسان المصري البصري أصله شامي صدوق من الثامنة ق",
 774: "بور بضم أوله ابن أصرم أبو بكر المروزي مشهور بكنيته مقبول من العاشرة مات سنة ثلاث وقيل ست وعشرين خ",
 775: "بلاد بكسر أوله وضبط ابن نقطة آخره بالزاي المعجمة وهو كوفي مقبول من الثالثة",
 776: "بلال ابن أبي بردة ابن أبي موسى الأشعري قاضي البصرة مقبول مقل من الخامسة مات سنة نيف وعشرين خت ت",
 777: "بلال ابن الحارث المزني أبو عبد الرحمن المدني صحابي مات سنة ستين وله ثمانون سنة 4",
 781: "بلال ابن عبد الله ابن عمر ابن الخطاب القرشي العدوي ثقة من الثالثة م",
 782: "بلال ابن كعب العكي مقبول من السابعة بخ",
 783: "بلال ابن مرداس ويقال ابن أبي موسى الفزاري المصيصي مقبول من السابعة د ت ق",
 784: "بلال ابن المنذر الحنفي الكوفي مجهول من الثالثة ر",
 785: "بلال ابن يحيى ابن طلحة ابن عبيد الله التيمي المدني لين من السابعة ت",
 786: "بلال ابن يحيى العبسي الكوفي صدوق من الثالثة بخ 4",
 787: "بلال ابن يسار ابن زيد القرشي مولاهم بصري مقبول من السابعة د ت",
 788: "بلال غير منسوب عن زيد ابن وهب مجهول من السادسة س",
 791: "بيان ابن عمرو البخاري أبو محمد العابد صدوق جليل من الحادية عشرة مات سنة اثنتين وعشرين خ",
 792: "بيهس بفتح أوله ثم تحتانية ساكنة وفتح الهاء بعدها مهملة ابن فهدان الأزدي الهنائي بضم الهاء بعدها نون ثم مدة ثقة من السادسة س",
 793: "تبيع بمثناة ثم موحدة مصغر ابن سليمان أبو العدبس بفتح العين والدال المهملتين وتثقيل الموحدة بعدها مهملة وهو بكنيته أشهر مجهول من السادسة د ق",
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
    parts[p] = json.load(open(f"{ROOT}/data/batch140_part{p}.json"))

# --- coordinator corrections to part B's recorded TK numbers (+1 error) ---
B_FIX = {
 2245: ("780", "779", "824", "823"),
 2246: ("781", "780", "825", "824"),
 2247: ("785", "784", "829", "828"),
}
for r in parts["B"]:
    n = r["n"]
    if n in B_FIX:
        old_tk, new_tk, old_pg, new_pg = B_FIX[n]
        for a in r["alerts"]:
            if a["name"] == "ترقيم تراجم المزي والتقريب":
                assert old_tk in a["note"] and old_pg in a["note"], (n, a["note"])
                a["note"] = (a["note"].replace("تهذيب الكمال " + old_tk, "تهذيب الكمال " + new_tk)
                             .replace("زائد أربعة", "زائد ثلاثة")
                             .replace("إسلام ويب " + old_pg, "إسلام ويب " + new_pg))
                print(f"FIXED B {n}: TK {old_tk}->{new_tk}, islamweb {old_pg}->{new_pg}")
        if n == 2246 and r.get("death") == "مات سنة 60 هـ":
            r["death"] = "60 هـ"
            print("FIXED B 2246: death normalized to Sahaba convention '60 هـ'")

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2241 + idx, (part, pos, r["n"], 2241 + idx)
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])
assert [r["n"] for r in merged] == list(range(2241, 2257)), [r["n"] for r in merged]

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
 2241: {"talamid": ["إسحاق بن منصور الكوسج",
                    "أبو خيثمة زهير بن حرب",
                    "محمد بن بشار بندار",
                    "أبو موسى محمد بن المثنى",
                    "أبو قلابة عبد الملك بن محمد الرقاشي",
                    "عمرو بن علي"]},
 2245: {"talamid": ["ثابت البناني",
                    "قتادة بن دعامة",
                    "سهل بن عطية",
                    "علي بن زيد بن جدعان",
                    "معاوية بن عبد الكريم الضال",
                    "عقبة بن أبي ثبيت"]},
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
json.dump(trimmed, open(f"{ROOT}/data/batch140.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch140_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch140_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 140, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch140_full.json (md5: %s)." % h1},
          open(f"{ROOT}/data/batch140_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in full_out)
tot_trim = sum(len(x.get("shuyukh", [])) + len(x.get("talamid", [])) for x in trimmed)
tot_alerts = sum(len(x.get("alerts", [])) for x in trimmed)
st = {}
for x in trimmed:
    for lst in ("shuyukh", "talamid"):
        for e in x[lst]:
            st[e["status"]] = st.get(e["status"], 0) + 1
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim} alerts={tot_alerts} statuses={st}")
print("WROTE data/batch140.json + archive + dropped report")

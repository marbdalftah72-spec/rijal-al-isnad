#!/usr/bin/env python3
"""Coordinator merge for batch 133: parts A, B, C, D + Repl (Taqrib entries
630-647; narrators 2129-2144; covered 634 <- 690, 639 <- 1613; no deferred,
no out-of-scope skips in this batch), archive full lists, apply coordinator
corrections, and validate. Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch133.py

CORRECTED TK NUMBERING (coordinator, verified 2026-11-25 by direct opens):
- islamweb 1001/681 opened directly: header "640 - ( ق ) : بحر بن مرار" --
  so entry 638 <- TK 640, NOT 638 as part C notes claimed. The +2 offset
  from walk part V holds through the whole batch (630 <- 632 ... 647 <- 649);
  part C's TK numbers and islamweb pages for 2137-2140 are off by exactly 2
  (its 679 is Bajir's page, its 681/682/683 are 640/641/642).
- Part C's claim that entries 631/632 have no numbered TK tarjama is also
  wrong: part A opened islamweb 674 (TK 633, Ayyub from al-Qasim) and 675
  (TK 634, Ayyub from Makhul) directly and read both.
- Printed Taqrib page: entries 630-642 on printed 119 (shamela 8609/45),
  entries 643-647 on printed 120 (shamela 8609/46). Part A wrongly put
  entry 633 on 120/46; part B corrected it (633-637 all on 119/45).
- islamweb page = TK tarjama + 41 throughout.
"""
import json, copy, hashlib, re, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, position, taqrib entry, tk tarjama, islamweb page, shamela page, printed taqrib page)
ASSIGN = [
    ("A", 0, 630, 632, 673, 45, 119), ("A", 1, 631, 633, 674, 45, 119),
    ("A", 2, 632, 634, 675, 45, 119), ("A", 3, 633, 635, 676, 45, 119),
    ("Repl", 0, 647, 649, 690, 46, 120),
    ("B", 0, 635, 637, 678, 45, 119), ("B", 1, 636, 638, 679, 45, 119),
    ("B", 2, 637, 639, 680, 45, 119),
    ("C", 0, 638, 640, 681, 45, 119), ("C", 1, 640, 642, 683, 45, 119),
    ("C", 2, 641, 643, 684, 45, 119), ("C", 3, 642, 644, 685, 45, 119),
    ("D", 0, 643, 645, 686, 46, 120), ("D", 1, 644, 646, 687, 46, 120),
    ("D", 2, 645, 647, 688, 46, 120), ("D", 3, 646, 648, 689, 46, 120),
]
COVERED = {634: 690, 639: 1613}  # entry -> covering narrator number

TAQRIB = {
 630: "ايوب ابن واقد الكوفي ابو الحسن ويقال ابو سهل سكن البصرة متروك من الثامنة ت",
 631: "ايوب عن القاسم الشامي مقبول من السابعة س",
 632: "ايوب عن مكحول مستور من السابعة يحتمل ان يكون الذي قبله قد",
 633: "باب بموحدتين ابن عمير الشامي مقبول من السابعة د",
 635: "بجالة بفتح الموحدة بعدها جيم ابن عبدة بفتحتين التميمي العنبري البصري ثقة من الثانية خ د ت س",
 636: "بجير بالجيم مصغر ابن ابي بجير حجازي ويقال اسم ابيه سالم مجهول من الثالثة د",
 637: "بحر بفتح اوله وسكون المهملة ابن كنيز بنون وزاي السقاء ابو الفضل البصري ضعيف من السابعة مات سنة ستين ق",
 638: "بحر ابن مرار بفتح الميم وتشديد الراء ابن عبد الرحمن ابن ابي بكرة الثقفي ابو معاذ البصري صدوق اختلط باخرة من السادسة ق",
 640: "بحير بكسر المهملة ابن سعد السحولي بمهملتين ابو خالد الحمصي ثقة ثبت من السادسة بخ 4",
 641: "البختري ابن ابي البختري بفتح الموحدة وسكون المعجمة وفتح المثناة وكسر الراء واسم ابيه المختار عبدي بصري صدوق من السادسة مات سنة ثمان واربعين م س",
 642: "البختري ابن عبيد الطابخي بالموحدة والمعجمة الكلبي الشامي من اهل القلمون بفتح القاف واللام ضعيف متروك من السابعة ق",
 643: "بدر ابن عثمان الاموي مولاهم الكوفي ثقة من السادسة م س",
 644: "بدر ابن عمرو ابن جراد السعدي لقبه عليلة بضم المهملة تميمي كوفي والد الربيع مجهول من الرابعة ق",
 645: "بدل بفتحتين ابن المحبر بالمهملة ثم الموحدة ابو المنير بوزن مطيع التميمي البصري اصله من واسط ثقة ثبت الا في حديثه عن زايدة من التاسعة مات سنة بضع عشرة خ 4",
 646: "بديل مصغر العقيلي بضم العين ابن ميسرة البصري ثقة من الخامسة مات سنة خمس وعشرين او ثلاثين م 4",
 647: "البراء ابن زيد البصري ابن بنت انس مقبول من الثالثة تم",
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

def _subseq(short, long_):
    it = iter(long_)
    return all(any(w == x for x in it) for w in short)

def match_kept(kept, tk_name, used=None):
    """Find the kept entry whose name matches a TK-order name (kept names may
    be shortened). Only unused kept entries are considered, and an exact
    normalized match is preferred over a subsequence match, so that e.g.
    'عبد الكريم بن عبد الله بن شقيق' never steals 'عبد الله بن شقيق'."""
    nk = norm(tk_name).split()
    cands = [e for e in kept if used is None or id(e) not in used]
    for e in cands:
        if norm(e["name"]).split() == nk:
            return e
    for e in cands:
        ne = norm(e["name"]).split()
        if _subseq(ne, nk) or _subseq(nk, ne):
            return e
    return None

parts = {}
for p in ("A", "B", "C", "D", "Repl"):
    parts[p] = json.load(open(f"{ROOT}/data/batch133_part{p}.json"))

merged = []
for idx, (part, pos, entry, tk, page, sham, prt) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    assert r["n"] == 2129 + idx, (part, pos, r["n"])
    r["_entry"] = entry
    r["_tk"] = tk
    r["_page"] = page
    r["_shamela"] = sham
    r["_printed"] = prt
    merged.append(r)
merged.sort(key=lambda r: r["n"])

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
    assert norm(r["tabaqa"]) in norm(t), (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- coordinator trim: 2136 has 7 shuyukh in the part file; drop least famous ---
r2136 = next(r for r in merged if r["n"] == 2136)
assert len(r2136["shuyukh"]) == 7
drop_name = "عثمان بن ساج"
r2136["shuyukh"] = [s for s in r2136["shuyukh"] if s["name"] != drop_name]
assert len(r2136["shuyukh"]) == 6
for a in r2136["alerts"]:
    if a["name"] == "القائمتان والقطع":
        a["note"] = "سبعة شيوخ وخمسة تلاميذ في قائمتي تهذيب الكمال فأدرج الأشهر ستة شيوخ وخمسة تلاميذ على قاعدة ستة زائد ستة والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"
r2136["alerts"].append({"name": "الأسماء المسقطة بالقطع",
    "note": "من الشيوخ عثمان بن ساج — والقائمة الكاملة في أرشيف القوائم الكاملة"})
print("TRIMMED 2136: dropped shaykh عثمان بن ساج (least famous of the seven)")

# --- coordinator corrections: trim alerts missing from part files ---
DROPPED_ALERTS = {
 2138: (2, 9, {"talamid": ["محمد بن حمير", "أبو مطيع معاوية بن يحيى", "يزيد بن عبد الملك الجزري"]}),
 2139: (7, 7, {"shuyukh": ["أبو الحسن عبيد بن الحسن المزني"],
               "talamid": ["أبو جنادة حصين بن مخارق السلولي"]}),
 2140: (2, 8, {"talamid": ["حماد أبو يحيى السكوني", "سلمة بن بشر بن صيفي الدمشقي"]}),
}
def has_alert(r, frag):
    return any(frag in a.get("name", "") or frag in a.get("note", "") for a in r.get("alerts", []))
for r in merged:
    n = r["n"]
    if n not in DROPPED_ALERTS:
        continue
    sh_n, ta_n, dropped = DROPPED_ALERTS[n]
    if not has_alert(r, "قطع"):
        r["alerts"].append({"name": "القائمتان والقطع",
            "note": f"{sh_n} شيخا في قائمة روى عن و{ta_n} تلميذا في قائمة روى عنه في تهذيب الكمال فأدرج الأشهر ستة وستة على قاعدة ستة زائد ستة والقائمة الكاملة محفوظة في أرشيف القوائم الكاملة"})
        print(f"ADDED trim-count alert n={n}")
    if not has_alert(r, "المسقطة"):
        bits = []
        for lst, label in (("shuyukh", "من الشيوخ"), ("talamid", "ومن التلاميذ")):
            if lst in dropped:
                bits.append(f"{label} " + "، ".join(dropped[lst]))
        r["alerts"].append({"name": "الأسماء المسقطة بالقطع", "note": "، ".join(bits) + " — والقائمة الكاملة في أرشيف القوائم الكاملة"})
        print(f"ADDED dropped-names alert n={n}")

# --- full lists (TK order, from the parts' notes) ---
TK_ORDER = {
 2136: {"shuyukh": ["الحسن البصري", "عبد العزيز بن أبي بكرة", "عثمان بن ساج",
    "عمرو بن دينار", "عمران القصير", "قتادة بن دعامة", "محمد بن مسلم بن شهاب الزهري"]},
 2138: {"talamid": ["إسماعيل بن رافع المدني", "إسماعيل بن عياش", "بقية بن الوليد",
    "ثور بن يزيد", "محمد بن حرب الخولاني", "محمد بن حمير", "معاوية بن صالح",
    "أبو مطيع معاوية بن يحيى", "يزيد بن عبد الملك الجزري"]},
 2139: {"shuyukh": ["عبد الرحمن بن مسعود اليشكري", "عبد الرحمن بن معقل بن مقرن المزني",
    "أبو الحسن عبيد بن الحسن المزني", "عيسى بن موسى بن طلحة بن عبيد الله",
    "أبو بردة بن أبي موسى الأشعري", "أبو بكر بن عمارة بن رويبة الثقفي",
    "أبو بكر بن أبي موسى الأشعري"],
   "talamid": ["أبو جنادة حصين بن مخارق السلولي", "سفيان الثوري", "شعبة بن الحجاج",
    "عيسى بن يونس", "محمد بن بشر العبدي", "المعذل بن غيلان بن البختري", "وكيع بن الجراح"]},
 2140: {"talamid": ["إسماعيل بن عياش", "حماد أبو يحيى السكوني",
    "سلمة بن بشر بن صيفي الدمشقي", "سليمان بن عبد الرحمن بن بنت شرحبيل",
    "محمد بن أبي السري العسقلاني", "محمد بن المبارك الصوري", "هشام بن عمار", "الوليد بن مسلم"]},
 2141: {"talamid": ["عبد الله بن داود الخريبي", "عبد الله بن نمير", "عبيد الله بن موسى",
    "عثمان بن سعيد بن مرة المري", "أبو داود عمر بن سعد الحفري",
    "أبو نعيم الفضل بن دكين", "وكيع بن الجراح"]},
 2143: {"shuyukh": ["إسماعيل بن مسلم العبدي", "أبو جعفر جسر بن فرقد القصاب",
    "جويرية بن بشير", "حرب بن أبي العالية", "حرب بن ميمون الأنصاري",
    "الخليل بن أحمد الأزدي صاحب العروض", "زائدة بن قدامة",
    "أبو علي سعيد بن زون الثعلبي", "سعيد بن الفضل الزهري",
    "شداد بن سعيد أبو طلحة الراسبي", "شعبة بن الحجاج", "عباد بن راشد",
    "عبد السلام بن عجلان", "عبد الملك بن الوليد بن معدان", "معاذ بن العلاء المازني",
    "معدي بن سليمان صاحب الطعام", "المفضل بن لاحق والد بشر بن المفضل",
    "أبو المقدام هشام بن زياد", "أبو الحارث الكرماني", "أم الحكم بنت ذكوان"],
   "talamid": ["البخاري", "أبو مسلم إبراهيم بن عبد الله الكجي",
    "إبراهيم بن محمد بن الحسن الحريري", "إبراهيم بن المستمر العروقي",
    "أبو الأزهر أحمد بن الأزهر النيسابوري", "أحمد بن يوسف السلمي",
    "إسحاق بن إبراهيم الصواف", "الحسن بن يحيى الرزي", "الحسين بن معدان",
    "أبو بكر حفص بن عمر السياري", "حماد بن الحسن بن عنبسة الوراق",
    "زيد بن الحريش الأهوازي", "سفيان بن زياد بن آدم العقيلي",
    "أبو بدر عباد بن الوليد الغبري", "أبو يحيى عبد الله بن أحمد بن أبي مسرة المكي",
    "عبد الله بن إسحاق الجوهري بدعة", "عبد الله بن خازم الأبلي",
    "عبد الله بن الصباح العطار", "عبد الله بن محمد بن عيشون الحراني",
    "عبد الرحمن بن محمد بن سلام الطرسوسي", "أبو قلابة عبد الملك بن محمد الرقاشي",
    "عبيد الله بن جرير بن جبلة بن أبي رواد العتكي", "عبيد الله بن حجاج بن المنهال",
    "عمرو بن علي الصيرفي الفلاس", "محمد بن أحمد بن الجنيد الدقاق",
    "محمد بن إسماعيل بن أبي سمينة البصري", "محمد بن بشار بندار",
    "محمد بن الحسين البرجلاني", "محمد بن سعيد بن يزيد بن إبراهيم التستري",
    "محمد بن سفيان بن أبي الزرد الأبلي", "محمد بن عبد الله بن نمير",
    "محمد بن عبد الملك الدقيقي", "أبو موسى محمد بن المثنى",
    "محمد بن مهران الرازي الجمال", "محمد بن المؤمل بن الصباح",
    "أبو سهل محمد بن هاشم البصري", "محمد بن يحيى بن أبي سمينة البغدادي التمار",
    "محمد بن يونس الكديمي", "هلال بن بشر", "يحيى بن محمد بن السكن",
    "أبو يوسف يعقوب بن إسحاق القلوسي", "يعقوب بن شيبة السدوسي البصري"]},
 2144: {"shuyukh": ["أنس بن مالك", "أبو الجوزاء أوس بن عبد الله الربعي",
    "الحسن بن مسلم بن يناق", "شهر بن حوشب", "عبد الله بن شقيق العقيلي",
    "عبد الله بن الصامت الغفاري", "عبد الله بن عبيد بن عمير",
    "عبد الكريم بن عبد الله بن شقيق العقيلي", "عطاء بن أبي رباح", "علي بن أبي طلحة",
    "أبو العالية البراء", "أبو عطية مولى بني عقيل", "أبو الوضيء القيسي",
    "دقرة بنت غالب", "صفية بنت شيبة", "المغيرة بن حكيم"],
   "talamid": ["أبان بن يزيد العطار", "إبراهيم بن طهمان",
    "إسماعيل بن أبي خالد وهو من أقرانه", "الحسن بن أبي جعفر الجفري",
    "حسين بن ذكوان المعلم", "حماد بن زيد", "شعبة بن الحجاج",
    "عبد الله بن بديل بن ميسرة", "عبد الرحمن بن بديل بن ميسرة",
    "عبد السلام بن حرب الملائي", "قتادة ومات قبله", "قرة بن خالد",
    "محمد بن أبي حفصة", "منصور بن سعد البصري", "موسى بن سروان",
    "هارون بن موسى النحوي", "هشام الدستوائي", "أبو عمرو بن العلاء المازني النحوي"]},
}
# statuses of dropped names that are NOT thabit (all others thabit)
STATUS_OVERRIDES = {
 2144: {"shuyukh": {"المغيرة بن حكيم": "mukhtalaf",
                    "عبد الله بن الصامت الغفاري": "mursal"}},
}

full = []
dropped_report = {}
for r in merged:
    fr = copy.deepcopy(r)
    n = r["n"]
    if n in TK_ORDER:
        for lst in ("shuyukh", "talamid"):
            if lst not in TK_ORDER[n]:
                continue
            kept = r[lst]
            rebuilt = []
            used = set()
            dropped = []
            for tk_name in TK_ORDER[n][lst]:
                e = match_kept(kept, tk_name, used)
                if e is not None:
                    rebuilt.append(e)
                    used.add(id(e))
                else:
                    st = STATUS_OVERRIDES.get(n, {}).get(lst, {}).get(tk_name, "thabit")
                    rebuilt.append({"name": tk_name, "death": "غير مذكورة", "status": st})
                    dropped.append(tk_name)
            assert len(rebuilt) == len(TK_ORDER[n][lst]), (n, lst, len(rebuilt), len(TK_ORDER[n][lst]))
            assert len(used) == len(kept), (n, lst, "kept not all placed",
                                             [k["name"] for k in kept if id(k) not in used])
            fr[lst] = rebuilt
            if dropped:
                dropped_report.setdefault(str(n), {})[lst] = dropped
    full.append(fr)

def strip(records):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

trimmed = strip(merged)
full_out = strip(full)
json.dump(trimmed, open(f"{ROOT}/data/batch133.json", "w"), ensure_ascii=False, indent=1)
json.dump(full_out, open(f"{ROOT}/data/full_lists_archive/batch133_full.json", "w"), ensure_ascii=False, indent=1)
h1 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch133_full.json", "rb").read()).hexdigest()
print("full archive md5:", h1)
json.dump({"batch": 133, "dropped": dropped_report,
           "note": "القوائم الكاملة في data/full_lists_archive/batch133_full.json (md5: %s)؛ وفيات المسقطين غير مذكورة لأن كاتبي الأجزاء لم يسجلوها، وتُستعاد من صفحات تهذيب الكمال المباشرة المذكورة في سجل التدقيق." % h1},
          open(f"{ROOT}/data/batch133_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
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
print("WROTE data/batch133.json + archive + dropped report")

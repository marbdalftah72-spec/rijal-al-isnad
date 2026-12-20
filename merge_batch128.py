#!/usr/bin/env python3
"""Coordinator merge for batch 128: parts A-D (Taqrib entries 534, 535, 537, 538,
539-544, 546-551; covered 531 <- 908, 532 <- 441, 533 <- 1250, 536 <- 1385;
entry 545 al-Agharr al-Raqashi NOT covered: independent TK tarjama 545 proven
by direct islamweb 1001/583 reading, so it stays an unconsumed substitute
candidate; no deferred, no out-of-scope skips in this batch), renumber by
Taqrib entry order, archive full lists, apply the 6+6 fame-first trim, and
validate.
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch128.py
"""
import json, glob, hashlib, re, copy, sys, shutil

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama)
ASSIGN = [
    ("A", 0, 534, 534), ("A", 1, 535, 535), ("A", 2, 537, 537), ("A", 3, 538, 538),
    ("B", 0, 539, 539), ("B", 1, 540, 540), ("B", 2, 541, 541), ("B", 3, 542, 542),
    ("C", 0, 543, 543), ("C", 1, 544, 544), ("C", 2, 546, 546), ("C", 3, 547, 547),
    ("D", 0, 548, 548), ("D", 1, 549, 549), ("D", 2, 550, 550), ("D", 3, 551, 551),
]
TAQRIB_PAGE = {}
for e in range(534, 540):
    TAQRIB_PAGE[e] = (39, 113)
for e in range(540, 552):
    TAQRIB_PAGE[e] = (40, 114)

def norm(s):
    s = s.replace("ابن", "بن").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")
    s = s.replace("ة", "ه").replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي")
    return re.sub(r"\s+", " ", s).strip()

NISBAS = {
    "المكي", "المدني", "البصري", "الكوفي", "البغدادي", "الدمشقي", "الشامي",
    "الواسطي", "اليمني", "المصري", "الحمصي", "الرازي", "النيسابوري",
    "الخراساني", "الجزري", "الأزدي", "التميمي", "الأسدي", "الهاشمي",
    "القرشي", "الأموي", "العبسي", "الثقفي", "السلمي", "الأنصاري",
    "الأوسي", "الخزرجي", "الجمحي", "المخزومي", "الزهري", "التيمي",
    "البجلي", "الكلبي", "الهذلي", "الغنوي", "السعدي", "الدوسي",
    "اليماني", "الحجازي", "العراقي", "المروزي", "البلخي", "السجزي",
    "القطان", "الخزاز", "النحوي", "الجرمي", "العبيدي", "الكلابي",
    "الجعفي", "العنزي", "الطائي", "النخعي", "الهمداني", "العقيلي",
    "القيسي", "الزبيري", "العبشمي", "الأنباري", "الدوري",
    "السراج", "الوراق", "الحداد", "الخباز", "الصيرفي", "الجوهري",
    "العطار", "البزاز", "الخياط", "الطحان", "السمان", "الحذاء",
    "الأيلي", "الغساني", "الكناني", "العذري", "المعافري", "الحميري",
    "الأحمس", "الأحمسي", "الضبي", "السكوني", "الجذامي",
    "الخثعمي", "الثوري", "الأودي", "المرادي", "الزبيدي", "الحارثي",
    "الجشمي", "السبيعي", "اليربوعي", "الهلالي",
    "العامري", "السلولي", "المنقري", "العجلي", "الفزاري", "الضبعي",
    "الأشجعي", "الحبطي", "الذبياني", "الكندي", "الأشعثي", "العصفري",
    "الأبلي", "الباهلي", "الخطمي", "النميري",
    "الغامدي", "البلوي", "الجهني", "المزني", "الأسلمي",
    "الخزاعي", "الدؤلي", "الأشعري", "اليسكري", "التنوخي",
    "الزرقي", "الجحدري", "الطلحي",
}

def fame_key(name):
    words = norm(name).split()
    while len(words) > 2 and words[-1] in NISBAS:
        words = words[:-1]
    return " ".join(words)

parts = {}
for p in "ABCD":
    parts[p] = json.load(open(f"{ROOT}/data/batch128_part{p}.json"))

# Taqrib entry texts verified verbatim by the coordinator from
# tmp/taqrib_entries.json (the Taqrib text itself) and the parts' direct
# Shamela readings 8609/39-40.
TAQRIB = {
 534: "اشهل بالمعجمة ابن حاتم الجمحي مولاهم ابو عمرو وقيل ابو حاتم بصري صدوق يخطيء من التاسعة مات سنة ثمان ومايتين خ ت",
 535: "اصبغ اخره معجمة ابن زيد ابن علي الجهني الوراق ابو عبد الله الواسطي كاتب المصاحف صدوق يغرب من السادسة مات سنة سبع وخمسين ت س ق",
 537: "اصبغ ابن نباتة التميمي الحنظلي الكوفي يكني ابا القاسم متروك رمي بالرفض من الثالثة ق",
 538: "اصبغ مولي عمرو ابن حريث المخزومي ثقة تغير من الرابعة د ق",
 539: "اعين الخوارزمي نزل البصرة مجهول من الخامسة بخ",
 540: "الاغر بفتح المعجمة بعدها راء ابن سليك وقيل ابن حنظلة كوفي صدوق من الثالثة س",
 541: "الاغر ابن الصباح التميمي المنقري مولاهم كوفي ثقة من السادسة د ت س",
 542: "الاغر ابن عبد الله ويقال ابن يسار المزني ويقال الجهني ومنهم من فرق بينهما صحابي قال البخاري المزني اصح بخ م د س",
 543: "الاغر اخر قيل انه غفاري صحابي يروي عنه ابو روح س",
 544: "الاغر ابو مسلم المديني نزيل الكوفة ثقة من الثالثة وهو غير سلمان الاغر الذي يكني ابا عبد الله وقد قلبه الطبراني فقال اسمه مسلم ويكني ابا عبد الله بخ م 4",
 546: "افلت بفاء ومثناة ابن خليفة العامري ويقال الذهلي ويقال الهذلي ابو حسان الكوفي ويقال له فليت صدوق من الخامسة د س",
 547: "افلح ابن حميد ابن نافع الانصاري المدني يكني ابا عبد الرحمن يقال له ابن صفيرا ثقة من السابعة مات سنة ثمان وخمسين وقيل بعدها خ م د س ق",
 548: "افلح ابن سعيد الانصاري القبايي بضم القاف المدني ابو محمد صدوق مات سنة ست وخمسين من السابعة ايضا م س",
 549: "افلح مولي ابي ايوب الانصاري ابو عبد الرحمن وقيل ابو كثير مخضرم ثقة من الثانية مات سنة ثلاث وستين م",
 550: "اقرع موذن عمر ابن الخطاب مخضرم ثقة من الثانية د",
 551: "امي بالتصغير ابن ربيعة المرادي الصيرفي كوفي يكني ابا عبد الرحمن ثقة من السابعة قد",
}

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 2049 + idx
    r["_entry"] = entry
    r["_tk"] = tk
    merged.append(r)

# --- normalize age/birth 'غير مذكور' to the batch convention ---
for r in merged:
    for k in ("age", "birth"):
        if r.get(k) == "غير مذكور":
            r[k] = "غير مذكورة"
            print(f"NORMALIZED n={r['n']} {k} -> غير مذكورة")

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    if r["_entry"] in (542, 543):
        # sahabi: Taqrib text has no rank word ("صحابي") — rank "صحابي" is the
        # Taqrib's own sahaba wording, as in 498/500 and 513/519
        assert r["rank"] == "صحابي", (r["n"], r["rank"])
        assert r["tabaqa"] == "الأولى", r["tabaqa"]
    else:
        assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
        assert norm(r["tabaqa"]) in norm(t), (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in merged]
json.dump(full, open(f"{ROOT}/data/batch128.json", "w"), ensure_ascii=False, indent=1)
shutil.copyfile(f"{ROOT}/data/batch128.json", f"{ROOT}/data/full_lists_archive/batch128_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch128.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch128_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)
assert h1 == h2

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch128.json"):
        continue
    try:
        dd = json.load(open(f))
    except Exception:
        continue
    narr = dd if isinstance(dd, list) else dd.get("narrators") or []
    for n in narr:
        if not isinstance(n, dict):
            continue
        for src in [n.get("name")]:
            if src:
                fame[fame_key(src)] = fame.get(fame_key(src), 0) + 1
        for lst in ("shuyukh", "talamid"):
            for it in n.get(lst, []) or []:
                k = fame_key(it.get("name", ""))
                fame[k] = fame.get(k, 0) + 1
for n in full:
    fame[fame_key(n["name"])] = fame.get(fame_key(n["name"]), 0) + 1
    for lst in ("shuyukh", "talamid"):
        for it in n.get(lst, []) or []:
            k = fame_key(it.get("name", ""))
            fame[k] = fame.get(k, 0) + 1

def trim_list(items, alert_titles, cap=6):
    if len(items) <= cap:
        return items, []
    locked_idx = set()
    for i, it in enumerate(items):
        if it.get("status") in ("mukhtalaf", "mursal"):
            locked_idx.add(i)
            continue
        nk = fame_key(it.get("name", ""))
        nm = norm(it.get("name", ""))
        nm3 = " ".join(nm.split()[:3])
        for t in alert_titles:
            nt = norm(t)
            if nk and (nk in nt or nm in nt or nm3 in nt):
                locked_idx.add(i)
                break
    locked = [items[i] for i in sorted(locked_idx)]
    rest = [items[i] for i in range(len(items)) if i not in locked_idx]
    rest.sort(key=lambda it: -fame.get(fame_key(it.get("name", "")), 0))
    keep = locked + rest[: max(0, cap - len(locked))]
    keep_idx = sorted(items.index(k) for k in keep)
    kept = [items[i] for i in keep_idx]
    dropped = [items[i] for i in range(len(items)) if i not in set(keep_idx)]
    return kept, dropped

dropped_report = {}
trimmed = copy.deepcopy(full)
for r in trimmed:
    titles = [a.get("name", "") for a in r.get("alerts", [])]
    for lst in ("shuyukh", "talamid"):
        kept, dropped = trim_list(r.get(lst, []) or [], titles)
        if dropped:
            dropped_report.setdefault(r["n"], {})[lst] = [d["name"] for d in dropped]
        r[lst] = kept

json.dump(trimmed, open(f"{ROOT}/data/batch128.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch128_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch128.json (trimmed) + archive + dropped report")

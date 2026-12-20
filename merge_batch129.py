#!/usr/bin/env python3
"""Coordinator merge for batch 129: parts A-D (Taqrib entries 553-557,
558-562, 561/562/566/567, 568-571; covered 552 <- 1411, 563 <- 682,
564 <- 1153, 565 <- 4; entry 545 al-Agharr al-Raqashi NOT consumed, stays
substitute head; no deferred, no out-of-scope skips in this batch),
renumber by Taqrib entry order, archive full lists, apply the 6+6
fame-first trim, and validate.
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch129.py
"""
import json, glob, hashlib, re, copy, sys, shutil

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama)
# TK offsets proven by direct opening: +1 from entry 550 (Aflah al-Hamdani
# tarjama 550 "wa-min al-awham", no Taqrib entry); +2 from 559 (Umayya ibn
# al-Qasim tarjama 560, no Taqrib entry); +3 from 562 (Anas ibn Abi Anas
# tarjama 564, no Taqrib entry).
ASSIGN = [
    ("A", 0, 553, 554), ("A", 1, 554, 555), ("A", 2, 555, 556), ("A", 3, 556, 557),
    ("B", 0, 557, 558), ("B", 1, 558, 559), ("B", 2, 559, 561), ("B", 3, 560, 562),
    ("C", 0, 561, 563), ("C", 1, 562, 565), ("C", 2, 566, 569), ("C", 3, 567, 570),
    ("D", 0, 568, 571), ("D", 1, 569, 572), ("D", 2, 570, 573), ("D", 3, 571, 574),
]
TAQRIB_PAGE = {}
for e in range(553, 558):
    TAQRIB_PAGE[e] = (40, 114)
for e in range(558, 572):
    TAQRIB_PAGE[e] = (41, 115)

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
    parts[p] = json.load(open(f"{ROOT}/data/batch129_part{p}.json"))

# Taqrib entry texts verified verbatim by the coordinator from
# tmp/taqrib_entries.json and the parts' direct Shamela readings 8609/40-41.
TAQRIB = {
 553: "امية ابن خالد ابن الاسود القيسي ابو عبد الله البصري اخو هدبة وهو الكبير صدوق من التاسعة مات سنة مايتين او احدي م ت س",
 554: "امية ابن زيد الازدي البصري مقبول من السابعة خد",
 555: "امية ابن صفوان ابن امية ابن خلف الجمحي المكي مقبول من الرابعة بخ د ت س",
 556: "امية ابن صفوان ابن عبد الله ابن صفوان ابن امية الجمحي المكي مقبول ايضا من السادسة م س ق",
 557: "امية ابن عبد الله ابن خالد ابن اسيد بفتح الهمزة ابن ابي العيص بكسر المهملة المكي اخو خالد ثقة من الثالثة مات سنة سبع وثمانين س ق",
 558: "امية ابن عمرو ابن سعيد ابن العاص ابن سعيد ابن العاص ابن امية الاموي ولد الاشدق صدوق من السادسة خد",
 559: "امية ابن مخشي بفتح الميم وسكون المعجمة وكسر الشين المعجمة بعدها ياء كياء النسب صحابي يكني ابا عبد الله د س",
 560: "امية ابن هند المزني حجازي ويقال انه ابن هند ابن سعد ابن سهل ابن حنيف مقبول من الخامسة س ق",
 561: "امية عن ابي مجلز مجهول من السادسة د",
 562: "انس ابن حكيم الضبي البصري مستور من الثالثة د ق",
 566: "انس ابن مالك القشيري الكعبي ابو امية وقيل ابو اميمة او ابو مية صحابي نزل البصرة 4",
 567: "انس القيسي البصري ابن عم اسماء بنت يزيد القيسية مقبول من السادسة س",
 568: "انيس بالتصغير ابن ابي يحيي الاسلمي واسم ابي يحيي سمعان اخو محمد ثقة من السابعة د س",
 569: "اهبان بضم اوله ابن اوس الاسلمي ويقال وهبان صحابي شهد بيعة الرضوان خ",
 570: "اهبان ابن صيفي بفتح المهملة وتحتانية ساكنة وفاء الغفاري ويقال وهبان ايضا صحابي يكني ابا مسلم مات بالبصرة ت ق",
 571: "اهبان الغفاري والد عديسة ابن امراة ابي ذر وقيل ابن اخته من الثانية وقد ذكر في الصحابة س",
}
# sahabi entries: Taqrib text has no rank word ("صحابي") and no tabaqa
# word for 559/566/569/570 — rank "صحابي" + tabaqa الأولى is the Taqrib's
# own sahaba wording (as in 498/500, 513/519, 542/543); 571 has "الثانية".
SAHABI_TABQA = {559: "الأولى", 566: "الأولى", 569: "الأولى", 570: "الأولى", 571: "الثانية"}

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 2065 + idx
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
    if r["_entry"] in SAHABI_TABQA:
        assert r["rank"] == "صحابي", (r["n"], r["rank"])
        assert r["tabaqa"] == SAHABI_TABQA[r["_entry"]], (r["n"], r["tabaqa"])
    else:
        assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
        assert norm(r["tabaqa"]) in norm(t), (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in merged]
json.dump(full, open(f"{ROOT}/data/batch129.json", "w"), ensure_ascii=False, indent=1)
shutil.copyfile(f"{ROOT}/data/batch129.json", f"{ROOT}/data/full_lists_archive/batch129_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch129.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch129_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)
assert h1 == h2

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch129.json"):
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

json.dump(trimmed, open(f"{ROOT}/data/batch129.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch129_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch129.json (trimmed) + archive + dropped report")

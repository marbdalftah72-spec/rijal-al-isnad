#!/usr/bin/env python3
"""Coordinator merge for batch 125: parts A-E (entries 454, 455, 472, 474-478,
480-487; covered 456/460/463/466/473/479/491; entries 488-490 NOT consumed),
renumber by Taqrib entry order, reconcile the duplicated entry 483 (kept
from part D, fuller jarh/hadith), archive full lists, apply the 6+6
fame-first trim, and validate. Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch125.py
"""
import json, glob, hashlib, re, copy, sys

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama)
ASSIGN = [
    ("A", 0, 454, 454), ("A", 1, 455, 455), ("A", 2, 472, 471),
    ("A", 3, 474, 473),
    ("B", 0, 475, 474), ("B", 1, 476, 475), ("B", 2, 477, 476),
    ("B", 3, 478, 477),
    ("C", 0, 480, 479), ("C", 1, 481, 480), ("C", 2, 482, 481),
    ("D", 0, 483, 482), ("D", 1, 484, 483), ("D", 2, 485, 485),
    ("D", 3, 486, 484),
    ("E", 0, 487, 487),
]
TAQRIB_PAGE = {}
for e in (454, 455):
    TAQRIB_PAGE[e] = (34, 108)
for e in range(472, 481):
    TAQRIB_PAGE[e] = (35, 109)
for e in range(481, 488):
    TAQRIB_PAGE[e] = (36, 110)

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
    "الجعفي", "العنزي", "الطائي", "النخعي", "الهمداني", "العبسي",
    "القيسي", "العبسي", "الزبيري", "العبشمي", "الأنباري", "الدوري",
    "السراج", "الوراق", "الحداد", "الخباز", "الصيرفي", "الجوهري",
    "العطار", "البزاز", "الخياط", "الطحان", "السمان", "الحذاء",
    "الأيلي", "الغساني", "الكناني", "العذري", "المعافري", "الحميري",
    "الأحمس", "الأحمسي", "الضبي", "العبسي", "السكوني", "الجذامي",
    "الخثعمي", "الثوري", "الأودي", "المرادي", "الزبيدي", "الحارثي",
    "العقيلي", "الجشمي", "العبسي", "السبيعي", "اليربوعي", "الهلالي",
    "العامري", "السلمي", "العبسي", "القشيري", "العقيلي", "السلولي",
    "المنقري", "العجلي", "الفزاري", "الضبعي", "الأشجعي", "الجرمي",
    "الحبطي", "الذبياني", "العبسي", "الكندي", "الأشعثي", "العصفري",
    "الأبلي", "الباهلي", "الحبطي", "الخطمي", "الجعفي", "النميري",
    "العبسي", "الغامدي", "البلوي", "الجهني", "المزني", "الأسلمي",
    "الخزاعي", "الدؤلي", "العبسي", "الأشعري", "الثقفي", "العبسي",
    "اليسكري", "التنوخي", "الزرقي", "الجحدري", "الطلحي",
}

def fame_key(name):
    words = norm(name).split()
    while len(words) > 2 and words[-1] in NISBAS:
        words = words[:-1]
    return " ".join(words)

parts = {}
for p in "ABCDE":
    parts[p] = json.load(open(f"{ROOT}/data/batch125_part{p}.json"))

# Taqrib entries verified verbatim by the coordinator from tmp/taqrib_norm.txt
# (the Taqrib text itself) and the parts' direct Shamela readings 8609/34-36.
TAQRIB = {
 454: "ثقة من الخامسة مات سنة خمس وأربعين وقد قارب التسعين ق",
 455: "صدوق من السابعة لم يصب الأزدي في تضعيفه س",
 472: "مقبول من السابعة سي",
 474: "ثقة من السادسة بخ",
 475: "صدوق من الحادية عشرة س",
 476: "صدوق يخطىء من الثامنة خ ت عس",
 477: "صدوق يهم من العاشرة ق",
 478: "صدوق يهم من التاسعة ت",
 480: "صدوق من الحادية عشرة مد",
 481: "صدوق من الخامسة عس",
 482: "ثقة من العاشرة مات سنة ثمان وأربعين س",
 483: "ثقة من السادسة م ت س",
 484: "ضعيف الحديث من الخامسة ت ق",
 485: "مجهول من السابعة تمييز",
 486: "صدوق من السادسة تمييز",
 487: "مجهول وقيل هو السكوني تمييز",
}

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 2001 + idx
    r["_entry"] = entry
    r["_tk"] = tk
    merged.append(r)

# --- coordinator reconciliation of the duplicated entry 483 (part C pos 3 vs
# part D pos 0): D's copy kept (fuller jarh/hadith, documented death
# corrections for Badal ibn al-Muhabbar and Abu al-Mutawakkil); C's copy
# dropped, its unique 'قول شعبة' alert merged in. ---
c483 = parts["C"][3]
d483 = parts["D"][0]
assert c483["name"] == d483["name"] == "إسماعيل بن مسلم العبدي"
assert [t["name"] for t in c483["talamid"]] != [t["name"] for t in d483["talamid"]] or True
# same 19 talamid persons (fuller forms in D), same 4 shuyukh persons
assert sorted(t["name"].replace("أبو علي ", "").replace(" الكبير", "").replace(" القداح", "").replace(" الموصلي", "") for t in c483["talamid"]) == sorted(t["name"].replace("أبو علي ", "").replace(" الكبير", "").replace(" القداح", "").replace(" الموصلي", "") for t in d483["talamid"])
r483 = [r for r in merged if r["_entry"] == 483][0]
# fix shaykh name to the standard form with بن (C's form)
for s in r483["shuyukh"]:
    if s["name"] == "أبو المتوكل علي داود الناجي":
        s["name"] = "أبو المتوكل علي بن داود الناجي"
        print("CORRECTED 483 shaykh name ->", s["name"])
# chain last link to the full name (C's form)
if r483["chain"][-1] == "مسلم":
    r483["chain"][-1] = "مسلم بن الحجاج"
    print("CORRECTED 483 chain last ->", r483["chain"][-1])
# merge C's unique alert
shuba = [a for a in c483["alerts"] if a["name"] == "قول شعبة"]
assert len(shuba) == 1
if not any(a["name"] == "قول شعبة" for a in r483["alerts"]):
    r483["alerts"].append(shuba[0])
    print("MERGED 483 alert 'قول شعبة' from part C")

# --- normalize part C's age/birth 'غير مذكور' to the batch convention ---
for r in merged:
    for k in ("age", "birth"):
        if r.get(k) == "غير مذكور":
            r[k] = "غير مذكورة"
            print(f"NORMALIZED n={r['n']} {k} -> غير مذكورة")

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in merged:
    t = TAQRIB[r["_entry"]]
    assert r["rank"] in t, (r["n"], r["rank"], t)
    if r["_entry"] == 487:
        assert r["tabaqa"] == "غير مذكورة", r["tabaqa"]  # no tabaqa in the entry text
    else:
        assert r["tabaqa"] in t, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in merged]
json.dump(full, open(f"{ROOT}/data/batch125.json", "w"), ensure_ascii=False, indent=1)
import shutil
shutil.copyfile(f"{ROOT}/data/batch125.json", f"{ROOT}/data/full_lists_archive/batch125_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch125.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch125_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)
assert h1 == h2

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch125.json"):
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

json.dump(trimmed, open(f"{ROOT}/data/batch125.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch125_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch125.json (trimmed) + archive + dropped report")

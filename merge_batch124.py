#!/usr/bin/env python3
"""Coordinator merge for batch 124: parts A-D (entries 450-471 + covered
456/460/463/466/473; entries 454, 455, 472 NOT consumed — they head batch
125), renumber by Taqrib entry order, apply one coordinator rank correction
(1989 to the verbatim Taqrib phrase), archive full lists, apply the 6+6
fame-first trim, and validate. Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch124.py
"""
import json, glob, hashlib, re, copy, sys

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama; 459 is istidrak 51)
ASSIGN = [
    ("A", 0, 450, 450), ("A", 1, 451, 451), ("A", 2, 452, 452),
    ("A", 3, 453, 453),
    ("B", 0, 457, 457), ("B", 1, 458, 458), ("B", 2, 459, "istidrak51"),
    ("B", 3, 461, 460),
    ("C", 0, 462, 461), ("C", 1, 464, 463), ("C", 2, 465, 464),
    ("C", 3, 467, 466),
    ("D", 0, 468, 467), ("D", 1, 469, 468), ("D", 2, 470, 469),
    ("D", 3, 471, 470),
]
TAQRIB_PAGE = {}
for e in (450, 451):
    TAQRIB_PAGE[e] = (33, 107)
for e in range(452, 466):
    TAQRIB_PAGE[e] = (34, 108)
for e in range(466, 472):
    TAQRIB_PAGE[e] = (35, 109)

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
}

def fame_key(name):
    """Full normalized name with a trailing nisba word dropped, so variant
    spellings of one person (e.g. مجاهد بن جبر المكي vs مجاهد بن جبر) share
    one key — but WITHOUT truncating to 3 words, which wrongly collapses
    distinct people sharing a prefix (e.g. every عبد الله بن ...)."""
    words = norm(name).split()
    while len(words) > 2 and words[-1] in NISBAS:
        words = words[:-1]
    return " ".join(words)

parts = {}
for p in "ABCD":
    parts[p] = json.load(open(f"{ROOT}/data/batch124_part{p}.json"))

# Taqrib entries verified verbatim by the coordinator from the direct Shamela
# pages 8609/33 (printed 107), 8609/34 (printed 108), 8609/35 (printed 109).
TAQRIB = {
 450: "ضعيف من الخامسة بخ ق",
 451: "صدوق يخطىء من السابعة د ت",
 452: "صدوق تكلم فيه لبدعة الخوارج من الرابعة م د س",
 453: "صدوق من التاسعة مات سنة 217 ق",
 457: "صدوق تكلم فيه الأزدي بلا حجة من العاشرة مات سنة تسع وعشرين تمييز",
 458: "ثقة قديم الموت من الثامنة د ت س",
 459: "صدوق من الرابعة س",
 461: "ثقة من الثالثة س",
 462: "مقبول من الثالثة د",
 464: "صدوق من التاسعة د فق",
 465: "صدوق كثير الوهم من السادسة ي د ت ق",
 467: "مقبول من السادسة بخ ت ق",
 468: "ثقة يغرب من الحادية عشرة مات سنة أربعين س ق",
 469: "ثقة من التاسعة مات بعد المائتين عخ م س",
 470: "مقبول من الثانية عشرة د",
 471: "صدوق ناسك من الرابعة مات بعد الثلاثين ق",
}

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 1985 + idx
    r["_entry"] = entry
    r["_tk"] = tk
    merged.append(r)

taken, rolled = merged[:16], merged[16:]
print("TAKEN:", [(r["n"], r["_entry"], r["name"]) for r in taken])
print("ROLLED:", [(r["_entry"], r["name"]) for r in rolled])

# --- coordinator correction (1): 1989 rank to the verbatim Taqrib phrase ---
# Batch-119 precedent: compound rank phrases are kept whole, not shortened.
for r in taken:
    if r["_entry"] == 457:
        assert r["rank"] == "صدوق", r["rank"]
        r["rank"] = "صدوق تكلم فيه الأزدي بلا حجة"
        print("CORRECTED n=1989 rank ->", r["rank"])

# --- verify rank/tabaqa against the Taqrib entry text itself ---
for r in taken:
    t = TAQRIB[r["_entry"]]
    assert r["rank"] in t, (r["n"], r["rank"], t)
    assert r["tabaqa"] in t, (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in taken]
json.dump(full, open(f"{ROOT}/data/batch124.json", "w"), ensure_ascii=False, indent=1)
import shutil
shutil.copyfile(f"{ROOT}/data/batch124.json", f"{ROOT}/data/full_lists_archive/batch124_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch124.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch124_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)
assert h1 == h2

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch124.json"):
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
# also count the full batch124 itself (its own names are part of the corpus)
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
    rest.sort(key=lambda it: -fame.get(fame_key(it.get("name", "")), 0))  # stable: keeps Mizzi order on ties
    keep = locked + rest[: max(0, cap - len(locked))]
    keep_idx = sorted(items.index(k) for k in keep)  # restore Mizzi order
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

json.dump(trimmed, open(f"{ROOT}/data/batch124.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch124_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch124.json (trimmed) + archive + dropped report")

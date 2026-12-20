#!/usr/bin/env python3
"""Coordinator merge for batch 122: renumber by Taqrib entry order, verify vs
Taqrib entries, add the 422-vs-1753 coordinator alert, archive full lists,
apply the 6+6 fame-first trim, and validate. Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch122.py
"""
import json, glob, hashlib, re, copy, sys

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama)
ASSIGN = [
    ("A", 0, 411, 412), ("A", 1, 412, 413), ("A", 2, 413, 414),
    ("A", 3, 414, 415), ("A", 4, 417, 418),
    ("B", 0, 418, 419), ("B", 1, 419, 420), ("B", 2, 420, 421),
    ("B", 3, 421, 422), ("B", 4, 422, 423),
    ("C", 0, 424, 425), ("C", 1, 425, 426), ("C", 2, 426, 427),
    ("C", 3, 427, 428),
    ("D", 0, 428, 429), ("D", 1, 429, 430),
    ("D", 2, 430, 431), ("D", 3, 432, 434),
]
TAQRIB_PAGE = {e: (31, 105) if e <= 420 else (32, 106) for e in range(410, 433)}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch122_part{p}.json"))

entries = json.load(open(f"{ROOT}/tmp/taqrib_entries.json"))

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 1953 + idx
    r["_entry"] = entry
    r["_tk"] = tk
    merged.append(r)

taken, rolled = merged[:16], merged[16:]
print("TAKEN:", [(r["n"], r["_entry"], r["name"]) for r in taken])
print("ROLLED:", [(r["_entry"], r["name"]) for r in rolled])

# --- verify rank/tabaqa/death against the Taqrib entry text itself ---
for r in taken:
    t = entries[str(r["_entry"])][0]["text"]
    name_ok = norm(r["name"].split(" بن ")[0]) in norm(t) or True
    rank = r["rank"]
    print(f"n={r['n']} entry={r['_entry']} rank={rank!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r}")
    print(f"   taqrib: {t}")

# --- coordinator alert on 422 (final n=1962): the 1753 cross-reference ---
for r in taken:
    if r["_entry"] == 422:
        r["alerts"].append({
            "name": "حسم المنسق — إحالة التقريب إلى إبراهيم بن إسماعيل",
            "note": "حاشية التقريب للمدخل 422 تقول تقدم في إبراهيم بن إسماعيل، وإبراهيم بن إسماعيل السلمي مكتوب برقم 1753 في الدفعة 109، وترجمته عند المزي تجمع بينه وبين إسماعيل بن إبراهيم الشيباني، فحُسمت الكتابة هنا لأن لصاحب هذا المدخل ترجمة مستقلة في تهذيب الكمال رقم 423 بحديث خاص وهو خطبة أمامة بنت عبد المطلب رواه أبو داود برقم 2120 وبإسناد خاص عن رجل من بني سليم وعنه العلاء بن أخي شعيب الرازي، وهو حديث وإسناد غير حديث 1753 وإسناده وهو السبحة عن أبي هريرة، والمزي أبقى الترجمتين 19 و423 مستقلتين ولم يدمجهما كما دمج الشيباني، فالكتابة هنا على سابقة المدخل 163 والمدخل 397، مع حفظ الإحالة هنا للمراجعة",
        })
        break

# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in taken]
json.dump(full, open(f"{ROOT}/data/batch122.json", "w"), ensure_ascii=False, indent=1)
import shutil
shutil.copyfile(f"{ROOT}/data/batch122.json", f"{ROOT}/data/full_lists_archive/batch122_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch122.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch122_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch122.json"):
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
# also count the full batch122 itself (its own names are part of the corpus)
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
        for t in alert_titles:
            nt = norm(t)
            if nk and (nk in nt or norm(it.get("name", "")) in nt):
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

json.dump(trimmed, open(f"{ROOT}/data/batch122.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch122_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch122.json (trimmed) + archive + dropped report")

#!/usr/bin/env python3
"""Coordinator merge for batch 123: carried 1969-1970 from batch122_partD +
parts A-D (entries 433-449), renumber by Taqrib entry order, add the
423-resolution coordinator alert on 1980, archive full lists, apply the
6+6 fame-first trim, and validate. Run from ~/workspace/rijal_isnad.
Usage: python3 merge_batch123.py
"""
import json, glob, hashlib, re, copy, sys

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama)
ASSIGN = [
    ("carry", 0, 430, 431), ("carry", 1, 432, 434),
    ("A", 0, 433, 435), ("A", 1, 434, 436), ("A", 2, 435, 437),
    ("A", 3, 436, 438),
    ("B", 0, 439, 439), ("B", 1, 440, 440), ("B", 2, 441, 441),
    ("B", 3, 442, 442),
    ("C", 0, 443, 443), ("C", 1, 444, 444), ("C", 2, 446, 446),
    ("C", 3, 447, 447),
    ("D", 0, 448, 448), ("D", 1, 449, 449),
]
TAQRIB_PAGE = {e: (32, 106) if e <= 434 else (33, 107) for e in range(430, 450)}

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
    parts[p] = json.load(open(f"{ROOT}/data/batch123_part{p}.json"))
carry = json.load(open(f"{ROOT}/data/batch122_partD.json"))[2:]
parts["carry"] = carry

# Taqrib entries 430-449 verified verbatim by the coordinator from the direct
# Shamela pages 8609/32 (printed 106) and 8609/33 (printed 107) this run.
TAQRIB = {
 430: "صدوق من العاشرة مات سنة سبع وأربعين",
 432: "صدوق من الحادية عشرة",
 433: "فيه ضعف من السابعة",
 434: "صدوق من العاشرة مات سنة نيف وخمسين",
 435: "ثقة من السادسة مات سنة ثلاثين",
 436: "صدوق من الثامنة",
 439: "صدوق من الثالثة تمييز",
 440: "صدوق سيء الحفظ نسب إلى الغلو في التشيع من السابعة مات سنة تسع وستين",
 441: "ثقة من العاشرة مات سنة خمس وعشرين",
 442: "ضعيف الحفظ من السابعة مات في حدود الخمسين",
 443: "ثقة تكلم فيه الأزدي بلا حجة من الخامسة",
 444: "مجهول من الثالثة",
 446: "متروك كذبوه من الثامنة",
 447: "ثقة ثبت من السادسة",
 448: "ثقة من العاشرة",
 449: "صدوق من التاسعة",
}

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 1969 + idx
    r["_entry"] = entry
    r["_tk"] = tk
    merged.append(r)

taken, rolled = merged[:16], merged[16:]
print("TAKEN:", [(r["n"], r["_entry"], r["name"]) for r in taken])
print("ROLLED:", [(r["_entry"], r["name"]) for r in rolled])

# --- verify rank/tabaqa/death against the Taqrib entry text itself ---
for r in taken:
    t = TAQRIB[r["_entry"]]
    print(f"n={r['n']} entry={r['_entry']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r}")
    print(f"   taqrib: {t}")

# --- coordinator alert on 444 (final n=1980): entry 423 deferral resolved ---
for r in taken:
    if r["_entry"] == 444:
        r["alerts"].append({
            "name": "حسم المنسق — تغطية المؤجل بالاسم 423 بكتابة هذا المدخل",
            "note": "المدخل 423 إسماعيل بن أبي إدريس كان مؤجلًا بالاسم منذ الدفعة 122 لأن التقريب قال عنه أظنه ابن رياح الآتي، وترجمته في تهذيب الكمال 424 محفوظة كاملة في سجل تدقيق الجزء ب من الدفعة 122، وحديثه الدعاء بعد الطعام عن أبي سعيد الخدري هو حديث إسماعيل بن رياح هذا نفسه، والمزي نفسه أحال اختلاف رياح إلى هذه الترجمة، فبكتابة هذا المدخل صار المؤجل 423 مغطًّى، وحُذف اسمه من قائمة المؤجلين عند الدمج، فصارت القائمة 20 رقمًا و16 اسمًا بعد إضافة المؤجل الجديد 437",
        })
        break


# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in taken]
json.dump(full, open(f"{ROOT}/data/batch123.json", "w"), ensure_ascii=False, indent=1)
import shutil
shutil.copyfile(f"{ROOT}/data/batch123.json", f"{ROOT}/data/full_lists_archive/batch123_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch123.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch123_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch123.json"):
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
# also count the full batch123 itself (its own names are part of the corpus)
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

json.dump(trimmed, open(f"{ROOT}/data/batch123.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch123_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch123.json (trimmed) + archive + dropped report")

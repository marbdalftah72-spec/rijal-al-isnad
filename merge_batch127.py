#!/usr/bin/env python3
"""Coordinator merge for batch 127: parts A-D (Taqrib entries 510, 512-516, 519-523,
525, 526, 528-530; covered 508 <- 585, 509 <- 36, 511 <- 2033 (same person as
510, Ibn Hajar: "bal huwa huwa"), 517 <- 307, 524 <- 907, 527 <- 906;
deferred by name: 518 Usayd ibn Rafi' ibn Khudayj, "lam yadhkurhu al-Mizzi"),
renumber by Taqrib entry order, archive full lists, apply the 6+6 fame-first
trim, and validate.
Run from ~/workspace/rijal_isnad. Usage: python3 merge_batch127.py
"""
import json, glob, hashlib, re, copy, sys

ROOT = "/home/hatch/workspace/rijal_isnad"

# (part, file position, taqrib entry, tk tarjama)
ASSIGN = [
    ("A", 0, 510, 510), ("A", 1, 512, 512), ("A", 2, 513, None), ("A", 3, 514, 514),
    ("B", 0, 515, 515), ("B", 1, 516, 516), ("B", 2, 519, 519), ("B", 3, 520, 520),
    ("C", 0, 521, 521), ("C", 1, 522, 522), ("C", 2, 523, 523), ("C", 3, 525, 525),
    ("D", 0, 526, 526), ("D", 1, 528, 528), ("D", 2, 529, 529), ("D", 3, 530, 530),
]
TAQRIB_PAGE = {}
for e in range(510, 512):
    TAQRIB_PAGE[e] = (37, 111)
for e in range(512, 522):
    TAQRIB_PAGE[e] = (38, 112)
for e in range(522, 531):
    TAQRIB_PAGE[e] = (39, 113)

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
for p in "ABCD":
    parts[p] = json.load(open(f"{ROOT}/data/batch127_part{p}.json"))

# Taqrib entry texts verified verbatim by the coordinator from
# tmp/taqrib_entries.json (the Taqrib text itself) and the parts' direct
# Shamela readings 8609/36-37.
TAQRIB = {
 510: "صدوق واسم ابيه يزيد وهو غير اسيد ابن علي من الخامسة مات في اول خلافة المنصور بخ 4",
 512: "ضعيف افرط ابن معين فكذبه وما له في البخاري سوي حديث واحد مقرون بغيره من العاشرة مات قبل العشرين خ",
 513: "مذكور في الصحابة روي عن علي فق",
 514: "ثقة من السادسة مات سنة اربع واربعين د",
 515: "صدوق من الخامسة بخ د ق",
 516: "ثقة من الثانية ق",
 519: "له ولابيه صحبة مات في خلافة مروان 4",
 520: "مقبول من الرابعة د",
 521: "صدوق من السابعة تمييز",
 522: "ثقة من الثالثة س",
 523: "متروك من السادسة ت ق",
 525: "مقبول من الثامنة د",
 526: "ثقة من السادسة مات سنة خمس وعشرين ع",
 528: "ثقة من التاسعة د",
 529: "صدوق يخطيء من التاسعة ت",
 530: "صدوق من السابعة د ت س",
}

merged = []
for idx, (part, pos, entry, tk) in enumerate(ASSIGN):
    r = copy.deepcopy(parts[part][pos])
    r["n"] = 2033 + idx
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
    if r["_entry"] in (513, 519):
        # sahabi: Taqrib text has no rank word ("مذكور في الصحابة" / "له ولأبيه
        # صحبة") — rank "صحابي" is the Taqrib's own sahaba wording, as in 498/500
        assert r["rank"] == "صحابي", (r["n"], r["rank"])
        assert r["tabaqa"] == "الأولى", r["tabaqa"]
    else:
        assert norm(r["rank"]) in norm(t), (r["n"], r["rank"], t)
        assert norm(r["tabaqa"]) in norm(t), (r["n"], r["tabaqa"], t)
    print(f"n={r['n']} entry={r['_entry']} tk={r['_tk']} rank={r['rank']!r} tabaqa={r['tabaqa']!r} death={r.get('death')!r} OK vs taqrib")

# --- write merged file (full lists) and archive before trim ---
full = [{k: v for k, v in r.items() if not k.startswith("_")} for r in merged]
json.dump(full, open(f"{ROOT}/data/batch127.json", "w"), ensure_ascii=False, indent=1)
import shutil
shutil.copyfile(f"{ROOT}/data/batch127.json", f"{ROOT}/data/full_lists_archive/batch127_full.json")
h1 = hashlib.md5(open(f"{ROOT}/data/batch127.json", "rb").read()).hexdigest()
h2 = hashlib.md5(open(f"{ROOT}/data/full_lists_archive/batch127_full.json", "rb").read()).hexdigest()
print("md5 match:", h1 == h2, h1)
assert h1 == h2

# --- fame counts over all merged batch files (main + relation names) ---
fame = {}
for f in sorted(glob.glob(f"{ROOT}/data/batch[0-9]*.json")):
    if "_part" in f or f.endswith("batch127.json"):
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

json.dump(trimmed, open(f"{ROOT}/data/batch127.json", "w"), ensure_ascii=False, indent=1)
tot_full = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in full)
tot_trim = sum(len(n.get("shuyukh", [])) + len(n.get("talamid", [])) for n in trimmed)
print(f"relations full={tot_full} trimmed={tot_trim} dropped={tot_full - tot_trim}")
for n, d in sorted(dropped_report.items()):
    print(n, json.dumps(d, ensure_ascii=False))
json.dump(dropped_report, open(f"{ROOT}/data/batch127_trim_dropped.json", "w"), ensure_ascii=False, indent=1)
print("WROTE data/batch127.json (trimmed) + archive + dropped report")

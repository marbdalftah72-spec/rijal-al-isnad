# فحص تغطية الدفعة 301 v2 — المداخل 4081–4107
# مطابقة بادئة من بداية حقل name أو بداية حقل full (بعد توحيد بن/ابن)
# لاستبعاد إصابات الأبناء/الآباء (بكار بن عبد العزيز، عبد الملك بن عبد العزيز...)
import json, glob, re, os

def norm(s):
    s = s or ""
    s = re.sub(r"[ًٌٍَُِّْـ\[\]]", "", s)
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ة", "ه").replace("ى", "ي")
    s = s.replace(" ابن ", " بن ")
    s = re.sub(r"\s+", " ", s).strip()
    return s

cands = {
4081: "عبد الصمد بن عبد الوهاب الحضرمي",
4082: "عبد الصمد بن معقل بن منبه",
4083: "عبد العزيز بن أبان",
4084: "عبد العزيز بن أسيد الطاحي",
4085: "عبد العزيز بن بشير بن كعب",
4086: "عبد العزيز بن أبي بكرة",
4087: "عبد العزيز بن جريج",
4088: "عبد العزيز بن أبي حازم",
4089: "عبد العزيز بن خالد بن زياد",
4090: "عبد العزيز بن الخطاب",
4091: "عبد العزيز بن الربيع بن سبرة",
4092: "عبد العزيز بن الربيع الباهلي",
4093: "عبد العزيز بن ربيعة البناني",
4094: "عبد العزيز بن أبي رزمة",
4095: "عبد العزيز بن رفيع",
4096: "عبد العزيز بن أبي رواد",
4097: "عبد العزيز بن السري",
4098: "عبد العزيز بن أبي سلمة بن عبيد الله",
4099: "عبد العزيز بن أبي سليمان الهذلي",
4100: "عبد العزيز بن سياه",
4101: "عبد العزيز بن أبي الصعبة",
4102: "عبد العزيز بن صهيب",
4103: "عبد العزيز بن عبد الله بن خالد بن أسيد",
4104: "عبد العزيز بن عبد الله بن أبي سلمة الماجشون",
4105: "عبد العزيز بن عبد الله بن عبد الله بن عمر",
4106: "عبد العزيز بن عبد الله بن يحيى الأويسي",
4107: "عبد العزيز بن عبد الله القرشي النرمقي",
}

idx = []
for f in sorted(glob.glob("data/batch[0-9]*.json")):
    base = os.path.basename(f)
    if "_part" in base or "_trim_dropped" in base:
        continue
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print("SKIP", f, e); continue
    narrs = d if isinstance(d, list) else d.get("narrators", [])
    for n in narrs:
        if not n.get("name"):
            continue
        idx.append((n.get("n"), base, n.get("name", ""), n.get("full", "")))
print("indexed narrators:", len(idx))

def is_prefix(short, longt):
    return len(longt) >= len(short) and longt[:len(short)] == short

for entry, name in sorted(cands.items()):
    ct = norm(name).split()
    hits = []
    for num, base, nm, full in idx:
        nt = norm(nm).split()
        ft = norm(full).split()
        if is_prefix(ct, nt) or is_prefix(nt, ct) or is_prefix(ct, ft):
            hits.append((num, base, nm, full[:90]))
    seen = {}
    for h in hits:
        seen[h[0]] = h
    if seen:
        print(entry, name, "=> COVERED:")
        for h in sorted(seen.values(), key=lambda x: x[0] or 0):
            print("    ", h[0], h[1], "|", h[2], "| full:", h[3])
    else:
        print(entry, name, "=> NEW")

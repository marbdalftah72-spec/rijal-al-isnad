# فحص تغطية الدفعة 302 v2 — المداخل 4102–4120
# مطابقة بادئة من بداية حقل name أو بداية حقل full (بعد توحيد بن/ابن)
# لاستبعاد إصابات الأبناء/الآباء
import json, glob, re, os

def norm(s):
    s = s or ""
    s = re.sub(r"[ًٌٍَُِّْـ\[\]]", "", s)
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ة", "ه").replace("ى", "ي")
    s = s.replace(" ابن ", " بن ")
    s = re.sub(r"\s+", " ", s).strip()
    return s

cands = {
4102: "عبد العزيز بن صهيب",
4103: "عبد العزيز بن عبد الله بن خالد بن أسيد",
4104: "عبد العزيز بن عبد الله بن أبي سلمة الماجشون",
4105: "عبد العزيز بن عبد الله بن عبد الله بن عمر",
4106: "عبد العزيز بن عبد الله بن يحيى الأويسي",
4107: "عبد العزيز بن عبد الله القرشي النرمقي",
4108: "عبد العزيز بن عبد الصمد العمي",
4109: "عبد العزيز بن عبد الملك بن أبي محذورة",
4110: "عبد العزيز بن عبد الملك القرشي",
4111: "عبد العزيز بن عبيد الله بن حمزة بن صهيب",
4112: "عبد العزيز بن عثمان بن جبلة",
4113: "عبد العزيز بن عمر بن عبد العزيز",
4114: "عبد العزيز بن عمران بن عبد العزيز",
4115: "عبد العزيز بن عياش",
4116: "عبد العزيز بن قرير",
4117: "عبد العزيز بن قيس العبدي",
4118: "عبد العزيز بن قيس بن عبد الرحمن",
4119: "عبد العزيز بن محمد الدراوردي",
4120: "عبد العزيز بن المختار الدباغ",
4121: "عبد العزيز بن مروان بن الحكم",
4122: "عبد العزيز بن مسلم القسملي",
4123: "عبد العزيز بن مسلم المدني",
4124: "عبد العزيز بن المطلب بن عبد الله",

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

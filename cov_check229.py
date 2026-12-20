#!/usr/bin/env python3
"""Coverage check for batch 229 walk: Taqrib entries 2607-2640 vs merged batch*.json (name+full)."""
import json, glob, re, unicodedata

def norm(s):
    if not s:
        return ""
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("ـ", "").replace("ی", "ي").replace("ك", "ك").replace("ؤ", "و").replace("ئ", "ي")
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ة", "ه")
    s = re.sub(r"[^\w\s]", " ", s)
    toks = [("ابن" if t == "بن" else t) for t in re.sub(r"\s+", " ", s).strip().split()]
    return " ".join(toks)

covered = {}  # normalized name -> (number, field, name)
for path in sorted(glob.glob("data/batch[0-9]*.json")):
    m = re.search(r"batch(\d+)\.json$", path)
    if not m:
        continue
    try:
        data = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        print("SKIP", path, e)
        continue
    narrators = data if isinstance(data, list) else (data.get("narrators") or data.get("entries") or [])
    for n in narrators:
        num = n.get("n")
        for field in ("name", "full"):
            v = n.get(field)
            if v:
                covered.setdefault(norm(v), (num, field, v))

print(f"coverage index: {len(covered)} normalized names from main batch files")

text = open("tmp/taqrib_norm.txt", encoding="utf-8").read()
for c in ("\u200e", "\u200f", "\u202a", "\u202b", "\u202c", "\u202d", "\u202e",
          "\u2066", "\u2067", "\u2068", "\u2069", "\ufeff"):
    text = text.replace(c, "")
lines = text.splitlines()
entries = {}
cur = None
for ln in lines:
    m = re.match(r"\s*-\s*(\d{4})\s*(.*)", ln)
    if m:
        num = int(m.group(1))
        cur = num
        entries[num] = m.group(2).strip()
    elif cur is not None and ln.strip() and not ln.strip().startswith("الحدیث"):
        if "الجزء" in ln and "الصفحة" in ln:
            continue
        entries[cur] += " " + ln.strip()

def entry_name(raw):
    # name = tokens before the rank word
    STOP = {"ثقه", "صدوق", "مقبول", "مجهول", "ضعيف", "لين", "منكر", "صحابي",
            "حافظ", "امام", "عابد", "ثقه ثقه", "لا", "فیه", "فقيه", "امام"}
    toks = norm(raw).split()
    out = []
    for t in toks:
        if t in STOP:
            break
        out.append(t)
    return " ".join(out)

for num in range(2607, 2641):
    raw = entries.get(num, "")
    nm = entry_name(raw)
    hit = covered.get(norm(nm))
    # also try full-entry-name token subsequence: try first 4 tokens
    hit2 = None
    if not hit:
        toks = norm(nm).split()
        for L in range(len(toks), 3, -1):
            cand = " ".join(toks[:L])
            if cand in covered:
                hit2 = covered[cand]
                break
    status = ""
    if hit:
        status = f"COVERED <- {hit[0]} ({hit[1]}: {hit[2]})"
    elif hit2:
        status = f"COVERED? <- {hit2[0]} ({hit2[1]}: {hit2[2]}) via prefix"
    else:
        status = "NEW"
    print(f"{num}: {nm}  => {status}")
    print(f"     raw: {raw[:160]}")

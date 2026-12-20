#!/usr/bin/env python3
"""Coverage check for batch 227 walk: Taqrib entries 2566+ vs merged batch*.json (name+full)."""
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

# Load coverage index from main batch files only (batchNNN.json)
covered = {}  # normalized name -> (number, name)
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
        v = n.get("name")
        if v:
            covered.setdefault(norm(v), (num, n.get("name")))

print(f"coverage index: {len(covered)} normalized names from main batch files")

# Parse taqrib entries from norm text
text = open("tmp/taqrib_norm.txt", encoding="utf-8").read()
# strip bidi control chars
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
        # continuation line of the same entry (skip page-marker lines)
        if "الجزء" in ln and "الصفحة" in ln:
            continue
        entries[cur] += " " + ln.strip()

RANK_WORDS = {"ثقه", "صدوق", "مقبول", "مجهول", "ضعيف", "لين", "منكر", "صحابي", "لا", "ثقه ثقه", "حافظ", "امام", "عابد"}
STOP = {"ثقه", "صدوق", "مقبول", "مجهول", "ضعيف", "لين", "منكر", "صحابي", "حافظ", "امام", "عابد", "ثقه ثقه"}

def entry_name(raw):
    toks = norm(raw).split()
    out = []
    for t in toks:
        if t in STOP:
            break
        out.append(t)
        if len(out) >= 8:
            break
    return " ".join(out)

for num in range(2566, 2616):
    raw = entries.get(num, "")
    if not raw:
        print(num, "MISSING FROM NORM")
        continue
    nm = entry_name(raw)
    # STRICT: covered short name tokens must be a subsequence of the entry core
    # tokens (or vice versa for abbreviated covered names), first tokens equal.
    etoks = nm.split()
    def subseq(short, long):
        it = iter(long)
        return all(t in it for t in short)
    hits = []
    for k, v in covered.items():
        kt = k.split()
        if len(kt) < 3 or not etoks or kt[0] != etoks[0]:
            continue
        if subseq(kt, etoks) or subseq(etoks, kt):
            hits.append(v)
    # also try full core name as substring
    print(f"{num}: {nm}  ||  covered={hits if hits else '-'}")

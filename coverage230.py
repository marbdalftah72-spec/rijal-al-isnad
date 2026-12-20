#!/usr/bin/env python3
"""Coverage check for Rijal batch 230: entries 2632+ of Taqrib al-Tahdhib.

- Parses tmp/taqrib_norm.txt entries in the requested range.
- Builds the written index from data/batch*.json (name + full fields).
- Reports candidate matches per entry (manual verification required:
  a match counts only if name/full in the cited batch file really is
  the same man, not mere name similarity).
"""
import json, glob, re, sys, unicodedata

ROOT = "/home/hatch/workspace/rijal_isnad"

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("ی", "ي").replace("ک", "ك").replace("ى", "ي")
    s = s.replace("ـ", "").replace("ٱ", "ا")
    s = re.sub(r"[ًٌٍَُِّْٰـ]", "", s)  # diacritics/tatweel
    s = re.sub(r"[\[\](){}«»\"'.,:؛؟!…\-–—/\\|]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    # unify hamza variants and ibn/bin (norm text uses ابن, JSONs use بن)
    s = re.sub(r"[أإآٱ]", "ا", s)
    s = re.sub(r"\b(ابن|بن)\b", "بن", s)
    return s

DESCR = {"بمعجمة", "بمهملة", "بفتح", "بضم", "بكسر", "بسكون", "مصغرا",
         "بصيغة", "التصغير", "بوزن", "الذي", "قبله", "لكن", "اخره",
         "راء", "نون", "ثم", "جيم", "وقيل", "هو", "ويقال", "او",
         "بنون", "ثقيلة", "خفيفة", "مثناة", "موحدة", "تحتانية",
         "فوقانية", "معجمة", "مهملة", "ساكنة", "مفتوحة", "مضمومة",
         "مكسورة", "بعدها", "قبلها", "اوله", "اخره", "كذا", "وقع",
         "عنده", "بعض", "النسخ", "صوابه", "تقدم", "ياتي", "في",
         "من", "الي", "ايضا", "تمييز"}

def tokens(s):
    return norm(s).split()

# ---- written index ----
written = []  # (n, name, full, batchfile)
for f in sorted(glob.glob(f"{ROOT}/data/batch*.json")):
    if "_part" in f or "_full" in f or "_trim" in f:
        continue
    try:
        data = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print(f"WARN cannot load {f}: {e}", file=sys.stderr)
        continue
    entries = data if isinstance(data, list) else data.get("entries", [])
    for e in entries:
        written.append((e.get("n"), e.get("name", ""), e.get("full", ""), f.split("/")[-1]))

print(f"written index: {len(written)} narrators from batch files", file=sys.stderr)
name_tok = [(n, tokens(name), tokens(full), name, full, bf)
            for (n, name, full, bf) in written]

# ---- parse taqrib_norm.txt ----
lines = open(f"{ROOT}/tmp/taqrib_norm.txt", encoding="utf-8").read().split("\n")
entries = {}   # entry_no -> text
cur = None
for ln in lines:
    s = unicodedata.normalize("NFKC", ln)
    s = s.replace("\u202a", "").replace("\u202b", "").replace("\u202c", "").replace("\u202d", "").replace("\u202e", "")
    m = re.search(r"-\s*(\d{4})\s*(.*)", s)
    if m:
        cur = int(m.group(1))
        entries[cur] = m.group(2).strip()
    elif cur is not None and s.strip() and not s.strip().startswith("الحدیث") and "الصفحة" not in s and "الجزء" not in s:
        # continuation line of the current entry (skip page-marker lines)
        if re.search(r"[؀-ۿ]", s):
            entries[cur] += " " + s.strip()
    # referral lines like "][ ... ]تقدم[" have no number: keep as note attached to next entry
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for en in range(lo, hi + 1):
    txt = entries.get(en)
    if txt is None:
        print(f"\n### {en}: (no entry text found in norm file)")
        continue
    et = tokens(txt)
    # name tokens: first tokens up to rank/descriptor words
    stop = {"صدوق", "ثقة", "مقبول", "مجهول", "ضعيف", "صحابي", "كوفي", "بصري",
            "مدني", "شامي", "مكي", "يماني", "واسطي", "بغدادي", "خراساني",
            "مصري", "دمشقي", "حجازي", "عراقي", "أنصاري", "قرشي", "هاشمي"}
    name_tokens = []
    for t in et:
        if t in stop:
            break
        if t in DESCR:
            continue
        name_tokens.append(t)
        if len(name_tokens) >= 7:
            break
    # also laqab-ish tokens later in the text (after 'ابو' or known laqabs)
    print(f"\n### {en}: {txt[:160]}")
    print(f"    name-tokens: {' '.join(name_tokens)}")
    # matching: subsequence of name_tokens in written name tokens, or in full tokens
    cands = []
    for (n, nt, ft, name, full, bf) in name_tok:
        def subseq(a, b):
            it = iter(b)
            return all(any(x == y for y in it) for x in a)
        score = 0
        if name_tokens and subseq(name_tokens[:3], nt):
            score = 3
        elif name_tokens and subseq(name_tokens[:2], nt):
            score = 2
        elif name_tokens and subseq(name_tokens[:2], ft):
            score = 1
        if score:
            cands.append((score, n, name, full, bf))
    cands.sort(key=lambda c: (-c[0], c[1] or 0))
    seen = set()
    for score, n, name, full, bf in cands[:6]:
        key = (n, bf)
        if key in seen:
            continue
        seen.add(key)
        print(f"    [{score}] #{n} {bf}: name={name} | full={full[:110]}")
    if not cands:
        print("    (no candidate match in written index)")

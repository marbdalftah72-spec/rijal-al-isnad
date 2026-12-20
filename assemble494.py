#!/usr/bin/env python3
"""assemble494.py — assembles data/batch494.json + data/full_lists_archive/batch494_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/494/survey494.md): entries 8073-8089 = 16 new (7974-7989)
+ covered/deferred: 8087 Abu Dharr <- 269; deferred after batch: 283 active, next 287.
Breaks 456-2698 (2243 items; new 2626-2698 recorded in batch 494,
positions in batch 517-518 range; in-range recorded breaks cited again
by part B after the span). For 495 the parts were built on HISTORY_493/
BREAKS_493 awaiting 494 closure: history span and break span are rebuilt
in memory from HISTORY_494/BREAKS_494 (breaks 2626-2698 NOT renumbered)
and stale awaiting-494 sentences updated in memory (FIX 2); drafts untouched.
GATE: four parts complete, untouched over 20 minutes at assembly start,
data/batch494.json did not exist; no render/merge, no PROGRESS edit.
STEP 0: stored BREAKS carries stale break 525 part-B wording, parens and
colon/period/semicolon in old and new break items (tofu in visible
fields); drafts carry normalised forms. Normalised IN MEMORY only.
STEP 0b: stored HISTORY carries two hash signs and (TK 6947) and parens
in the 494 extension tail; normalised in memory (hashes/TK as in 493,
parens removed, double spaces collapsed) to the form the drafts carry.
Part C dropped the two asterisks and four dash forms (FIX 1, 492/493
precedent). SPAN: break spans rebuilt from BREAKS_494.json with
distances recomputed per narrator (part D dist_phrase, embedded).
Expected tallies asserted below: jarh/hadith/deaths (6, 1, 9, 5, 6, 5, 1, 1, 14);
relations full/box (37, 45, 31, 37); alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 494
FIRST, LAST = 7974, 7989

# GATE: parts complete only (no prior closure required in this run).
for _p in PARTS:
    for _f in ("draft.json", "full_lists.json", "notes.md"):
        _path = os.path.join(ROOT, "tmp", str(BATCH), _p, _f)
        assert os.path.exists(_path), ("GATE: part file missing", _path)
print("GATE: four parts complete (draft + full_lists + notes); no prior closure required")

def load(p):
    with open(os.path.join(ROOT, "tmp", str(BATCH), p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", str(BATCH), p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
    out = {}
    for k, v in fl.items():
        nd = {}
        for kind in ("shuyukh", "talamid"):
            items = []
            for x in v[kind]:
                assert isinstance(x, dict), (p, k, kind, x, "bare string full-list item")
                items.append(x)
            nd[kind] = items
        out[k] = nd
    return out

records = []
full_lists = {}
part_of = {}
for p in PARTS:
    draft = load(p)
    assert isinstance(draft, list) and len(draft) == 4, (p, len(draft))
    for r in draft:
        part_of[r["n"]] = p
    records.extend(draft)
    for k, v in load_full(p).items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(FIRST, LAST + 1)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(FIRST, LAST + 1)}, set(full_lists)

# FIX 1 (coordinator): part C dropped the two asterisks of the laqab
# chapter heads and the four dash forms of the new history tail;
# restore them in memory to the canonical HISTORY_493 form (STEP 0b).
for _r in records:
    if part_of[_r["n"]] == "C":
        _note = _r["alerts"][0]["note"]
        for _old, _new in (
            ("وفصل من الألقاب أبو الأحوص", "وفصل من الألقاب * أبو الأحوص"),
            ("وفصل آخر من الألقاب البابلتي", "وفصل آخر من الألقاب * البابلتي"),
            ("المحاربي وسليمان بن الأشعث", "المحاربي و- سليمان بن الأشعث"),
            ("وعبد الواحد بن زياد وعبيد الله بن سعد", "وعبد الواحد بن زياد و- عبيد الله بن سعد"),
            ("وعدي بن ثابت وعروة بن الزبير", "وعدي بن ثابت و- عروة بن الزبير"),
            ("ومحمد بن عمرو بن عطاء ومحمد بن عيسى بن سورة", "ومحمد بن عمرو بن عطاء و- محمد بن عيسى بن سورة"),
        ):
            assert _note.count(_old) == 1, (_r["n"], _old)
            _note = _note.replace(_old, _new)
        _r["alerts"][0]["note"] = _note
print("FIX 1: part C history asterisks + dash forms restored to canonical history form")

# Covered/deferred per survey494 composition; clause asserted per part below.
for rec in records:
    _note = rec["alerts"][0]["note"]
    assert "283" in _note and "287" in _note, (rec["n"], "active/next missing")
print("DEFERRED active/next tokens present in all 16 notes")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp/494/HISTORY_493.txt"), encoding="utf-8").read().strip()
HISTORY_STORED = open(os.path.join(ROOT, "tmp/494/HISTORY_494.txt"), encoding="utf-8").read().strip()
assert HISTORY_STORED.startswith(HISTORY_PREV), "HISTORY must start with previous HISTORY verbatim"
assert HISTORY_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_STORED and "المؤجل #262" in HISTORY_STORED and "(TK 6947)" in HISTORY_STORED, \
    "STEP 0b: stored HISTORY expected to carry two hashes + (TK 6947) (normalised in memory)"
def _norm_history(h):
    h = (h.replace("المؤجل #270", "المؤجل 270")
           .replace("المؤجل #262", "المؤجل 262")
           .replace("(TK 6947)", "برقم الترجمة 6947")
           .replace("(", "").replace(")", ""))
    return re.sub(r"  +", " ", h)
HISTORY = _norm_history(HISTORY_STORED)
HISTORY_PREV_NORM = _norm_history(HISTORY_PREV)
assert "#" not in HISTORY and "TK" not in HISTORY and "(" not in HISTORY and ")" not in HISTORY
print("HISTORY stored (hashes + TK parens + extension parens normalised in memory) canonical")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# dist_phrase embedded verbatim from tmp/493/D/build_draft.py (no numbering493.py in 493)
UNITS = {1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة',
         6: 'ستة', 7: 'سبعة', 8: 'ثمانية', 9: 'تسعة', 10: 'عشرة'}
TEENS = {11: 'أحد عشر', 12: 'اثنا عشر', 13: 'ثلاثة عشر', 14: 'أربعة عشر',
         15: 'خمسة عشر', 16: 'ستة عشر', 17: 'سبعة عشر', 18: 'ثمانية عشر',
         19: 'تسعة عشر'}
TENS = {20: 'عشرون', 30: 'ثلاثون', 40: 'أربعون', 50: 'خمسون', 60: 'ستون',
        70: 'سبعون', 80: 'ثمانون', 90: 'تسعون'}
TENS_GEN = {20: 'عشرين', 30: 'ثلاثين', 40: 'أربعين', 50: 'خمسين',
            60: 'ستين', 70: 'سبعين', 80: 'ثمانين', 90: 'تسعين'}
UNITS_C = {1: 'واحد', 2: 'اثنين', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة',
           6: 'ستة', 7: 'سبعة', 8: 'ثمانية', 9: 'تسعة'}

def arwords(n):
    """Arabic words for 0..1999 (alf branch as in 462-465)."""
    assert 0 <= n <= 1999, n
    if n >= 1000:
        if n == 1000:
            return 'ألف'
        return 'ألف و' + arwords(n - 1000)
    if n == 0:
        return 'صفر'
    if n <= 10:
        return UNITS[n]
    if n <= 19:
        return TEENS[n]
    if n in TENS:
        return TENS[n]
    if n < 100:
        return '%s و%s' % (UNITS_C[n % 10], TENS_GEN[(n // 10) * 10])
    if n == 100:
        return 'مئة'
    if n < 200:
        return 'مئة و' + arwords(n - 100)
    if n == 200:
        return 'مئتين'
    if n < 300:
        return 'مئتين و' + arwords(n - 200)
    if n == 300:
        return 'ثلاثمئة'
    if n < 400:
        return 'ثلاثمئة و' + arwords(n - 300)
    if n == 400:
        return 'أربعمئة'
    if n < 500:
        return 'أربعمئة و' + arwords(n - 400)
    if n == 500:
        return 'خمسمئة'
    if n < 600:
        return 'خمسمئة و' + arwords(n - 500)
    if n == 600:
        return 'ستمئة'
    if n < 700:
        return 'ستمئة و' + arwords(n - 600)
    if n == 700:
        return 'سبعمئة'
    if n < 800:
        return 'سبعمئة و' + arwords(n - 700)
    if n == 800:
        return 'ثمانمئة'
    if n < 900:
        return 'ثمانمئة و' + arwords(n - 800)
    if n == 900:
        return 'تسعمئة'
    return 'تسعمئة و' + arwords(n - 900)

def dist_phrase(direction, dist):
    """direction: 'قبل' or 'بعد'; dist: non-negative int."""
    assert direction in ('قبل', 'بعد') and dist >= 0
    if dist == 0:
        return 'يقع %s هذا المدخل مباشرة' % direction
    if dist == 1:
        return 'يقع %s مدخل واحد' % direction
    if dist == 2:
        return 'يقع %s مدخلين' % direction
    if dist in TENS_GEN:
        return 'يقع %s %s مدخلا' % (direction, TENS_GEN[dist])
    return 'يقع %s %s مدخلا' % (direction, arwords(dist))
_BRX = re.compile(r"^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)(.*)$")
_BREAKS = json.load(open(os.path.join(ROOT, "tmp/494/BREAKS_494.json"), encoding="utf-8"))
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp/494/BREAKS_493.json"), encoding="utf-8"))
assert len(_BREAKS) == 2243 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 2698
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 2626} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks 2626-2698"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(2626, 2698 + 1))
assert not [k for k, v in _BREAKS.items() if "\ufffd" in v], "STEP 0: no replacement character in breaks"
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, "unparsable fracture %s" % key
    assert int(m.group(1)) == num
    text = m.group(3)
    if num == 525:
        text = text.replace("في الجزء ب", "في الجزء ج")
        assert "في الجزء ج" in text and "في الجزء ب" not in text
    # STEP 0: parens/colon/period/semicolon in break items are tofu in
    # visible fields; drafts carry them removed. Normalise in memory.
    if any(c in text for c in "():;."):
        for _c in "():;.":
            text = text.replace(_c, "")
        text = re.sub(r"  +", " ", text).strip()
        assert not any(c in text for c in "():;."), num
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 2243 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 2698
print("STEP0: break 525 + paren/colon/period/semicolon breaks normalised in memory (BREAKS file left untouched)")

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb, tail in FRACTURES:
        if entry <= ba:
            ph = dist_phrase("بعد", ba - entry)
        elif entry < bb:
            ph = dist_phrase("قبل", 0)
        else:
            ph = dist_phrase("قبل", entry - bb)
        parts.append("والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d%s"
                     % (num, iw, text, ph, ba, bb, tail))
    return " ".join(parts)

# Box-order step: reorder boxes to al-Mizzi (full-list) order where a part
# ordered them by fame; patch the kept-names enumeration to match.
for rec in records:
    n = rec["n"]
    fl = full_lists[str(n)]
    for kind in ("shuyukh", "talamid"):
        full_names = [x["name"] for x in fl[kind]]
        box = rec[kind]
        idx = [full_names.index(x["name"]) for x in box]
        if idx != sorted(idx):
            old_names = [x["name"] for x in box]
            box.sort(key=lambda x: full_names.index(x["name"]))
            new_names = [x["name"] for x in box]
            print(f"BOX-ORDER {n} {kind}: box reordered to al-Mizzi order")
            q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
            assert q, (n, "no alert for box-order fix")
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert q[0]["note"].count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = q[0]["note"].replace(old_join, new_join)
            print(f"BOX-ORDER {n} {kind}: kept-names enumeration reordered to match")

PART_CLAUSE = {'A': 'والمغطى في مدى الدفعة المدخل 8087 أبو ذر الغفاري مغطى بالراوي 269 ولا مؤجل بالاسم في مدى الدفعة من المدخل 8073 إلى المدخل 8089 والمؤجلون الفعالون 283 والتالي 287 وحدودية الدفعة التالية 495 من المدخل 8090 أبو رافع القبطي مغطى بالراوي 361 إلى المدخل 8110 أبو زيد عن أبي المغيرة جديدا بالراوي 8005 السادس عشر وفيها المدخل 8099 أبو رفاعة العدوي مغطى بالراوي 472 والمدخل 8102 أبو رمثة مغطى بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى بالراوي 684 والمدخل 8094 أبو رجاء مولى أبي بكر الصديق مؤجل بالاسم رقم 287 و', 'B': 'والمغطاة في الدفعة المدخل 8087 أبو ذر الغفاري مغطى بالراوي 269 والمؤجلة لا مدخل مؤجل فيها والمؤجلون النشطون 283 والمؤجل التالي 287 وبين 8075 و8076 الكسر 817 صفحة إسلام ويب 8911 إحالة أبو خالد مهاجر بن مخلد مغطى بالراوي 7064 وبين 8075 و8076 الكسر 818 صفحة إسلام ويب 8912 إحالة أبو خداش الشرعبي اسمه حبان بن زيد مغطى بالراوي 2483 وبين 8076 و8077 الكسر 819 صفحة إسلام ويب 8914 إحالة أبو خراش السلمي اسمه حدرد بن أبي حدرد مغطى بالراوي 2548 وبين 8078 و8079 الكسر 820 صفحة إسلام ويب 8917 إحالة أبو خزيمة المزني اسمه عمرو بن خزيمة مغطى بالراوي 5593 وبين 8078 و8079 الكسر 821 صفحة إسلام ويب 8918 إحالة أبو خشينة الثقفي اسمه حاجب بن عمر مغطى بالراوي 2422 وبين 8078 و8079 الكسر 822 صفحة إسلام ويب 8919 إحالة أبو الخصيب القيسي اسمه زياد بن عبد الرحمن مغطى بالراوي 3330 وبين 8078 و8079 الكسر 823 صفحة إسلام ويب 8920 إحالة أبو الخطاب زياد بن يحيى الحساني مغطى بالراوي 3333 وبين 8081 و8082 الكسر 824 صفحة إسلام ويب 8924 إحالة أبو الخطاب حميد بن يزيد مغطى بالراوي 2915 وبين 8082 و8083 الكسر 825 صفحة إسلام ويب 8926 إحالة أبو خلدة السعدي اسمه خالد بن دينار مغطى بالراوي 2965 وبين 8083 و8084 الكسر 826 صفحة إسلام ويب 8928 إحالة أبو خلف العمي اسمه موسى بن خلف مغطى بالراوي 7092 وبين 8084 و8085 الكسر 827 صفحة إسلام ويب 8930 إحالة أبو الخليل الحضرمي اسمه عبد الله بن الخليل مغطى بالراوي 4258 وبين 8084 و8085 الكسر 828 صفحة إسلام ويب 8931 إحالة أبو الخليل الضبعي اسمه صالح بن أبي مريم مغطى بالراوي 637 وبين 8084 و8085 الكسر 829 صفحة إسلام ويب 8932 إحالة أبو الخليل أو ابن الخليل هو عبد الله بن الخليل الحضرمي مغطى بالراوي 4258 وبين 8085 و8086 الكسر 830 صفحة إسلام ويب 8934 إحالة أبو خيثمة زهير بن معاوية مغطى بالراوي 119 وبين 8085 و8086 الكسر 831 صفحة إسلام ويب 8935 إحالة أبو خيثمة زهير بن حرب مغطى بالراوي 178 وبين 8085 و8086 الكسر 832 صفحة إسلام ويب 8936 إحالة أبو الخير مرثد بن عبد الله اليزني مغطى بالراوي 594 وبين 8085 و8086 الكسر 833 صفحة إسلام ويب 8937 إحالة أبو داود الأعمى اسمه نفيع بن الحارث مغطى بالراوي 7274 وبين 8085 و8086 الكسر 834 صفحة إسلام ويب 8938 إحالة أبو داود الحراني اسمه سليمان بن سيف مغطى بالراوي 1645 وبين 8085 و8086 الكسر 835 صفحة إسلام ويب 8939 إحالة أبو داود الحفري اسمه عمر بن سعد مغطى بالراوي 1215 وبين 8085 و8086 الكسر 836 صفحة إسلام ويب 8940 إحالة أبو داود الطيالسي اسمه سليمان بن داود مغطى بالراوي 97 وبين 8085 و8086 الكسر 837 صفحة إسلام ويب 8941 وهم أبو داود عن أبي سعيد صوابه داود السراج مغطى بالراوي 3112 وبين 8085 و8086 الكسر 838 صفحة إسلام ويب 8942 إحالة أبو الدرداء اسمه عويمر مغطى بالراوي 270 وبين 8085 و8086 الكسر 839 صفحة إسلام ويب 8943 إحالة أبو الدهماء العدوي اسمه قرفة بن بهيس مغطى بالراوي 5994 وبين 8086 و8087 الكسر 840 صفحة إسلام ويب 8945 إحالة أبو دوس اليحصبي اسمه عثمان بن عبيد مغطى بالراوي 5215 وبين 8086 و8087 الكسر 841 صفحة إسلام ويب 8946 إحالة أبو ذبيان التميمي اسمه خليفة بن كعب مغطى بالراوي 3052 والجديد السادس عشر المدخل 8089 أبو راشد عن عمار مكتوب بالراوي 7989 في الجزء د وحدودية 495 المداخل 8090 إلى 8110 ستة عشر جديدا 7990 إلى 8005 وأربع مغطاة المدخل 8090 أبو رافع القبطي مغطى بالراوي 361 والمدخل 8099 أبو رفاعة العدوي مغطى بالراوي 472 والمدخل 8102 أبو رمثة مغطى بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى بالراوي 684 ومؤجلة واحدة المدخل 8094 أبو رجاء مولى أبي بكر الصديق رقمها 287 بلا جسم والجديد السادس عشر فيها المدخل 8110 أبو زيد عن أبي المغيرة مكتوب بالراوي 8005 و', 'C': 'والمغطاة الواحدة في مدى الدفعة من المدخل 8073 إلى المدخل 8089 هي المدخل 8087 أبو ذر الغفاري مغطاة مكتوبة بالراوي 269 ولا مؤجلة بالاسم في المدى والمؤجلون الفعّالون 283 والتالي 287 وحدودية الدفعة 495 تبدأ بالمدخل 8090 أبو رافع القبطي مغطى مكتوبا بالراوي 361 وأول جددها المدخل 8091 أبو رافع غير منسوب جديدا متوقعا بالراوي 7990 وتنتهي بالمدخل 8110 أبو زيد عن أبي المغيرة جديدا سادس عشر متوقعا بالراوي 8005 وفيها المغطاة 8099 أبو رفاعة العدوي مغطاة مكتوبة بالراوي 472 والمغطاة 8102 أبو رمثة مغطاة مكتوبة بالراوي 383 والمغطاة 8103 أبو زرعة بن عمرو بن جرير مغطاة مكتوبة بالراوي 684 والمؤجلة الواحدة المدخل 8094 أبو رجاء مولى أبي بكر الصديق مؤجلة بالاسم 287 بلا جسم والمؤجلون قبلها 283 والتالي 287 وبعدها 284 والتالي 288 و', 'D': 'والمغطاة واحدة في مدى الدفعة فالمداخل 8073 إلى 8089 سبعة عشر مدخلا ستة عشر جديدا ومغطاة واحدة المدخل 8087 أبو ذر الغفاري مغطى بالراوي 269 وصفر مؤجلة والكسور 817 إلى 841 داخل المدى في تنبيهات جيرانها وحدودية الدفعة 495 المداخل 8090 إلى 8110 واحد وعشرون مدخلا ستة عشر جديدا وأربع مغطاة المدخل 8090 أبو رافع القبطي مغطى بالراوي 361 والمدخل 8099 أبو رفاعة العدوي مغطى بالراوي 472 والمدخل 8102 أبو رمثة مغطى بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى بالراوي 684 ومؤجلة واحدة المدخل 8094 أبو رجاء مولى أبي بكر الصديق مؤجل بالاسم رقم 287 بلا جسم والسادس عشر المدخل 8110 أبو زيد عن أبي المغيرة جديد متوقع بالراوي 8005 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 282 المدخل 7986 أبو بكر بن عياش السلمي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 283 المدخل 8005 أبو بهيسة الفزاري باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 284 المدخل 8018 أبو جعفر الأنصاري آخر تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 285 المدخل 8023 أبو جعفر عن أبي سلمان عن أبي محذورة في الأذان باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 286 المدخل 8028 أبو الجويرية العبدي آخر عبد الرحمن بن مسعود تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 283 والتالي 287 و'}
TAIL_BY_N = {7974: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7975: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7976: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7977: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7978: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7979: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7980: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7981: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 561', 7982: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 562', 7983: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 562', 7984: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 562', 7985: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 562', 7986: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 562', 7987: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 563', 7988: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 564', 7989: 'والأجسام حية من مسح 494 ونص التقريب حي من الشاملة 564'}
ORDINAL = {7974: 'الأول', 7975: 'الثاني', 7976: 'الثالث', 7977: 'الرابع', 7978: 'الخامس', 7979: 'السادس', 7980: 'السابع', 7981: 'الثامن', 7982: 'التاسع', 7983: 'العاشر', 7984: 'الحادي عشر', 7985: 'الثاني عشر', 7986: 'الثالث عشر', 7987: 'الرابع عشر', 7988: 'الخامس عشر', 7989: 'السادس عشر'}
EXTRA_B = [817, 818, 819, 820, 821, 822, 823, 824, 825, 826, 827, 828, 829, 830, 831, 832, 833, 834, 835, 836, 837, 838, 839, 840, 841]
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert TAIL_BY_N[rec["n"]] in _num["note"] and _num["note"].endswith(TAIL_BY_N[rec["n"]]), \
        (rec["n"], "batch tail missing/wrong")
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    assert "هذا هو الجديد %s في الدفعة" % ORDINAL[rec["n"]] in _num["note"], \
        (rec["n"], "ordinal marker wrong")

# Deslash guard.
_SLASH_RE = re.compile(r"(\d+)/(\d+)")
def _deslash(note):
    while _SLASH_RE.search(note):
        note = _SLASH_RE.sub(r"\1 و\2", note)
    return note
for rec in records:
    _num = rec["alerts"][0]
    assert _num["name"] == "ترقيم تراجم المزي والتقريب", (rec["n"], _num["name"])
    if "/" in _num["note"]:
        _num["note"] = _deslash(_num["note"])
        print(f"DESLASH {rec['n']}: numbering-note tail deslashed")

for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    _ci = _num["note"].find(PART_CLAUSE[p]) + len(PART_CLAUSE[p])
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_num["note"].find(PART_CLAUSE[p]):_ni]
    assert "283" in _seg and "287" in _seg, (rec["n"], "deferred clause missing/incomplete")
print("COVERED/DEFERRED clause + active/next in all 16 notes")

# (coordinator, batch 494): Companion(s) may have the Prophet as shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-SHAYKH {rec['n']}: Companion, Prophet in shuyukh box")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7974: (8073, 7337, 8908, 561, 736, 1571), 7975: (8074, 7338, 8909, 561, 736, 1571), 7976: (8075, 7339, 8910, 561, 736, 1571), 7977: (8076, 7340, 8913, 561, 736, 1573), 7978: (8077, 7341, 8915, 561, 736, 1574), 7979: (8078, 7342, 8916, 561, 736, 1574), 7980: (8079, 7343, 8921, 561, 736, 1578), 7981: (8080, 7344, 8922, 561, 736, 1578), 7982: (8081, 7345, 8923, 562, 736, 1578), 7983: (8082, 7346, 8925, 562, 736, 1579), 7984: (8083, 7347, 8927, 562, 736, 1580), 7985: (8084, 7348, 8929, 562, 736, 1581), 7986: (8085, 7349, 8933, 562, 736, 1584), 7987: (8086, 7350, 8944, 563, 736, 1594), 7988: (8088, 7352, 8948, 564, 736, 1596), 7989: (8089, 7353, 8949, 564, 736, 1596)}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off, iwoff = MAP[n]
    assert entry - off == tk and tk + iwoff == iw, (n, "offset arithmetic")
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) == 5, (n, "alerts != 5")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() in (HISTORY + " و", HISTORY, HISTORY_PREV_NORM + " و", HISTORY_PREV_NORM), (n, "draft history is not canonical HISTORY (494) or its predecessor (495 parts)")
    note = note[:s] + HISTORY + " و" + note[e:]
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale 525 survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "525 part C missing")
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 2698 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 2698 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 2243 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "283" in _seg and "287" in _seg, (n, "deferred clause missing")
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله" or prev == "النبي محمد", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    _first, _last = rec["chain"][0], rec["chain"][-1]
    assert _first in _sh or _first == "رسول الله" or _first == "النبي محمد" or _first == rec["name"], (n, "chain first not in shuyukh")
    assert _last in _ta or _last == rec["name"] or _last == "رسول الله" or _last == "النبي محمد", (n, "chain last not in talamid")
    for s_ in rec["shuyukh"] + rec["talamid"]:
        assert s_["status"] in ("thabit", "mukhtalaf", "mursal"), (n, s_)
    fl = full_lists[str(n)]
    rec["shuyukh_full"] = copy.deepcopy(fl["shuyukh"])
    rec["talamid_full"] = copy.deepcopy(fl["talamid"])
    full_sh = [s["name"] for s in rec["shuyukh_full"]]
    full_ta = [t["name"] for t in rec["talamid_full"]]
    for kind, flist, bx in (("shuyukh", full_sh, _sh), ("talamid", full_ta, _ta)):
        idx = [flist.index(b) for b in bx]
        assert idx == sorted(idx), (n, kind, "box order violates al-Mizzi order")
    drop_sh = [x for x in full_sh if x not in _sh]
    drop_ta = [x for x in full_ta if x not in _ta]
    dropped_status = {s["name"]: s["status"] for s in rec["shuyukh_full"] + rec["talamid_full"]}
    nonthabit_dropped = [x for x in drop_sh + drop_ta if dropped_status[x] != "thabit"]
    if nonthabit_dropped:
        print(f"  NOTE {n}: dropped non-thabit (documented): {[(x, dropped_status[x]) for x in nonthabit_dropped]}")
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no lists alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in lists alert")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "aba in lists alert")
    for a in rec["alerts"]:
        for field in ("name", "note"):
            v = a[field]
            assert "=" not in v and "#" not in v and "/" not in v, (n, a["name"], field)
        assert a["name"] and a["note"], (n, "empty alert")
    assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, rec["alerts"][-1]["name"])
    trec = copy.deepcopy(rec)
    del trec["shuyukh_full"], trec["talamid_full"]
    trimmed.append(trec)
    frec = copy.deepcopy(rec)
    frec["shuyukh"] = frec.pop("shuyukh_full")
    frec["talamid"] = frec.pop("talamid_full")
    full.append(frec)
    print(f"{n}: entry {entry} TK {tk} IW {iw} Shamela {sh} | sh {len(_sh)}/{len(full_sh)} "
          f"ta {len(_ta)}/{len(full_ta)} dropped {len(drop_sh)+len(drop_ta)} alerts {len(rec['alerts'])} "
          f"hi {rec['hi']} chain {len(rec['chain'])}")

def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY + " و" or list(spans)[0].rstrip() == HISTORY, "history span is not canonical"
print("HISTORY identical in all 16 (previous + new sentences, hashes normalised)")

def _scan(o, path):
    if isinstance(o, str):
        assert "=" not in o and "#" not in o, (path, o[:120])
    elif isinstance(o, dict):
        for k, v in o.items():
            _scan(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            _scan(v, "%s[%d]" % (path, i))
for r in trimmed + full:
    _scan(r, str(r["n"]))
print("SCAN: no equals sign and no hash sign in any string value of the 16 records")

_jarh = {"literal": 0, "formulated": 0, "unmentioned": 0}
_hadith = {"text": 0, "topic": 0, "none": 0}
_deaths = {"numeric": 0, "textual": 0, "none": 0}
JARH_LITERAL = {7974, 7979, 7981, 7983, 7984, 7988}
JARH_FORMULATED = {7989}
JARH_UNKNOWN = {7975, 7976, 7977, 7978, 7980, 7982, 7985, 7986, 7987}
HADITH_TEXT = {7975, 7981, 7982, 7983, 7984}
HADITH_TOPIC = {7977, 7978, 7980, 7985, 7986, 7989}
HADITH_NONE = {7974, 7976, 7979, 7987, 7988}
DEATH_NUMERIC = {7974}
DEATH_TEXTUAL = {7984}
DEATH_UNKNOWN = set(range(7974, 7990)) - DEATH_NUMERIC - DEATH_TEXTUAL
for r in trimmed:
    if r["n"] in JARH_UNKNOWN:
        assert r["jarh"].startswith("غير مذكور"), r["n"]
        _jarh["unmentioned"] += 1
    elif r["n"] in JARH_FORMULATED:
        _jarh["formulated"] += 1
    else:
        assert r["n"] in JARH_LITERAL, r["n"]
        _jarh["literal"] += 1
    if r["n"] in HADITH_NONE:
        assert r["hadith"].startswith("لم يرد في ترجمته عند المزي حديث"), (r["n"], r["hadith"][:80])
        _hadith["none"] += 1
    elif r["n"] in HADITH_TOPIC:
        _hadith["topic"] += 1
    else:
        assert r["n"] in HADITH_TEXT, r["n"]
        _hadith["text"] += 1
    if r["n"] in DEATH_UNKNOWN:
        assert r["death"] == "غير مذكورة", (r["n"], r["death"])
        _deaths["none"] += 1
    elif r["n"] in DEATH_NUMERIC:
        assert re.search(r"\d", r["death"]) or "سنة" in r["death"], (r["n"], r["death"])
        _deaths["numeric"] += 1
    else:
        assert r["n"] in DEATH_TEXTUAL, r["n"]
        _deaths["textual"] += 1
_full_sh = sum(len(r["shuyukh"]) for r in full)
_full_ta = sum(len(r["talamid"]) for r in full)
_box_sh = sum(len(r["shuyukh"]) for r in trimmed)
_box_ta = sum(len(r["talamid"]) for r in trimmed)
_alerts = sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"])
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"])
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"])
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta)
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"],
        _hadith["text"], _hadith["topic"], _hadith["none"],
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (6, 1, 9, 5, 6, 5, 1, 1, 14)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (37, 45, 31, 37), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", f"batch{BATCH}.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", f"batch{BATCH}_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print(f"ASSEMBLE{BATCH} OK")

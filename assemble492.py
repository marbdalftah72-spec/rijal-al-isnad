#!/usr/bin/env python3
"""assemble492.py — assembles data/batch492.json + data/full_lists_archive/batch492_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/492/survey492.md): entries 8040-8055 = 16 new (7942-7957)
+ 0 covered + 0 deferred; deferred active 283, next 287.
Breaks 456-2475 (2020 items; new 2327-2475 recorded in 492,
positions in batch 517 range; in-range recorded breaks 763-782
cited again by part B after the span).
GATE (coordinator instruction for this run): the four parts are complete
(draft.json + full_lists.json + notes.md in tmp/492/{A,B,C,D}/, untouched
for over 20 minutes) and data/batch492.json did not exist; no render/merge
and no other batch is touched here.
STEP 0: BREAKS_492.json still carries break 525 stale in part B wording
(correct part C), parentheses in breaks 1475, 1486, 1496, 1528, 1572, and
colon/period/semicolon in break items (tofu in visible fields);
drafts already carry the normalised forms. Normalised IN MEMORY only;
source files untouched. BREAKS_492 = BREAKS_491 + new breaks exactly.
Trailing deferred-entry tails after break entry pairs are preserved verbatim.
STEP 0b: HISTORY_492.txt carries two hash signs (deferred 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Part C dropped the two
asterisks of the new history tail (after the two laqab chapter heads);
FIX 1 restores them in memory to the canonical HISTORY_492 form so the
history span is identical in all 16; stored file untouched.
SPAN: break spans rebuilt from BREAKS_492.json with distances recomputed
per narrator using the part D dist_phrase (embedded below, since batch 492
has no numbering492.py); nominative exact-tens variants in other parts
are unified (documented in audit).
Expected tallies (survey + part notes, asserted below): jarh/hadith/deaths
(3, 3, 10, 6, 3, 7, 2, 1, 13); relations full/box (54, 42, 35, 31);
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 492
FIRST, LAST = 7942, 7957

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

# FIX 1 (coordinator): part C dropped the two asterisks of the new
# history tail; restore them in memory to the canonical form (STEP 0b).
for _r in records:
    if part_of[_r["n"]] == "C":
        _note = _r["alerts"][0]["note"]
        assert _note.count("وفصل من الألقاب أبو الأحوص") == 1, _r["n"]
        assert _note.count("وفصل آخر من الألقاب البابلتي") == 1, _r["n"]
        _note = _note.replace("وفصل من الألقاب أبو الأحوص", "وفصل من الألقاب * أبو الأحوص")
        _note = _note.replace("وفصل آخر من الألقاب البابلتي", "وفصل آخر من الألقاب * البابلتي")
        _r["alerts"][0]["note"] = _note
print("FIX 1: part C history asterisks restored to canonical HISTORY_492 form")

# No covered and no deferred entry in 8040-8055 (survey492 composition).
for rec in records:
    _note = rec["alerts"][0]["note"]
    assert "283" in _note and "287" in _note, (rec["n"], "active/next missing")
print("DEFERRED active/next tokens present in all 16 notes; 0 covered, 0 deferred in range")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp", str(BATCH), "HISTORY_491.txt"), encoding="utf-8").read().strip()
HISTORY_STORED = open(os.path.join(ROOT, "tmp", str(BATCH), f"HISTORY_{BATCH}.txt"), encoding="utf-8").read().strip()
assert HISTORY_STORED.startswith(HISTORY_PREV), "HISTORY must start with previous HISTORY verbatim"
assert HISTORY_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_STORED and "المؤجل #262" in HISTORY_STORED and "(TK 6947)" in HISTORY_STORED, \
    "STEP 0b: stored HISTORY expected to carry two hashes + (TK 6947) (normalised in memory)"
HISTORY = (HISTORY_STORED.replace("المؤجل #270", "المؤجل 270")
           .replace("المؤجل #262", "المؤجل 262")
           .replace("(TK 6947)", "برقم الترجمة 6947"))
assert "#" not in HISTORY and "TK" not in HISTORY
print("HISTORY stored (hashes + TK parens normalised in memory) canonical")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# dist_phrase embedded verbatim from tmp/492/D/build_draft.py (no numbering492.py in 492)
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
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), f"BREAKS_{BATCH}.json"), encoding="utf-8"))
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), "BREAKS_491.json"), encoding="utf-8"))
assert len(_BREAKS) == 2020 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 2475
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 2327} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(2327, 2475 + 1))
assert [int(k) for k, v in _BREAKS.items() if "(" in v] == [1475, 1486, 1496, 1528, 1572], \
    "STEP 0: parentheses only in the five documented old break items"
assert not [k for k, v in _BREAKS.items() if "\ufffd" in v], "STEP 0: no replacement character in breaks (598 safeguard no-op)"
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
    if num in (1475, 1486, 1496, 1528, 1572):
        text = text.replace("(", "").replace(")", "")
        assert "(" not in text and ")" not in text, num
    # STEP 0 (batch 492): colon/period/semicolon in break items are tofu
    # in visible fields; drafts carry them removed. Normalise in memory.
    if ":" in text or "." in text or ";" in text:
        text = text.replace(" : ", " ").replace(" . ", " ").replace(" ; ", " ")
        assert ":" not in text and "." not in text and ";" not in text, num
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 2020 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 2475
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

PART_CLAUSE = {'A': 'ولا مغطى ولا مؤجل بالاسم في مدى الدفعة من المدخل 8040 إلى المدخل 8055 والمؤجلون الفعالون 283 والتالي 287 وأبو', 'B': 'والمغطاة في الدفعة لا مدخل مغطى من 8040 إلى 8055 والمؤجلة لا مدخل مؤجل فيها والمؤجلون النشطون 283 والمؤجل التالي 287 وبين 8040 و8041 الكسر 763 صفحة إسلام ويب 8822 إحالة أبو حذيفة الأرحبي اسمه سلمة بن صهيب مغطى بالراوي 3649 وبين 8040 و8041 الكسر 764 صفحة إسلام ويب 8823 إحالة أبو حذيفة النهدي اسمه موسى بن مسعود مغطى بالراوي 1279 وبين 8043 و8044 الكسر 765 صفحة إسلام ويب 8827 إحالة أبو حرمل العامري ويقال أبو حومل يأتي في الكنى هدفه مستقبلي وبين 8043 و8044 الكسر 766 صفحة إسلام ويب 8828 إحالة أبو حرملة الأسلمي اسمه عبد الرحمن بن حرملة مغطى بالراوي 4693 وبين 8044 و8045 الكسر 767 صفحة إسلام ويب 8830 إحالة أبو حرة البصري اسمه واصل بن عبد الرحمن مغطى بالراوي 7440 وبين 8044 و8045 الكسر 768 صفحة إسلام ويب 8831 إحالة أبو حرة الرقاشي اسمه حنيفة مغطى بالراوي 2935 وبين 8044 و8045 الكسر 769 صفحة إسلام ويب 8832 إحالة أبو حريز الأزدي اسمه عبد الله بن الحسين مغطى بالراوي 4241 وبين 8045 و8046 الكسر 770 صفحة إسلام ويب 8834 إحالة أبو حريز أو حريز بالشك تقدم فيمن اسمه حريز مغطى بالراوي 2577 وبين 8045 و8046 الكسر 771 صفحة إسلام ويب 8835 إحالة أبو حريز مولى معاوية تقدم فيمن اسمه حريز مغطى بالراوي 2576 وبين 8045 و8046 الكسر 772 صفحة إسلام ويب 8836 إحالة أبو حزرة المدني القاص اسمه يعقوب بن مجاهد هدفه المدخل 7831 جديد متوقع في الدفعة 481 وبين 8047 و8048 الكسر 773 صفحة إسلام ويب 8839 إحالة أبو حسان العامري اسمه أفلت بن خليفة مغطى بالراوي 2059 وبين 8047 و8048 الكسر 774 صفحة إسلام ويب 8840 إحالة أبو حسان القيسي اسمه خالد بن غلاق مغطى بالراوي 2997 وبين 8047 و8048 الكسر 775 صفحة إسلام ويب 8841 إحالة أبو الحسن التيمي الصائغ اسمه مهاجر أبو الحسن مغطى بالراوي 7067 وبين 8049 و8050 الكسر 776 صفحة إسلام ويب 8844 إحالة أبو الحسن المزني اسمه عبيد بن الحسن مغطى بالراوي 5107 وبين 8049 و8050 الكسر 777 صفحة إسلام ويب 8845 إحالة أبو الحسن الميموني اسمه عبد الملك بن عبد الحميد مغطى بالراوي 1640 وبين 8043 و8044 الكسر 778 صفحة إسلام ويب 8829 ترجمة أبو حرملة الشيباني اسمه حرملة بن إياس مرقمة في تهذيب الكمال 7307 بلا مدخل تقريب مغطى بالراوي 2564 وبين 8053 و8054 الكسر 779 صفحة إسلام ويب 8851 إحالة أبو الحسين العكلي اسمه زيد بن الحباب مغطى بالراوي 1206 وبين 8053 و8054 الكسر 780 صفحة إسلام ويب 8852 إحالة أبو حصين بن أحمد بن عبد الله بن يونس اسمه عبد الله مغطى بالراوي 4185 وبين 8054 و8055 الكسر 781 صفحة إسلام ويب 8854 إحالة أبو حصين الأسدي اسمه عثمان بن عاصم مغطى بالراوي 806 وبين 8054 و8055 الكسر 782 صفحة إسلام ويب 8855 إحالة أبو الحصين الحجري اسمه الهيثم بن شفي مغطى بالراوي 7431 والجديد السادس عشر المدخل 8055 أبو الحصين الفلسطيني مكتوب بالراوي 7957 في الجزء د وأبو', 'C': 'ولا مغطاة ولا مؤجلة بالاسم في مدى الدفعة من المدخل 8040 إلى المدخل 8055 والمؤجلون الفعّالون 283 والتالي 287 وأبو', 'D': 'ولا مغطاة ولا مؤجلة في مدى الدفعة فالمداخل 8040 إلى 8055 ستة عشر مدخلا ستة عشر جديدا والكسور 763 إلى 782 داخل المدى في تنبيهات جيرانها والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 282 المدخل 7986 أبو بكر بن عياش السلمي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 283 المدخل 8005 أبو بهيسة الفزاري باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 284 المدخل 8018 أبو جعفر الأنصاري آخر تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 285 المدخل 8023 أبو جعفر عن أبي سلمان عن أبي محذورة في الأذان باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 286 المدخل 8028 أبو الجويرية العبدي آخر عبد الرحمن بن مسعود تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 283 والتالي 287 وأبو'}
TAIL_BY_N = {7942: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7943: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7944: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7945: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7946: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7947: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7948: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7949: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 557', 7950: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7951: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7952: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7953: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7954: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7955: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7956: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558', 7957: 'والأجسام حية من مسح 492 ونص التقريب حي من الشاملة 558'}
ORDINAL = {7942: 'الأول', 7943: 'الثاني', 7944: 'الثالث', 7945: 'الرابع', 7946: 'الخامس', 7947: 'السادس', 7948: 'السابع', 7949: 'الثامن', 7950: 'التاسع', 7951: 'العاشر', 7952: 'الحادي عشر', 7953: 'الثاني عشر', 7954: 'الثالث عشر', 7955: 'الرابع عشر', 7956: 'الخامس عشر', 7957: 'السادس عشر'}
EXTRA_B = [763, 764, 765, 766, 767, 768, 769, 770, 771, 772, 773, 774, 775, 776, 777, 778, 779, 780, 781, 782]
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

# (coordinator, batch 492): Companion 7942 has the Prophet as shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-SHAYKH {rec['n']}: Companion, Prophet in shuyukh box")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7942: (8040, 7303, 8821, 557, 737, 1518), 7943: (8041, 7304, 8824, 557, 737, 1520), 7944: (8042, 7305, 8825, 557, 737, 1520), 7945: (8043, 7306, 8826, 557, 737, 1520), 7946: (8044, 7308, 8833, 557, 736, 1525), 7947: (8045, 7309, 8837, 557, 736, 1528), 7948: (8046, 7310, 8838, 557, 736, 1528), 7949: (8047, 7311, 8842, 557, 736, 1531), 7950: (8048, 7312, 8843, 558, 736, 1531), 7951: (8049, 7313, 8846, 558, 736, 1533), 7952: (8050, 7314, 8847, 558, 736, 1533), 7953: (8051, 7315, 8848, 558, 736, 1533), 7954: (8052, 7316, 8849, 558, 736, 1533), 7955: (8053, 7317, 8850, 558, 736, 1533), 7956: (8054, 7318, 8853, 558, 736, 1535), 7957: (8055, 7319, 8856, 558, 736, 1537)}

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
    assert note[s:e].rstrip() == HISTORY + " و" or note[s:e].rstrip() == HISTORY, (n, "draft history is not canonical HISTORY")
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
    assert sorted(_nums) == list(range(456, 2475 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 2475 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 2020 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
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
JARH_LITERAL = {7948, 7954, 7956}
JARH_FORMULATED = {7944, 7945, 7951}
JARH_UNKNOWN = {7942, 7943, 7946, 7947, 7949, 7950, 7952, 7953, 7955, 7957}
HADITH_TEXT = {7942, 7944, 7945, 7946, 7951, 7955}
HADITH_TOPIC = {7953, 7954, 7957}
HADITH_NONE = {7943, 7947, 7948, 7949, 7950, 7952, 7956}
DEATH_NUMERIC = {7944, 7948}
DEATH_TEXTUAL = {7942}
DEATH_UNKNOWN = {7943, 7945, 7946, 7947, 7949, 7950, 7951, 7952, 7953, 7954, 7955, 7956, 7957}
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
        assert re.search(r"\d", r["death"]) or "سنة" in r["death"], (r["n"], r["death"])  # 7944 numeric death worded in words (108/109)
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (3, 3, 10, 6, 3, 7, 2, 1, 13)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (54, 42, 35, 31), (_full_sh, _full_ta, _box_sh, _box_ta)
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

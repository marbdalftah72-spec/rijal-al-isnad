#!/usr/bin/env python3
"""assemble493.py — assembles data/batch493.json + data/full_lists_archive/batch493_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/493/survey493.md): entries 8056-8072 = 16 new (7958-7973)
+ 1 covered (8065 Abu Humayd al-Saidi <- 354) + 0 deferred; deferred active
283, next 287.
Breaks 456-2625 (2170 items; new 2476-2625 recorded in 493,
positions in batch 517 range; in-range recorded breaks 786-815
cited again by part B after the span).
GATE (coordinator instruction for this run): the four parts are complete
(draft.json + full_lists.json + notes.md in tmp/493/{A,B,C,D}/, untouched
for over 20 minutes) and data/batch493.json did not exist; assembly is
complete through 492 (last narrator 7957); no render/merge and no other
batch is touched here.
STEP 0: BREAKS_493.json still carries break 525 stale in part B wording
(correct part C), parentheses in breaks 1475, 1486, 1496, 1528, 1572, and
colon/period/semicolon in older break items (tofu in visible fields);
drafts already carry the normalised forms. Normalised IN MEMORY only;
source files untouched. BREAKS_493 = BREAKS_492 + new breaks exactly.
Trailing deferred-entry tails after break entry pairs are preserved verbatim.
STEP 0b: HISTORY_493.txt carries two hash signs (deferred 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Part C dropped the two
asterisks of the laqab chapter heads and the four dash forms of the new
history tail (cleaned as visible-field chars in its build); FIX 1 restores
them in memory to the canonical HISTORY_493 form so the history span is
identical in all 16 (492 precedent: canonical text wins, stars/dashes of
break items likewise restored by the span rebuild); stored file untouched.
SPAN: break spans rebuilt from BREAKS_493.json with distances recomputed
per narrator using the part D dist_phrase (embedded below, since batch 493
has no numbering493.py); nominative exact-tens variants in other parts
are unified (documented in audit).
Expected tallies (survey + part notes, asserted below): jarh/hadith/deaths
(4, 1, 11, 7, 3, 6, 0, 0, 16); relations full/box (42, 29, 26, 26);
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 493
FIRST, LAST = 7958, 7973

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
print("FIX 1: part C history asterisks + dash forms restored to canonical HISTORY_493 form")

# One covered entry (8065 <- 354) and no deferred entry in 8056-8072
# (survey493 composition); covered clause asserted per part below.
for rec in records:
    _note = rec["alerts"][0]["note"]
    assert "283" in _note and "287" in _note, (rec["n"], "active/next missing")
print("DEFERRED active/next tokens present in all 16 notes; 1 covered (8065), 0 deferred in range")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp", str(BATCH), "HISTORY_492.txt"), encoding="utf-8").read().strip()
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
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), f"BREAKS_{BATCH}.json"), encoding="utf-8"))
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), "BREAKS_492.json"), encoding="utf-8"))
assert len(_BREAKS) == 2170 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 2625
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 2476} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(2476, 2625 + 1))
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
    # STEP 0 (batch 493): colon/period/semicolon in break items are tofu
    # in visible fields; drafts carry them removed. Normalise in memory.
    if ":" in text or "." in text or ";" in text:
        text = text.replace(" : ", " ").replace(" . ", " ").replace(" ; ", " ")
        assert ":" not in text and "." not in text and ";" not in text, num
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 2170 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 2625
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

PART_CLAUSE = {'A': 'والمغطى في مدى الدفعة المدخل 8065 أبو حميد الساعدي مغطى بالراوي 354 ولا مؤجل بالاسم في مدى الدفعة من المدخل 8056 إلى المدخل 8072 والمؤجلون الفعالون 283 والتالي 287 وحدودية الدفعة التالية 494 من المدخل 8073 أبو خالد الوالبي جديدا بالراوي 7974 إلى المدخل 8089 أبو راشد عن عمار جديدا بالراوي 7989 السادس عشر وفيها المدخل 8087 أبو ذر الغفاري مغطى بالراوي 269 و', 'B': 'والمغطاة في الدفعة المدخل 8065 أبو حميد الساعدي مغطى بالراوي 354 والمؤجلة لا مدخل مؤجل فيها والمؤجلون النشطون 283 والمؤجل التالي 287 وبين 8057 و8058 الكسر 786 صفحة إسلام ويب 8862 إحالة أبو حفص الصيرفي الفلاس اسمه عمرو بن علي مغطى بالراوي 127 وبين 8058 و8059 الكسر 787 صفحة إسلام ويب 8864 إحالة أبو حفصة الحبشي اسمه حبيش بن شريح مغطى بالراوي 2524 وبين 8058 و8059 الكسر 788 صفحة إسلام ويب 8865 إحالة أبو الحكم البجلي اسمه عبد الرحمن بن أبي نعم مغطى بالراوي 697 وبين 8059 و8060 الكسر 789 صفحة إسلام ويب 8867 إحالة أبو الحكم السلمي اسمه عمران بن الحارث مغطى بالراوي 5686 وبين 8059 و8060 الكسر 790 صفحة إسلام ويب 8868 إحالة أبو الحكم العنزي البصري اسمه زيد بن أبي الشعثاء مغطى بالراوي 3369 وبين 8059 و8060 الكسر 791 صفحة إسلام ويب 8869 إحالة أبو الحكم العنزي الواسطي اسمه سيار مغطى بالراوي 805 وبين 8060 و8061 الكسر 792 صفحة إسلام ويب 8871 وهم أبو الحكم يوسف هدفه المدخل 7859 يوسف بن الحكم جديد متوقع في الدفعة 483 وبين 8062 و8063 الكسر 793 صفحة إسلام ويب 8874 إحالة أبو حمان هو حمان مغطى بالراوي 2873 وبين 8063 و8064 الكسر 794 صفحة إسلام ويب 8876 إحالة أبو حمزة بن سليم الرستني اسمه عيسى بن سليم مغطى بالراوي 5795 وبين 8063 و8064 الكسر 795 صفحة إسلام ويب 8877 إحالة أبو حمزة الأعور القصاب اسمه ميمون مغطى بالراوي 7172 وبين 8063 و8064 الكسر 796 صفحة إسلام ويب 8878 إحالة أبو حمزة البصري اسمه عبد الله بن جابر مغطى بالراوي 4215 وبين 8063 و8064 الكسر 797 صفحة إسلام ويب 8879 إحالة أبو حمزة الثمالي اسمه ثابت بن أبي صفية مغطى بالراوي 2276 وبين 8063 و8064 الكسر 798 صفحة إسلام ويب 8880 إحالة أبو حمزة السكري اسمه محمد بن ميمون مغطى بالراوي 1045 وبين 8063 و8064 الكسر 799 صفحة إسلام ويب 8881 إحالة أبو حمزة الصيرفي اسمه سوار بن داود مغطى بالراوي 3785 وبين 8063 و8064 الكسر 800 صفحة إسلام ويب 8882 إحالة أبو حمزة العطار اسمه إسحاق بن الربيع مغطى بالراوي 1910 وبين 8063 و8064 الكسر 801 صفحة إسلام ويب 8883 إحالة أبو حمزة القصاب اسمه عمران بن أبي عطاء مغطى بالراوي 803 وبين 8063 و8064 الكسر 802 صفحة إسلام ويب 8884 إحالة أبو حمزة مولى الأنصار اسمه طلحة بن يزيد مغطى بالراوي 4059 وبين 8063 و8064 الكسر 803 صفحة إسلام ويب 8885 إحالة أبو حمزة جار شعبة اسمه عبد الرحمن بن عبد الله المازني مغطى بالراوي 4767 وبين 8063 و8064 الكسر 804 صفحة إسلام ويب 8886 إحالة أبو حمزة اسمه سيار الكوفي مغطى بالراوي 3811 وبين 8065 و8066 الكسر 805 صفحة إسلام ويب 8889 إحالة أبو حميد العوهي اسمه أحمد بن محمد بن المغيرة مغطى بالراوي 1720 وبين 8065 و8066 الكسر 806 صفحة إسلام ويب 8890 إحالة أبو حميد المصيصي اسمه عبد الله بن محمد بن تميم مغطى بالراوي 4479 وبين 8067 و8068 الكسر 807 صفحة إسلام ويب 8893 إحالة أبو حنيفة الكوفي الفقيه اسمه النعمان بن ثابت مغطى بالراوي 44 وبين 8067 و8068 الكسر 808 صفحة إسلام ويب 8894 إحالة أبو الحواري العمي اسمه زيد بن الحواري مغطى بالراوي 3363 وبين 8067 و8068 الكسر 809 صفحة إسلام ويب 8895 إحالة أبو الحوراء السعدي اسمه ربيعة بن شيبان مغطى بالراوي 3187 وبين 8068 و8069 الكسر 810 صفحة إسلام ويب 8897 إحالة أبو الحويرث الزرقي اسمه عبد الرحمن بن معاوية مغطى بالراوي 4830 وبين 8069 و8070 الكسر 811 صفحة إسلام ويب 8899 إحالة أبو حي المؤذن اسمه شداد بن حي مغطى بالراوي 3836 وبين 8069 و8070 الكسر 812 صفحة إسلام ويب 8900 إحالة أبو حيان التيمي اسمه يحيى بن سعيد بن حيان مغطى بالراوي 7566 وبين 8070 و8071 الكسر 813 صفحة إسلام ويب 8902 إحالة أبو حية الكلبي اسمه حي مغطى بالراوي 2948 وبين 8070 و8071 الكسر 814 صفحة إسلام ويب 8903 إحالة أبو حيوة الحضرمي اسمه شريح بن يزيد مؤجل بالاسم رقم 96 وبين 8070 و8071 الكسر 815 صفحة إسلام ويب 8904 إحالة أبو خالد الأحمر اسمه سليمان بن حيان مغطى بالراوي 171 والجديد السادس عشر المدخل 8072 أبو خالد الدالاني الأسدي مكتوب بالراوي 7973 في الجزء د وحدودية 494 المداخل 8073 إلى 8089 ستة عشر جديدا 7974 إلى 7989 ومغطاة واحدة المدخل 8087 أبو ذر الغفاري مغطى بالراوي 269 ولا مؤجلة فيها والجديد السادس عشر فيها المدخل 8089 أبو راشد عن عمار مكتوب بالراوي 7989 و', 'C': 'والمغطاة الواحدة في مدى الدفعة من المدخل 8056 إلى المدخل 8072 هي المدخل 8065 أبو حميد الساعدي مغطاة مكتوبة بالراوي 354 ولا مؤجلة بالاسم في المدى والمؤجلون الفعّالون 283 والتالي 287 وحدودية الدفعة 494 تبدأ بالمدخل 8073 أبو خالد الوالبي جديدا متوقعا بالراوي 7974 وتنتهي بالمدخل 8089 أبو راشد عن عمار جديدا سادس عشر متوقعا بالراوي 7989 وفيها المغطاة 8087 أبو ذر الغفاري مغطاة مكتوبة بالراوي 269 ولا مؤجلة فيها والمؤجلون قبلها وبعدها 283 والتالي 287 و', 'D': 'والمغطاة واحدة في مدى الدفعة فالمداخل 8056 إلى 8072 سبعة عشر مدخلا ستة عشر جديدا ومغطاة واحدة المدخل 8065 أبو حميد الساعدي مغطى بالراوي 354 وصفر مؤجلة والكسور 786 إلى 815 داخل المدى في تنبيهات جيرانها وحدودية الدفعة 494 المداخل 8073 إلى 8089 سبعة عشر مدخلا ستة عشر جديدا ومغطاة واحدة المدخل 8087 أبو ذر الغفاري مغطى بالراوي 269 وصفر مؤجلة والسادس عشر المدخل 8089 أبو راشد عن عمار جديد متوقع بالراوي 7989 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 282 المدخل 7986 أبو بكر بن عياش السلمي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 283 المدخل 8005 أبو بهيسة الفزاري باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 284 المدخل 8018 أبو جعفر الأنصاري آخر تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 285 المدخل 8023 أبو جعفر عن أبي سلمان عن أبي محذورة في الأذان باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 286 المدخل 8028 أبو الجويرية العبدي آخر عبد الرحمن بن مسعود تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 283 والتالي 287 و'}
TAIL_BY_N = {7958: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 558', 7959: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 558', 7960: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 558', 7961: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 559', 7962: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 559', 7963: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 559', 7964: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 559', 7965: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 559', 7966: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 559', 7967: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 560', 7968: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 560', 7969: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 560', 7970: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 560', 7971: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 560', 7972: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 561', 7973: 'والأجسام حية من مسح 493 ونص التقريب حي من الشاملة 561'}
ORDINAL = {7958: 'الأول', 7959: 'الثاني', 7960: 'الثالث', 7961: 'الرابع', 7962: 'الخامس', 7963: 'السادس', 7964: 'السابع', 7965: 'الثامن', 7966: 'التاسع', 7967: 'العاشر', 7968: 'الحادي عشر', 7969: 'الثاني عشر', 7970: 'الثالث عشر', 7971: 'الرابع عشر', 7972: 'الخامس عشر', 7973: 'السادس عشر'}
EXTRA_B = [786, 787, 788, 789, 790, 791, 792, 793, 794, 795, 796, 797, 798, 799, 800, 801, 802, 803, 804, 805, 806, 807, 808, 809, 810, 811, 812, 813, 814, 815]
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

# (coordinator, batch 493): 7965 (rank from al-Bukhari) has the Prophet as shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-SHAYKH {rec['n']}: Companion, Prophet in shuyukh box")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7958: (8056, 7320, 8860, 558, 736, 1540), 7959: (8057, 7321, 8861, 558, 736, 1540), 7960: (8058, 7322, 8863, 558, 736, 1541), 7961: (8059, 7323, 8866, 559, 736, 1543), 7962: (8060, 7324, 8870, 559, 736, 1546), 7963: (8061, 7325, 8872, 559, 736, 1547), 7964: (8062, 7326, 8873, 559, 736, 1547), 7965: (8063, 7327, 8875, 559, 736, 1548), 7966: (8064, 7328, 8887, 559, 736, 1559), 7967: (8066, 7330, 8891, 560, 736, 1561), 7968: (8067, 7331, 8892, 560, 736, 1561), 7969: (8068, 7332, 8896, 560, 736, 1564), 7970: (8069, 7333, 8898, 560, 736, 1565), 7971: (8070, 7334, 8901, 560, 736, 1567), 7972: (8071, 7335, 8905, 561, 736, 1570), 7973: (8072, 7336, 8906, 561, 736, 1570)}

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
    assert sorted(_nums) == list(range(456, 2625 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 2625 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 2170 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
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
JARH_LITERAL = {7959, 7965, 7971, 7973}
JARH_FORMULATED = {7972}
JARH_UNKNOWN = {7958, 7960, 7961, 7962, 7963, 7964, 7966, 7967, 7968, 7969, 7970}
HADITH_TEXT = {7959, 7962, 7963, 7965, 7967, 7971, 7972}
HADITH_TOPIC = {7958, 7960, 7970}
HADITH_NONE = {7961, 7964, 7966, 7968, 7969, 7973}
DEATH_NUMERIC = set()
DEATH_TEXTUAL = set()
DEATH_UNKNOWN = set(range(7958, 7974))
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (4, 1, 11, 7, 3, 6, 0, 0, 16)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (42, 29, 26, 26), (_full_sh, _full_ta, _box_sh, _box_ta)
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

#!/usr/bin/env python3
"""assemble495.py — assembles data/batch495.json + data/full_lists_archive/batch495_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/495/survey495.md): entries 8090-8110 = 16 new (7990-8005)
+ covered/deferred: 8090<-361, 8099<-472, 8102<-383, 8103<-684; deferred 8094 no.287; deferred after batch: 284 active, next 288.
Breaks 456-2698 (2243 items; new 2626-2698 recorded in batch 494,
positions in batch 517-518 range; in-range recorded breaks cited again
by part B after the span). For 495 the parts were built on HISTORY_493/
BREAKS_493 awaiting 494 closure: history span and break span are rebuilt
in memory from HISTORY_494/BREAKS_494 (breaks 2626-2698 NOT renumbered)
and stale awaiting-494 sentences updated in memory (FIX 2); drafts untouched.
GATE: four parts complete, untouched over 20 minutes at assembly start,
data/batch495.json did not exist; no render/merge, no PROGRESS edit.
STEP 0: stored BREAKS carries stale break 525 part-B wording, parens and
colon/period/semicolon in old and new break items (tofu in visible
fields); drafts carry normalised forms. Normalised IN MEMORY only.
STEP 0b: stored HISTORY carries two hash signs and (TK 6947) and parens
in the 494 extension tail; normalised in memory (hashes/TK as in 493,
parens removed, double spaces collapsed) to the form the drafts carry.
Part C dropped the two asterisks and four dash forms (FIX 1, 492/493
precedent). SPAN: break spans rebuilt from BREAKS_494.json with
distances recomputed per narrator (part D dist_phrase, embedded).
Expected tallies asserted below: jarh/hadith/deaths (5, 1, 10, 7, 4, 5, 0, 0, 16);
relations full/box (22, 36, 22, 30); alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 495
FIRST, LAST = 7990, 8005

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
# FIX 2 (coordinator, batch 495): parts built on 493 materials awaiting
# 494 closure; update stale sentences in memory only (survey495 caveat).
STALE_FIX = [('والترقيم على مواد 493 بانتظار إغلاق مسح 494 فلا كسور امتداد جديدة مخترعة فيه', 'والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا'), ('والترقيم على مواد 493 بانتظار إغلاق مسح 494 الجاري الذي قد يضيف كسور امتداد لم تخترع هنا', 'والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا'), ('والترقيم على مواد 493 بانتظار إغلاق مسح 494 الجاري', 'والترقيم على مواد 494 بعد إغلاق مسحها وكسورها الجديدة 2626 إلى 2698 لا يعاد ترقيمها هنا'), ('والترقيم على مواد 493 بانتظار إغلاق 494 وكسور الامتداد التي قد يضيفها مسح 494 لم تخترع', 'والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا'), ('والأجسام من ملف الأجسام الاحتياطي بانتظار وصول أجسام هذا المدى في الجلب الحي', 'والأجسام حية من مسح 495'), ('والكسور 2476 إلى 2625 حدودية في مدى الدفعة 517', 'والكسور 2626 إلى 2698 حدودية في مدى الدفعتين 517 و518')]
for _r in records:
    for _a in _r["alerts"]:
        for _old, _new in STALE_FIX:
            _a["note"] = _a["note"].replace(_old, _new)
print("FIX 2: stale awaiting-494 sentences updated to 494 materials in memory")


# Covered/deferred per survey495 composition; clause asserted per part below.
for rec in records:
    _note = rec["alerts"][0]["note"]
    assert "284" in _note and "288" in _note, (rec["n"], "active/next missing")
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

PART_CLAUSE = {'A': 'والمغطاة في مدى الدفعة المدخل 8090 أبو رافع القبطي مغطى بالراوي 361 والمدخل 8099 أبو رفاعة العدوي مغطى بالراوي 472 والمدخل 8102 أبو رمثة التميمي مغطى بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى بالراوي 684 والمؤجل بالاسم في مدى الدفعة المدخل 8094 أبو رجاء مولى أبي بكر الصديق المؤجل 287 وكان المؤجلون الفعالون قبله 283 فصاروا 284 والتالي 288 وحدودية الدفعة التالية 496 من المدخل 8111 أبو زيد شيخ لأبي الجهم جديدا بالراوي 8006 إلى المدخل 8128 أبو سعيد الحميري جديدا بالراوي 8021 السادس عشر وفيها المدخل 8122 أبو سعيد بن المعلى مغطى بالراوي 373 والمدخل 8127 أبو سعيد الخير الأنماري مؤجل بالاسم المؤجل 288 و', 'B': 'والمغطاة في الدفعة المدخل 8090 أبو رافع القبطي مغطى بالراوي 361 والمدخل 8099 أبو رفاعة العدوي مغطى بالراوي 472 والمدخل 8102 أبو رمثة البلوي مغطى بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى بالراوي 684 والمؤجلة المدخل 8094 أبو رجاء مولى أبي بكر الصديق المؤجل 287 والمؤجلون النشطون 284 والمؤجل التالي 288 وبين 8090 و8091 الكسر 843 صفحة إسلام ويب 8952 إحالة أبو رافع المدني القاص اسمه إسماعيل بن رافع مغطى بالراوي 1978 وبين 8091 و8092 الكسر 844 صفحة إسلام ويب 8954 وهم أبو رافع عن جابر صوابه عبيد الله بن عبد الرحمن بن رافع مغطى بالراوي 5067 وبين 8091 و8092 الكسر 845 صفحة إسلام ويب 8955 إحالة أبو الربيع الزهراني اسمه سليمان بن داود مغطى بالراوي 1395 وبين 8091 و8092 الكسر 846 صفحة إسلام ويب 8956 إحالة أبو الربيع السمان اسمه أشعث بن سعيد مغطى بالراوي 2043 وبين 8092 و8093 الكسر 847 صفحة إسلام ويب 8958 إحالة أبو الربيع المهري اسمه سليمان بن داود بن حماد مغطى بالراوي 3685 وبين 8093 و8095 الكسر 848 صفحة إسلام ويب 8960 إحالة أبو رجاء الحداني اسمه محمد بن سيف مغطى بالراوي 6327 والمدخل 8094 مؤجل بينهما وبين 8093 و8095 الكسر 849 صفحة إسلام ويب 8961 إحالة أبو رجاء الجزري اسمه محرز بن عبد الله مغطى بالراوي 6742 والمدخل 8094 مؤجل بينهما وبين 8093 و8095 الكسر 850 صفحة إسلام ويب 8962 إحالة أبو رجاء الخراساني الهروي اسمه عبد الله بن واقد مغطى بالراوي 4563 والمدخل 8094 مؤجل بينهما وبين 8093 و8095 الكسر 851 صفحة إسلام ويب 8963 إحالة أبو رجاء العطاردي اسمه عمران بن ملحان مغطى بالراوي 584 والمدخل 8094 مؤجل بينهما وبين 8093 و8095 الكسر 852 صفحة إسلام ويب 8964 إحالة أبو رجاء مولى أبي قلابة اسمه سلمان مغطى بالراوي 3634 والمدخل 8094 مؤجل بينهما وبين 8095 و8096 الكسر 853 صفحة إسلام ويب 8966 ترجمة أبو الرجال الأنصاري اسمه محمد بن عبد الرحمن مرقمة في تهذيب الكمال 7359 بلا مدخل تقريب مغطى بالراوي 6419 وبين 8097 و8098 الكسر 854 صفحة إسلام ويب 8969 إحالة أبو الرداد الليثي هو رداد مغطى بالراوي 3205 وبين 8098 و8099 الكسر 855 صفحة إسلام ويب 8971 إحالة أبو رزين الأسدي اسمه مسعود بن مالك مغطى بالراوي 6830 وبين 8098 و8099 الكسر 856 صفحة إسلام ويب 8972 إحالة أبو رزين العقيلي اسمه لقيط بن صبرة مغطى بالراوي 6121 وبين 8098 و8099 الكسر 857 صفحة إسلام ويب 8973 ترجمة أبو رزين عن علي مرقمة في تهذيب الكمال 7363 بلا مدخل تقريب صوابه عبد الله بن زرير مغطى بالراوي 4272 وبين 8098 و8099 الكسر 858 صفحة إسلام ويب 8974 إحالة أبو رشدين كريب مولى ابن عباس مغطى بالراوي 638 وبين 8099 و8100 الكسر 859 صفحة إسلام ويب 8976 إحالة أبو رفاعة عن أبي سعيد هو رفاعة بن عوف مغطى بالراوي 3225 وبين 8102 و8103 الكسر 860 صفحة إسلام ويب 8980 إحالة أبو رملة اسمه عامر مغطى بالراوي 4119 وبين 8102 و8103 الكسر 861 صفحة إسلام ويب 8981 إحالة أبو رهم السماعي اسمه أحزاب مغطى بالراوي 1854 وبين 8102 و8103 الكسر 862 صفحة إسلام ويب 8982 إحالة أبو رهم الغفاري اسمه كلثوم بن الحصين مغطى بالراوي 6098 وبين 8102 و8103 الكسر 863 صفحة إسلام ويب 8983 إحالة أبو رواحة الشامي اسمه يزيد بن أيهم مغطى بالراوي 7672 وبين 8102 و8103 الكسر 864 صفحة إسلام ويب 8984 إحالة أبو روح الشامي اسمه شبيب بن نعيم مغطى بالراوي 3829 وبين 8102 و8103 الكسر 865 صفحة إسلام ويب 8985 إحالة أبو روح العتكي اسمه عبد الرحمن بن قيس مغطى بالراوي 4809 وبين 8102 و8103 الكسر 866 صفحة إسلام ويب 8986 إحالة أبو روق الهمداني اسمه عطية بن الحارث مغطى بالراوي 5304 وبين 8102 و8103 الكسر 867 صفحة إسلام ويب 8987 إحالة أبو ريحانة الأزدي اسمه شمعون مغطى بالراوي 3889 وبين 8102 و8103 الكسر 868 صفحة إسلام ويب 8988 إحالة أبو ريحانة السعدي اسمه عبد الله بن مطر مغطى بالراوي 4516 وبين 8102 و8103 الكسر 869 صفحة إسلام ويب 8989 ترجمة أبو ريمة مرقمة في تهذيب الكمال 7368 بلا مدخل تقريب هدفه المدخل 8102 أبو رمثة جديد متوقع في الدفعة 495 وبين 8102 و8103 الكسر 870 صفحة إسلام ويب 8990 إحالة أبو الزاهرية الحمصي اسمه حدير بن كريب مغطى بالراوي 2550 وبين 8102 و8103 الكسر 871 صفحة إسلام ويب 8991 ترجمة أبو زايد أو أبو زيد مرقمة في تهذيب الكمال 7369 بلا مدخل تقريب هدفه أبو زيد في الكنى مستقبلا وبين 8102 و8103 الكسر 872 صفحة إسلام ويب 8992 إحالة أبو زبيد عبثر بن القاسم مغطى بالراوي 1090 وبين 8102 و8103 الكسر 873 صفحة إسلام ويب 8993 إحالة أبو الزبير المكي اسمه محمد بن مسلم مغطى بالراوي 71 وبين 8102 و8103 الكسر 874 صفحة إسلام ويب 8994 إحالة أبو زرارة المصري اسمه ليث بن عاصم مغطى بالراوي 6125 وبين 8103 و8104 الكسر 875 صفحة إسلام ويب 8996 إحالة أبو زرعة الدمشقي اسمه عبد الرحمن بن عمرو مغطى بالراوي 186 وبين 8103 و8104 الكسر 876 صفحة إسلام ويب 8997 إحالة أبو زرعة الرازي اسمه عبيد الله بن عبد الكريم مغطى بالراوي 64 وبين 8103 و8104 الكسر 877 صفحة إسلام ويب 8998 إحالة أبو زرعة السيباني اسمه يحيى بن أبي عمرو مغطى بالراوي 7614 وبين 8104 و8105 الكسر 878 صفحة إسلام ويب 9000 إحالة أبو الزعراء الأزدي الأكبر اسمه عبد الله بن هانئ مغطى بالراوي 4558 وبين 8104 و8105 الكسر 879 صفحة إسلام ويب 9001 إحالة أبو الزعراء الجشمي الأصغر اسمه عمرو بن عمرو مغطى بالراوي 5631 وبين 8104 و8105 الكسر 880 صفحة إسلام ويب 9002 إحالة أبو الزعراء الطائي اسمه يحيى بن الوليد مغطى بالراوي 7653 وبين 8104 و8105 الكسر 881 صفحة إسلام ويب 9003 إحالة أبو زكير المدني اسمه يحيى بن محمد بن قيس مغطى بالراوي 1178 وبين 8104 و8105 الكسر 882 صفحة إسلام ويب 9004 إحالة أبو زميل سماك بن الوليد الحنفي مغطى بالراوي 765 وبين 8104 و8105 الكسر 883 صفحة إسلام ويب 9005 إحالة أبو الزناد عبد الله بن ذكوان مغطى بالراوي 39 وبين 8105 و8106 الكسر 884 صفحة إسلام ويب 9007 إحالة أبو زهير عبد الرحمن بن مغراء الدوسي مغطى بالراوي 1179 وبين 8105 و8106 الكسر 885 صفحة إسلام ويب 9008 إحالة أبو زهير العلاء بن زهير الأزدي مغطى بالراوي 5751 وبين 8105 و8106 الكسر 886 صفحة إسلام ويب 9009 إحالة أبو زهير النميري ويقال أبو الأزهر هدفه المدخل 7931 أبو الأزهر الأنماري جديد متوقع في الدفعة 486 وبين 8105 و8106 الكسر 887 صفحة إسلام ويب 9010 إحالة أبو زياد الشامي اسمه خيار بن سلمة مغطى بالراوي 3071 وبين 8107 و8108 الكسر 888 صفحة إسلام ويب 9013 إحالة أبو زياد عبيد الله بن زيادة البكري مغطى بالراوي 5050 وبين 8107 و8108 الكسر 889 صفحة إسلام ويب 9014 إحالة أبو زيد الأنصاري اسمه عمرو بن أخطب مغطى بالراوي 380 وبين 8107 و8108 الكسر 890 صفحة إسلام ويب 9015 إحالة أبو زيد الأنصاري النحوي اسمه سعيد بن أوس مغطى بالراوي 1246 وبين 8108 و8109 الكسر 891 صفحة إسلام ويب 9017 إحالة أبو زيد الهروي اسمه سعيد بن الربيع مغطى بالراوي 1247 والجديد السادس عشر المدخل 8110 أبو زيد عن أبي المغيرة مكتوب بالراوي 8005 في الجزء د وحدودية 496 المداخل 8111 إلى 8128 ستة عشر جديدا 8006 إلى 8021 ومغطاة واحدة المدخل 8122 أبو سعيد بن المعلى الأنصاري مغطى بالراوي 373 ومؤجلة واحدة المدخل 8127 أبو سعيد الخير الأنماري المؤجل 288 والجديد السادس عشر فيها المدخل 8128 أبو سعيد الحميري مكتوب بالراوي 8021 و', 'C': 'والمغطاة الأربع في مدى الدفعة من المدخل 8090 إلى المدخل 8110 هي المدخل 8090 أبو رافع القبطي مغطى مكتوب بالراوي 361 والمدخل 8099 أبو رفاعة العدوي مغطى مكتوب بالراوي 472 والمدخل 8102 أبو رمثة مغطى مكتوب بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى مكتوب بالراوي 684 والمؤجلة الواحدة في المدى هي المدخل 8094 أبو رجاء مولى أبي بكر الصديق المؤجل 287 والمؤجلون الفعّالون بعده 284 والتالي 288 وحدودية الدفعة 496 تبدأ بالمدخل 8111 أبو زيد شيخ أبي الجهم جديدا متوقعا بالراوي 8006 وتنتهي بالمدخل 8128 أبو سعيد الحميري شامي جديدا سادس عشر متوقعا بالراوي 8021 وفيها المغطاة 8122 أبو سعيد بن المعلى الأنصاري مغطاة مكتوبة بالراوي 373 والمؤجلة 8127 أبو سعيد الخير الأنماري المؤجل 288 والمؤجلون قبلها 284 وبعدها 285 والتالي بعدها 289 والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا وبند الكسر 869 في هذا التنبيه يقول إن هدفه المدخل 8102 أبو رمثة جديد متوقع في الدفعة 495 وهو قول قديم خاطئ أبقي حرفيا كما في ملف الكسور والصحيح أن المدخل 8102 أبو رمثة مغطى مكتوب بالراوي 383 و', 'D': 'والمغطاة أربع في مدى الدفعة فالمداخل 8090 إلى 8110 واحد وعشرون مدخلا ستة عشر جديدا وأربع مغطاة المدخل 8090 أبو رافع القبطي مغطى بالراوي 361 والمدخل 8099 أبو رفاعة العدوي مغطى بالراوي 472 والمدخل 8102 أبو رمثة البلوي مغطى بالراوي 383 والمدخل 8103 أبو زرعة بن عمرو بن جرير مغطى بالراوي 684 ومؤجلة واحدة المدخل 8094 أبو رجاء مولى أبي بكر الصديق المؤجل 287 والكسور 888 إلى 891 في مدى هذا الجزء في تنبيهات جيرانها وحدودية الدفعة 496 المداخل 8111 إلى 8128 ثمانية عشر مدخلا ستة عشر جديدا بالرواة 8006 إلى 8021 ومغطاة واحدة المدخل 8122 أبو سعيد بن المعلى مغطى بالراوي 373 ومؤجلة واحدة المدخل 8127 أبو سعيد الخير المؤجل 288 والسادس عشر المدخل 8128 أبو سعيد الحميري جديد متوقع بالراوي 8021 والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 282 المدخل 7986 أبو بكر بن عياش السلمي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 283 المدخل 8005 أبو بهيسة الفزاري باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 284 المدخل 8018 أبو جعفر الأنصاري آخر تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 285 المدخل 8023 أبو جعفر عن أبي سلمان عن أبي محذورة في الأذان باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 286 المدخل 8028 أبو الجويرية العبدي آخر عبد الرحمن بن مسعود تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 287 المدخل 8094 أبو رجاء مولى أبي بكر الصديق باق مؤجلا وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 284 والتالي 288 و'}
TAIL_BY_N = {7990: 'والأجسام حية من جلب 495 ونص التقريب حي من الشاملة 564', 7991: 'والأجسام حية من جلب 495 ونص التقريب حي من الشاملة 564', 7992: 'والأجسام حية من جلب 495 ونص التقريب حي من الشاملة 564', 7993: 'والأجسام حية من جلب 495 ونص التقريب حي من الشاملة 564', 7994: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 565 والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا', 7995: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 565 والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا', 7996: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 565 والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا', 7997: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 565 والترقيم على مواد 494 بعد إغلاق مسحها فكسور الامتداد الجديدة 2626 إلى 2698 مسجلة في الدفعة 494 لا يعاد ترقيمها هنا', 7998: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 565', 7999: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 566', 8000: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 566', 8001: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 566', 8002: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 567', 8003: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 567', 8004: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 567', 8005: 'والأجسام حية من مسح 495 ونص التقريب حي من الشاملة 567'}
ORDINAL = {7990: 'الأول', 7991: 'الثاني', 7992: 'الثالث', 7993: 'الرابع', 7994: 'الخامس', 7995: 'السادس', 7996: 'السابع', 7997: 'الثامن', 7998: 'التاسع', 7999: 'العاشر', 8000: 'الحادي عشر', 8001: 'الثاني عشر', 8002: 'الثالث عشر', 8003: 'الرابع عشر', 8004: 'الخامس عشر', 8005: 'السادس عشر'}
EXTRA_B = [843, 844, 845, 846, 847, 848, 849, 850, 851, 852, 853, 854, 855, 856, 857, 858, 859, 860, 861, 862, 863, 864, 865, 866, 867, 868, 869, 870, 871, 872, 873, 874, 875, 876, 877, 878, 879, 880, 881, 882, 883, 884, 885, 886, 887, 888, 889, 890, 891]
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
    assert "284" in _seg and "288" in _seg, (rec["n"], "deferred clause missing/incomplete")
print("COVERED/DEFERRED clause + active/next in all 16 notes")

# (coordinator, batch 495): Companion(s) may have the Prophet as shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-SHAYKH {rec['n']}: Companion, Prophet in shuyukh box")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7990: (8091, 7355, 8953, 564, 736, 1598), 7991: (8092, 7356, 8957, 564, 736, 1601), 7992: (8093, 7357, 8959, 564, 736, 1602), 7993: (8095, 7358, 8965, 564, 737, 1607), 7994: (8096, 7360, 8967, 565, 736, 1607), 7995: (8097, 7361, 8968, 565, 736, 1607), 7996: (8098, 7362, 8970, 565, 736, 1608), 7997: (8100, 7365, 8977, 565, 735, 1612), 7998: (8101, 7366, 8978, 565, 735, 1612), 7999: (8104, 7371, 8999, 566, 733, 1628), 8000: (8105, 7372, 9006, 566, 733, 1634), 8001: (8106, 7373, 9011, 566, 733, 1638), 8002: (8107, 7374, 9012, 567, 733, 1638), 8003: (8108, 7375, 9016, 567, 733, 1641), 8004: (8109, 7376, 9018, 567, 733, 1642), 8005: (8110, 7377, 9019, 567, 733, 1642)}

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
    assert "284" in _seg and "288" in _seg, (n, "deferred clause missing")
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
JARH_LITERAL = {7991, 7994, 7995, 8003, 8005}
JARH_FORMULATED = {7997}
JARH_UNKNOWN = {7990, 7992, 7993, 7996, 7998, 7999, 8000, 8001, 8002, 8004}
HADITH_TEXT = {7990, 7992, 7995, 7998, 8003, 8004, 8005}
HADITH_TOPIC = {7993, 7996, 8000, 8002}
HADITH_NONE = {7991, 7994, 7997, 7999, 8001}
DEATH_NUMERIC = set()
DEATH_TEXTUAL = set()
DEATH_UNKNOWN = set(range(7990, 8006)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (5, 1, 10, 7, 4, 5, 0, 0, 16)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (22, 36, 22, 30), (_full_sh, _full_ta, _box_sh, _box_ta)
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

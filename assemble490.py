#!/usr/bin/env python3
"""assemble490.py — assembles data/batch490.json + data/full_lists_archive/batch490_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/490/survey490.md): entries 8000-8020 = 16 new (7910-7925)
+ covered {8001: 1029, 8006: 286, 8019: 1038} + deferred by name {8005: 283, 8018: 284};
deferred active 281, next 285.
Breaks 456-2174 (1719 items; new 1986-2174 recorded in 490,
positions beyond the range; in-range recorded breaks 717-741
cited again by part B after the span).
GATE (coordinator instruction for this run): the four parts are complete
(draft.json + full_lists.json + notes.md in tmp/490/{A,B,C,D}/); no prior
batch closure/render/merge is required or touched here.
STEP 0: BREAKS_490.json still carries break 525 stale in part B wording
(correct part C), parentheses in breaks 1475, 1486, 1496, 1528, 1572, and
colon/period/semicolon in the new break items (tofu in visible fields);
drafts already carry the normalised forms. Normalised IN MEMORY only;
source files untouched. BREAKS_490 = previous breaks + new breaks exactly.
Trailing deferred-entry tails after break entry pairs are preserved verbatim.
STEP 0b: HISTORY_490.txt carries two hash signs (deferred 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Parts A/B/C normalised it as
one wording, part D as another — FIX 1 unifies parts A/B/C to the D form
in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C
unified to the D canonical form, so HISTORY_490 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_490.json with distances recomputed
per narrator using part D dist_phrase; nominative exact-tens variants in
other parts are unified (documented in audit).
Expected tallies (survey + part notes, asserted below): jarh/hadith/deaths (5, 3, 8, 9, 2, 5, 1, 1, 14);
relations full/box (50, 59, 35, 41); alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 490
FIRST, LAST = 7910, 7925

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

# FIX 1 (coordinator): parts A/B/C history variant unified to the D
# canonical form (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form")

COVERED = {8001: 1029, 8006: 286, 8019: 1038}
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _e, _cn in COVERED.items():
        assert str(_e) in _note and f"مغطى بالراوي {_cn}" in _note, (rec["n"], "covered token missing", _e, _cn)
    assert "281" in _note and "285" in _note, (rec["n"], "active/next missing")
print("COVERED/DEFERRED tokens present in all 16 notes")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp", str(BATCH), "HISTORY_489.txt"), encoding="utf-8").read().strip()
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
_spec = importlib.util.spec_from_file_location(
    f"num{BATCH}D", os.path.join(ROOT, "tmp", str(BATCH), "D", f"numbering{BATCH}.py"))
numD = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(numD)
dist_phrase = numD.dist_phrase
_BRX = re.compile(r"^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)(.*)$")
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), f"BREAKS_{BATCH}.json"), encoding="utf-8"))
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), "BREAKS_489.json"), encoding="utf-8"))
assert len(_BREAKS) == 1719 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 2174
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 1986} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(1986, 2174 + 1))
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
    # STEP 0 (batch 490): colon/period/semicolon in new break items are tofu
    # in visible fields; drafts carry them removed. Normalise in memory.
    if ":" in text or "." in text or ";" in text:
        text = text.replace(" : ", " ").replace(" . ", " ").replace(" ; ", " ")
        assert ":" not in text and "." not in text and ";" not in text, num
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 1719 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 2174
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

PART_CLAUSE = {'A': 'والمداخل المغطاة الثلاثة في الدفعة 8001 أبو بكر النهشلي الكوفي مغطى بالراوي 1029 و8006 أبو ثعلبة الخشني مغطى بالراوي 286 و8019 أبو جعفر الرازي التميمي عيسى بن أبي عيسى ماهان مغطى بالراوي 1038 والمؤجلتان في الدفعة 8005 أبو بهيسة الفزاري رقمها 283 و8018 أبو جعفر الأنصاري آخر رقمها 284 والمؤجلون الفعالون 281 والتالي 285 وأبو', 'B': 'والمغطاة في الدفعة ثلاثة مداخل من 8000 إلى 8020 وهي 8001 أبو بكر النهشلي الكوفي مغطى بالراوي 1029 و8006 أبو ثعلبة الخشني مغطى بالراوي 286 و8019 أبو جعفر الرازي التميمي عيسى بن أبي عيسى ماهان مغطى بالراوي 1038 وبين 8002 و8003 الكسر 717 صفحة إسلام ويب 8742 إحالة أبو بكرة الثقفي اسمه نفيع بن الحارث مغطى بالراوي 301 وبين 8002 و8003 الكسر 718 صفحة إسلام ويب 8743 إحالة أبو بكير التيمي اسمه مرزوق أبو بكير التيمي مغطى بالراوي 6787 وبين 8002 و8003 الكسر 719 صفحة إسلام ويب 8744 إحالة أبو بكير النخعي اسمه عبد الله بن سعيد بن خازم مغطى بالراوي 4299 وبين 8004 و8006 الكسر 720 صفحة إسلام ويب 8747 إحالة أبو التجيب المصري مولى عبد الله بن سعد بن أبي سرح ويقال أبو النجيب وهو أشهر يأتي في الكنى هدفه مستقبلي والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 721 صفحة إسلام ويب 8748 إحالة أبو تحيى الحنفي اسمه حكيم بن سعد مغطى بالراوي 2851 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 722 صفحة إسلام ويب 8749 إحالة أبو تقي الحمصي اسمه عبد الحميد بن إبراهيم مغطى بالراوي 4621 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 723 صفحة إسلام ويب 8750 إحالة أبو تقي الحمصي الأصغر اسمه هشام بن عبد الملك اليزني مغطى بالراوي 1573 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 724 صفحة إسلام ويب 8751 إحالة أبو تميلة المروزي اسمه يحيى بن واضح مغطى بالراوي 1167 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 725 صفحة إسلام ويب 8752 إحالة أبو تميم الجيشاني اسمه عبد الله بن مالك مغطى بالراوي 532 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 726 صفحة إسلام ويب 8753 إحالة أبو تميمة الهجيمي اسمه طريف بن مجالد مغطى بالراوي 4039 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 727 صفحة إسلام ويب 8754 إحالة أبو توبة الحلبي اسمه الربيع بن نافع مغطى بالراوي 1384 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 728 صفحة إسلام ويب 8755 إحالة أبو التياح الضبعي اسمه يزيد بن حميد مغطى بالراوي 769 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 729 صفحة إسلام ويب 8756 إحالة أبو ثابت الثعلبي اسمه أيمن بن ثابت مغطى بالراوي 2101 والمدخل 8005 مؤجل بينهما وبين 8004 و8006 الكسر 730 صفحة إسلام ويب 8757 إحالة أبو ثابت المديني اسمه محمد بن عبيد الله بن محمد مغطى بالراوي 6449 والمدخل 8005 مؤجل بينهما وبين 8006 و8007 الكسر 731 صفحة إسلام ويب 8759 إحالة أبو ثفال المري اسمه ثمامة بن وائل مغطى بالراوي 2308 وبين 8008 و8009 الكسر 732 صفحة إسلام ويب 8762 إحالة أبو ثور الكلبي الفقيه اسمه إبراهيم بن خالد بن أبي اليمان مغطى بالراوي 1512 وبين 8008 و8009 الكسر 733 صفحة إسلام ويب 8763 إحالة أبو الثورين الجمحي اسمه محمد بن عبد الرحمن بن أبي بكر مغطى بالراوي 6415 وبين 8008 و8009 الكسر 734 صفحة إسلام ويب 8764 إحالة أبو الجارود الأعمى اسمه زياد بن المنذر مغطى بالراوي 3342 وبين 8011 و8012 الكسر 735 صفحة إسلام ويب 8768 إحالة أبو الجحاف التميمي اسمه داود بن أبي عوف مغطى بالراوي 3101 وبين 8011 و8012 الكسر 736 صفحة إسلام ويب 8769 إحالة أبو جحيفة السوائي اسمه وهب بن عبد الله مغطى بالراوي 311 وبين 8014 و8015 الكسر 737 صفحة إسلام ويب 8773 ترجمة أبو جري الهجيمي اسمه جابر بن سليم مرقمة في تهذيب الكمال 7280 بلا مدخل تقريب مغطى بالراوي 2315 وبين 8015 و8016 الكسر 738 صفحة إسلام ويب 8775 إحالة أبو الجعد الغطفاني اسمه رافع أبو الجعد مغطى بالراوي 3156 وبين 8017 و8019 الكسر 739 صفحة إسلام ويب 8778 إحالة أبو جعفر الباقر اسمه محمد بن علي بن الحسين مغطى بالراوي 245 والمدخل 8018 مؤجل بينهما وبين 8017 و8019 الكسر 740 صفحة إسلام ويب 8779 إحالة أبو جعفر الخطمي اسمه عمير بن يزيد مغطى بالراوي 5715 والمدخل 8018 مؤجل بينهما وبين 8019 و8020 الكسر 741 صفحة إسلام ويب 8781 إحالة أبو جعفر السمناني اسمه محمد بن جعفر السمناني مغطى بالراوي 6203 والجديد السادس عشر المدخل 8020 أبو جعفر الفراء الكوفي مكتوب بالراوي 7925 في الجزء د والمؤجلتان بالاسم في مدى الدفعة من 8000 إلى 8020 اثنتان وهما 8005 أبو بهيسة الفزاري رقمها 283 و8018 أبو جعفر الأنصاري آخر تمييز رقمها 284 والمؤجلون النشطون 281 والمؤجل التالي 285 وأبو', 'C': 'والمغطاة في مدى الدفعة من المدخل 8000 إلى المدخل 8020 ثلاث المدخل 8001 أبو بكر النهشلي الكوفي مغطى بالراوي 1029 والمدخل 8006 أبو ثعلبة الخشني مغطى بالراوي 286 والمدخل 8019 أبو جعفر الرازي التميمي عيسى بن أبي عيسى ماهان مغطى بالراوي 1038 والمؤجلتان بالاسم في المدى اثنتان المدخل 8005 أبو بهيسة الفزاري مؤجلة بالاسم رقمها 283 والمدخل 8018 أبو جعفر الأنصاري آخر تمييز مؤجلة بالاسم رقمها 284 والمؤجلون الفعّالون 281 والتالي 285 وأبو', 'D': 'والمغطات الثلاث في مدى الدفعة المدخل 8001 أبو بكر النهشلي الكوفي مغطى بالراوي 1029 والمدخل 8006 أبو ثعلبة الخشني مغطى بالراوي 286 والمدخل 8019 أبو جعفر الرازي التميمي عيسى بن أبي عيسى ماهان مغطى بالراوي 1038 والكسور 717 إلى 741 داخل المدى في تنبيهات جيرانها فالمداخل 8000 إلى 8020 واحد وعشرون مدخلا ستة عشر جديدا وثلاث مغطات ومؤجلتان بالاسم والمؤجلتان بالاسم في مدى الدفعة المدخل 8005 أبو بهيسة الفزاري المؤجل 283 بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمدخل 8018 أبو جعفر الأنصاري آخر تمييز المؤجل 284 بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 282 المدخل 7986 أبو بكر بن عياش السلمي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 281 والتالي 285 وأبو'}
TAIL_BY_N = {7910: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 550', 7911: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 550', 7912: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 550', 7913: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 550', 7914: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 552', 7915: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 552', 7916: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7917: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7918: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7919: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7920: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7921: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7922: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7923: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7924: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 553', 7925: 'والأجسام حية من مسح 490 ونص التقريب حي من الشاملة 554'}
ORDINAL = {7910: 'الأول', 7911: 'الثاني', 7912: 'الثالث', 7913: 'الرابع', 7914: 'الخامس', 7915: 'السادس', 7916: 'السابع', 7917: 'الثامن', 7918: 'التاسع', 7919: 'العاشر', 7920: 'الحادي عشر', 7921: 'الثاني عشر', 7922: 'الثالث عشر', 7923: 'الرابع عشر', 7924: 'الخامس عشر', 7925: 'السادس عشر'}
EXTRA_B = [717, 718, 719, 720, 721, 722, 723, 724, 725, 726, 727, 728, 729, 730, 731, 732, 733, 734, 735, 736, 737, 738, 739, 740, 741]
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
    assert "281" in _seg and "285" in _seg, (rec["n"], "deferred clause missing/incomplete")
print("COVERED/DEFERRED clause + active/next in all 16 notes")

# (coordinator, batch 490): the 489 no-Prophet-in-shuyukh assert does not
# apply here — Companions in this batch (7918 (and any other Companion)) have the Prophet as shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-SHAYKH {rec['n']}: Companion, Prophet in shuyukh box")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7910: (8000, 7266, 8739, 550, 734, 1473), 7911: (8002, 7268, 8741, 550, 734, 1473), 7912: (8003, 7269, 8745, 550, 734, 1476), 7913: (8004, 7270, 8746, 550, 734, 1476), 7914: (8007, 7272, 8760, 552, 735, 1488), 7915: (8008, 7273, 8761, 552, 735, 1488), 7916: (8009, 7274, 8765, 553, 735, 1491), 7917: (8010, 7275, 8766, 553, 735, 1491), 7918: (8011, 7276, 8767, 553, 735, 1491), 7919: (8012, 7277, 8770, 553, 735, 1493), 7920: (8013, 7278, 8771, 553, 735, 1493), 7921: (8014, 7279, 8772, 553, 735, 1493), 7922: (8015, 7281, 8774, 553, 734, 1493), 7923: (8016, 7282, 8776, 553, 734, 1494), 7924: (8017, 7283, 8777, 553, 734, 1494), 7925: (8020, 7285, 8782, 554, 735, 1497)}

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
    assert sorted(_nums) == list(range(456, 2174 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 2174 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 1719 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "281" in _seg and "285" in _seg, (n, "deferred clause missing")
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
JARH_LITERAL = {7910, 7911, 7912, 7914, 7925}
JARH_FORMULATED = {7915, 7916, 7919}
JARH_UNKNOWN = {7913, 7917, 7918, 7920, 7921, 7922, 7923, 7924}
HADITH_TEXT = {7914, 7915, 7916, 7918, 7919, 7920, 7922, 7924, 7925}
HADITH_TOPIC = {7921, 7923}
HADITH_NONE = {7910, 7911, 7912, 7913, 7917}
DEATH_NUMERIC = {7911}
DEATH_TEXTUAL = {7922}
DEATH_UNKNOWN = {7910, 7912, 7913, 7914, 7915, 7916, 7917, 7918, 7919, 7920, 7921, 7923, 7924, 7925}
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
        assert re.search(r"\d", r["death"]), (r["n"], r["death"])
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (5, 3, 8, 9, 2, 5, 1, 1, 14)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (50, 59, 35, 41), (_full_sh, _full_ta, _box_sh, _box_ta)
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

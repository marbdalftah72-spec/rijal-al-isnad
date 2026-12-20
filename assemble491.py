#!/usr/bin/env python3
"""assemble491.py — assembles data/batch491.json + data/full_lists_archive/batch491_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/491/survey491.md): entries 8021-8039 = 16 new (7926-7941)
+ covered {8021: 779} + deferred by name {8023: 285, 8028: 286};
deferred active 283, next 287.
Breaks 456-2326 (1871 items; new 2175-2326 recorded in 491,
positions beyond the range; in-range recorded breaks 742-762
cited again by part B after the span).
GATE (coordinator instruction for this run): the four parts are complete
(draft.json + full_lists.json + notes.md in tmp/491/{A,B,C,D}/); no prior
batch closure/render/merge is required or touched here.
STEP 0: BREAKS_491.json still carries break 525 stale in part B wording
(correct part C), parentheses in breaks 1475, 1486, 1496, 1528, 1572, and
colon/period/semicolon in the new break items (tofu in visible fields);
drafts already carry the normalised forms. Normalised IN MEMORY only;
source files untouched. BREAKS_491 = previous breaks + new breaks exactly.
Trailing deferred-entry tails after break entry pairs are preserved verbatim.
STEP 0b: HISTORY_491.txt carries two hash signs (deferred 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Parts A/B/C normalised it as
one wording, part D as another — FIX 1 unifies parts A/B/C to the D form
in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C
unified to the D canonical form, so HISTORY_491 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_491.json with distances recomputed
per narrator using part D dist_phrase; nominative exact-tens variants in
other parts are unified (documented in audit).
Expected tallies (survey + part notes, asserted below): jarh/hadith/deaths (4, 2, 10, 8, 2, 6, 0, 5, 11);
relations full/box (20, 34, 20, 34); alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 491
FIRST, LAST = 7926, 7941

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

COVERED = {8021: 779}
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _e, _cn in COVERED.items():
        assert str(_e) in _note and f"مغطى بالراوي {_cn}" in _note, (rec["n"], "covered token missing", _e, _cn)
    assert "283" in _note and "287" in _note, (rec["n"], "active/next missing")
print("COVERED/DEFERRED tokens present in all 16 notes")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp", str(BATCH), "HISTORY_490.txt"), encoding="utf-8").read().strip()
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
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), "BREAKS_490.json"), encoding="utf-8"))
assert len(_BREAKS) == 1871 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 2326
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 2175} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(2175, 2326 + 1))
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
    # STEP 0 (batch 491): colon/period/semicolon in new break items are tofu
    # in visible fields; drafts carry them removed. Normalise in memory.
    if ":" in text or "." in text or ";" in text:
        text = text.replace(" : ", " ").replace(" . ", " ").replace(" ; ", " ")
        assert ":" not in text and "." not in text and ";" not in text, num
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 1871 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 2326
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

PART_CLAUSE = {'A': 'والمدخل المغطى في الدفعة 8021 أبو جعفر القارئ يزيد بن القعقاع مغطى بالراوي 779 والمؤجلتان في الدفعة 8023 أبو جعفر عن أبي سلمان عن أبي محذورة رقمها 285 و8028 أبو الجويرية العبدي عبد الرحمن بن مسعود رقمها 286 والمؤجلون الفعالون 283 والتالي 287 وأبو', 'B': 'والمغطاة في الدفعة مدخل واحد من 8021 إلى 8039 وهو 8021 أبو جعفر القارئ يزيد بن القعقاع مغطى بالراوي 779 وبين 8021 و8022 الكسر 742 صفحة إسلام ويب 8784 إحالة أبو جعفر مؤذن مسجد العريان اسمه محمد بن إبراهيم بن مسلم بن مهران مغطى بالراوي 6137 وبين 8022 و8024 الكسر 743 صفحة إسلام ويب 8786 وهم أبو جعفر راوي حديث ابن عمر صوابه محمد بن علي بن الحسين مغطى بالراوي 245 والمدخل 8023 مؤجل بينهما وبين 8022 و8024 الكسر 744 صفحة إسلام ويب 8787 إحالة أبو جمرة الضبعي اسمه نصر بن عمران مغطى بالراوي 760 والمدخل 8023 مؤجل بينهما وبين 8024 و8025 الكسر 745 صفحة إسلام ويب 8789 إحالة أبو جميع الهجيمي اسمه سالم بن دينار مغطى بالراوي 3395 وبين 8024 و8025 الكسر 746 صفحة إسلام ويب 8790 إحالة أبو جميلة الطهوي اسمه ميسرة بن يعقوب مغطى بالراوي 7155 وبين 8024 و8025 الكسر 747 صفحة إسلام ويب 8791 إحالة أبو جناب الكلبي اسمه يحيى بن أبي حية مغطى بالراوي 7554 وبين 8024 و8025 الكسر 748 صفحة إسلام ويب 8792 إحالة أبو الجنوب اليشكري اسمه عقبة بن علقمة اليشكري مغطى بالراوي 5328 وبين 8024 و8025 الكسر 749 صفحة إسلام ويب 8793 إحالة أبو جهضم مولى بني هاشم اسمه موسى بن سالم مغطى بالراوي 7095 وبين 8024 و8025 الكسر 750 صفحة إسلام ويب 8794 إحالة أبو الجهم الجوزجاني اسمه سليمان بن الجهم مغطى بالراوي 3683 وبين 8024 و8025 الكسر 751 صفحة إسلام ويب 8795 إحالة أبو الجهم الحنفي اسمه الأزرق بن علي مغطى بالراوي 1868 وبين 8024 و8025 الكسر 752 صفحة إسلام ويب 8796 إحالة أبو جهمة الحنظلي اسمه زياد بن الحصين مغطى بالراوي 3315 وبين 8025 و8026 الكسر 753 صفحة إسلام ويب 8798 إحالة أبو الجواب الضبي اسمه الأحوص بن جواب مغطى بالراوي 1856 وبين 8026 و8027 الكسر 754 صفحة إسلام ويب 8800 إحالة أبو الجوزاء الربعي اسمه أوس بن عبد الله مغطى بالراوي 622 وبين 8026 و8027 الكسر 755 صفحة إسلام ويب 8801 إحالة أبو الجويرية الجرمي الكبير اسمه حطان بن خفاف مغطى بالراوي 2780 وبين 8027 و8029 الكسر 756 صفحة إسلام ويب 8803 إحالة أبو الجلاس الشامي اسمه عقبة بن سيار مغطى بالراوي 5322 والمدخل 8028 مؤجل بينهما وبين 8029 و8030 الكسر 757 صفحة إسلام ويب 8805 إحالة أبو حاتم الرازي اسمه محمد بن إدريس مغطى بالراوي 63 وبين 8030 و8031 الكسر 758 صفحة إسلام ويب 8807 إحالة أبو حاجب العنزي اسمه سوادة بن عاصم مغطى بالراوي 3784 وبين 8032 و8033 الكسر 759 صفحة إسلام ويب 8810 إحالة أبو حازم الأشجعي اسمه سلمان أبو حازم مغطى بالراوي 683 وبين 8032 و8033 الكسر 760 صفحة إسلام ويب 8811 إحالة أبو حازم الأعرج اسمه سلمة بن دينار مغطى بالراوي 831 وبين 8035 و8036 الكسر 761 صفحة إسلام ويب 8815 إحالة أبو حاضر الأزدي اسمه عثمان بن حاضر مغطى بالراوي 5183 وبين 8035 و8036 الكسر 762 صفحة إسلام ويب 8816 إحالة أبو الحباب المدني اسمه سعيد بن يسار مغطى بالراوي 707 والجديد السادس عشر المدخل 8039 أبو حبيبة الطائي مكتوب بالراوي 7941 في الجزء د والمؤجلتان بالاسم في مدى الدفعة من 8021 إلى 8039 اثنتان وهما 8023 أبو جعفر عن أبي سلمان عن أبي محذورة في الأذان رقمها 285 و8028 أبو الجويرية العبدي آخر عبد الرحمن بن مسعود تمييز رقمها 286 والمؤجلون النشطون 283 والمؤجل التالي 287 وأبو', 'C': 'والمغطاة في مدى الدفعة من المدخل 8021 إلى المدخل 8039 واحدة المدخل 8021 أبو جعفر القارئ يزيد بن القعقاع مغطى بالراوي 779 والمؤجلتان بالاسم في المدى اثنتان المدخل 8023 أبو جعفر عن أبي سلمان عن أبي محذورة مؤجلة بالاسم رقمها 285 والمدخل 8028 أبو الجويرية العبدي عبد الرحمن بن مسعود تمييز مؤجلة بالاسم رقمها 286 والمؤجلون الفعّالون 283 والتالي 287 وأبو حازم', 'D': 'والمغطاة الواحدة في مدى الدفعة المدخل 8021 أبو جعفر القارئ المدني يزيد بن القعقاع مغطى بالراوي 779 والكسور 742 إلى 762 داخل المدى في تنبيهات جيرانها فالمداخل 8021 إلى 8039 تسعة عشر مدخلا ستة عشر جديدا ومغطاة واحدة ومؤجلتان بالاسم والمؤجلتان بالاسم في مدى الدفعة المدخل 8023 أبو جعفر عن أبي سلمان عن أبي محذورة في الأذان المؤجل 285 بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمدخل 8028 أبو الجويرية العبدي آخر عبد الرحمن بن مسعود تمييز المؤجل 286 بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 282 المدخل 7986 أبو بكر بن عياش السلمي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 283 المدخل 8005 أبو بهيسة الفزاري باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 284 المدخل 8018 أبو جعفر الأنصاري آخر تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 283 والتالي 287 وأبو'}
TAIL_BY_N = {7926: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 554', 7927: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 554', 7928: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 554', 7929: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 555', 7930: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 555', 7931: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 555', 7932: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7933: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7934: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7935: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7936: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7937: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7938: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7939: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7940: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556', 7941: 'والأجسام حية من مسح 491 ونص التقريب حي من الشاملة 556'}
ORDINAL = {7926: 'الأول', 7927: 'الثاني', 7928: 'الثالث', 7929: 'الرابع', 7930: 'الخامس', 7931: 'السادس', 7932: 'السابع', 7933: 'الثامن', 7934: 'التاسع', 7935: 'العاشر', 7936: 'الحادي عشر', 7937: 'الثاني عشر', 7938: 'الثالث عشر', 7939: 'الرابع عشر', 7940: 'الخامس عشر', 7941: 'السادس عشر'}
EXTRA_B = [742, 743, 744, 745, 746, 747, 748, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762]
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

# (coordinator, batch 491): the 489 no-Prophet-in-shuyukh assert does not
# apply here — Companions in this batch (7935, 7937, 7938) have the Prophet as shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-SHAYKH {rec['n']}: Companion, Prophet in shuyukh box")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7926: (8022, 7287, 8785, 554, 735, 1498), 7927: (8024, 7288, 8788, 554, 736, 1500), 7928: (8025, 7289, 8797, 554, 736, 1508), 7929: (8026, 7290, 8799, 555, 736, 1509), 7930: (8027, 7291, 8802, 555, 736, 1511), 7931: (8029, 7292, 8804, 555, 737, 1512), 7932: (8030, 7293, 8806, 556, 737, 1513), 7933: (8031, 7294, 8808, 556, 737, 1514), 7934: (8032, 7295, 8809, 556, 737, 1514), 7935: (8033, 7296, 8812, 556, 737, 1516), 7936: (8034, 7297, 8813, 556, 737, 1516), 7937: (8035, 7298, 8814, 556, 737, 1516), 7938: (8036, 7299, 8817, 556, 737, 1518), 7939: (8037, 7300, 8818, 556, 737, 1518), 7940: (8038, 7301, 8819, 556, 737, 1518), 7941: (8039, 7302, 8820, 556, 737, 1518)}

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
    assert sorted(_nums) == list(range(456, 2326 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 2326 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 1871 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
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
JARH_LITERAL = {7936, 7929, 7932, 7933}
JARH_FORMULATED = {7940, 7941}
JARH_UNKNOWN = {7937, 7938, 7939, 7926, 7927, 7928, 7930, 7931, 7934, 7935}
HADITH_TEXT = {7937, 7940, 7941, 7926, 7928, 7931, 7932, 7935}
HADITH_TOPIC = {7938, 7933}
HADITH_NONE = {7936, 7939, 7927, 7929, 7930, 7934}
DEATH_NUMERIC = set()
DEATH_TEXTUAL = {7937, 7938, 7939, 7927, 7928}
DEATH_UNKNOWN = {7936, 7940, 7941, 7926, 7929, 7930, 7931, 7932, 7933, 7934, 7935}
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (4, 2, 10, 8, 2, 6, 0, 5, 11)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (20, 34, 20, 34), (_full_sh, _full_ta, _box_sh, _box_ta)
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

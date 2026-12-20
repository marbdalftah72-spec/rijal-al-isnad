#!/usr/bin/env python3
"""assemble488.py — assembles data/batch488.json + data/full_lists_archive/batch488_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/488/survey488.md): entries 7962-7980 (19) = 16 new (7878-7893) + 3 covered (7973<-1028, 7974<-963, 7976<-631) + 0 deferred by name; deferred active 278, next 282.
Offsets: TK entry-733 for all 16; IW TK +1448 (7878), +1451 (7879), +1457 (7880-7882), +1458 (7883-7884), +1460 (7885-7889), +1461 (7890-7893); Shamela 547 (7878-7882), 548 (7883-7893).
Breaks: breaks 1628-1805 recorded in 488 (positions in batch 516 range; 1350 total 456-1805); breaks 690-704 inside the range recorded earlier, part B cites them again after the span.
GATE (coordinator instruction for this run): the four parts are complete
(draft.json + full_lists.json + notes.md in tmp/488/{A,B,C,D}/); no prior
batch closure/render/merge is required or touched here.
STEP 0: BREAKS_488.json still carries break 525 stale in part B wording
(correct part C), parentheses in breaks 1475, 1486, 1496, 1528, 1572, and
the break 598 replacement-character safeguard is a no-op (none present);
drafts already carry the normalised forms. Normalised IN MEMORY only;
source files untouched. BREAKS_488 = previous breaks + new breaks exactly.
Trailing deferred-entry tails after break entry pairs are preserved verbatim.
STEP 0b: HISTORY_488.txt carries two hash signs (deferred 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Parts A/B/C normalised it as
one wording, part D as another — FIX 1 unifies parts A/B/C to the D form
in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C
unified to the D canonical form, so HISTORY_488 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_488.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite the in-range breaks again after the span
(inside the covered clause); the span itself is 456-1805 in all 16.
non-thabit 5 (mursal 7881; mukhtalaf 7879, 7884, 7887, 7891), all displayed.
documented reservation: father of 7880 is 2991 Khalid ibn Arfata al-Quda i al-Sahabi, not 2990 as the survey said (batch183 + its audit lines), documented in 7880 alert; break 697 item/clause target entry written 7987, correct target 7988 (covered by 788) — kept verbatim, documented, old items never changed.
Expected tallies (survey, asserted below): jarh/hadith/deaths (5, 4, 7, 12, 1, 3, 0, 2, 14);
relations full/box (50, 61, 46, 47); alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 488
FIRST, LAST = 7878, 7893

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

COVERED = {7973: 1028, 7974: 963, 7976: 631}
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _e, _cn in COVERED.items():
        assert str(_e) in _note and f"مغطى بالراوي {_cn}" in _note, (rec["n"], "covered token missing", _e, _cn)
    assert "278" in _note and "282" in _note, (rec["n"], "active/next missing")
print("COVERED/DEFERRED tokens present in all 16 notes")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp", str(BATCH), "HISTORY_487.txt"), encoding="utf-8").read().strip()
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
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), "BREAKS_487.json"), encoding="utf-8"))
assert len(_BREAKS) == 1350 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 1805
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 1628} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(1628, 1805 + 1))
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
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 1350 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 1805
print("STEP0: break 525 + paren breaks normalised in memory (BREAKS file left untouched)")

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

PART_CLAUSE = {'A': 'والمداخل المغطاة في الدفعة 7973 أبو بكر بن عبد الله بن محمد بن أبي سبرة مغطى بالراوي 1028 و7974 أبو بكر بن عبد الله بن أبي مريم الغساني مغطى بالراوي 963 و7976 أبو بكر بن عبد الرحمن بن الحارث بن هشام مغطى بالراوي 631 ولا مؤجلة في الدفعة والمؤجلون الفعالون 278 والتالي 282', 'B': 'والمغطاة في الدفعة ثلاثة مداخل من 7962 إلى 7980 وهي 7973 أبو بكر بن عبد الله بن محمد بن أبي سبرة مغطى بالراوي 1028 و7974 أبو بكر بن عبد الله بن أبي مريم الغساني مغطى بالراوي 963 و7976 أبو بكر بن عبد الرحمن بن الحارث بن هشام مغطى بالراوي 631 وبين 7961 و7962 الكسر 690 صفحة إسلام ويب 8675 إحالة أبو بكار الغزال اسمه الحكم بن فروخ مغطى بالراوي 2828 وبين 7961 و7962 الكسر 691 صفحة إسلام ويب 8676 إحالة أبو بكر بن أحمر اسمه جبريل بن أحمر مغطى بالراوي 2339 وبين 7962 و7963 الكسر 692 صفحة إسلام ويب 8678 إحالة أبو بكر بن إسحاق الصاغاني اسمه محمد بن إسحاق بن جعفر مغطى بالراوي 1622 وبين 7962 و7963 الكسر 693 صفحة إسلام ويب 8679 إحالة أبو بكر بن أبي الأسود اسمه عبد الله بن محمد بن حميد بن الأسود مغطى بالراوي 1380 وبين 7962 و7963 الكسر 694 صفحة إسلام ويب 8680 إحالة أبو بكر بن أصرم اسمه بور بن أصرم مغطى بالراوي 2242 وبين 7963 و7964 الكسر 695 صفحة إسلام ويب 8682 إحالة أبو بكر بن أبي أويس اسمه عبد الحميد بن عبد الله بن أويس مغطى بالراوي 4634 وبين 7963 و7964 الكسر 696 صفحة إسلام ويب 8683 إحالة أبو بكر بن أبي الجهم هو أبو بكر بن عبد الله بن أبي الجهم هدفه المدخل 7970 جديد متوقع في الدفعة 488 وبين 7963 و7964 الكسر 697 صفحة إسلام ويب 8684 إحالة أبو بكر بن حزم هو أبو بكر بن محمد بن عمرو بن حزم هدفه المدخل 7987 مغطى بالراوي 788 وبين 7963 و7964 الكسر 698 صفحة إسلام ويب 8685 إحالة أبو بكر بن حفص بن عمر بن سعد اسمه عبد الله بن حفص مغطى بالراوي 4242 وبين 7963 و7964 الكسر 699 صفحة إسلام ويب 8686 إحالة أبو بكر بن حفص الأبلي اسمه إسماعيل بن حفص مغطى بالراوي 1972 وبين 7963 و7964 الكسر 700 صفحة إسلام ويب 8687 إحالة أبو بكر بن حويطب اسمه رباح بن عبد الرحمن بن أبي سفيان بن حويطب مغطى بالراوي 3160 وبين 7966 و7967 الكسر 701 صفحة إسلام ويب 8691 إحالة أبو بكر بن أبي سبرة هو أبو بكر بن عبد الله بن محمد بن أبي سبرة هدفه المدخل 7973 مغطى بالراوي 1028 وبين 7968 و7969 الكسر 702 صفحة إسلام ويب 8694 إحالة أبو بكر بن شيبة الحزامي اسمه عبد الرحمن بن عبد الملك بن شيبة مغطى بالراوي 1432 وبين 7968 و7969 الكسر 703 صفحة إسلام ويب 8695 إحالة أبو بكر بن أبي شيبة اسمه عبد الله بن محمد بن أبي شيبة مغطى بالراوي 4474 وبين 7976 و7977 الكسر 704 صفحة إسلام ويب 8704 إحالة أبو بكر بن عبد الرحمن بن أبي سفيان بن حويطب هو أبو بكر بن حويطب اسمه رباح بن عبد الرحمن مغطى بالراوي 3160 والجديد السادس عشر المدخل 7980 أبو بكر بن عبيد الله بن أبي مليكة التيمي مكتوب بالراوي 7893 في الجزء د ولا مؤجلة بالاسم في مدى الدفعة من 7962 إلى 7980 والمؤجلون النشطون 278 والمؤجل التالي 282', 'C': 'والمغطات الثلاث في مدى الدفعة من المدخل 7962 إلى المدخل 7980 ثلاث المدخل 7973 أبو بكر بن عبد الله بن محمد بن أبي سبرة مغطى بالراوي 1028 والمدخل 7974 أبو بكر بن عبد الله بن أبي مريم الغساني مغطى بالراوي 963 والمدخل 7976 أبو بكر بن عبد الرحمن بن الحارث بن هشام مغطى بالراوي 631 ولا مؤجلة بالاسم في المدى والمؤجلون الفعّالون 278 والتالي 282', 'D': 'والمغطات في مدى الدفعة ثلاث المدخل 7973 أبو بكر بن عبد الله بن محمد بن أبي سبرة مغطى بالراوي 1028 والمدخل 7974 أبو بكر بن عبد الله بن أبي مريم الغساني مغطى بالراوي 963 والمدخل 7976 أبو بكر بن عبد الرحمن بن الحارث بن هشام مغطى بالراوي 631 والكسور 690 إلى 704 داخل المدى في تنبيهات جيرانها فالمداخل 7962 إلى 7980 تسعة عشر مدخلا ستة عشر جديدا وثلاث مغطات ولا مؤجلة بالاسم ولا مؤجلة بالاسم في مدى الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 278 والتالي 282'}
TAIL_BY_N = {7878: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 547', 7879: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 547', 7880: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 547', 7881: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 547', 7882: 'والأجسام حية من مسحي 487 و488 ونص التقريب حي من الشاملة 547', 7883: 'والأجسام حية من مسحي 487 و488 ونص التقريب حي من الشاملة 548', 7884: 'والأجسام حية من مسحي 487 و488 ونص التقريب حي من الشاملة 548', 7885: 'والأجسام حية من مسحي 487 و488 ونص التقريب حي من الشاملة 548', 7886: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7887: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7888: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7889: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7890: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7891: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7892: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548', 7893: 'والأجسام حية من مسح 488 ونص التقريب حي من الشاملة 548'}
ORDINAL = {7878: 'الأول', 7879: 'الثاني', 7880: 'الثالث', 7881: 'الرابع', 7882: 'الخامس', 7883: 'السادس', 7884: 'السابع', 7885: 'الثامن', 7886: 'التاسع', 7887: 'العاشر', 7888: 'الحادي عشر', 7889: 'الثاني عشر', 7890: 'الثالث عشر', 7891: 'الرابع عشر', 7892: 'الخامس عشر', 7893: 'السادس عشر'}
EXTRA_B = [690, 691, 692, 693, 694, 695, 696, 697, 698, 699, 700, 701, 702, 703, 704]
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
    assert "278" in _seg and "282" in _seg, (rec["n"], "deferred clause missing/incomplete")
print("COVERED/DEFERRED clause + active/next in all 16 notes")

for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names and "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7878: (7962, 7229, 8677, 547, 733, 1448), 7879: (7963, 7230, 8681, 547, 733, 1451), 7880: (7964, 7231, 8688, 547, 733, 1457), 7881: (7965, 7232, 8689, 547, 733, 1457), 7882: (7966, 7233, 8690, 547, 733, 1457), 7883: (7967, 7234, 8692, 548, 733, 1458), 7884: (7968, 7235, 8693, 548, 733, 1458), 7885: (7969, 7236, 8696, 548, 733, 1460), 7886: (7970, 7237, 8697, 548, 733, 1460), 7887: (7971, 7238, 8698, 548, 733, 1460), 7888: (7972, 7239, 8699, 548, 733, 1460), 7889: (7975, 7242, 8702, 548, 733, 1460), 7890: (7977, 7244, 8705, 548, 733, 1461), 7891: (7978, 7245, 8706, 548, 733, 1461), 7892: (7979, 7246, 8707, 548, 733, 1461), 7893: (7980, 7247, 8708, 548, 733, 1461)}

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
    assert sorted(_nums) == list(range(456, 1805 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 1805 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 1350 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "278" in _seg and "282" in _seg, (n, "deferred clause missing")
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
JARH_LITERAL = {7892, 7878, 7879, 7884, 7886}
JARH_FORMULATED = {7880, 7881, 7883, 7893}
JARH_UNKNOWN = {7888, 7889, 7890, 7891, 7882, 7885, 7887}
HADITH_TEXT = {7878, 7879, 7881, 7882, 7883, 7884, 7885, 7886, 7887, 7889, 7890, 7892}
HADITH_TOPIC = {7891}
HADITH_NONE = {7880, 7893, 7888}
DEATH_NUMERIC = set()
DEATH_TEXTUAL = {7892, 7887}
DEATH_UNKNOWN = {7878, 7879, 7880, 7881, 7882, 7883, 7884, 7885, 7886, 7888, 7889, 7890, 7891, 7893}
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (5, 4, 7, 12, 1, 3, 0, 2, 14)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (50, 61, 46, 47), (_full_sh, _full_ta, _box_sh, _box_ta)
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

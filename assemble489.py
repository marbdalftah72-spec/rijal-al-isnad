#!/usr/bin/env python3
"""assemble489.py — assembles data/batch489.json + data/full_lists_archive/batch489_full.json
from the four part drafts (A: first four, B: next four, C: next four, D: last four).
Composition (tmp/489/survey489.md): entries 7981-7999 (19) = 16 new (7894-7909) + 2 covered (7985<-205, 7988<-788) + 1 deferred by name (7986, deferred 282); deferred active 279, next 283.
Offsets: TK entry-733 (7894-7897), entry-734 (7898-7909, deferred 7986 has no tarjama); IW TK +1461 (7894), +1462 (7895-7898), +1464 (7899), +1465 (7900-7902), +1466 (7903-7906), +1468 (7907), +1472 (7908-7909); Shamela 548 (7894), 549 (7895-7903), 550 (7904-7909).
Breaks: breaks 1806-1985 recorded in 489 (positions in batches 516/517 range; 1530 total 456-1985); breaks 705-715 inside the range and 716 after it recorded earlier, part B cites 705-715 again after the span.
GATE (coordinator instruction for this run): the four parts are complete
(draft.json + full_lists.json + notes.md in tmp/489/{A,B,C,D}/); no prior
batch closure/render/merge is required or touched here.
STEP 0: BREAKS_489.json still carries break 525 stale in part B wording
(correct part C), parentheses in breaks 1475, 1486, 1496, 1528, 1572, and
the break 598 replacement-character safeguard is a no-op (none present);
drafts already carry the normalised forms. Normalised IN MEMORY only;
source files untouched. BREAKS_489 = previous breaks + new breaks exactly.
Trailing deferred-entry tails after break entry pairs are preserved verbatim.
STEP 0b: HISTORY_489.txt carries two hash signs (deferred 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Parts A/B/C normalised it as
one wording, part D as another — FIX 1 unifies parts A/B/C to the D form
in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C
unified to the D canonical form, so HISTORY_489 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_489.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite the in-range breaks again after the span
(inside the covered clause); the span itself is 456-1985 in all 16.
non-thabit 3 (mursal 7897, 7901; mukhtalaf 7900), all displayed.
documented deviations: 6498 is nephew (ibn akhi) of 7895, not his brother; break 697 item kept verbatim, its correct target is entry 7988; 7908 al-Ansi identity doubt is a probability (ahsib annahu ibn Abi Maryam) with its own numbered tarjama, so new; 7909 al-Ansi akhar tamyiz TK 7265, so new.
Expected tallies (survey, asserted below): jarh/hadith/deaths (7, 4, 5, 8, 1, 7, 4, 0, 12);
relations full/box (66, 99, 46, 60); alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
BATCH = 489
FIRST, LAST = 7894, 7909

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

COVERED = {7985: 205, 7988: 788}
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _e, _cn in COVERED.items():
        assert str(_e) in _note and f"مغطى بالراوي {_cn}" in _note, (rec["n"], "covered token missing", _e, _cn)
    assert "279" in _note and "283" in _note, (rec["n"], "active/next missing")
print("COVERED/DEFERRED tokens present in all 16 notes")

# HISTORY: stored file normalised in memory (STEP 0b); must start with the
# previous stored history verbatim.
HISTORY_PREV = open(os.path.join(ROOT, "tmp", str(BATCH), "HISTORY_488.txt"), encoding="utf-8").read().strip()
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
_BREAKS_PREV = json.load(open(os.path.join(ROOT, "tmp", str(BATCH), "BREAKS_488.json"), encoding="utf-8"))
assert len(_BREAKS) == 1530 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 1985
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS['525'] expected to carry the stale part-B form (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) < 1806} == _BREAKS_PREV, \
    "BREAKS must extend previous breaks with exactly the new breaks"
assert all(str(k) in _BREAKS and str(k) not in _BREAKS_PREV for k in range(1806, 1985 + 1))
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
assert len(FRACTURES) == 1530 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 1985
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

PART_CLAUSE = {'A': 'والمدخلان المغطيان في الدفعة 7985 أبو بكر بن عياش بن سالم الأسدي المقرئ مغطى بالراوي 205 و7988 أبو بكر بن محمد بن عمرو بن حزم مغطى بالراوي 788 والمؤجلة في الدفعة 7986 أبو بكر بن عياش السلمي رقمها 282 والمؤجلون الفعالون 279 والتالي 283', 'B': 'والمغطاة في الدفعة مدخلان من 7981 إلى 7999 وهما 7985 أبو بكر بن عياش بن سالم الأسدي مغطى بالراوي 205 و7988 أبو بكر بن محمد بن عمرو بن حزم مغطى بالراوي 788 وبين 7981 و7982 الكسر 705 صفحة إسلام ويب 8710 إحالة أبو بكر بن علي بن سعيد المروزي القاضي اسمه أحمد بن علي بن سعيد مغطى بالراوي 1669 وبين 7988 و7989 الكسر 706 صفحة إسلام ويب 8717 إحالة أبو بكر بن أبي مريم هو أبو بكر بن عبد الله بن أبي مريم هدفه المدخل 7974 مغطى بالراوي 963 وبين 7988 و7989 الكسر 707 صفحة إسلام ويب 8718 إحالة أبو بكر بن أبي مليكة هو أبو بكر بن عبيد الله بن أبي مليكة هدفه المدخل 7980 جديد متوقع في الدفعة 488 وبين 7989 و7990 الكسر 708 صفحة إسلام ويب 8720 إحالة أبو بكر بن موسى هو ابن أبي شيخ هدفه المدخل 7969 جديد متوقع في الدفعة 488 وبين 7992 و7993 الكسر 709 صفحة إسلام ويب 8724 إحالة أبو بكر بن نافع العبدي اسمه محمد بن أحمد بن نافع مغطى بالراوي 6151 وبين 7996 و7997 الكسر 710 صفحة إسلام ويب 8729 إحالة أبو بكر الأبلي العطار اسمه أحمد بن محمد بن إبراهيم مغطى بالراوي 1714 وبين 7996 و7997 الكسر 711 صفحة إسلام ويب 8730 إحالة أبو بكر الأنصاري المدني اسمه الفضل بن مبشر مغطى بالراوي 5900 وبين 7997 و7998 الكسر 712 صفحة إسلام ويب 8732 إحالة أبو بكر الحنفي الكبير اسمه عبد الله الحنفي مغطى بالراوي 4598 وبين 7997 و7998 الكسر 713 صفحة إسلام ويب 8733 إحالة أبو بكر الحنفي الصغير اسمه عبد الكبير بن عبد المجيد مغطى بالراوي 1242 وبين 7997 و7998 الكسر 714 صفحة إسلام ويب 8734 إحالة أبو بكر الصاغاني هو ابن إسحاق اسمه محمد بن إسحاق بن جعفر مغطى بالراوي 1622 وبين 7997 و7998 الكسر 715 صفحة إسلام ويب 8735 إحالة أبو بكر الصديق اسمه عبد الله بن عثمان مغطى بالراوي 257 والجديد السادس عشر المدخل 7999 أبو بكر العنسي آخر تمييز مكتوب بالراوي 7909 في الجزء د والمؤجلة بالاسم في مدى الدفعة من 7981 إلى 7999 واحدة وهي 7986 أبو بكر بن عياش السلمي رقمها 282 والمؤجلون النشطون 279 والمؤجل التالي 283', 'C': 'والمغطاتان في مدى الدفعة من المدخل 7981 إلى المدخل 7999 اثنتان المدخل 7985 أبو بكر بن عياش بن سالم الأسدي مغطى بالراوي 205 والمدخل 7988 أبو بكر بن محمد بن عمرو بن حزم مغطى بالراوي 788 والمؤجلة بالاسم في المدى واحدة المدخل 7986 أبو بكر بن عياش السلمي مؤجلة بالاسم رقمها 282 والمؤجلون الفعّالون 279 والتالي 283', 'D': 'والمغطاتان في مدى الدفعة المدخل 7985 أبو بكر بن عياش بن سالم الأسدي المقرئ مغطى بالراوي 205 والمدخل 7988 أبو بكر بن محمد بن عمرو بن حزم مغطى بالراوي 788 والكسور 705 إلى 716 داخل المدى وبعده في تنبيهات جيرانها فالمداخل 7981 إلى 7999 تسعة عشر مدخلا ستة عشر جديدا ومغطاتان ومؤجلة واحدة بالاسم والمؤجلة بالاسم في مدى الدفعة المدخل 7986 أبو بكر بن عياش السلمي تمييز المؤجل 282 بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 277 المدخل 7911 يونس بن عبيد الثقفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 278 المدخل 7915 يونس بن محمد الصدوق تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 279 المدخل 7937 أبو إسحاق عن أبي الحويرث باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 280 المدخل 7941 أبو الأسود السلمي باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 281 المدخل 7957 أبو بشر صاحب أبي الزاهرية باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 279 والتالي 283'}
TAIL_BY_N = {7894: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 548', 7895: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7896: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7897: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7898: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7899: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7900: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7901: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7902: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7903: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 549', 7904: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 550', 7905: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 550', 7906: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 550', 7907: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 550', 7908: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 550', 7909: 'والأجسام حية من مسح 489 ونص التقريب حي من الشاملة 550'}
ORDINAL = {7894: 'الأول', 7895: 'الثاني', 7896: 'الثالث', 7897: 'الرابع', 7898: 'الخامس', 7899: 'السادس', 7900: 'السابع', 7901: 'الثامن', 7902: 'التاسع', 7903: 'العاشر', 7904: 'الحادي عشر', 7905: 'الثاني عشر', 7906: 'الثالث عشر', 7907: 'الرابع عشر', 7908: 'الخامس عشر', 7909: 'السادس عشر'}
EXTRA_B = [705, 706, 707, 708, 709, 710, 711, 712, 713, 714, 715]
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
    assert "279" in _seg and "283" in _seg, (rec["n"], "deferred clause missing/incomplete")
print("COVERED/DEFERRED clause + active/next in all 16 notes")

for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names and "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7894: (7981, 7248, 8709, 548, 733, 1461), 7895: (7982, 7249, 8711, 549, 733, 1462), 7896: (7983, 7250, 8712, 549, 733, 1462), 7897: (7984, 7251, 8713, 549, 733, 1462), 7898: (7987, 7253, 8715, 549, 734, 1462), 7899: (7989, 7255, 8719, 549, 734, 1464), 7900: (7990, 7256, 8721, 549, 734, 1465), 7901: (7991, 7257, 8722, 549, 734, 1465), 7902: (7992, 7258, 8723, 549, 734, 1465), 7903: (7993, 7259, 8725, 549, 734, 1466), 7904: (7994, 7260, 8726, 550, 734, 1466), 7905: (7995, 7261, 8727, 550, 734, 1466), 7906: (7996, 7262, 8728, 550, 734, 1466), 7907: (7997, 7263, 8731, 550, 734, 1468), 7908: (7998, 7264, 8736, 550, 734, 1472), 7909: (7999, 7265, 8737, 550, 734, 1472)}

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
    assert sorted(_nums) == list(range(456, 1985 + 1)), (n, "break set")
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == \
        list(range(456, 1985 + 1)) + (EXTRA_B if part_of[n] == "B" else []), \
        (n, "breaks not sorted (part B cites in-range breaks again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no equals wording")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 1530 + (len(EXTRA_B) if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "279" in _seg and "283" in _seg, (n, "deferred clause missing")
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
JARH_LITERAL = {7904, 7908, 7897, 7898, 7899, 7901, 7902}
JARH_FORMULATED = {7896, 7900, 7894, 7895}
JARH_UNKNOWN = {7905, 7906, 7907, 7909, 7903}
HADITH_TEXT = {7905, 7909, 7894, 7896, 7897, 7898, 7901, 7902}
HADITH_TOPIC = {7907}
HADITH_NONE = {7904, 7906, 7908, 7895, 7899, 7900, 7903}
DEATH_NUMERIC = {7904, 7898, 7900, 7895}
DEATH_TEXTUAL = set()
DEATH_UNKNOWN = {7905, 7906, 7907, 7908, 7909, 7894, 7896, 7897, 7899, 7901, 7902, 7903}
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
        _deaths["numeric"], _deaths["textual"], _deaths["none"]) == (7, 4, 5, 8, 1, 7, 4, 0, 12)
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (66, 99, 46, 60), (_full_sh, _full_ta, _box_sh, _box_ta)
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

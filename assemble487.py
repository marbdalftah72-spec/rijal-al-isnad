#!/usr/bin/env python3
"""assemble487.py — assembles data/batch487.json + data/full_lists_archive/batch487_full.json
from the four part drafts (A: 7862-7865, B: 7866-7869, C: 7870-7873, D: 7874-7877
as written).

Composition (tmp/487/survey487.md, corrected at assembly): entries 7943-7961
(19) = 15 new (7862, 7863, 7865-7877) + 3 covered (7945 Abu Umama al-Balawi
<-413, 7952 Abu Burda ibn Abi Musa <-602, 7953 Abu Burda ibn Niyar <-439)
+ 1 deferred by name (7957 Abu Bishr sahib Abi al-Zahiriyya, deferral 281);
278 active deferrals, next 282. The survey wrote 16 new + 2 covered: entry
7945 is the SAME man as narrator 413 (batch26 main record "Abu Umama ibn
Tha'laba al-Ansari", audit_batch26.md line 49 cites TK 7213 / IW 8633 — the
live head of entry 7945 itself; direct read at assembly). Number 7864 stays
VACANT with no renumbering (coordinator decision in PROGRESS.md; precedent
6215 in batch 384, also 4901/6144/6159/6181/6183): record 7864 is deleted
from the assembled batch and the archive, and the numbering alerts of the
remaining 15 are updated IN MEMORY below (covered clause, neighbours of
7863/7865, ordinals from 7865 on, part B "sixteenth", part D composition);
the drafts are not modified.
Offsets: TK entry-732 (7943-7956) then entry-733 (7958-7961, deferred 7957
has no tarjama); IW TK+1411 to TK+1446 by narrator (see MAP); Shamela 544
(7862-7865), 545 (7866-7869), 546 (7870-7874), 547 (7875-7877).
Breaks 1454-1627 recorded in 487, positions in the 515-516 range (1172 total
456-1627); breaks 652-689 inside the range recorded earlier. Survey section
saying numbering alerts carry breaks 456-1453 is a copy error from 486
(documented in all four part notes); 456-1627 is built.
GATE: the four parts of 487 are complete (draft + full_lists + notes in
tmp/487/{A,B,C,D}/); no prior-batch closing is required here (assembly only,
no render/merge).
STEP 0: BREAKS_487.json still carries break 525 stale in part B wording
(correct part C) and parentheses in new breaks 1475/1486/1496/1528/1572;
drafts already carry the normalised forms. Normalised IN MEMORY only.
BREAKS_487 = BREAKS_486 + breaks 1454-1627 exactly. Breaks with a tail after
their two entries (deferred or covered entry between them: 615, 643, 651,
720-730, 739, 740, 743, 744, 756, 848-852, 946-948, 1014, 1015, 1054,
1068, 1069, 1162-1165, 1189-1191, 1204, 1205, 1234-1238, 1255-1258,
1268-1271, 1282, 1283, 1305, 1306, 1331, 1332, 1353, 1354, 1370-1375)
are preserved.
STEP 0b: HISTORY_487.txt carries two hash signs (deferrals 270, 262,
inherited) and (TK 6947) with parens/Latin, all tofu in visible fields
(343 lesson); drafts carry them normalised. Parts A/B/C normalised it as
one wording, part D as another — FIX 1 unifies parts A/B/C to the D form
in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C unified to the D
canonical form, so HISTORY_487 is identical in all 15.
FIX 2 (coordinator, vacant 7864): record 7864 deleted; numbering alerts of
the 15 updated in memory (see above); 7877's special alert "sixteenth" and
7870/7871's covered-pair wording updated likewise. Documented in audit.
SPAN: break spans rebuilt from BREAKS_487.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens); any draft
variant is unified (documented in audit). Part B additionally cites breaks
652-689 by number after the span (inside the covered clause).
Non-thabit 1 (mukhtalaf 7876 talmid Amara ibn Ghaziyya), displayed.
Expected tallies: jarh 6 literal / 2 formulated / 7 unmentioned;
hadith 12 text / 1 topic / 2 none;
deaths 2 numeric / 3 textual / 10 none;
relations full 25 shuyukh / 34 talamid, boxes 25 / 34, dropped 0 / 0;
alerts 75 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]
EXPECTED = [7862, 7863] + list(range(7865, 7878))  # 7864 VACANT (7945 covered <-413)

# GATE: parts of 487 complete (no prior closing gate; assembly only).
for _p in PARTS:
    for _f in ("draft.json", "full_lists.json", "notes.md"):
        _path = os.path.join(ROOT, "tmp", "487", _p, _f)
        assert os.path.exists(_path), f"GATE: {_path} missing — part {_p} of 487 incomplete"
print("GATE: parts A-D of 487 complete (draft + full_lists + notes)")

def load(p):
    with open(os.path.join(ROOT, "tmp", "487", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "487", p, "full_lists.json"), encoding="utf-8") as f:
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
    fl = load_full(p)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(7862, 7878)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7862, 7878)}, set(full_lists)

# FIX 2 (coordinator, vacant 7864): delete record 7864 (entry 7945, same man
# as narrator 413 — batch26 main record + audit_batch26.md line 49 + live
# head TK 7213/IW 8633) from batch and archive; number stays vacant.
_dup = next(r for r in records if r["n"] == 7864)
assert _dup["name"] == "أبو أمامة البلوي", _dup["name"]
records = [r for r in records if r["n"] != 7864]
del full_lists["7864"]
assert [r["n"] for r in records] == EXPECTED, [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in EXPECTED}, set(full_lists)
print("FIX 2: record 7864 deleted (7945 covered <-413); 7864 VACANT, no renumbering")

# FIX 1 (coordinator): parts A/B/C history variant unified to the D canonical.
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form")

# FIX 2 (continued): numbering alerts of the 15 updated in memory.
VACANT_CLAUSE = "والرقم 7864 شاغر بلا إعادة ترقيم لأن المدخل 7945 مغطى بالراوي 413"
PART_COVERED_OLD = {
    "A": "والمدخلان المغطيان في الدفعة 7952 أبو بردة بن أبي موسى الأشعري مغطى بالراوي 602 و7953 أبو بردة بن نيار البلوي مغطى بالراوي 439",
    "B": "والمغطاتان في الدفعة مدخلان من 7943 إلى 7961 وهما 7952 أبو بردة بن أبي موسى الأشعري مغطى بالراوي 602 و7953 أبو بردة بن نيار البلوي مغطى بالراوي 439",
    "C": "والمغطاتان في مدى الدفعة من المدخل 7943 إلى المدخل 7961 اثنتان المدخل 7952 أبو بردة بن أبي موسى الأشعري مغطى بالراوي 602 والمدخل 7953 أبو بردة بن نيار البلوي مغطى بالراوي 439",
    "D": "والمغطاتان في مدى الدفعة اثنتان المدخل 7952 أبو بردة بن أبي موسى مغطى بالراوي 602 والمدخل 7953 أبو بردة بن نيار مغطى بالراوي 439",
}
PART_COVERED_NEW = {
    "A": "والمداخل المغطاة في الدفعة ثلاثة 7945 أبو أمامة البلوي مغطى بالراوي 413 و7952 أبو بردة بن أبي موسى الأشعري مغطى بالراوي 602 و7953 أبو بردة بن نيار البلوي مغطى بالراوي 439 " + VACANT_CLAUSE,
    "B": "والمغطاة في الدفعة ثلاثة مداخل من 7943 إلى 7961 وهي 7945 أبو أمامة البلوي مغطى بالراوي 413 و7952 أبو بردة بن أبي موسى الأشعري مغطى بالراوي 602 و7953 أبو بردة بن نيار البلوي مغطى بالراوي 439 " + VACANT_CLAUSE,
    "C": "والمغطاة في مدى الدفعة من المدخل 7943 إلى المدخل 7961 ثلاثة المدخل 7945 أبو أمامة البلوي مغطى بالراوي 413 والمدخل 7952 أبو بردة بن أبي موسى الأشعري مغطى بالراوي 602 والمدخل 7953 أبو بردة بن نيار البلوي مغطى بالراوي 439 " + VACANT_CLAUSE,
    "D": "والمغطاة في مدى الدفعة ثلاثة المدخل 7945 أبو أمامة البلوي مغطى بالراوي 413 والمدخل 7952 أبو بردة بن أبي موسى مغطى بالراوي 602 والمدخل 7953 أبو بردة بن نيار مغطى بالراوي 439 " + VACANT_CLAUSE,
}
ORDINAL_OLD = {7865: "الرابع", 7866: "الخامس", 7867: "السادس", 7868: "السابع",
               7869: "الثامن", 7870: "التاسع", 7871: "العاشر", 7872: "الحادي عشر",
               7873: "الثاني عشر", 7874: "الثالث عشر", 7875: "الرابع عشر",
               7876: "الخامس عشر", 7877: "السادس عشر"}
ORDINAL_NEW = {7865: "الثالث", 7866: "الرابع", 7867: "الخامس", 7868: "السادس",
               7869: "السابع", 7870: "الثامن", 7871: "التاسع", 7872: "العاشر",
               7873: "الحادي عشر", 7874: "الثاني عشر", 7875: "الثالث عشر",
               7876: "الرابع عشر", 7877: "الخامس عشر"}
for _r in records:
    _n = _r["n"]
    _note = _r["alerts"][0]["note"]
    _p = part_of[_n]
    assert _note.count(PART_COVERED_OLD[_p]) == 1, (_n, "covered clause old form")
    _note = _note.replace(PART_COVERED_OLD[_p], PART_COVERED_NEW[_p])
    if _n == 7863:
        _old = "والمدخل بعده 7945 أبو أمامة البلوي جديد بالراوي 7864 في هذه الدفعة"
        assert _note.count(_old) == 1, _n
        _note = _note.replace(_old, "والمدخل بعده 7945 أبو أمامة البلوي مغطى بالراوي 413 والرقم 7864 شاغر بلا إعادة ترقيم")
    if _n == 7865:
        _old = "والمدخل قبله 7945 أبو أمامة البلوي جديد بالراوي 7864 في هذه الدفعة"
        assert _note.count(_old) == 1, _n
        _note = _note.replace(_old, "والمدخل قبله 7945 أبو أمامة البلوي مغطى بالراوي 413 والرقم 7864 شاغر بلا إعادة ترقيم")
    if _p == "B":
        _old = "والجديد السادس عشر المدخل 7961 أبو بصير العبدي مكتوب بالراوي 7877 في الجزء د"
        assert _note.count(_old) == 1, _n
        _note = _note.replace(_old, "والجديد الخامس عشر المدخل 7961 أبو بصير العبدي مكتوب بالراوي 7877 في الجزء د")
    if _p == "D":
        _old = "فالمداخل 7943 إلى 7961 تسعة عشر مدخلا ستة عشر جديدا واثنتان مغطاتان ومؤجلة واحدة بالاسم"
        assert _note.count(_old) == 1, _n
        _note = _note.replace(_old, "فالمداخل 7943 إلى 7961 تسعة عشر مدخلا خمسة عشر جديدا وثلاثة مغطاة ومؤجلة واحدة بالاسم والرقم 7864 شاغر بلا إعادة ترقيم")
    if _n in ORDINAL_OLD:
        _old = "هذا هو الجديد %s في الدفعة" % ORDINAL_OLD[_n]
        assert _note.count(_old) == 1, (_n, "ordinal old")
        _note = _note.replace(_old, "هذا هو الجديد %s في الدفعة" % ORDINAL_NEW[_n])
    _r["alerts"][0]["note"] = _note
# FIX 2 (special alerts): 7877 sixteenth -> fifteenth; 7870/7871 covered pair.
_r77 = next(r for r in records if r["n"] == 7877)
for _a in _r77["alerts"]:
    if "الجديد السادس عشر" in _a["name"]:
        _a["name"] = _a["name"].replace("الجديد السادس عشر", "الجديد الخامس عشر")
    if "هذا هو الجديد السادس عشر في الدفعة" in _a["note"]:
        _a["note"] = _a["note"].replace("هذا هو الجديد السادس عشر في الدفعة",
                                        "هذا هو الجديد الخامس عشر في الدفعة والرقم 7864 شاغر بلا إعادة ترقيم لأن المدخل 7945 مغطى بالراوي 413")
_r70 = next(r for r in records if r["n"] == 7870)
for _a in _r70["alerts"][2:]:
    if "ثم المغطاتان المدخل 7952" in _a["note"]:
        _a["note"] = _a["note"].replace("ثم المغطاتان المدخل 7952",
                                        "ثم المغطيان بعده المدخل 7952")
        _a["note"] += " والمغطى الثالث في الدفعة المدخل 7945 أبو أمامة البلوي مغطى بالراوي 413 والرقم 7864 شاغر بلا إعادة ترقيم"
_r71 = next(r for r in records if r["n"] == 7871)
for _a in _r71["alerts"][2:]:
    if "وقبله المغطاتان المدخل 7952" in _a["note"]:
        _a["note"] = _a["note"].replace("وقبله المغطاتان المدخل 7952",
                                        "وقبله المغطيان المدخل 7952")
        _a["note"] += " والمغطى الثالث في الدفعة المدخل 7945 أبو أمامة البلوي مغطى بالراوي 413 والرقم 7864 شاغر بلا إعادة ترقيم"
print("FIX 2: numbering alerts of the 15 updated (3 covered incl. 7945<-413, vacant 7864, ordinals)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7945", "413", "7952", "602", "7953", "439", "7957", "281", "278", "282", "7864"):
        assert _cov in _note, (rec["n"], "covered/deferred/vacant token missing", _cov)
print("COVERED: 3 covered (7945<-413, 7952<-602, 7953<-439) + 1 deferred (7957, 281) / 278 active, next 282, vacant 7864, in all 15 notes")

# HISTORY_487 canonical: stored file with hashes/TK normalised in memory.
HISTORY_487_STORED = open(os.path.join(ROOT, "tmp", "487", "HISTORY_487.txt"), encoding="utf-8").read().strip()
HISTORY_486_STORED = open(os.path.join(ROOT, "tmp", "487", "HISTORY_486.txt"), encoding="utf-8").read().strip()
assert HISTORY_487_STORED.startswith(HISTORY_486_STORED), "HISTORY_487 must start with HISTORY_486 verbatim"
assert HISTORY_487_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_487_STORED and "المؤجل #262" in HISTORY_487_STORED and "(TK 6947)" in HISTORY_487_STORED, \
    "STEP 0b: stored HISTORY_487 expected to carry two hashes + (TK 6947) (normalised in memory)"
HISTORY_487 = (HISTORY_487_STORED.replace("المؤجل #270", "المؤجل 270")
               .replace("المؤجل #262", "المؤجل 262")
               .replace("(TK 6947)", "برقم الترجمة 6947"))
NEW_SENTENCES_487 = HISTORY_487[len(HISTORY_486_STORED.replace("المؤجل #270", "المؤجل 270")
                                 .replace("المؤجل #262", "المؤجل 262")
                                 .replace("(TK 6947)", "برقم الترجمة 6947")):].strip()
assert NEW_SENTENCES_487 and "9906" in NEW_SENTENCES_487 and "2351" in NEW_SENTENCES_487
print("HISTORY_487 stored (hashes + TK parens normalised in memory) == canonical; new tail breaks 1454-1627")

# ---------------------------------------------------------------- STEP 0 (in-memory)
_spec = importlib.util.spec_from_file_location(
    'num487D', os.path.join(ROOT, "tmp", "487", "D", "numbering487.py"))
num487D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num487D)
dist_phrase = num487D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)((?: والمدخل \d+ (?:مؤجل|مغطى) بينهما)|(?: والمدخلان \d+ و\d+ مؤجلان بينهما))?$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "487", "BREAKS_487.json"), encoding="utf-8"))
_BREAKS_486 = json.load(open(os.path.join(ROOT, "tmp", "487", "BREAKS_486.json"), encoding="utf-8"))
assert len(_BREAKS) == 1172 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 1627
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_487['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 1453} == _BREAKS_486, \
    "BREAKS_487 must extend BREAKS_486 with exactly breaks 1454-1627"
for _k, _iw in (("1454", "9906"), ("1455", "9907"), ("1475", "9931"), ("1623", "10090"), ("1627", "10094")):
    assert "صفحة إسلام ويب " + _iw in _BREAKS[_k], (_k, _iw)
_PAREN_BREAKS = [k for k, v in _BREAKS.items() if "(" in v or ")" in v]
assert _PAREN_BREAKS == ["1475", "1486", "1496", "1528", "1572"], _PAREN_BREAKS
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
for _k in _PAREN_BREAKS:
    _BREAKS[_k] = _BREAKS[_k].replace("(", "").replace(")", "")
print("STEP0: break 525 + parens in 1475/1486/1496/1528/1572 normalised in memory (BREAKS_487.json untouched)")
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 1172 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 1627

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb, tail in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        elif entry < bb:
            ph = dist_phrase('قبل', 0)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d%s'
                     % (num, iw, text, ph, ba, bb, tail))
    return ' '.join(parts)

# Box-order step (458 FIX 6): reorder boxes to al-Mizzi (full-list) order.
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
            assert q, (n, "no القائمتان alert for box-order fix")
            qnote = q[0]["note"]
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert qnote.count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = qnote.replace(old_join, new_join)
            print(f"BOX-ORDER {n} {kind}: القائمتان kept-names enumeration reordered to match")

TAIL_BY_N = {7862: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 544',
             7863: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 544',
             7865: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 544',
             7866: 'والأجسام حية من مسحي 486 و487 ونص التقريب حي من الشاملة 545',
             7867: 'والأجسام حية من مسحي 486 و487 ونص التقريب حي من الشاملة 545',
             7868: 'والأجسام حية من مسحي 486 و487 ونص التقريب حي من الشاملة 545',
             7869: 'والأجسام حية من مسحي 486 و487 ونص التقريب حي من الشاملة 545',
             7870: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 546',
             7871: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 546',
             7872: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 546',
             7873: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 546',
             7874: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 546',
             7875: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 547',
             7876: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 547',
             7877: 'والأجسام حية من مسح 487 ونص التقريب حي من الشاملة 547'}
ORDINAL = {7862: 'الأول', 7863: 'الثاني'}
ORDINAL.update(ORDINAL_NEW)
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert TAIL_BY_N[rec["n"]] in _num["note"] and _num["note"].endswith(TAIL_BY_N[rec["n"]]), \
        (rec["n"], "batch tail missing/wrong")
    assert PART_COVERED_NEW[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    assert "هذا هو الجديد %s في الدفعة" % ORDINAL[rec["n"]] in _num["note"], \
        (rec["n"], "ordinal marker wrong")

# Deslash guard (458 FIX 7).
_SLASH_RE = re.compile(r'(\d+)/(\d+)')
def _deslash(note):
    while _SLASH_RE.search(note):
        note = _SLASH_RE.sub(r'\1 و\2', note)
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
    assert PART_COVERED_NEW[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    _ci = _num["note"].find(PART_COVERED_NEW[p]) + len(PART_COVERED_NEW[p])
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_num["note"].find(PART_COVERED_NEW[p]):_ni]
    assert "278" in _seg and "282" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg[:200])
print("COVERED/DEFERRED: 3 covered + 1 deferred in range (278 active, next 282) + vacant 7864 in all 15 notes")

# Prophet in shaykh boxes: 7862, 7867, 7876 are Companions (expected).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if "النبي محمد" in _names or "رسول الله" in _names:
        print(f"PROPHET-IN-BOX {rec['n']}: Companion, shaykh box as written")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7862: (7943, 7211, 8622, 544, 732, 1411), 7863: (7944, 7212, 8630, 544, 732, 1418),
       7865: (7946, 7214, 8634, 544, 732, 1420), 7866: (7947, 7215, 8635, 545, 732, 1420),
       7867: (7948, 7216, 8639, 545, 732, 1423), 7868: (7949, 7217, 8648, 545, 732, 1431),
       7869: (7950, 7218, 8651, 545, 732, 1433), 7870: (7951, 7219, 8655, 546, 732, 1436),
       7871: (7954, 7222, 8663, 546, 732, 1441), 7872: (7955, 7223, 8664, 546, 732, 1441),
       7873: (7956, 7224, 8669, 546, 732, 1445), 7874: (7958, 7225, 8670, 546, 733, 1445),
       7875: (7959, 7226, 8671, 547, 733, 1445), 7876: (7960, 7227, 8672, 547, 733, 1445),
       7877: (7961, 7228, 8674, 547, 733, 1446)}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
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
    assert note[s:e].rstrip() == HISTORY_487 + " و" or note[s:e].rstrip() == HISTORY_487, (n, "draft history is not canonical HISTORY_487")
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_487.json canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale 525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "525 الجزء ج missing")
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 1628)), (n, "break set", len(_nums))
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    _extra = list(range(652, 690)) if part_of[n] == "B" else []
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 1628)) + _extra, \
        (n, "breaks not sorted (part B cites 652-689 again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_487 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 1172 + len(_extra), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_COVERED_NEW[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "278" in _seg and "282" in _seg, (n, "deferred clause missing", _seg[:200])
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
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "أبا in القائمتان")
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
assert len(spans) == 1, f"HISTORY_487 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_487 + " و" or list(spans)[0].rstrip() == HISTORY_487, "history span is not canonical"
print("HISTORY_487 identical in all 15 (HISTORY_486 + breaks 1454-1627 sentences, hashes normalised)")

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
print("SCAN: no equals sign and no hash sign in any string value of the 15 records")

_jarh = {"literal": 0, "formulated": 0, "unmentioned": 0}
_hadith = {"text": 0, "topic": 0, "none": 0}
_deaths = {"numeric": 0, "textual": 0, "none": 0}
JARH_LITERAL = {7865, 7868, 7870, 7871, 7872, 7874}
JARH_FORMULATED = {7866, 7877}
JARH_UNKNOWN = {7862, 7863, 7867, 7869, 7873, 7875, 7876}
HADITH_TEXT = {7862, 7863, 7865, 7866, 7867, 7868, 7871, 7872, 7873, 7874, 7875, 7876}
HADITH_TOPIC = {7869}
HADITH_NONE = {7870, 7877}
DEATH_NUMERIC = {7870, 7873}
DEATH_TEXTUAL = {7868, 7871, 7876}
DEATH_UNKNOWN = set(EXPECTED) - DEATH_NUMERIC - DEATH_TEXTUAL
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
        _deaths["textual"] += 1
_full_sh = sum(len(r["shuyukh"]) for r in full)
_full_ta = sum(len(r["talamid"]) for r in full)
_box_sh = sum(len(r["shuyukh"]) for r in trimmed)
_box_ta = sum(len(r["talamid"]) for r in trimmed)
_alerts = sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 6/2/7)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 12/1/2)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 2/3/10)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 25/34, boxes 25/34, dropped 0/0)")
print("TALLY alerts:", _alerts, "(expected 75)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (6, 2, 7), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (12, 1, 2), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (2, 3, 10), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (25, 34, 25, 34), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 75, _alerts

out = os.path.join(ROOT, "data", "batch487.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch487_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE487 OK")

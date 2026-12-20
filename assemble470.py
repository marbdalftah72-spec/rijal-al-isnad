#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble470.py — assembles data/batch470.json + data/full_lists_archive/batch470_full.json
from the four part drafts (A: 7590-7593, B: 7594-7597, C: 7598-7601, D: 7602-7605).
Composition (tmp/470/survey470.md): entries 7588-7606 (19 entries)
= 16 new (7590-7605) + 3 covered (7591 <-216, 7604 <-1576, 7605 <-1659)
+ 0 deferred in range (268: entry 7607 after the range; 267 active, next 269).
Offsets: TK is entry minus 723 through entry 7599, entry minus 722 from
entry 7600 (TK 6877 has no Taqrib entry); IW is TK plus 1331 through
TK 6867, plus 1332 from TK 6868 (break 573); Shamela 519 (7590-7599),
520 (7600-7605). Head IW 8196 reads 6885, a typo for printed 6865.
GATE: batch 469 closed (data/batch469.json present).
STEP 0: BREAKS_470.json still carries break 525 stale «في الجزء ب» (correct
«في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY only.
BREAKS_470 = BREAKS_469 + break 573 exactly (118 breaks 456-573).
ASSEMBLE_FIX 1: 7605 box/full death of Yahya ibn Abd Allah ibn Ubayd Allah
ibn Abi Mulayka «غير مذكورة» -> «ت 173 هـ» from governing delivered record
7589 (batch469, closed after part D was written; D notes flag this).
Expected tallies (survey, corrected shuyukh sum 78 not 85, boxes 55 not 60,
dropped 23 not 25; per-narrator survey counts sum to 78):
jarh 13 literal / 2 formulated / 1 unmentioned;
hadith 2 text / 0 topic / 14 none; deaths 3 numeric / 1 textual / 12 none;
relations full 78 shuyukh / 125 talamid, boxes 55 / 64, dropped 23 / 61;
alerts 80 (5 each). All relations thabit.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 470 is built only after 469 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch469.json")), \
    "GATE: data/batch469.json missing — 469 must be closed before 470 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "470", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "470", p, "full_lists.json"), encoding="utf-8") as f:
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
    fl = load_full(p, draft)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(7590, 7606)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7590, 7606)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 3-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7591", "216", "7604", "1576", "7605", "1659"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 3 covered (7591<-216, 7604<-1576, 7605<-1659) in all 16 notes")

# HISTORY_470 = HISTORY_469 (stored) + the five new survey sentences
# (8196 head correction, break 573, TK 6877, deferred 7607, 7614/7615 swap).
HISTORY_469_STORED = open(os.path.join(ROOT, "tmp", "469", "HISTORY_469.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_470 = 'ثم تبين في الدفعة 470 أن رأس جسم إسلام ويب 8196 «6885» خطأ مطبعي وأن رقم الترجمة المطبوع ليحيى بن عبد الله بن مالك بن عياض 6865 من نص تهذيب الكمال المطبوع المحلي فالترجمة تساوي المدخل ناقص 723 للمدخل 7588 والرقم 6885 للمدخل 7608 يحيى بن عروة بن الزبير وحده ثم جسم إسلام ويب 8199 وهم يحيى بن عبد الله مولى أبي بكر صوابه يحيى بن عثمان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1332 من الترجمة 6868 ثم الترجمة 6877 يحيى بن عبيد الله عن عبيد الله بن مسلم بلا مدخل تقريب فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 722 من المدخل 7600 ثم في الدفعة 470 المدخل 7607 يحيى بن عثمان الحربي تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 723 من المدخل 7608 ثم الترجمة 6891 يحيى بن أبي عمر العدني قبل الترجمة 6892 يحيى بن عمرو بن مالك النكري في ترتيب تهذيب الكمال على خلاف ترتيب التقريب فصارت الترجمة تساوي المدخل ناقص 724 للمدخل 7615 وناقص 722 للمدخل 7614'
HISTORY_470 = HISTORY_469_STORED + " " + NEW_SENTENCES_470
HISTORY_470_STORED = open(os.path.join(ROOT, "tmp", "470", "HISTORY_470.txt"), encoding="utf-8").read().strip()
assert HISTORY_470_STORED == HISTORY_470, "HISTORY_470 file must equal HISTORY_469 + the five new sentences"
print("HISTORY_470 stored == canonical (HISTORY_469 + the five new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_470.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering470.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num470D', os.path.join(ROOT, "tmp", "470", "D", "numbering470.py"))
num470D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num470D)
dist_phrase = num470D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "470", "BREAKS_470.json"), encoding="utf-8"))
_BREAKS_469 = json.load(open(os.path.join(ROOT, "tmp", "469", "BREAKS_469.json"), encoding="utf-8"))
assert len(_BREAKS) == 118 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 573
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_470['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 572} == _BREAKS_469, \
    "BREAKS_470 must extend BREAKS_469 with exactly break 573"
assert "صفحة إسلام ويب 8199" in _BREAKS["573"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_470.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 469).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 118 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 573

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        elif entry < bb:
            ph = dist_phrase('قبل', 0)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d'
                     % (num, iw, text, ph, ba, bb))
    return ' '.join(parts)

# Box-order step (458 FIX 6): reorder boxes to al-Mizzi (full-list)
# order where a part ordered them by fame; patch the kept-names
# enumerations in the «القائمتان» note to match.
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

# Covered clause (3 covered, full clause in every note) +
# deferred clause (1 new by name after range, 268; 267 active, next 269)
# — exact clause per part asserted below.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7591 يحيى بن عبد الحميد الحماني مغطى بالراوي 216 و7604 يحيى بن عثمان الحمصي مغطى بالراوي 1576 و7605 يحيى بن عثمان بن صالح السهمي مغطى بالراوي 1659 والمدخل المؤجل بالاسم بعد الدفعة 7607 يحيى بن عثمان الحربي مؤجل بالاسم 268 والمؤجلون الفعالون 267 والتالي 269',
    'B': 'والمداخل المغطاة في الدفعة 7591 يحيى بن عبد الحميد الحماني مغطى بالراوي 216 و7604 يحيى بن عثمان الحمصي مغطى بالراوي 1576 و7605 يحيى بن عثمان بن صالح السهمي مغطى بالراوي 1659 والجديد السادس عشر المدخل 7606 يحيى بن عثمان التيمي مكتوب بالراوي 7605 في الجزء د والمؤجل بالاسم بعد المدى المدخل 7607 يحيى بن عثمان الحربي وهو المؤجل 268 والمؤجلون الفعالون 267 والمؤجل التالي 269',
    'C': 'والمغطاة في مدى الدفعة ثلاثة المدخل 7591 يحيى بن عبد الحميد الحماني مغطى بالراوي 216 والمدخل 7604 يحيى بن عثمان الحمصي مغطى بالراوي 1576 والمدخل 7605 يحيى بن عثمان بن صالح السهمي مغطى بالراوي 1659 والمؤجلون بالاسم في الدفعة 470 واحد المدخل 7607 يحيى بن عثمان الحربي المؤجل 268 والمؤجلون الفعّالون 267 والتالي 269',
    'D': 'والمداخل المغطاة في الدفعة 7591 يحيى بن عبد الحميد الحماني مغطى بالراوي 216 و7604 يحيى بن عثمان الحمصي مغطى بالراوي 1576 و7605 يحيى بن عثمان بن صالح السهمي مغطى بالراوي 1659 وبعد مدى الدفعة 470 مؤجل جديد بالاسم المؤجل 268 المدخل 7607 يحيى بن عثمان الحربي بلا ترجمة مستقلة مرقمة في تهذيب الكمال فالمؤجلون الفعالون مئتين وسبعة وستين والتالي 269',
}
TAIL_BY_N = {}
for _n in range(7590, 7600):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 469 و470 ونص التقريب حي من الشاملة 519"
for _n in range(7600, 7606):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 469 و470 ونص التقريب حي من الشاملة 520"
ORDINAL = {
    7590: 'الأول',
    7591: 'الثاني',
    7592: 'الثالث',
    7593: 'الرابع',
    7594: 'الخامس',
    7595: 'السادس',
    7596: 'السابع',
    7597: 'الثامن',
    7598: 'التاسع',
    7599: 'العاشر',
    7600: 'الحادي عشر',
    7601: 'الثاني عشر',
    7602: 'الثالث عشر',
    7603: 'الرابع عشر',
    7604: 'الخامس عشر',
    7605: 'السادس عشر',
}
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert TAIL_BY_N[rec["n"]] in _num["note"] and _num["note"].endswith(TAIL_BY_N[rec["n"]]), \
        (rec["n"], "batch tail missing/wrong")
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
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

# Covered/deferred clauses present in every note.
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    _ci = _num["note"].find(PART_CLAUSE[p]) + len(PART_CLAUSE[p])
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_num["note"].find(PART_CLAUSE[p]):_ni]
    assert ("267" in _seg or "مئتين وسبعة وستين" in _seg) and "269" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (3 covered) + deferred clause (268 new after range; 267 active, next 269) in all 16 notes")

# النبي محمد is shaykh of none of 7590-7605.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7590: (7588, 6865, 8196, 519, 723, 1331),
    7591: (7589, 6866, 8197, 519, 723, 1331),
    7592: (7590, 6867, 8198, 519, 723, 1331),
    7593: (7592, 6869, 8201, 519, 723, 1332),
    7594: (7593, 6870, 8202, 519, 723, 1332),
    7595: (7594, 6871, 8203, 519, 723, 1332),
    7596: (7595, 6872, 8204, 519, 723, 1332),
    7597: (7596, 6873, 8205, 519, 723, 1332),
    7598: (7597, 6874, 8206, 519, 723, 1332),
    7599: (7598, 6875, 8207, 519, 723, 1332),
    7600: (7599, 6876, 8208, 520, 723, 1332),
    7601: (7600, 6878, 8210, 520, 722, 1332),
    7602: (7601, 6879, 8211, 520, 722, 1332),
    7603: (7602, 6880, 8212, 520, 722, 1332),
    7604: (7603, 6881, 8213, 520, 722, 1332),
    7605: (7606, 6884, 8216, 520, 722, 1332),
}

# ASSEMBLE_FIX 1: governing death for 7589 now delivered (see docstring).
for _r in records:
    if _r["n"] == 7605:
        for _x in _r["shuyukh"]:
            if _x["name"] == "يحيى بن عبد الله بن عبيد الله بن أبي مليكة":
                assert _x["death"] == "غير مذكورة", _x
                _x["death"] = "ت 173 هـ"
                print("ASSEMBLE_FIX 1: 7605 shaykh 7589 death غير مذكورة -> ت 173 هـ (batch469 governing)")
        for _x in full_lists["7605"]["shuyukh"]:
            if _x["name"] == "يحيى بن عبد الله بن عبيد الله بن أبي مليكة":
                assert _x["death"] == "غير مذكورة", _x
                _x["death"] = "ت 173 هـ"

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
    assert note[s:e].rstrip() == HISTORY_470 + " و" or note[s:e].rstrip() == HISTORY_470, (n, "draft history is not canonical HISTORY_470")
    # Rebuild the break span from BREAKS_470.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_470.json canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale 525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "525 الجزء ج missing")
    # Break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 574)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 574)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_470 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 118, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("267" in _seg or "مئتين وسبعة وستين" in _seg) and "269" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_470 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_470 + " و" or list(spans)[0].rstrip() == HISTORY_470, "history span is not canonical"
print("HISTORY_470 identical in all 16 (HISTORY_469 + the five new sentences)")

# Visible-field scan: no equals sign and no hash sign in any string value.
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

# Tallies against the survey expectation (printed, and asserted here so a
# silent drift cannot pass assembly).
_jarh = {"literal": 0, "formulated": 0, "unmentioned": 0}
_hadith = {"text": 0, "topic": 0, "none": 0}
_deaths = {"numeric": 0, "textual": 0, "none": 0}
for r in trimmed:
    # Explicit classification (survey): 7596/7597 Ibn Hibban alone ->
    # formulated; 7603 unmentioned.
    if r["n"] in (7603,):
        assert r["jarh"].startswith("غير مذكور"), r["n"]
        _jarh["unmentioned"] += 1
    elif r["n"] in (7596, 7597):
        _jarh["formulated"] += 1
    else:
        _jarh["literal"] += 1
    if r["hadith"].startswith("لم يرد في ترجمته عند المزي حديث بنصه"):
        _hadith["none"] += 1
    else:
        _hadith["text"] += 1
    if r["death"] == "غير مذكورة":
        _deaths["none"] += 1
    elif re.search(r"\d", r["death"]):
        _deaths["numeric"] += 1
    else:
        _deaths["textual"] += 1
_full_sh = sum(len(r["shuyukh"]) for r in full)
_full_ta = sum(len(r["talamid"]) for r in full)
_box_sh = sum(len(r["shuyukh"]) for r in trimmed)
_box_ta = sum(len(r["talamid"]) for r in trimmed)
_alerts = sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 13/2/1)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 2/0/14)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 3/1/12)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 78/125, boxes 55/64, dropped 23/61)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (13, 2, 1), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (2, 0, 14), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (3, 1, 12), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (78, 125, 55, 64), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch470.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch470_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE470 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble468.py — assembles data/batch468.json + data/full_lists_archive/batch468_full.json
from the four part drafts (A: 7558-7561, B: 7562-7565, C: 7566-7569, D: 7570-7573).
Composition (tmp/468/survey468.md): entries 7541-7566 (26 entries)
= 16 new (7558-7573) + 7 covered (7548 <-167, 7549 <-1680, 7554 <-1160,
7557 <-54, 7558 <-1237, 7559 <-149, 7563 <-1186)
+ 3 deferred by name (264: entry 7541, 265: entry 7544, 266: entry 7552;
265 active after this batch, next 267).
Offsets: TK is entry minus 721 through entry 7543, entry minus 722 from
entry 7545 (7544 deferred), entry minus 723 from entry 7553 (7552 deferred),
entry minus 722 from entry 7562 (TK 6839 has no Taqrib entry, break 566);
IW is TK plus 1324 through TK 6821, plus 1325 from TK 6822 (break 565),
plus 1326 from TK 6840 (break 567), plus 1327 from TK 6842 (break 568),
plus 1328 from TK 6843 (break 569); Shamela 516 (7558-7566), 517 (7567-7573).
GATE: batch 467 closed (data/batch467.json present).
STEP 0: BREAKS_468.json still carries break 525 stale «في الجزء ب» (correct
«في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY only.
BREAKS_468 = BREAKS_467 + breaks 565-569 exactly (114 breaks 456-569).
Expected tallies (survey): jarh 11 literal / 4 formulated / 1 unmentioned;
hadith 8 text / 0 topic / 8 none; deaths 5 numeric / 3 textual / 8 none;
relations full 114 shuyukh / 169 talamid, boxes 70 / 73, dropped 44 / 96;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 468 is built only after 467 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch467.json")), \
    "GATE: data/batch467.json missing — 467 must be closed before 468 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "468", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "468", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7558, 7574)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7558, 7574)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 7-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7548", "167", "7549", "1680", "7554", "1160", "7557", "54", "7558", "1237", "7559", "149", "7563", "1186"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 7 covered (7548<-167, 7549<-1680, 7554<-1160, 7557<-54, 7558<-1237, 7559<-149, 7563<-1186) in all 16 notes")

# HISTORY_468 = HISTORY_467 (stored) + the eight new survey sentences
# (deferred 7541, break 565, deferred 7544, deferred 7552, TK 6839 with
# no Taqrib entry, breaks 567, 568, 569).
HISTORY_467_STORED = open(os.path.join(ROOT, "tmp", "467", "HISTORY_467.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_468 = 'ثم في الدفعة 468 المدخل 7541 يحيى بن داود بن ميمون الواسطي بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 721 من المدخل 7542 ثم جسم إسلام ويب 8146 إحالة يحيى بن دينار أبو هاشم الرماني إلى الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1325 من الترجمة 6822 ثم المدخل 7544 يحيى بن راشد آخر شامي تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 722 من المدخل 7545 ثم المدخل 7552 يحيى بن زياد بن عبد الله الفراء النحوي بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 723 من المدخل 7553 ثم الترجمة 6839 يحيى بن أبي سلمة بلا مدخل تقريب فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 722 من المدخل 7562 ثم جسم إسلام ويب 8165 إحالة يحيى بن سليم بن بلج أبو بلج إلى الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1326 من الترجمة 6840 ثم جسم إسلام ويب 8168 إحالة يحيى بن سليم البكاء ويقال يحيى بن مسلم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1327 من الترجمة 6842 ثم جسم إسلام ويب 8170 وهم يحيى بن سليمان عن ابن جريج وإنما هو يحيى بن سليم الطائفي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1328 من الترجمة 6843'
HISTORY_468 = HISTORY_467_STORED + " " + NEW_SENTENCES_468
HISTORY_468_STORED = open(os.path.join(ROOT, "tmp", "468", "HISTORY_468.txt"), encoding="utf-8").read().strip()
assert HISTORY_468_STORED == HISTORY_468, "HISTORY_468 file must equal HISTORY_467 + the eight new sentences"
print("HISTORY_468 stored == canonical (HISTORY_467 + the eight new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_468.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering468.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num468D', os.path.join(ROOT, "tmp", "468", "D", "numbering468.py"))
num468D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num468D)
dist_phrase = num468D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "468", "BREAKS_468.json"), encoding="utf-8"))
_BREAKS_467 = json.load(open(os.path.join(ROOT, "tmp", "467", "BREAKS_467.json"), encoding="utf-8"))
assert len(_BREAKS) == 114 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 569
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_468['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 564} == _BREAKS_467, \
    "BREAKS_468 must extend BREAKS_467 with exactly breaks 565-569"
assert "صفحة إسلام ويب 8146" in _BREAKS["565"] and "صفحة إسلام ويب 8164" in _BREAKS["566"]
assert "صفحة إسلام ويب 8165" in _BREAKS["567"] and "صفحة إسلام ويب 8168" in _BREAKS["568"]
assert "صفحة إسلام ويب 8170" in _BREAKS["569"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_468.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 467).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 114 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 569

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

# Covered clause (7 covered, full clause in every note) +
# deferred clause (3 new by name, 264 and 265 and 266; 265 active,
# next 267) — exact clause per part asserted below.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7548 يحيى بن زكريا بن أبي زائدة مغطى بالراوي 167 و7549 يحيى بن زكريا بن يحيى النيسابوري مغطى بالراوي 1680 و7554 يحيى بن سعيد بن أبان مغطى بالراوي 1160 و7557 يحيى بن سعيد القطان مغطى بالراوي 54 و7558 يحيى بن سعيد العطار مغطى بالراوي 1237 و7559 يحيى بن سعيد بن قيس مغطى بالراوي 149 و7563 يحيى بن سليم الطائفي مغطى بالراوي 1186 والمداخل المؤجلة بالاسم في الدفعة 7541 يحيى بن داود بن ميمون الواسطي مؤجل بالاسم 264 و7544 يحيى بن راشد آخر شامي مؤجل بالاسم 265 و7552 يحيى بن زياد بن عبد الله الفراء النحوي مؤجل بالاسم 266 والمؤجلون الفعالون 265 والتالي 267',
    'B': 'والمداخل المغطاة في الدفعة 7548 يحيى بن زكريا بن أبي زائدة مغطى بالراوي 167 و7549 يحيى بن زكريا بن يحيى النيسابوري مغطى بالراوي 1680 و7554 يحيى بن سعيد بن أبان مغطى بالراوي 1160 و7557 يحيى بن سعيد القطان مغطى بالراوي 54 و7558 يحيى بن سعيد العطار مغطى بالراوي 1237 و7559 يحيى بن سعيد بن قيس مغطى بالراوي 149 و7563 يحيى بن سليم الطائفي مغطى بالراوي 1186 والجديد السادس عشر المدخل 7566 يحيى بن سيرين الأنصاري مكتوب بالراوي 7573 في الجزء د والمؤجلون بالاسم في الدفعة المدخل 7541 يحيى بن داود بن ميمون الواسطي وهو المؤجل 264 والمدخل 7544 يحيى بن راشد آخر شامي وهو المؤجل 265 والمدخل 7552 يحيى بن زياد بن عبد الله الفراء النحوي وهو المؤجل 266 والمؤجلون الفعالون 265 والمؤجل التالي 267',
    'C': 'والمغطاة في مدى الدفعة سبعة المدخل 7548 يحيى بن زكريا بن أبي زائدة مغطى بالراوي 167 والمدخل 7549 يحيى بن زكريا بن يحيى النيسابوري مغطى بالراوي 1680 والمدخل 7554 يحيى بن سعيد بن أبان مغطى بالراوي 1160 والمدخل 7557 يحيى بن سعيد القطان مغطى بالراوي 54 والمدخل 7558 يحيى بن سعيد العطار مغطى بالراوي 1237 والمدخل 7559 يحيى بن سعيد بن قيس مغطى بالراوي 149 والمدخل 7563 يحيى بن سليم الطائفي مغطى بالراوي 1186 والمؤجلون بالاسم في الدفعة 468 ثلاثة المدخل 7541 يحيى بن داود بن ميمون الواسطي المؤجل 264 والمدخل 7544 يحيى بن راشد آخر شامي المؤجل 265 والمدخل 7552 يحيى بن زياد بن عبد الله الفراء النحوي المؤجل 266 والمؤجلون الفعّالون 265 والتالي 267',
    'D': 'والمداخل المغطاة في الدفعة 7548 يحيى بن زكريا بن أبي زائدة مغطى بالراوي 167 و7549 يحيى بن زكريا بن يحيى النيسابوري مغطى بالراوي 1680 و7554 يحيى بن سعيد بن أبان مغطى بالراوي 1160 و7557 يحيى بن سعيد القطان مغطى بالراوي 54 و7558 يحيى بن سعيد العطار مغطى بالراوي 1237 و7559 يحيى بن سعيد بن قيس مغطى بالراوي 149 و7563 يحيى بن سليم الطائفي مغطى بالراوي 1186 وفي الدفعة 468 مؤجلون جدد بالاسم المؤجل 264 المدخل 7541 يحيى بن داود بن ميمون الواسطي والمؤجل 265 المدخل 7544 يحيى بن راشد آخر شامي والمؤجل 266 المدخل 7552 يحيى بن زياد بن عبد الله الفراء النحوي بلا ترجمة مستقلة مرقمة في تهذيب الكمال فالمؤجلون الفعالون مئتين وخمسة وستين والتالي 267',
}
TAIL_BY_N = {}
for _n in range(7558, 7567):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 467 و468 ونص التقريب حي من الشاملة 516"
for _n in range(7567, 7574):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 467 و468 ونص التقريب حي من الشاملة 517"
ORDINAL = {
    7558: 'الأول',
    7559: 'الثاني',
    7560: 'الثالث',
    7561: 'الرابع',
    7562: 'الخامس',
    7563: 'السادس',
    7564: 'السابع',
    7565: 'الثامن',
    7566: 'التاسع',
    7567: 'العاشر',
    7568: 'الحادي عشر',
    7569: 'الثاني عشر',
    7570: 'الثالث عشر',
    7571: 'الرابع عشر',
    7572: 'الخامس عشر',
    7573: 'السادس عشر',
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
    assert ("265" in _seg or "مئتين وخمسة وستين" in _seg) and "267" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (7 covered) + deferred clause (264, 265, 266 new; 265 active, next 267) in all 16 notes")

# النبي محمد is shaykh of none of 7558-7573.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7558: (7542, 6821, 8145, 516, 721, 1324),
    7559: (7543, 6822, 8147, 516, 721, 1325),
    7560: (7545, 6823, 8148, 516, 722, 1325),
    7561: (7546, 6824, 8149, 516, 722, 1325),
    7562: (7547, 6825, 8150, 516, 722, 1325),
    7563: (7550, 6828, 8153, 516, 722, 1325),
    7564: (7551, 6829, 8154, 516, 722, 1325),
    7565: (7553, 6830, 8155, 516, 723, 1325),
    7566: (7555, 6832, 8157, 516, 723, 1325),
    7567: (7556, 6833, 8158, 517, 723, 1325),
    7568: (7560, 6837, 8162, 517, 723, 1325),
    7569: (7561, 6838, 8163, 517, 723, 1325),
    7570: (7562, 6840, 8166, 517, 722, 1326),
    7571: (7564, 6842, 8169, 517, 722, 1327),
    7572: (7565, 6843, 8171, 517, 722, 1328),
    7573: (7566, 6844, 8172, 517, 722, 1328),
}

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
    assert note[s:e].rstrip() == HISTORY_468 + " و" or note[s:e].rstrip() == HISTORY_468, (n, "draft history is not canonical HISTORY_468")
    # Rebuild the break span from BREAKS_468.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_468.json canonical text")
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
    assert sorted(_nums) == list(range(456, 570)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 570)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_468 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 114, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("265" in _seg or "مئتين وخمسة وستين" in _seg) and "267" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_468 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_468 + " و" or list(spans)[0].rstrip() == HISTORY_468, "history span is not canonical"
print("HISTORY_468 identical in all 16 (HISTORY_467 + the eight new sentences)")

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
    if r["jarh"].startswith("غير مذكور"):
        _jarh["unmentioned"] += 1
    elif r["jarh"].startswith("ذكره ابن حبان في كتاب الثقات"):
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 11/4/1)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 8/0/8)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 5/3/8)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 114/169, boxes 70/73, dropped 44/96)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (11, 4, 1), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (8, 0, 8), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (5, 3, 8), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (114, 169, 70, 73), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch468.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch468_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE468 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble466.py — assembles data/batch466.json + data/full_lists_archive/batch466_full.json
from the four part drafts (A: 7526-7529, B: 7530-7533, C: 7534-7537, D: 7538-7541).
Composition (tmp/466/survey466.md): entries 7489-7515 (27 entries)
= 16 new (7526-7541) + 10 covered (7489 <-997, 7490 <-163, 7496 <-122,
7499 <-1253, 7507 <-1502, 7509 <-1663, 7510 <-1066, 7511 <-1065,
7512 <-1453, 7513 <-1379) + 1 deferred by name (#262, entry 7502).
Deferrals after 466: 260 active, next #263.
Offsets: TK = entry-718 through 7501, entry-719 from 7503 (7502 deferred,
no numbered TK tarjama); IW = TK+1319 (7526-7527), +1320 (7528-7534),
+1321 (7535-7541); Shamela 513 (7526-7538), 514 (7539-7541).
GATE: batch 465 closed (live pair _7525).
STEP 0: BREAKS_466.json still carries break #525 stale «في الجزء ب» (correct
«في الجزء ج», 7311 in part C of 452); drafts already carry «ج».
Normalised IN MEMORY only; file untouched. BREAKS_466 = BREAKS_465 +
#560-#562 exactly (asserted; 107 breaks #456-#562).
Expected tallies (survey, to be recounted at audit): jarh 9/4/3; hadith
5 text/1 topic/10 none; deaths 5 numeric/0 textual/11 none; relations
full 107/133, boxes 68/70, dropped 39/63; alerts 80 (5 each).
Numbering: 107 breaks #456-#562.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 466 is built only after 465 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch465.json")), \
    "GATE: data/batch465.json missing — 465 must be closed before 466 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "466", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "466", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7526, 7542)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7526, 7542)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 6-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7489", "997", "7490", "163", "7496", "122", "7499", "1253", "7507", "1502", "7509", "1663", "7510", "1066", "7511", "1065", "7512", "1453", "7513", "1379"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 10 covered (7489<-997, 7490<-163, 7496<-122, 7499<-1253, 7507<-1502, 7509<-1663, 7510<-1066, 7511<-1065, 7512<-1453, 7513<-1379) in all 16 notes")

# HISTORY_466 = HISTORY_465 (stored) + the #560-#562 + deferred-7502 sentence.
HISTORY_465_STORED = open(os.path.join(ROOT, "tmp", "465", "HISTORY_465.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_466 = 'ثم في الدفعة 466 جسم إسلام ويب 8094 إحالة يحمد أبو أمية الشعباني إلى الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1320 من الترجمة 6775 ثم المدخل 7502 يحيى بن أبي إسحاق الهنائي بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 719 من المدخل 7503 ثم جسم إسلام ويب 8104 وهم يحيى بن أبي إسحاق الهنائي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1321 من الترجمة 6784 ثم جسم إسلام ويب 8118 إحالة يحيى بن بكير المصري هو يحيى بن عبد الله بن بكير بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1322 من الترجمة 6797'
HISTORY_466 = HISTORY_465_STORED + " " + NEW_SENTENCES_466
HISTORY_466_STORED = open(os.path.join(ROOT, "tmp", "466", "HISTORY_466.txt"), encoding="utf-8").read().strip()
assert HISTORY_466_STORED == HISTORY_466, "HISTORY_466 file must equal HISTORY_465 + the #560-#562 sentence"
print("HISTORY_466 stored == canonical (HISTORY_465 + #560-#562 sentence)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_466.json, with #525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering466.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num466D', os.path.join(ROOT, "tmp", "466", "D", "numbering466.py"))
num466D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num466D)
dist_phrase = num466D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "466", "BREAKS_466.json"), encoding="utf-8"))
_BREAKS_465 = json.load(open(os.path.join(ROOT, "tmp", "465", "BREAKS_465.json"), encoding="utf-8"))
assert len(_BREAKS) == 107 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 562
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_466['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 559} == _BREAKS_465, \
    "BREAKS_466 must extend BREAKS_465 with exactly #560-#562"
assert "صفحة إسلام ويب 8094" in _BREAKS["560"] and "صفحة إسلام ويب 8104" in _BREAKS["561"] and "صفحة إسلام ويب 8118" in _BREAKS["562"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break #525 normalised ب->ج in memory (BREAKS_466.json left untouched)")
# «لم يكتب بعد» survives ONLY in #476/#480 and #520 (as in 461).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 107 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 562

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

# Covered clause (10 covered, full clause in every note) +
# deferred clause (1 new, #262) — the exact clause per part is asserted below.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7489 وهيب بن الورد مغطى بالراوي 997 و7490 لاحق بن حميد مغطى بالراوي 163 و7496 يحيى بن آدم مغطى بالراوي 122 و7499 يحيى بن إسحاق السيلحيني مغطى بالراوي 1253 و7507 يحيى بن أكثم مغطى بالراوي 1502 و7509 يحيى بن أيوب بن بادي مغطى بالراوي 1663 و7510 يحيى بن أيوب بن أبي زرعة مغطى بالراوي 1066 و7511 يحيى بن أيوب الغافقي مغطى بالراوي 1065 و7512 يحيى بن أيوب المقابري مغطى بالراوي 1453 و7513 يحيى بن بشر بن كثير الحريري مغطى بالراوي 1379 والمدخل المؤجل بالاسم في الدفعة 7502 يحيى بن أبي إسحاق الهنائي مؤجل بالاسم 262 والمؤجلون الفعالون 260 والتالي 263',
    'B': 'والمداخل المغطاة في الدفعة 7489 وهيب بن الورد مغطى بالراوي 997 و7490 لاحق بن حميد مغطى بالراوي 163 و7496 يحيى بن آدم مغطى بالراوي 122 و7499 يحيى بن إسحاق السيلحيني مغطى بالراوي 1253 و7507 يحيى بن أكثم مغطى بالراوي 1502 و7509 يحيى بن أيوب بن بادي مغطى بالراوي 1663 و7510 يحيى بن أيوب بن أبي زرعة مغطى بالراوي 1066 و7511 يحيى بن أيوب الغافقي مغطى بالراوي 1065 و7512 يحيى بن أيوب المقابري مغطى بالراوي 1453 و7513 يحيى بن بشر بن كثير الحريري مغطى بالراوي 1379 والجديد السادس عشر المدخل 7515 يحيى بن بشير بن خلاد مكتوب بالراوي 7541 في الجزء د والمؤجل بالاسم في الدفعة المدخل 7502 يحيى بن أبي إسحاق الهنائي وهو المؤجل 262 والمؤجلون الفعالون 260 والمؤجل التالي 263',
    'C': 'والمغطاة في مدى الدفعة عشرة المدخل 7489 وهيب بن الورد مغطى بالراوي 997 والمدخل 7490 لاحق بن حميد مغطى بالراوي 163 والمدخل 7496 يحيى بن آدم مغطى بالراوي 122 والمدخل 7499 يحيى بن إسحاق السيلحيني مغطى بالراوي 1253 والمدخل 7507 يحيى بن أكثم مغطى بالراوي 1502 والمدخل 7509 يحيى بن أيوب بن بادي مغطى بالراوي 1663 والمدخل 7510 يحيى بن أيوب بن أبي زرعة مغطى بالراوي 1066 والمدخل 7511 يحيى بن أيوب الغافقي مغطى بالراوي 1065 والمدخل 7512 يحيى بن أيوب المقابري مغطى بالراوي 1453 والمدخل 7513 يحيى بن بشر بن كثير الحريري مغطى بالراوي 1379 والمؤجل بالاسم في الدفعة 466 واحد المدخل 7502 يحيى بن أبي إسحاق الهنائي المؤجل 262 والمؤجلون الفعّالون 260 والتالي 263',
    'D': 'والمداخل المغطاة في الدفعة 7489 وهيب بن الورد مغطى بالراوي 997 و7490 لاحق بن حميد مغطى بالراوي 163 و7496 يحيى بن آدم مغطى بالراوي 122 و7499 يحيى بن إسحاق السيلحيني مغطى بالراوي 1253 و7507 يحيى بن أكثم مغطى بالراوي 1502 و7509 يحيى بن أيوب بن بادي مغطى بالراوي 1663 و7510 يحيى بن أيوب بن أبي زرعة مغطى بالراوي 1066 و7511 يحيى بن أيوب الغافقي مغطى بالراوي 1065 و7512 يحيى بن أيوب المقابري مغطى بالراوي 1453 و7513 يحيى بن بشر بن كثير الحريري مغطى بالراوي 1379 وفي الدفعة 466 مؤجل جديد بالاسم المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي بلا ترجمة مستقلة مرقمة في تهذيب الكمال فالمؤجلون الفعالون مئتان وستون والتالي 263',
}
TAIL_BY_N = {}
for _n in range(7526, 7530):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 465 و466 ونص التقريب حي من الشاملة 513"
for _n in range(7530, 7534):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 465 و466 ونص التقريب حي من الشاملة 513 و514"
for _n in range(7534, 7538):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 465 و466 ونص التقريب حي من الشاملة 513"
TAIL_BY_N[7538] = "والأجسام حية من مسح 466 ونص التقريب حي من الشاملة 513"
for _n in range(7539, 7542):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 466 ونص التقريب حي من الشاملة 514"
ORDINAL = {
    7526: 'الأول',
    7527: 'الثاني',
    7528: 'الثالث',
    7529: 'الرابع',
    7530: 'الخامس',
    7531: 'السادس',
    7532: 'السابع',
    7533: 'الثامن',
    7534: 'التاسع',
    7535: 'العاشر',
    7536: 'الحادي عشر',
    7537: 'الثاني عشر',
    7538: 'الثالث عشر',
    7539: 'الرابع عشر',
    7540: 'الخامس عشر',
    7541: 'السادس عشر',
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
    assert ("260" in _seg or "مئتان وستون" in _seg) and "263" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (10 covered) + deferred clause (#262 new; 260 active, next #263) in all 16 notes")

# النبي محمد is shaykh of none of 7526-7541 (7535's shaykh is his father).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7526: (7491, 6773, 8092, 513, 718, 1319),
    7527: (7492, 6774, 8093, 513, 718, 1319),
    7528: (7493, 6775, 8095, 513, 718, 1320),
    7529: (7494, 6776, 8096, 513, 718, 1320),
    7530: (7495, 6777, 8097, 513, 718, 1320),
    7531: (7497, 6779, 8099, 513, 718, 1320),
    7532: (7498, 6780, 8100, 513, 718, 1320),
    7533: (7500, 6782, 8102, 513, 718, 1320),
    7534: (7501, 6783, 8103, 513, 718, 1320),
    7535: (7503, 6784, 8105, 513, 719, 1321),
    7536: (7504, 6785, 8106, 513, 719, 1321),
    7537: (7505, 6786, 8107, 513, 719, 1321),
    7538: (7506, 6787, 8108, 513, 719, 1321),
    7539: (7508, 6789, 8110, 514, 719, 1321),
    7540: (7514, 6795, 8116, 514, 719, 1321),
    7541: (7515, 6796, 8117, 514, 719, 1321),
}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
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
    assert note[s:e].rstrip() == HISTORY_466 + " و" or note[s:e].rstrip() == HISTORY_466, (n, "draft history is not canonical HISTORY_466")
    # Rebuild the break span from BREAKS_466.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_466.json canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale #525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "#525 الجزء ج missing")
    # Break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 563)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 563)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_466 in note, (n, "no #560-#562 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 107, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("260" in _seg or "مئتان وستون" in _seg) and "263" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_466 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_466 + " و" or list(spans)[0].rstrip() == HISTORY_466, "history span is not canonical"
print("HISTORY_466 identical in all 16 (HISTORY_465 + #560-#562 sentence)")

out = os.path.join(ROOT, "data", "batch466.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch466_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE466 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble467.py — assembles data/batch467.json + data/full_lists_archive/batch467_full.json
from the four part drafts (A: 7542-7545, B: 7546-7549, C: 7550-7553, D: 7554-7557).
Composition (tmp/467/survey467.md): entries 7516-7540 (25 entries)
= 16 new (7542-7557) + 8 covered (7516 <-1248, 7521 <-1518, 7522 <-886,
7526 <-1443, 7529 <-1276, 7534 <-1570, 7535 <-204, 7536 <-1115)
+ 1 deferred by name (#263, entry 7524; boundary #264 expected counted
in the notes: 262 active, next #265, as in the survey).
Offsets: TK = entry-719 through 7523, entry-720 from 7525 (7524 deferred);
IW = TK+1322 through TK 6808, +1323 from TK 6809 (break #563);
Shamela 514 (7542-7545), 515 (7546-7556; entry 7523 is on 515, not 514
as the survey table said — live text governs), 516 (7557).
GATE: batch 466 closed (live pair _7541).
STEP 0: BREAKS_467.json still carries break #525 stale «في الجزء ب» (correct
«في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY only.
BREAKS_467 = BREAKS_466 + #563-#564 exactly (109 breaks #456-#564).
Expected tallies (survey): jarh 9/5/2; hadith 3 text/2 topic/11 none;
deaths 5 numeric/1 textual/10 none; relations full 138/142,
boxes 64/64, dropped 74/78; alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 467 is built only after 466 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch466.json")), \
    "GATE: data/batch466.json missing — 466 must be closed before 467 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "467", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "467", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7542, 7558)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7542, 7558)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 8-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7516", "1248", "7521", "1518", "7522", "886", "7526", "1443", "7529", "1276", "7534", "1570", "7535", "204", "7536", "1115"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 8 covered (7516<-1248, 7521<-1518, 7522<-886, 7526<-1443, 7529<-1276, 7534<-1570, 7535<-204, 7536<-1115) in all 16 notes")

# HISTORY_467 = HISTORY_466 (stored) + deferred-7524 + #563-#564 sentences.
HISTORY_466_STORED = open(os.path.join(ROOT, "tmp", "466", "HISTORY_466.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_467 = 'ثم المدخل 7524 يحيى بن الحارث عن أخيه زهدم تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 720 من المدخل 7525 ثم جسم إسلام ويب 8131 وهم يحيى بن حزام الترمذي السقطي وإنما هو يحيى بن خذام بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1323 من الترجمة 6809 ثم جسم إسلام ويب 8144 وهم يحيى بن داود بن ميمون الواسطي أبو السقر العسكري وإنما هو يحيى بن يزداد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1324 من الترجمة 6821'
HISTORY_467 = HISTORY_466_STORED + " " + NEW_SENTENCES_467
HISTORY_467_STORED = open(os.path.join(ROOT, "tmp", "467", "HISTORY_467.txt"), encoding="utf-8").read().strip()
assert HISTORY_467_STORED == HISTORY_467, "HISTORY_467 file must equal HISTORY_466 + the new sentences"
print("HISTORY_467 stored == canonical (HISTORY_466 + deferred-7524/#563-#564 sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_467.json, with #525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering467.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num467D', os.path.join(ROOT, "tmp", "467", "D", "numbering467.py"))
num467D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num467D)
dist_phrase = num467D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "467", "BREAKS_467.json"), encoding="utf-8"))
_BREAKS_466 = json.load(open(os.path.join(ROOT, "tmp", "466", "BREAKS_466.json"), encoding="utf-8"))
assert len(_BREAKS) == 109 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 564
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_467['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 562} == _BREAKS_466, \
    "BREAKS_467 must extend BREAKS_466 with exactly #563-#564"
assert "صفحة إسلام ويب 8131" in _BREAKS["563"] and "صفحة إسلام ويب 8144" in _BREAKS["564"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break #525 normalised ب->ج in memory (BREAKS_467.json left untouched)")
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
assert len(FRACTURES) == 109 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 564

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

# Covered clause (8 covered, full clause in every note) +
# deferred clause (1 new, #263; boundary #264 expected in D; 262 active,
# next #265 as in the survey) — exact clause per part asserted below.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7516 يحيى بن أبي بكير الكرماني مغطى بالراوي 1248 و7521 يحيى بن جعفر بن أعين مغطى بالراوي 1518 و7522 يحيى بن الحارث الذماري مغطى بالراوي 886 و7526 يحيى بن حبيب بن عربي مغطى بالراوي 1443 و7529 يحيى بن حسان التنيسي مغطى بالراوي 1276 و7534 يحيى بن حكيم المقوم مغطى بالراوي 1570 و7535 يحيى بن حماد بن أبي زياد مغطى بالراوي 204 و7536 يحيى بن حمزة بن واقد مغطى بالراوي 1115 والمدخل المؤجل بالاسم في الدفعة 7524 يحيى بن الحارث عن أخيه زهدم مؤجل بالاسم 263 والمؤجلون الفعالون 262 والتالي 265',
    'B': 'والمداخل المغطاة في الدفعة 7516 يحيى بن أبي بكير الكرماني مغطى بالراوي 1248 و7521 يحيى بن جعفر بن أعين مغطى بالراوي 1518 و7522 يحيى بن الحارث الذماري مغطى بالراوي 886 و7526 يحيى بن حبيب بن عربي مغطى بالراوي 1443 و7529 يحيى بن حسان التنيسي مغطى بالراوي 1276 و7534 يحيى بن حكيم المقوم مغطى بالراوي 1570 و7535 يحيى بن حماد بن أبي زياد مغطى بالراوي 204 و7536 يحيى بن حمزة بن واقد مغطى بالراوي 1115 والجديد السادس عشر المدخل 7540 يحيى بن خلاد بن رافع مكتوب بالراوي 7557 في الجزء د والمؤجل بالاسم في الدفعة المدخل 7524 يحيى بن الحارث عن أخيه زهدم وهو المؤجل 263 والمؤجلون الفعالون 262 والمؤجل التالي 265',
    'C': 'والمغطاة في مدى الدفعة ثمانية المدخل 7516 يحيى بن أبي بكير الكرماني مغطى بالراوي 1248 والمدخل 7521 يحيى بن جعفر بن أعين مغطى بالراوي 1518 والمدخل 7522 يحيى بن الحارث الذماري مغطى بالراوي 886 والمدخل 7526 يحيى بن حبيب بن عربي مغطى بالراوي 1443 والمدخل 7529 يحيى بن حسان التنيسي مغطى بالراوي 1276 والمدخل 7534 يحيى بن حكيم المقوم مغطى بالراوي 1570 والمدخل 7535 يحيى بن حماد بن أبي زياد مغطى بالراوي 204 والمدخل 7536 يحيى بن حمزة بن واقد مغطى بالراوي 1115 والمؤجل بالاسم في الدفعة 467 واحد المدخل 7524 يحيى بن الحارث عن أخيه زهدم المؤجل 263 والمؤجلون الفعّالون 262 والتالي 265',
    'D': 'والمداخل المغطاة في الدفعة 7516 يحيى بن أبي بكير الكرماني مغطى بالراوي 1248 و7521 يحيى بن جعفر بن أعين مغطى بالراوي 1518 و7522 يحيى بن الحارث الذماري مغطى بالراوي 886 و7526 يحيى بن حبيب بن عربي مغطى بالراوي 1443 و7529 يحيى بن حسان التنيسي مغطى بالراوي 1276 و7534 يحيى بن حكيم المقوم مغطى بالراوي 1570 و7535 يحيى بن حماد بن أبي زياد مغطى بالراوي 204 و7536 يحيى بن حمزة بن واقد مغطى بالراوي 1115 وفي الدفعة 467 مؤجل جديد بالاسم المؤجل 263 المدخل 7524 يحيى بن الحارث عن أخيه زهدم بلا ترجمة مستقلة مرقمة في تهذيب الكمال ومع المؤجل المتوقع 264 المدخل 7541 يحيى بن داود بن ميمون في حدودية 468 فالمؤجلون الفعالون مئتان واثنان وستون والتالي 265',
}
TAIL_BY_N = {}
for _n in range(7542, 7546):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 466 و467 ونص التقريب حي من الشاملة 514"
for _n in range(7546, 7550):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 466 و467 ونص التقريب حي من الشاملة 514 و515 و516"
for _n in range(7550, 7557):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 467 ونص التقريب حي من الشاملة 515"
TAIL_BY_N[7557] = "والأجسام حية من مسح 467 ونص التقريب حي من الشاملة 516"
ORDINAL = {
    7542: 'الأول',
    7543: 'الثاني',
    7544: 'الثالث',
    7545: 'الرابع',
    7546: 'الخامس',
    7547: 'السادس',
    7548: 'السابع',
    7549: 'الثامن',
    7550: 'التاسع',
    7551: 'العاشر',
    7552: 'الحادي عشر',
    7553: 'الثاني عشر',
    7554: 'الثالث عشر',
    7555: 'الرابع عشر',
    7556: 'الخامس عشر',
    7557: 'السادس عشر',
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
    assert ("262" in _seg or "مئتان واثنان وستون" in _seg) and "265" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (8 covered) + deferred clause (#263 new, #264 boundary expected; 262 active, next #265) in all 16 notes")

# النبي محمد is shaykh of none of 7542-7557 (7542 has no shuyukh at all).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7542: (7517, 6798, 8120, 514, 719, 1322),
    7543: (7518, 6799, 8121, 514, 719, 1322),
    7544: (7519, 6800, 8122, 514, 719, 1322),
    7545: (7520, 6801, 8123, 514, 719, 1322),
    7546: (7523, 6804, 8126, 515, 719, 1322),
    7547: (7525, 6805, 8127, 515, 720, 1322),
    7548: (7527, 6807, 8129, 515, 720, 1322),
    7549: (7528, 6808, 8130, 515, 720, 1322),
    7550: (7530, 6810, 8133, 515, 720, 1323),
    7551: (7531, 6811, 8134, 515, 720, 1323),
    7552: (7532, 6812, 8135, 515, 720, 1323),
    7553: (7533, 6813, 8136, 515, 720, 1323),
    7554: (7537, 6817, 8140, 515, 720, 1323),
    7555: (7538, 6818, 8141, 515, 720, 1323),
    7556: (7539, 6819, 8142, 515, 720, 1323),
    7557: (7540, 6820, 8143, 516, 720, 1323),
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
    assert note[s:e].rstrip() == HISTORY_467 + " و" or note[s:e].rstrip() == HISTORY_467, (n, "draft history is not canonical HISTORY_467")
    # Rebuild the break span from BREAKS_467.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_467.json canonical text")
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
    assert sorted(_nums) == list(range(456, 565)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 565)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_467 in note, (n, "no deferred-7524/#563-#564 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 109, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("262" in _seg or "مئتان واثنان وستون" in _seg) and "265" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_467 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_467 + " و" or list(spans)[0].rstrip() == HISTORY_467, "history span is not canonical"
print("HISTORY_467 identical in all 16 (HISTORY_466 + new sentences)")

out = os.path.join(ROOT, "data", "batch467.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch467_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE467 OK")

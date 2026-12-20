#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble469.py — assembles data/batch469.json + data/full_lists_archive/batch469_full.json
from the four part drafts (A: 7574-7577, B: 7578-7581, C: 7582-7585, D: 7586-7589).
Composition (tmp/469/survey469.md): entries 7567-7587 (21 entries)
= 16 new (7574-7589) + 4 covered (7568 <-1349, 7571 <-1249, 7580 <-143,
7585 <-1306) + 1 deferred by name (267: entry 7583; 266 active after
this batch, next 268).
Offsets: TK is entry minus 722 through entry 7583, entry minus 723 from
entry 7584 (7583 deferred); IW is TK plus 1328 through TK 6851, plus
1329 from TK 6852 (break 570), plus 1330 from TK 6856 (break 571), plus
1331 from TK 6862 (break 572); Shamela 517 (7574), 518 (7575-7587),
519 (7588-7589).
GATE: batch 468 closed (data/batch468.json present).
STEP 0: BREAKS_469.json still carries break 525 stale «في الجزء ب» (correct
«في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY only.
BREAKS_469 = BREAKS_468 + breaks 570-572 exactly (117 breaks 456-572).
Expected tallies (survey, corrected full counts 7581 sh 20 / 7585 ta 22):
jarh 9 literal / 5 formulated / 2 unmentioned (7587 formulated:
«مستقيم الحديث» description, not rank-judgment — explicit sets below);
hadith 4 text / 0 topic / 12 none; deaths 3 numeric / 3 textual / 10 none;
relations full 91 shuyukh / 114 talamid, boxes 61 / 61, dropped 30 / 53;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 469 is built only after 468 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch468.json")), \
    "GATE: data/batch468.json missing — 468 must be closed before 469 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "469", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "469", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7574, 7590)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7574, 7590)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 4-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7568", "1349", "7571", "1249", "7580", "143", "7585", "1306"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 4 covered (7568<-1349, 7571<-1249, 7580<-143, 7585<-1306) in all 16 notes")

# HISTORY_469 = HISTORY_468 (stored) + the four new survey sentences
# (breaks 570, 571, deferred 7583, break 572).
HISTORY_468_STORED = open(os.path.join(ROOT, "tmp", "468", "HISTORY_468.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_469 = 'ثم جسم إسلام ويب 8180 وهم يحيى بن عباد بن حمزة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1329 من الترجمة 6852 ثم جسم إسلام ويب 8185 إحالة يحيى بن عباد في يحيى بن عمارة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1330 من الترجمة 6856 ثم في الدفعة 469 المدخل 7583 يحيى بن عبد الله بن خاقان تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 723 من المدخل 7584 ثم جسم إسلام ويب 8192 إحالة يحيى بن عبد الله بن صيفي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1331 من الترجمة 6862'
HISTORY_469 = HISTORY_468_STORED + " " + NEW_SENTENCES_469
HISTORY_469_STORED = open(os.path.join(ROOT, "tmp", "469", "HISTORY_469.txt"), encoding="utf-8").read().strip()
assert HISTORY_469_STORED == HISTORY_469, "HISTORY_469 file must equal HISTORY_468 + the four new sentences"
print("HISTORY_469 stored == canonical (HISTORY_468 + the four new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_469.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering469.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num469D', os.path.join(ROOT, "tmp", "469", "D", "numbering469.py"))
num469D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num469D)
dist_phrase = num469D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "469", "BREAKS_469.json"), encoding="utf-8"))
_BREAKS_468 = json.load(open(os.path.join(ROOT, "tmp", "468", "BREAKS_468.json"), encoding="utf-8"))
assert len(_BREAKS) == 117 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 572
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_469['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 569} == _BREAKS_468, \
    "BREAKS_469 must extend BREAKS_468 with exactly breaks 570-572"
assert "صفحة إسلام ويب 8180" in _BREAKS["570"] and "صفحة إسلام ويب 8185" in _BREAKS["571"]
assert "صفحة إسلام ويب 8192" in _BREAKS["572"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_469.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 468).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 117 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 572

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

# Covered clause (4 covered, full clause in every note) +
# deferred clause (1 new by name, 267; 266 active, next 268)
# — exact clause per part asserted below.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7568 يحيى بن صالح الوحاظي مغطى بالراوي 1349 و7571 يحيى بن الضريس مغطى بالراوي 1249 و7580 يحيى بن عبد الله بن بكير مغطى بالراوي 143 و7585 يحيى بن عبد الله بن الضحاك البابلتي مغطى بالراوي 1306 والمدخل المؤجل بالاسم في الدفعة 7583 يحيى بن عبد الله بن خاقان مؤجل بالاسم 267 والمؤجلون الفعالون 266 والتالي 268',
    'B': 'والمداخل المغطاة في الدفعة 7568 يحيى بن صالح الوحاظي مغطى بالراوي 1349 و7571 يحيى بن الضريس مغطى بالراوي 1249 و7580 يحيى بن عبد الله بن بكير مغطى بالراوي 143 و7585 يحيى بن عبد الله بن الضحاك البابلتي مغطى بالراوي 1306 والجديد السادس عشر المدخل 7587 يحيى بن عبد الله بن أبي مليكة مكتوب بالراوي 7589 في الجزء د والمؤجلون بالاسم في الدفعة المدخل 7583 يحيى بن عبد الله بن خاقان وهو المؤجل 267 والمؤجلون الفعالون 266 والمؤجل التالي 268',
    'C': 'والمغطاة في مدى الدفعة أربعة المدخل 7568 يحيى بن صالح الوحاظي مغطى بالراوي 1349 والمدخل 7571 يحيى بن الضريس مغطى بالراوي 1249 والمدخل 7580 يحيى بن عبد الله بن بكير مغطى بالراوي 143 والمدخل 7585 يحيى بن عبد الله بن الضحاك البابلتي مغطى بالراوي 1306 والمؤجلون بالاسم في الدفعة 469 واحد المدخل 7583 يحيى بن عبد الله بن خاقان المؤجل 267 والمؤجلون الفعّالون 266 والتالي 268',
    'D': 'والمداخل المغطاة في الدفعة 7568 يحيى بن صالح الوحاظي مغطى بالراوي 1349 و7571 يحيى بن الضريس مغطى بالراوي 1249 و7580 يحيى بن عبد الله بن بكير مغطى بالراوي 143 و7585 يحيى بن عبد الله بن الضحاك البابلتي مغطى بالراوي 1306 وفي الدفعة 469 مؤجل جديد بالاسم المؤجل 267 المدخل 7583 يحيى بن عبد الله بن خاقان بلا ترجمة مستقلة مرقمة في تهذيب الكمال فالمؤجلون الفعالون مئتين وستة وستين والتالي 268',
}
TAIL_BY_N = {7574: "والأجسام حية من مسح 468 و469 ونص التقريب حي من الشاملة 517"}
for _n in range(7575, 7588):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 468 و469 ونص التقريب حي من الشاملة 518"
for _n in range(7588, 7590):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 468 و469 ونص التقريب حي من الشاملة 519"
ORDINAL = {
    7574: 'الأول',
    7575: 'الثاني',
    7576: 'الثالث',
    7577: 'الرابع',
    7578: 'الخامس',
    7579: 'السادس',
    7580: 'السابع',
    7581: 'الثامن',
    7582: 'التاسع',
    7583: 'العاشر',
    7584: 'الحادي عشر',
    7585: 'الثاني عشر',
    7586: 'الثالث عشر',
    7587: 'الرابع عشر',
    7588: 'الخامس عشر',
    7589: 'السادس عشر',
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
    assert ("266" in _seg or "مئتين وستة وستين" in _seg) and "268" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (4 covered) + deferred clause (267 new; 266 active, next 268) in all 16 notes")

# النبي محمد is shaykh of none of 7574-7589.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7574: (7567, 6845, 8173, 517, 722, 1328),
    7575: (7569, 6847, 8175, 518, 722, 1328),
    7576: (7570, 6848, 8176, 518, 722, 1328),
    7577: (7572, 6850, 8178, 518, 722, 1328),
    7578: (7573, 6851, 8179, 518, 722, 1328),
    7579: (7574, 6852, 8181, 518, 722, 1329),
    7580: (7575, 6853, 8182, 518, 722, 1329),
    7581: (7576, 6854, 8183, 518, 722, 1329),
    7582: (7577, 6855, 8184, 518, 722, 1329),
    7583: (7578, 6856, 8186, 518, 722, 1330),
    7584: (7579, 6857, 8187, 518, 722, 1330),
    7585: (7581, 6859, 8189, 518, 722, 1330),
    7586: (7582, 6860, 8190, 518, 722, 1330),
    7587: (7584, 6861, 8191, 518, 723, 1330),
    7588: (7586, 6863, 8194, 519, 723, 1331),
    7589: (7587, 6864, 8195, 519, 723, 1331),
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
    assert note[s:e].rstrip() == HISTORY_469 + " و" or note[s:e].rstrip() == HISTORY_469, (n, "draft history is not canonical HISTORY_469")
    # Rebuild the break span from BREAKS_469.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_469.json canonical text")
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
    assert sorted(_nums) == list(range(456, 573)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 573)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_469 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 117, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("266" in _seg or "مئتين وستة وستين" in _seg) and "268" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_469 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_469 + " و" or list(spans)[0].rstrip() == HISTORY_469, "history span is not canonical"
print("HISTORY_469 identical in all 16 (HISTORY_468 + the four new sentences)")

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
    # Explicit classification (survey): 7587 «مستقيم الحديث» + «ربما أغرب»
    # are descriptions, not rank-judgments -> formulated (precedent
    # 3607/221), although its jarh opens with al-Nasa'i's words.
    if r["n"] in (7574, 7586):
        assert r["jarh"].startswith("غير مذكور"), r["n"]
        _jarh["unmentioned"] += 1
    elif r["n"] in (7583, 7584, 7587, 7588, 7589):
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 9/5/2)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 4/0/12)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 3/3/10)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 91/114, boxes 61/61, dropped 30/53)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (9, 5, 2), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (4, 0, 12), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (3, 3, 10), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (91, 114, 61, 61), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch469.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch469_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE469 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble471.py — assembles data/batch471.json + data/full_lists_archive/batch471_full.json
from the four part drafts (A: 7606-7609, B: 7610-7613, C: 7614-7617, D: 7618-7621).
Composition (tmp/471/survey471.md): entries 7607-7624 (18 entries)
= 16 new (7606-7621) + 1 covered (7619 <-1220) + 1 deferred in range
(268: entry 7607); boundary deferrals 269 (7625) and 270 (7627);
269 active, next 271. Offsets: TK entry-723 except swap 7614/7615
(7614 TK 6892 = -722, 7615 TK 6891 = -724); IW TK+1332 throughout;
Shamela 520 (7606-7613), 521 (7614-7621). Breaks 574 (IW 8240) and
575 (IW 8243) after the range. GATE: batch 470 closed.
STEP 0: BREAKS_471.json still carries break 525 stale «في الجزء ب»
(correct «في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY.
BREAKS_471 = BREAKS_470 + breaks 574,575 exactly (120 breaks 456-575).
No assemble fix: 7616 shaykhs 7591/7600 deaths «غير مذكورة» already match
their governing delivered batch470 records. Death of 7617 is 220 from
live Taqrib text (survey tally said 210; part C documented deviation).
Expected tallies: jarh 8 literal / 4 formulated / 4 unmentioned;
hadith 3 text / 1 topic / 12 none; deaths 5 numeric / 0 textual / 11 none;
relations full 107 shuyukh / 135 talamid, boxes 51 / 69, dropped 56 / 66;
alerts 80 (5 each). Mukhtalaf: 7616 one shaykh, 7620 two talamid, none dropped.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 471 is built only after 470 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch470.json")), \
    "GATE: data/batch470.json missing — 470 must be closed before 471 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "471", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "471", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7606, 7622)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7606, 7622)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 1-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7619", "1220", "7607", "268", "7625", "269", "7627", "270"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 1 covered (7619<-1220) + deferred 268 in range, 269/270 boundary, in all 16 notes")

# HISTORY_471 = HISTORY_470 (stored) + the four new survey sentences
# (breaks 574/575, deferrals 7625/7627).
HISTORY_470_STORED = open(os.path.join(ROOT, "tmp", "470", "HISTORY_470.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_471 = 'ثم في الدفعة 471 جسم إسلام ويب 8240 إحالة يحيى بن مالك أبو أيوب المراغي إلى الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1333 من الترجمة 6908 ثم جسم إسلام ويب 8243 وهم يحيى بن محمد بن حرب بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1334 من الترجمة 6910 ثم في الدفعة 471 المدخل 7625 يحيى بن فلان عن محمد بن كعب بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 724 من المدخل 7626 ثم المدخل 7627 يحيى بن قيس الكندي بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 725 من المدخل 7628'
HISTORY_471 = HISTORY_470_STORED + " " + NEW_SENTENCES_471
HISTORY_471_STORED = open(os.path.join(ROOT, "tmp", "471", "HISTORY_471.txt"), encoding="utf-8").read().strip()
assert HISTORY_471_STORED == HISTORY_471, "HISTORY_471 file must equal HISTORY_470 + the four new sentences"
print("HISTORY_471 stored == canonical (HISTORY_470 + the four new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_471.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering471.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num471D', os.path.join(ROOT, "tmp", "471", "D", "numbering471.py"))
num471D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num471D)
dist_phrase = num471D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "471", "BREAKS_471.json"), encoding="utf-8"))
_BREAKS_470 = json.load(open(os.path.join(ROOT, "tmp", "470", "BREAKS_470.json"), encoding="utf-8"))
assert len(_BREAKS) == 120 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 575
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_471['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 573} == _BREAKS_470, \
    "BREAKS_471 must extend BREAKS_470 with exactly breaks 574 and 575"
assert "صفحة إسلام ويب 8240" in _BREAKS["574"] and "صفحة إسلام ويب 8243" in _BREAKS["575"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_471.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 470).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 120 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 575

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

# Covered clause (1 covered) + deferred clause (268 in range;
# 269/270 boundary; 269 active, next 271) — exact clause per part.
PART_CLAUSE = {
    'A': 'والمدخل المغطى في الدفعة 7619 يحيى بن عيسى التميمي مغطى بالراوي 1220 والمدخل المؤجل بالاسم داخل مدى الدفعة 7607 يحيى بن عثمان الحربي مؤجل بالاسم 268 ومؤجلا الحدودية بعد الدفعة 7625 يحيى بن فلان مؤجل بالاسم 269 و7627 يحيى بن قيس الكندي مؤجل بالاسم 270 والمؤجلون الفعالون 269 والتالي 271',
    'B': 'والمدخل المغطى في الدفعة 7619 يحيى بن عيسى التميمي مغطى بالراوي 1220 والجديد السادس عشر المدخل 7624 يحيى بن فياض الزماني مكتوب بالراوي 7621 في الجزء د والمؤجل بالاسم داخل المدى المدخل 7607 يحيى بن عثمان الحربي وهو المؤجل 268 ومؤجلا الحدودية المدخل 7625 يحيى بن فلان وهو المؤجل 269 والمدخل 7627 يحيى بن قيس الكندي وهو المؤجل 270 والمؤجلون الفعالون 269 والمؤجل التالي 271',
    'C': 'والمغطاة في مدى الدفعة واحد المدخل 7619 يحيى بن عيسى التميمي مغطى بالراوي 1220 والمؤجلون بالاسم في الدفعة 471 واحد المدخل 7607 يحيى بن عثمان الحربي المؤجل 268 ومؤجلا الحدودية المدخل 7625 يحيى بن فلان المؤجل 269 والمدخل 7627 يحيى بن قيس الكندي المؤجل 270 والمؤجلون الفعّالون 269 والتالي 271',
    'D': 'والمدخل المغطى في الدفعة 7619 يحيى بن عيسى التميمي مغطى بالراوي 1220 والمؤجل بالاسم داخل مدى الدفعة المؤجل 268 المدخل 7607 يحيى بن عثمان الحربي بلا ترجمة مستقلة مرقمة في تهذيب الكمال وبعد مدى الدفعة مؤجلا الحدودية المؤجل 269 المدخل 7625 يحيى بن فلان عن محمد بن كعب والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي بلا ترجمة مرقمة في تهذيب الكمال فالمؤجلون الفعالون مئتين وتسعة وستين والتالي 271',
}
TAIL_BY_N = {}
for _n in range(7606, 7614):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 470 و471 ونص التقريب حي من الشاملة 520"
for _n in range(7614, 7622):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 470 و471 ونص التقريب حي من الشاملة 521"
ORDINAL = {
    7606: 'الأول', 7607: 'الثاني', 7608: 'الثالث', 7609: 'الرابع',
    7610: 'الخامس', 7611: 'السادس', 7612: 'السابع', 7613: 'الثامن',
    7614: 'التاسع', 7615: 'العاشر', 7616: 'الحادي عشر', 7617: 'الثاني عشر',
    7618: 'الثالث عشر', 7619: 'الرابع عشر', 7620: 'الخامس عشر', 7621: 'السادس عشر',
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
    assert ("269" in _seg or "مئتين وتسعة وستين" in _seg) and "271" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (1 covered) + deferred clause (268 in range, 269/270 boundary; 269 active, next 271) in all 16 notes")

# النبي محمد is shaykh of none of 7606-7621.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7606: (7608, 6885, 8217, 520, 723, 1332),
    7607: (7609, 6886, 8218, 520, 723, 1332),
    7608: (7610, 6887, 8219, 520, 723, 1332),
    7609: (7611, 6888, 8220, 520, 723, 1332),
    7610: (7612, 6889, 8221, 520, 723, 1332),
    7611: (7613, 6890, 8222, 520, 723, 1332),
    7612: (7614, 6892, 8224, 520, 722, 1332),
    7613: (7615, 6891, 8223, 520, 724, 1332),
    7614: (7616, 6893, 8225, 521, 723, 1332),
    7615: (7617, 6894, 8226, 521, 723, 1332),
    7616: (7618, 6895, 8227, 521, 723, 1332),
    7617: (7620, 6897, 8229, 521, 723, 1332),
    7618: (7621, 6898, 8230, 521, 723, 1332),
    7619: (7622, 6899, 8231, 521, 723, 1332),
    7620: (7623, 6900, 8232, 521, 723, 1332),
    7621: (7624, 6901, 8233, 521, 723, 1332),
}

# No assemble fix (see docstring).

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
    assert note[s:e].rstrip() == HISTORY_471 + " و" or note[s:e].rstrip() == HISTORY_471, (n, "draft history is not canonical HISTORY_471")
    # Rebuild the break span from BREAKS_471.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_471.json canonical text")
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
    assert sorted(_nums) == list(range(456, 576)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 576)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_471 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 120, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("269" in _seg or "مئتين وتسعة وستين" in _seg) and "271" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_471 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_471 + " و" or list(spans)[0].rstrip() == HISTORY_471, "history span is not canonical"
print("HISTORY_471 identical in all 16 (HISTORY_470 + the four new sentences)")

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
JARH_LITERAL = {7606, 7608, 7610, 7612, 7614, 7615, 7616, 7617}
JARH_FORMULATED = {7607, 7611, 7618, 7619}  # Ibn Hibban alone; 7618 «مستقيم الحديث», 7619 «يغرب» descriptions
JARH_UNKNOWN = {7609, 7613, 7620, 7621}
HADITH_TEXT = {7612, 7613, 7617}
HADITH_TOPIC = {7611}
HADITH_NONE = set(range(7606, 7622)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7609, 7614, 7616, 7617, 7619}  # 7617: 220 live Taqrib, not survey 210
DEATH_TEXTUAL = set()
DEATH_UNKNOWN = set(range(7606, 7622)) - DEATH_NUMERIC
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 8/4/4)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 3/1/12)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 5/0/11)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 107/135, boxes 51/69, dropped 56/66)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (8, 4, 4), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (3, 1, 12), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (5, 0, 11), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (107, 135, 51, 69), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch471.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch471_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE471 OK")

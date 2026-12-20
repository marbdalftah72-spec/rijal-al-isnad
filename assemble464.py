#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble464.py — assembles data/batch464.json + data/full_lists_archive/batch464_full.json
from the four part drafts (A: 7494-7497, B: 7498-7501, C: 7502-7505, D: 7506-7509).
Composition (tmp/464/survey464.md): entries 7447-7466 (20 entries)
= 16 new (7494-7509) + 4 covered (7447 الوليد بن القاسم <-1231,
7452 الوليد بن كثير المخزومي <-962, 7454 الوليد بن مزيد <-1217
composition correction, 7456 الوليد بن مسلم القرشي الدمشقي <-140)
+ 0 deferred by name. Deferrals after 464: 259 active, next #262.
Offsets: TK = entry-719 throughout; IW = TK+1311 (7494-7497),
TK+1312 (7498-7509, after break #552); Shamela 509 (7494-7498),
510 (7499-7509). GATE: batch 463 closed (live pair _7493).
STEP 0: BREAKS_464.json carries break #525 stale «في الجزء ب» (correct
«في الجزء ج», 7311 in part C of 452); all drafts already carry «ج».
Normalised IN MEMORY only; file untouched. BREAKS_464 = BREAKS_463 +
#553-#555 exactly (asserted; 100 breaks #456-#555).
No assembly fix needed: all four parts carry the 4-covered clause.
Coordinator adjudications kept as drafted: cities 7496 الشام /
7497 الكوفة (residence) / 7498 البلقاء / 7501 مكة / 7504 قنسرين /
7506 المدينة; 7494 أبو سعيد الخدري mukhtalaf (شك السماع);
7508 jarh formulated («الثقة الرضى» from his talmid alone);
7501 hadith formula with «ذكرناه للتمييز بينهما» verbatim.
Expected tallies (recounted): jarh 10/3/3 (formulated 7494,7503,7508;
not mentioned 7502,7505,7509); hadith 3 text (7497,7503,7506)/
4 topic (7495,7496,7505,7508)/9 none; deaths 2 numeric (7498:181/182,
7500:172)/2 textual (7494,7504)/12 none; relations full 78/102,
boxes 60/70, dropped 18/32; alerts 80 (5 each). Numbering: 100
breaks #456-#555; break 456 distance 1025-1044 (ألف branch).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 464 is built only after 463 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch463.json")), \
    "GATE: data/batch463.json missing — 463 must be closed before 464 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "464", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "464", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7494, 7510)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7494, 7510)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 4-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7447", "1231", "7452", "962", "7454", "1217", "7456", "140"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 4 covered (7447<-1231, 7452<-962, 7454<-1217, 7456<-140) in all 16 notes")

# HISTORY_464 = HISTORY_463 (stored) + the #553-#555 sentence.
HISTORY_463_STORED = open(os.path.join(ROOT, "tmp", "463", "HISTORY_463.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_464 = ("ثم في الدفعة 464 أجسام إسلام ويب 8060 إحالة الوليد أبو زيد مولى بني ثعلبة إلى الكنى "
                     "و8061 إحالة الوليد أبو المغيرة أو المغيرة أبو الوليد إلى الكنى في ترجمة أبي الوليد البجلي "
                     "و8062 وهم الوليد أبو هشام عن فرقد والصواب الوليد بن أبي هشام بلا أرقام تراجم "
                     "فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1315 من الترجمة 6748")
HISTORY_464 = HISTORY_463_STORED + " " + NEW_SENTENCES_464
HISTORY_464_STORED = open(os.path.join(ROOT, "tmp", "464", "HISTORY_464.txt"), encoding="utf-8").read().strip()
assert HISTORY_464_STORED == HISTORY_464, "HISTORY_464 file must equal HISTORY_463 + the #553-#555 sentence"
print("HISTORY_464 stored == canonical (HISTORY_463 + #553-#555 sentence)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_464.json, with #525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering464.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num464D', os.path.join(ROOT, "tmp", "464", "D", "numbering464.py"))
num464D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num464D)
dist_phrase = num464D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "464", "BREAKS_464.json"), encoding="utf-8"))
_BREAKS_463 = json.load(open(os.path.join(ROOT, "tmp", "463", "BREAKS_463.json"), encoding="utf-8"))
assert len(_BREAKS) == 100 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 555
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_464['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 552} == _BREAKS_463, \
    "BREAKS_464 must extend BREAKS_463 with exactly #553-#555"
assert "صفحة إسلام ويب 8060" in _BREAKS["553"] and "صفحة إسلام ويب 8061" in _BREAKS["554"] and "صفحة إسلام ويب 8062" in _BREAKS["555"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break #525 normalised ب->ج in memory (BREAKS_464.json left untouched)")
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
assert len(FRACTURES) == 100 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 555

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
# deferred clause (0 new) — the exact clause per part is asserted below.
PART_CLAUSE = {
    "A": ("والمداخل المغطاة في الدفعة 7447 الوليد بن القاسم بن الوليد الهمداني مغطى بالراوي 1231 "
          "و7452 الوليد بن كثير المخزومي مغطى بالراوي 962 و7454 الوليد بن مزيد مغطى بالراوي 1217 "
          "و7456 الوليد بن مسلم القرشي الدمشقي مغطى بالراوي 140 "
          "والمداخل المؤجلة بالاسم في الدفعة بلا جديد والمؤجلون الفعالون 259 والتالي 262"),
    "B": ("والمداخل المغطاة في الدفعة 7447 الوليد بن القاسم مغطى بالراوي 1231 "
          "و7452 الوليد بن كثير المخزومي مغطى بالراوي 962 و7454 الوليد بن مزيد مغطى بالراوي 1217 "
          "و7456 الوليد بن مسلم القرشي الدمشقي مغطى بالراوي 140 وهو تصحيح تكوين الدفعة "
          "والجديد السادس عشر المدخل 7466 الوليد بن يزيد الهدادي مكتوب بالراوي 7509 في الجزء د "
          "ولا مؤجل جديد بالاسم في الدفعة والمؤجلون الفعالون 259 والمؤجل التالي 262"),
    "C": ("والمغطاة في الدفعة أربعة المدخل 7447 الوليد بن القاسم مغطى بالراوي 1231 "
          "والمدخل 7452 الوليد بن كثير المخزومي مغطى بالراوي 962 "
          "والمدخل 7454 الوليد بن مزيد مغطى بالراوي 1217 "
          "والمدخل 7456 الوليد بن مسلم القرشي الدمشقي مغطى بالراوي 140 "
          "ولا مؤجل جديد بالاسم في الدفعة 464 والمؤجلون الفعّالون 259 والتالي 262"),
    "D": ("والمداخل المغطاة في الدفعة أربعة 7447 الوليد بن القاسم مغطى بالراوي 1231 "
          "و7452 الوليد بن كثير المخزومي مغطى بالراوي 962 و7454 الوليد بن مزيد مغطى بالراوي 1217 "
          "و7456 الوليد بن مسلم القرشي الدمشقي مغطى بالراوي 140 "
          "ولا مؤجل جديد بالاسم في الدفعة 464 والمؤجلون الفعالون مئتان وتسعة وخمسون والتالي 262"),
}
TAIL_BY_N = {}
for _n in range(7494, 7499):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 463 و464 ونص التقريب حي من الشاملة 509"
for _n in range(7499, 7510):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 463 و464 ونص التقريب حي من الشاملة 510"
ORDINAL = {
    7494: "الأول", 7495: "الثاني", 7496: "الثالث", 7497: "الرابع",
    7498: "الخامس", 7499: "السادس", 7500: "السابع", 7501: "الثامن",
    7502: "التاسع", 7503: "العاشر", 7504: "الحادي عشر", 7505: "الثاني عشر",
    7506: "الثالث عشر", 7507: "الرابع عشر", 7508: "الخامس عشر", 7509: "السادس عشر",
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
    assert ("259" in _seg or "مئتان وتسعة وخمسون" in _seg) and "262" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (7447<-1231, 7452<-962, 7454<-1217, 7456<-140) + deferred clause (0 new; 259 active, next #262) in all 16 notes")

# No record carries النبي محمد or رسول الله as a shaykh in 464.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names and "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7494: (7448, 6729, 8040, 509, 719, 1311), 7495: (7449, 6730, 8041, 509, 719, 1311),
    7496: (7450, 6731, 8042, 509, 719, 1311), 7497: (7451, 6732, 8043, 509, 719, 1311),
    7498: (7453, 6734, 8046, 509, 719, 1312), 7499: (7455, 6736, 8048, 510, 719, 1312),
    7500: (7457, 6738, 8050, 510, 719, 1312), 7501: (7458, 6739, 8051, 510, 719, 1312),
    7502: (7459, 6740, 8052, 510, 719, 1312), 7503: (7460, 6741, 8053, 510, 719, 1312),
    7504: (7461, 6742, 8054, 510, 719, 1312), 7505: (7462, 6743, 8055, 510, 719, 1312),
    7506: (7463, 6744, 8056, 510, 719, 1312), 7507: (7464, 6745, 8057, 510, 719, 1312),
    7508: (7465, 6746, 8058, 510, 719, 1312), 7509: (7466, 6747, 8059, 510, 719, 1312),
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
    assert note[s:e].rstrip() == HISTORY_464 + " و" or note[s:e].rstrip() == HISTORY_464, (n, "draft history is not canonical HISTORY_464")
    # Rebuild the break span from BREAKS_464.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_464.json canonical text")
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
    assert sorted(_nums) == list(range(456, 556)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 556)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_464 in note, (n, "no #553-#555 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 100, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert ("259" in _seg or "مئتان وتسعة وخمسون" in _seg) and "262" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_464 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_464 + " و" or list(spans)[0].rstrip() == HISTORY_464, "history span is not canonical"
print("HISTORY_464 identical in all 16 (HISTORY_463 + #553-#555 sentence)")

out = os.path.join(ROOT, "data", "batch464.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch464_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE464 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble465.py — assembles data/batch465.json + data/full_lists_archive/batch465_full.json
from the four part drafts (A: 7510-7513, B: 7514-7517, C: 7518-7521, D: 7522-7525).
Composition (tmp/465/survey465.md): entries 7467-7488 (22 entries)
= 16 new (7510-7525) + 6 covered (7469 <-1473, 7472 <-1233,
7479 <-311, 7483 <-751, 7485 <-88, 7487 <-1087)
+ 0 deferred by name. Deferrals after 465: 259 active, next #262.
Offsets: TK = entry-719 through 7482, entry-718 from 7483 (tamyiz
TK 6764); IW = TK+1315 (7510-7516), +1316 (7517-7518),
+1318 (7519-7522), +1319 (7523-7525); Shamela 510 (7510-7513),
511 (7514-7524), 512 (7525). GATE: batch 464 closed (live pair _7509).
STEP 0: BREAKS_465.json carries break #525 stale «في الجزء ب» (correct
«في الجزء ج», 7311 in part C of 452); all drafts already carry «ج».
Normalised IN MEMORY only; file untouched. BREAKS_465 = BREAKS_464 +
#556-#559 exactly (asserted; 104 breaks #456-#559).
Coordinator adjudications kept as drafted: 7522 jarh not mentioned
(Ibn Hibban wording names the grandson, not him; body ends mid-sentence);
7523/7525 full brackets verbatim Taqrib (documented tofu exception);
7519 irsal from Salman documented, no box; 7520 identity not asserted.
Expected tallies (recounted): jarh 6/7/3 (formulated 7510,7517,7520,
7521,7523,7524,7525; not mentioned 7514,7516,7522); hadith 6 text
(7510,7513,7514,7516,7523,7524)/4 topic (7517,7520,7522,7525)/6 none;
deaths 1 numeric (7512:246)/1 textual (7514)/14 none; relations full
46/65, boxes 38/42, dropped 8/23; alerts 80 (5 each). Numbering: 104
breaks #456-#559; break 456 distance 1045-1066 (ألف branch).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 465 is built only after 464 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch464.json")), \
    "GATE: data/batch464.json missing — 464 must be closed before 465 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "465", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "465", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7510, 7526)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7510, 7526)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 6-covered clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7469", "1473", "7472", "1233", "7479", "311", "7483", "751", "7485", "88", "7487", "1087"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 6 covered (7469<-1473, 7472<-1233, 7479<-311, 7483<-751, 7485<-88, 7487<-1087) in all 16 notes")

# HISTORY_465 = HISTORY_464 (stored) + the #556-#559 sentence.
HISTORY_464_STORED = open(os.path.join(ROOT, "tmp", "464", "HISTORY_464.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_465 = 'ثم في الدفعة 465 جسم إسلام ويب 8072 إحالة وهب بن أبي دبي هو وهب بن عبد الله بن أبي دبي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1316 من الترجمة 6757 ثم جسما إسلام ويب 8075 إحالة وهب بن سعيد بن عطية هو عبد الوهاب بن سعيد و8076 وهم وهب بن سفيان والصواب هريم بن سفيان بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1318 من الترجمة 6759 ثم الترجمة 6764 وهب بن عقبة الجعفي تمييز بلا مدخل تقريب فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 718 من المدخل 7483 ثم جسم إسلام ويب 8083 وهم وهب بن عمرو بن عثمان النمري وإنما هو وهيب بالتصغير بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1319 من الترجمة 6765'
HISTORY_465 = HISTORY_464_STORED + " " + NEW_SENTENCES_465
HISTORY_465_STORED = open(os.path.join(ROOT, "tmp", "465", "HISTORY_465.txt"), encoding="utf-8").read().strip()
assert HISTORY_465_STORED == HISTORY_465, "HISTORY_465 file must equal HISTORY_464 + the #556-#559 sentence"
print("HISTORY_465 stored == canonical (HISTORY_464 + #556-#559 sentence)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_465.json, with #525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering465.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num465D', os.path.join(ROOT, "tmp", "465", "D", "numbering465.py"))
num465D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num465D)
dist_phrase = num465D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "465", "BREAKS_465.json"), encoding="utf-8"))
_BREAKS_464 = json.load(open(os.path.join(ROOT, "tmp", "464", "BREAKS_464.json"), encoding="utf-8"))
assert len(_BREAKS) == 104 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 559
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_465['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 555} == _BREAKS_464, \
    "BREAKS_465 must extend BREAKS_464 with exactly #556-#559"
assert "صفحة إسلام ويب 8072" in _BREAKS["556"] and "صفحة إسلام ويب 8075" in _BREAKS["557"] and "صفحة إسلام ويب 8076" in _BREAKS["558"] and "صفحة إسلام ويب 8083" in _BREAKS["559"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break #525 normalised ب->ج in memory (BREAKS_465.json left untouched)")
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
assert len(FRACTURES) == 104 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 559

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

# Covered clause (6 covered, full clause in every note) +
# deferred clause (0 new) — the exact clause per part is asserted below.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7469 وهب بن بقية مغطى بالراوي 1473 و7472 وهب بن جرير مغطى بالراوي 1233 و7479 وهب بن عبد الله أبو جحيفة مغطى بالراوي 311 و7483 وهب بن كيسان مغطى بالراوي 751 و7485 وهب بن منبه مغطى بالراوي 88 و7487 وهيب بن خالد مغطى بالراوي 1087 والمداخل المؤجلة بالاسم في الدفعة بلا جديد والمؤجلون الفعالون 259 والتالي 262',
    'B': 'والمداخل المغطاة في الدفعة 7469 وهب بن بقية مغطى بالراوي 1473 و7472 وهب بن جرير مغطى بالراوي 1233 و7479 وهب بن عبد الله أبو جحيفة مغطى بالراوي 311 و7483 وهب بن كيسان مغطى بالراوي 751 و7485 وهب بن منبه مغطى بالراوي 88 و7487 وهيب بن خالد مغطى بالراوي 1087 والجديد السادس عشر المدخل 7488 وهيب بن عمرو بن عثمان النمري مكتوب بالراوي 7525 في الجزء د ولا مؤجل جديد بالاسم في الدفعة والمؤجلون الفعالون 259 والمؤجل التالي 262',
    'C': 'والمغطاة في مدى الدفعة ستة المدخل 7469 وهب بن بقية مغطى بالراوي 1473 والمدخل 7472 وهب بن جرير مغطى بالراوي 1233 والمدخل 7479 وهب بن عبد الله السوائي أبو جحيفة مغطى بالراوي 311 والمدخل 7483 وهب بن كيسان مغطى بالراوي 751 والمدخل 7485 وهب بن منبه مغطى بالراوي 88 والمدخل 7487 وهيب بن خالد مغطى بالراوي 1087 ولا مؤجل جديد بالاسم في الدفعة 465 والمؤجلون الفعّالون 259 والتالي 262',
    'D': 'والمداخل المغطاة في الدفعة 7469 وهب بن بقية مغطى بالراوي 1473 و7472 وهب بن جرير مغطى بالراوي 1233 و7479 وهب بن عبد الله أبو جحيفة مغطى بالراوي 311 و7483 وهب بن كيسان مغطى بالراوي 751 و7485 وهب بن منبه مغطى بالراوي 88 و7487 وهيب بن خالد مغطى بالراوي 1087 ولا مؤجل جديد بالاسم في الدفعة 465 والمؤجلون الفعالون مئتان وتسعة وخمسون والتالي 262',
}
TAIL_BY_N = {}
for _n in range(7510, 7514):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 464 و465 ونص التقريب حي من الشاملة 510"
for _n in range(7514, 7525):
    TAIL_BY_N[_n] = "والأجسام حية من مسح 464 و465 ونص التقريب حي من الشاملة 511"
TAIL_BY_N[7525] = "والأجسام حية من مسح 464 و465 ونص التقريب حي من الشاملة 512"
ORDINAL = {
    7510: 'الأول',
    7511: 'الثاني',
    7512: 'الثالث',
    7513: 'الرابع',
    7514: 'الخامس',
    7515: 'السادس',
    7516: 'السابع',
    7517: 'الثامن',
    7518: 'التاسع',
    7519: 'العاشر',
    7520: 'الحادي عشر',
    7521: 'الثاني عشر',
    7522: 'الثالث عشر',
    7523: 'الرابع عشر',
    7524: 'الخامس عشر',
    7525: 'السادس عشر',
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
print("COVERED/DEFERRED: covered clause (7469<-1473, 7472<-1233, 7479<-311, 7483<-751, 7485<-88, 7487<-1087) + deferred clause (0 new; 259 active, next #262) in all 16 notes")

# النبي محمد is shaykh of the two Companions 7514/7516 only.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert ("النبي محمد" in _names) == (rec["n"] in (7514, 7516)), (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7510: (7467, 6748, 8063, 510, 719, 1315),
    7511: (7468, 6749, 8064, 510, 719, 1315),
    7512: (7470, 6751, 8066, 510, 719, 1315),
    7513: (7471, 6752, 8067, 510, 719, 1315),
    7514: (7473, 6754, 8069, 511, 719, 1315),
    7515: (7474, 6755, 8070, 511, 719, 1315),
    7516: (7475, 6756, 8071, 511, 719, 1315),
    7517: (7476, 6757, 8073, 511, 719, 1316),
    7518: (7477, 6758, 8074, 511, 719, 1316),
    7519: (7478, 6759, 8077, 511, 719, 1318),
    7520: (7480, 6761, 8079, 511, 719, 1318),
    7521: (7481, 6762, 8080, 511, 719, 1318),
    7522: (7482, 6763, 8081, 511, 719, 1318),
    7523: (7484, 6766, 8085, 511, 718, 1319),
    7524: (7486, 6768, 8087, 511, 718, 1319),
    7525: (7488, 6770, 8089, 512, 718, 1319),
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
    assert note[s:e].rstrip() == HISTORY_465 + " و" or note[s:e].rstrip() == HISTORY_465, (n, "draft history is not canonical HISTORY_465")
    # Rebuild the break span from BREAKS_465.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_465.json canonical text")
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
    assert sorted(_nums) == list(range(456, 560)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 560)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off), str(iwoff)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_465 in note, (n, "no #556-#559 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 104, (n, note.count("الكسر"))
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
assert len(spans) == 1, f"HISTORY_465 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_465 + " و" or list(spans)[0].rstrip() == HISTORY_465, "history span is not canonical"
print("HISTORY_465 identical in all 16 (HISTORY_464 + #556-#559 sentence)")

out = os.path.join(ROOT, "data", "batch465.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch465_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE465 OK")

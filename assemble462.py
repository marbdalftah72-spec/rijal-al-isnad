#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble462.py — assembles data/batch462.json + data/full_lists_archive/batch462_full.json
from the four part drafts (A: 7462-7465, B: 7466-7469, C: 7470-7473, D: 7474-7477).

Composition (tmp/462/survey462.md): entries 7411-7429 (19 named entries)
= 16 new (7462-7477) + 3 covered (7413 وقدان أبو يعفور <-745, 7414 وكيع
بن الجراح <-52, 7428 الوليد بن شجاع <-1504) + 0 deferred by name.
Deferrals after 462: 259 active, next #262 (unchanged).
Offsets from live heads: TK = entry-719 throughout; IW = TK+1305
(7462-7467), +1307 (7468-7471, breaks #546/#547), +1308 (7472, #548),
+1310 (7473-7475, #549/#550), +1311 (7476-7477, #551); Shamela 507
(7462-7471), 508 (7472-7477).
GATE: batch 461 closed (data/batch461.json delivered, live pair _7461).

STEP 0 (break #525, in-memory only): tmp/462/BREAKS_462.json reverted
#525 to the stale «في الجزء ب» (BREAKS_461.json carries the corrected
«في الجزء ج»; 7311 is in part C of 452). The four part numbering462.py
scripts assert the stale form in the file and normalise it when
printing, and all 16 draft numbering notes already carry «ج». So —
unlike 461, where the coordinator corrected the file itself and patched
the part scripts — this script normalises #525 ب->ج IN MEMORY when
rebuilding every break span, asserts the file diff vs BREAKS_461 is
exactly that one word plus the six new breaks #546-#551, and leaves
BREAKS_462.json untouched. The assembled data carries «الجزء ج».

FIX 1 (covered clause, part C): parts A/B/D carry the full covered
clause (all three covered entries) in every numbering note; part C
carried NO covered clause (its notes.md §2: none of the three is
adjacent to C entries). Coordinator ruling: B carrying all three is
accepted (461 part D precedent), and for uniformity the same covered
clause is INSERTED into the four C numbering notes at assembly (before
their deferred clause). Drafts are not edited; the insertion is
documented in audit_batch462.md.

Coordinator notes (for the audit, NOT assembly blockers):
- Expected audit tallies (survey462 + part notes, recounted from the
  full fields): jarh 9 literal / 6 formulated (7463, 7464, 7466, 7472,
  7473, 7474) / 1 not mentioned (7475); hadith 5 with text (7463, 7469,
  7472, 7474, 7475) / 4 by topic (7465, 7466, 7467, 7470) / 7 without;
  deaths 1 numeric (7471: 117) / 0 textual / 15 not mentioned;
  relations full 92 shuyukh / 130 talamid (boxes 48/67, dropped
  44/63); alerts 89 (A 20, B 24, C 24, D 21).
- Numbering notes carry 96 breaks (#456-#551); history is the canonical
  HISTORY_462 in all 16. Break 456 distance crosses 1000 first time
  (999-1007) — dist_phrase from part D numbering462.py has the ألف
  branch. Covered clause in every note after FIX 1; deferred clause in
  every note (0 new; 259 active, next #262).
- Non-thabit relations: 7463 أبو الدرداء mursal (in box), 7472 أنس بن
  مالك mukhtalaf (in box, chain head — the hadith route itself), 7475
  علي بن أبي طالب mukhtalaf (in box), 7476 واثلة بن الخطاب mursal
  (dropped by trim, documented by name in his special alert).
- Adjudications kept as drafted, all documented in special alerts:
  7466 kunya أبو جناب (Taqrib) vs أبو خباب (TK head); 7467 name
  الوليد بن ثعلبة (TK head) vs ثعلب in Taqrib full; 7468 origin يمامي
  الأصل (head) vs يقال أصله فلسطيني (Abu Dawud), city فلسطين; 7476
  symbol صد س ق (live Shamela 508 + norm dump) vs مد س ق (TK head);
  7475 Ali mukhtalaf (Mizzi احتمال). Box deaths with no governing
  delivered record stay غير مذكورة.
- Visible-field scan: no brackets/colons in any full (7464 carries ٤
  from Taqrib, renders fine); ASCII quote hits only from inherited
  break #535 text, as in 461.
- Tails: A/B/C «والأجسام حية من مسح 461 و462 ونص التقريب حي من الشاملة
  507 و508»; D «والأجسام حية من مسح 462 ونص التقريب حي من الشاملة 508»
  (D bodies/Shamela are 462/508 only — kept truthful per part).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 462 is built only after 461 is closed (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch461.json")), \
    "GATE: data/batch461.json missing — 461 must be closed before 462 is assembled"

def load(p):
    with open(os.path.join(ROOT, "tmp", "462", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "462", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7462, 7478)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7462, 7478)}, set(full_lists)

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# ---------------------------------------------------------------- FIX 1
# Part C covered clause insertion (see docstring). Parts A/B/D already
# carry the full covered clause; C carried none.
COVERED_CLAUSE = ("والمداخل المغطاة في الدفعة 7413 وقدان أبو يعفور مغطى بالراوي 745 "
                  "و7414 وكيع بن الجراح مغطى بالراوي 52 و7428 الوليد بن شجاع مغطى بالراوي 1504 ")
for rec in records:
    _note = rec["alerts"][0]["note"]
    if part_of[rec["n"]] == "C":
        assert COVERED_CLAUSE.strip() not in _note, (rec["n"], "C already carries covered clause")
        _anchor = "ولا مؤجل جديد بالاسم في الدفعة 462"
        assert _note.count(_anchor) == 1, (rec["n"], "C deferred anchor")
        rec["alerts"][0]["note"] = _note.replace(_anchor, COVERED_CLAUSE + _anchor)
        print(f"FIX1 {rec['n']}: covered clause inserted into part-C numbering note")
    else:
        assert COVERED_CLAUSE.strip() in _note, (rec["n"], "covered clause missing outside C")

# HISTORY_462 = HISTORY_461 (stored) + the #546-#551 sentences.
HISTORY_461_STORED = open(os.path.join(ROOT, "tmp", "461", "HISTORY_461.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_462 = ("ثم في الدفعة 462 أجسام إسلام ويب 8005 إحالة الوليد بن أبي ثور هو الوليد بن عبد الله بن أبي ثور "
                     "و8006 إحالة الوليد بن جميع هو الوليد بن عبد الله بن جميع بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين "
                     "فصارت إسلام ويب تساوي الترجمة زائد 1307 من الترجمة 6700 ثم جسم إسلام ويب 8011 إحالة الوليد بن رباح "
                     "ويقال رباح بن الوليد الذماري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة "
                     "زائد 1308 من الترجمة 6704 ثم جسما إسلام ويب 8013 إحالة الوليد بن زياد أخو هشام بن زياد هو الوليد بن "
                     "أبي هشام و8014 وهم الوليد بن زياد الهمداني وإنما هو ابن يزيد الهدادي بلا رقمي ترجمة فأزاحا إسلام ويب "
                     "مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1310 من الترجمة 6705 ثم جسم إسلام ويب 8018 وهم الوليد بن "
                     "سلمة وإنما هو الوليد بن مسلم بن شهاب العنبري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام "
                     "ويب تساوي الترجمة زائد 1311 من الترجمة 6708")
HISTORY_462 = HISTORY_461_STORED + " " + NEW_SENTENCES_462
HISTORY_462_STORED = open(os.path.join(ROOT, "tmp", "462", "HISTORY_462.txt"), encoding="utf-8").read().strip()
assert HISTORY_462_STORED == HISTORY_462, "HISTORY_462 file must equal HISTORY_461 + the #546-#551 sentences"
print("HISTORY_462 stored == canonical (HISTORY_461 + #546-#551 sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_462.json, with #525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering462.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num462D', os.path.join(ROOT, "tmp", "462", "D", "numbering462.py"))
num462D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num462D)
dist_phrase = num462D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "462", "BREAKS_462.json"), encoding="utf-8"))
_BREAKS_461 = json.load(open(os.path.join(ROOT, "tmp", "461", "BREAKS_461.json"), encoding="utf-8"))
assert len(_BREAKS) == 96 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 551
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_462['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert _BREAKS["525"].replace("في الجزء ب", "في الجزء ج") == _BREAKS_461["525"], \
    "STEP 0: normalised BREAKS_462['525'] must equal BREAKS_461['525']"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 545 and k != "525"} == \
       {k: v for k, v in _BREAKS_461.items() if k != "525"}, \
    "BREAKS_462 must extend BREAKS_461 with exactly #546-#551 (plus the #525 stale word)"
for _k, _iw in (("546", 8005), ("547", 8006), ("548", 8011), ("549", 8013), ("550", 8014), ("551", 8018)):
    assert f"صفحة إسلام ويب {_iw}" in _BREAKS[_k], (_k, _iw)
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break #525 normalised ب->ج in memory (BREAKS_462.json left untouched)")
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
assert len(FRACTURES) == 96 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 551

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

# Covered clause (3 covered, full clause in every note after FIX 1) +
# deferred clause (0 new) — the exact clause per part is asserted below.
PART_CLAUSE = {
    "A": ("والمداخل المغطاة في الدفعة 7413 وقدان أبو يعفور مغطى بالراوي 745 و7414 وكيع بن الجراح مغطى بالراوي 52 "
          "و7428 الوليد بن شجاع مغطى بالراوي 1504 والمداخل المؤجلة بالاسم في الدفعة بلا جديد والمؤجلون الفعالون 259 والتالي 262"),
    "B": ("والمداخل المغطاة في الدفعة 7413 وقدان أبو يعفور مغطى بالراوي 745 و7414 وكيع بن الجراح مغطى بالراوي 52 "
          "و7428 الوليد بن شجاع مغطى بالراوي 1504 ولا مؤجل جديد بالاسم في الدفعة والمؤجلون الفعالون 259 والمؤجل التالي 262"),
    "C": ("والمداخل المغطاة في الدفعة 7413 وقدان أبو يعفور مغطى بالراوي 745 و7414 وكيع بن الجراح مغطى بالراوي 52 "
          "و7428 الوليد بن شجاع مغطى بالراوي 1504 ولا مؤجل جديد بالاسم في الدفعة 462 والمؤجلون الفعّالون 259 والتالي 262"),
    "D": ("والمداخل المغطاة في الدفعة 7413 وقدان أبو يعفور مغطى بالراوي 745 و7414 وكيع بن الجراح مغطى بالراوي 52 "
          "و7428 الوليد بن شجاع مغطى بالراوي 1504 ولا مؤجل جديد بالاسم في الدفعة 462 والمؤجلون الفعالون مئتان وتسعة وخمسون والتالي 262"),
}
PART_TAIL = {p: "والأجسام حية من مسح 461 و462 ونص التقريب حي من الشاملة 507 و508" for p in ("A", "B", "C")}
PART_TAIL["D"] = "والأجسام حية من مسح 462 ونص التقريب حي من الشاملة 508"
ORDINAL = {
    7462: "الأول", 7463: "الثاني", 7464: "الثالث", 7465: "الرابع",
    7466: "الخامس", 7467: "السادس", 7468: "السابع", 7469: "الثامن",
    7470: "التاسع", 7471: "العاشر", 7472: "الحادي عشر", 7473: "الثاني عشر",
    7474: "الثالث عشر", 7475: "الرابع عشر", 7476: "الخامس عشر", 7477: "السادس عشر",
}
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_TAIL[p] in _num["note"] and _num["note"].endswith(PART_TAIL[p]), \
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
print("COVERED/DEFERRED: covered clause (7413 <-745, 7414 <-52, 7428 <-1504) + deferred clause (0 new; 259 active, next #262) in all 16 notes")

# No record carries النبي محمد or رسول الله as a shaykh in 462
# (7475's shaykh is علي بن أبي طالب, mukhtalaf).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names and "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7462: (7411, 6692, 7997, 507, 719, 1305), 7463: (7412, 6693, 7998, 507, 719, 1305),
    7464: (7415, 6696, 8001, 507, 719, 1305), 7465: (7416, 6697, 8002, 507, 719, 1305),
    7466: (7417, 6698, 8003, 507, 719, 1305), 7467: (7418, 6699, 8004, 507, 719, 1305),
    7468: (7419, 6700, 8007, 507, 719, 1307), 7469: (7420, 6701, 8008, 507, 719, 1307),
    7470: (7421, 6702, 8009, 507, 719, 1307), 7471: (7422, 6703, 8010, 507, 719, 1307),
    7472: (7423, 6704, 8012, 508, 719, 1308), 7473: (7424, 6705, 8015, 508, 719, 1310),
    7474: (7425, 6706, 8016, 508, 719, 1310), 7475: (7426, 6707, 8017, 508, 719, 1310),
    7476: (7427, 6708, 8019, 508, 719, 1311), 7477: (7429, 6710, 8021, 508, 719, 1311),
}

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) <= 6, (n, "alerts > 6")
    if len(rec["alerts"]) == 6:
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق", (n, "6th alert must be generic")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_462 + " و" or note[s:e].rstrip() == HISTORY_462, (n, "draft history is not canonical HISTORY_462")
    # Rebuild the break span from BREAKS_462.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_462.json canonical text")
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
    assert sorted(_nums) == list(range(456, 552)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 552)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_462 in note, (n, "no #546-#551 history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 96, (n, note.count("الكسر"))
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
assert len(spans) == 1, f"HISTORY_462 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_462 + " و" or list(spans)[0].rstrip() == HISTORY_462, "history span is not canonical"
print("HISTORY_462 identical in all 16 (HISTORY_461 + #546-#551 sentences)")

out = os.path.join(ROOT, "data", "batch462.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch462_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE462 OK")

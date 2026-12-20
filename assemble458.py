#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble458.py — assembles data/batch458.json + data/full_lists_archive/batch458_full.json
from the four part drafts (A: 7398-7401, B: 7402-7405, C: 7406-7409, D: 7410-7413).

Composition (tmp/458/survey458.md, coordinator-verified from the live bodies):
entries 7334-7352 (19 named entries) = 16 new (7398-7413) + 2 covered
(7344 هلال بن علي <-775; 7346 هلال بن العلاء <-1658) + 1 deferred by name
(#259 7350 هلال بن أبي هلال البصري). Deferrals after 458: 257 active,
next #260.
Offsets from live heads: TK = entry-718 for 7334-7344, -717 for 7345-7350
(the late tarjama 6627, entry 7328's, shifts the sequence), -718 from
7351 (entry 7350 has no numbered tarjama); IW = TK+1297 to TK 6629,
+1300 from TK 6630 (breaks #538/#539/#540), +1301 from TK 6631 (break
#541), +1303 from TK 6635 (breaks #542/#543); Shamela 501 (7334-7343),
502 (7344-7352).
Six new breaks in 458: #538 (IW 7927, إحالة هلال بن عياض — target عياض بن
هلال 5785, batch 357); #539 (IW 7928, إحالة هلال بن فياض — target شاذ بن
فياض 1338, batch 83); #540 (IW 7929, إحالة هلال بن مقلاص — target هلال بن
أبي حميد 7397, batch 457); #541 (IW 7931, إحالة هلال بن أبي ميمونة —
target هلال بن علي 775, batch 48); #542 (IW 7936, إحالة هلال الوزان —
target هلال بن أبي حميد 7397, batch 457); #543 (IW 7937, إحالة هلال أبو
طعمة — target in الكنى, future). Live IW heads 7913-7935 consecutive TK
6616-6634 apart from those break pages, no NONE/BLOCKED.
Boundary 459 (survey458.md §حدودية 459): 7353 هلال مولى ربعي first new.

FIX 1 (coordinator, before assembly): BREAKS_458.json #525 corrected
upstream «مكتوب بالراوي 7311 في الجزء ب» -> «في الجزء ج» (7311 نيار بن
مكرم is in tmp/452/C/draft.json = [7310, 7311, 7312, 7313]; audit452 FIX 5
«وكيل الجزء ج»; BREAKS_456.json and BREAKS_457.json already carry «ج»).
The four part-D numbering notes (7410-7413) still carry the stale «ب»
(verify458_independent.md §5/تناقض 1); the FIX 2b rebuild below rewrites
every break span from the corrected BREAKS_458.json, so the stale form is
gone from the assembled notes — asserted after the rebuild. The parts'
numbering458.py files for A/B/C already normalize #525 at runtime; D's
does not, which is exactly why the rebuild matters.
FIX 1b (coordinator, at assembly — DECISION, not a data change):
verify458_independent.md §3/تناقض 6 notes the full-list form «وهب بن عبد
الله أبو جحيفة السوائي» (7398 shaykh, in full_lists.json + the
«القائمتان» note only, NOT in the box) is unattested in delivered data
(0 occurrences) vs «أبو جحيفة وهب بن عبد الله السوائي» (4). The person is
unambiguous (governing record 311 «أبو جحيفة وهب بن عبد الله»; the live
body IW 7913 says «وهب أبي جحيفة السوائي»). The form is KEPT as written:
it is a documented expansion from the governing record, the verifier
itself offers keeping it with the decision documented, and the task's
brief states #525 is the ONLY data defect in this batch. No rename is
applied; the decision is recorded here and in audit_batch458.md §2.
No other data FIXes: no city fix, no box-death fix — the parts already
carry the covered-2 + deferred-1 clauses and no other defect.

Coordinator notes (for the audit, NOT assembly blockers — verify458 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full field
  reads (438 lesson). Expected audit tallies (verify458_independent §6,
  recounted from the full fields): jarh 8 literal / 4 formulated / 4 not
  mentioned; hadith 4 with text (7402, 7404, 7406, 7410) / 3 by topic
  (7399, 7400, 7407) / 9 without; deaths 1 numeric (7398: 144) / 1 textual
  (7403: «بقي إلى رأس المائة») / 14 not mentioned.
- Numbering notes carry 88 breaks (#456-#543); history is the canonical
  HISTORY_458 in all 16. Covered clause present in every note (2 covered);
  deferred clause present in every note (1 deferred, #259) — wording varies
  by part («والمداخل المؤجلة بالاسم» / «والمدخل المؤجل بالاسم» /
  «والمؤجل بالاسم» / «مؤجل بالاسم رقم») but every variant names 7350 +
  #259; the assembler asserts the common elements, not one wording.
- 7410's chain is [النبي محمد، هلال بن أبي هلال الأسلمي، أم بلال بنت هلال]
  hi=1 (7410 is a Sahabi who narrated from the Prophet; audit450 FIX 11
  precedent). No other record carries النبي محمد as a shaykh. No record in
  this batch has an empty shuyukh box, so no hi=0 chain.
- 7409 symbol dispute documented: Taqrib says «د س», the TK body says
  «روى له أبو داود وابن ماجه» (د ق) — the hadith field follows the body,
  `full` follows Taqrib; a dedicated alert documents the dispute.
- 7404 «مد» alone is in scope (399 precedent, 48 delivered «مد»-only
  narrators). 7413's full carries the Eastern Arabic digit «٤» («خت م ٤»)
  — renders fine (4188 precedent).
- Adjudicated at assembly from the live bodies: 7413's 29 shuyukh / 15
  talamid trimmed 6+6 by fame (kept: the most famous six each side;
  chain ends in the boxes — 396 rule); 7398's 12 shuyukh / 14 talamid
  trimmed 6+6; 7411's 14 talamid trimmed 6+6; 7400's 8 talamid trimmed
  6+6. Dropped names are all documented by name in «القائمتان».
- Tail form: all 16 notes end «والأجسام حية من مسح 457 و458 ونص التقريب
  حي من الشاملة 501 و502».
- The 457 blocker from verify458_independent §11/تناقض 3 is RESOLVED:
  data/batch457.json on disk carries 7392 هلال بن أسامة الفهري and 7397
  هلال بن أبي حميد (corrected composition, closed 2026-12-10); no هلال بن
  خباب duplication, no 7328 without a record. 7398's tail «7333 هلال بن
  أبي حميد جديد مكتوب بالراوي 7397 في الجزء د» is correct on the delivered
  457.
"""

import copy
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "458", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "458", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7398, 7414)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7398, 7414)}, set(full_lists)

# HISTORY_458 = HISTORY_457 (stored, already carrying the corrected 7328
# sentence) + 5 new sentences (late tarjama 6627; entry 7350 with no
# numbered tarjama; breaks #538/#539/#540; break #541; breaks #542/#543).
HISTORY_457_STORED = open(os.path.join(ROOT, "tmp", "457", "HISTORY_457.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_6627 = ("ثم في الدفعة 458 الترجمة 6627 ترجمة المدخل 7328 هلال بن أسامة الفهري في موضعها المتأخر "
                     "بعد الترجمة 6626 فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 717 من المدخل 7345")
NEW_SENTENCE_7350 = ("ثم المدخل 7350 هلال بن أبي هلال البصري تمييز بلا ترجمة مرقمة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 718 من المدخل 7351")
NEW_SENTENCE_7927_7929 = ("ثم أجسام إسلام ويب 7927 إحالة هلال بن عياض و7928 إحالة هلال بن فياض و7929 إحالة هلال بن مقلاص "
                          "بلا أرقام تراجم فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1300 من الترجمة 6630")
NEW_SENTENCE_7931 = ("ثم جسم إسلام ويب 7931 إحالة هلال بن أبي ميمونة بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1301 من الترجمة 6631")
NEW_SENTENCE_7936_7937 = ("ثم جسما إسلام ويب 7936 إحالة هلال الوزان و7937 إحالة هلال أبو طعمة بلا رقمي ترجمة "
                          "فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1303 من الترجمة 6635")
HISTORY_458 = (HISTORY_457_STORED + " " + NEW_SENTENCE_6627 + " " + NEW_SENTENCE_7350 + " "
               + NEW_SENTENCE_7927_7929 + " " + NEW_SENTENCE_7931 + " " + NEW_SENTENCE_7936_7937)
HISTORY_458_STORED = open(os.path.join(ROOT, "tmp", "458", "HISTORY_458.txt"), encoding="utf-8").read().strip()
assert HISTORY_458_STORED == HISTORY_458, "HISTORY_458 file must equal HISTORY_457 + the 5 new sentences"
print("HISTORY_458 stored == canonical (HISTORY_457 + 5 new sentences)")

# FIX 2b — canonical fracture clauses from BREAKS_458.json directly
# (FIX 1: #525 already reads «في الجزء ج» in the file, corrected upstream
# before assembly; the drafts' numbering files for A/B/C normalize the
# stale form at runtime, D's does not — the rebuild below fixes D's notes).
_spec = importlib.util.spec_from_file_location(
    'num458D', os.path.join(ROOT, "tmp", "458", "D", "numbering458.py"))
num458D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num458D)
dist_phrase = num458D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "458", "BREAKS_458.json"), encoding="utf-8"))
_BREAKS_457 = json.load(open(os.path.join(ROOT, "tmp", "457", "BREAKS_457.json"), encoding="utf-8"))
assert len(_BREAKS) == 88 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 543
assert {k: v for k, v in _BREAKS.items() if int(k) <= 537} == _BREAKS_457, "BREAKS_458 must extend BREAKS_457 with exactly #538-#543"
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], "BREAKS_458['525'] must carry the corrected الجزء ج text (FIX 1)"
assert _BREAKS["537"] == _BREAKS_457["537"], "BREAKS_458['537'] must equal the corrected BREAKS_457 text"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #538's target
# is covered (5785), #539's target is covered (1338), #540/#542's target
# is written (7397), #541's target is covered (775), #543's target is in
# الكنى (future, worded «مستقبلي» not «لم يكتب بعد»).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 88 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 543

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

# FIX 6 — reorder boxes to al-Mizzi (full-list) order where a part
# ordered them by fame; patch the kept-names enumerations in the
# «القائمتان» note to match (dropped enumerations already in order).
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
            print(f"FIX6 {n} {kind}: box reordered to al-Mizzi order")
            q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
            assert q, (n, "no القائمتان alert for FIX6")
            qnote = q[0]["note"]
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert qnote.count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = qnote.replace(old_join, new_join)
            print(f"FIX6 {n} {kind}: القائمتان kept-names enumeration reordered to match")

# Covered clause (2 covered) — identical in all four parts.
COVERED_CLAUSE = ("والمداخل المغطاة في الدفعة 7344 هلال بن علي مغطى بالراوي 775 "
    "و7346 هلال بن العلاء مغطى بالراوي 1658")
# Deferred clause (1 deferred, #259) — wording varies by part; the common
# elements asserted below are «7350 هلال بن أبي هلال البصري» + «259» +
# «مؤجل» in the segment between the covered clause and «هذا هو الجديد».
# Tails (458): every note ends «والأجسام حية من مسح 457 و458 ونص التقريب
# حي من الشاملة 501 و502».
TAIL = "والأجسام حية من مسح 457 و458 ونص التقريب حي من الشاملة 501 و502"
for rec in records:
    _num = rec["alerts"][0]
    assert TAIL in _num["note"] and _num["note"].endswith(TAIL), (rec["n"], "batch tail missing/wrong")
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")

# FIX 7 — the numbering-note tail must carry NO slash; '/' is in the
# visible-field scan's BAD set (443 FIX 7 precedent). All 16 notes already
# use the no-slash tail; the deslash pass is a guard.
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
        print(f"FIX7 {rec['n']}: numbering-note tail deslashed")

# FIX 8 — covered clause present for both covered entries in every
# numbering note, and the deferred clause present (1 deferred, #259).
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    _ci = _num["note"].find(COVERED_CLAUSE) + len(COVERED_CLAUSE)
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_ci:_ni]
    assert "مؤجل" in _seg and "7350" in _seg and "259" in _seg, (rec["n"], "deferred clause missing/incomplete", _seg)
print("FIX8: covered clause present (2 covered) and deferred clause present (#259) in any note")

# النبي محمد as a shaykh: ONLY 7410 carries him, thabit (coordinator —
# a Sahabi who narrated from the Prophet; audit450 FIX 11 precedent).
# No other record has him, and no record has رسول الله as a shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    if rec["n"] == 7410:
        _hits = [x for x in rec["shuyukh"] if x["name"] == "النبي محمد"]
        assert len(_hits) == 1 and _hits[0]["status"] == "thabit", (rec["n"], _hits)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7398: (7334, 6616, 7913, 501, 718, 1297), 7399: (7335, 6617, 7914, 501, 718, 1297),
    7400: (7336, 6618, 7915, 501, 718, 1297), 7401: (7337, 6619, 7916, 501, 718, 1297),
    7402: (7338, 6620, 7917, 501, 718, 1297), 7403: (7339, 6621, 7918, 501, 718, 1297),
    7404: (7340, 6622, 7919, 501, 718, 1297), 7405: (7341, 6623, 7920, 501, 718, 1297),
    7406: (7342, 6624, 7921, 501, 718, 1297), 7407: (7343, 6625, 7922, 501, 718, 1297),
    7408: (7345, 6628, 7925, 502, 717, 1297), 7409: (7347, 6630, 7930, 502, 717, 1300),
    7410: (7348, 6631, 7932, 502, 717, 1301), 7411: (7349, 6632, 7933, 502, 717, 1301),
    7412: (7351, 6633, 7934, 502, 718, 1301), 7413: (7352, 6634, 7935, 502, 718, 1301),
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
    # chain centre is the narrator himself.
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_458.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_458 + " و" or note[s:e].rstrip() == HISTORY_458, (n, "draft history is not canonical HISTORY_458")
    # FIX 2b — rebuild the break span from BREAKS_458.json (canonical
    # cores + distances recomputed for this narrator's entry). This also
    # carries FIX 1 into the part-D notes (#525 «الجزء ج»).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_458.json canonical text")
    note = _head + _new_span + _tail
    # FIX 1 assert — the stale «7311 في الجزء ب» must be gone from every note.
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale #525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "#525 الجزء ج missing")
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 544)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 544)), (n, "breaks not sorted after FIX 2c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCE_6627 in note, (n, "no 6627 history sentence")
    assert NEW_SENTENCE_7350 in note, (n, "no 7350 history sentence")
    assert NEW_SENTENCE_7927_7929 in note, (n, "no #538/#539/#540 history sentence")
    assert NEW_SENTENCE_7931 in note, (n, "no #541 history sentence")
    assert NEW_SENTENCE_7936_7937 in note, (n, "no #542/#543 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 88, (n, note.count("الكسر"))
    # covered clause present for both covered entries; deferred clause present.
    p = part_of[n]
    cov = COVERED_CLAUSE
    assert cov in note, (n, "covered clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[_ci:_ni]
    assert "مؤجل" in _seg and "7350" in _seg and "259" in _seg, (n, "deferred clause missing", _seg)
    # chain head in shuyukh; chain next in talamid; chain ends in boxes.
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
    # full lists from the parts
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
    # القائمتان alert is MANDATORY for every narrator
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "أبا in القائمتان")
    # no '=' or '#' anywhere visible except full
    for a in rec["alerts"]:
        for field in ("name", "note"):
            v = a[field]
            assert "=" not in v and "#" not in v and "/" not in v, (n, a["name"], field)
        assert a["name"] and a["note"], (n, "empty alert")
    # last alert is وفيات الصناديق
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

# HISTORY_458 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_458 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_458 + " و" or list(spans)[0].rstrip() == HISTORY_458, "history span is not canonical"
print("HISTORY_458 identical in all 16 (HISTORY_457 + 5 sentences)")

out = os.path.join(ROOT, "data", "batch458.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch458_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE458 OK")

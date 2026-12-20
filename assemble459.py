#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble459.py — assembles data/batch459.json + data/full_lists_archive/batch459_full.json
from the four part drafts (A: 7414-7417, B: 7418-7421, C: 7422-7425, D: 7426-7429).

Composition (tmp/459/survey459.md, coordinator-verified from the live bodies,
independently verified in tmp/459/verify459_independent.md):
entries 7353-7373 (21 named entries) = 16 new (7414-7429) + 3 covered
(7359 الهيثم بن جميل <-1325; 7362 الهيثم بن حميد <-1114; 7364 الهيثم بن خارجة
<-1351) + 2 deferred by name (#260 7361 الهيثم بن حبيب شيخ محمد بن رزيق;
#261 7367 الهيثم بن خالد بن يزيد أبو صالح الكوفي وراق أبي نعيم). No new
break in 459: BREAKS_459 = BREAKS_458 (88 breaks, #456-#543). Deferrals
after 459: 259 active, next #262.
Offsets from live heads: TK = entry-718 for 7353-7361, -719 for 7362-7365
(the #260 deferral shifts the sequence), then jumps inside the
«الهيثم بن خالد» group (7366: -718, 7368: -721, 7369: -719, 7370: -721,
7371: -720), -720 from 7371 (the #261 deferral); IW = TK+1303 throughout;
Shamela 502 (7353-7355), 503 (7356-7374).
Boundary 460 (survey459.md): 7374 الهيثم بن أبي سنان first new.

FIX 1 (coordinator, before assembly): BREAKS_459.json #525 corrected
upstream «مكتوب بالراوي 7311 في الجزء ب» -> «في الجزء ج» (7311 نيار بن
مكرم is in tmp/452/C/draft.json = [7310, 7311, 7312, 7313]; audit452 FIX 5
«وكيل الجزء ج»; BREAKS_458.json already carries «ج», and BREAKS_459 now
equals BREAKS_458 exactly). The part-C/D numbering notes (7422-7429) still
carry the stale «ب» (verify459_independent.md §5/تناقض 1); the FIX 2b
rebuild below rewrites every break span from the corrected BREAKS_459.json,
so the stale form is gone from the assembled notes — asserted after the
rebuild. (NOTE: verify459 §5 claimed BREAKS_459 was byte-identical to
BREAKS_458 with both carrying «ب» — wrong on disk: BREAKS_458.json already
carried «ج» from the 458 assembly fix; the file on disk is the authority.)
FIX 2 (coordinator, at assembly — verify459_independent §11/تناقض 3):
7423's talmid «أحمد بن محمد البغدادي شيخ الساجي» drops «لزكريا بن يحيى»
from the live body wording (IW 7951: «أحمد بن محمد البغدادي شيخ لزكريا بن
يحيى الساجي»). Renamed to the full live-body form in the box, the chain,
the chain title, the «القائمتان» note and the full list. The bare name
«أحمد بن محمد البغدادي» is unambiguous (no delivered record by that name),
but the full body form is the faithful one; the person is the same.
FIX 3 (coordinator, at assembly — box deaths, verify459 §13/§8 open
questions, all KEPT as written, with governing records):
- موسى بن مروان الرقي «ت 246 هـ» (7425 shaykh): governing record 7133
  (data/batch441.json) «موسى بن مروان أبو عمران التمار البغدادي», death
  «ت 246 هـ», full «مات بالرقة سنة ست وأربعين» — matches «الرقي».
- زيد بن الحباب «ت 203 هـ»: governing record 1206 «ت 203 هـ» (the 456/D
  «غير مذكورة» for the same man is the outlier; delivered 456 data is NOT
  modified).
- قرة بن خالد «ت 154 هـ»: governing record 974 «ت 154 هـ» (the «ت 155 هـ»
  in other delivered records is a variant, not the governing record).
- عمرو بن عثمان «ت 250 هـ»: no delivered record by that exact name, but
  the book precedent for this exact box name is three delivered records
  (1142, 1150, 1264 — all talamid «ت 250 هـ»); kept.
- موسى بن إسماعيل «ت 223 هـ»: governing record 124 «223 هـ».
No other data FIXes. The parts already carry the covered-3 + deferred-2
clauses and no other defect.

Coordinator notes (for the audit, NOT assembly blockers — verify459 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full field
  reads (438 lesson). Expected audit tallies (verify459_independent §6,
  recounted from the full fields): jarh 9 literal / 2 formulated / 5 not
  mentioned; hadith 4 with text (7414, 7416, 7417, 7429) / 3 by topic
  (7415, 7418, 7428) / 9 without; deaths 4 numeric (7416: 177, 7419: 238,
  7422: 239, 7423: 237) / 1 textual (7418: «مات دون المائة بعد الثمانين»)
  / 11 not mentioned; alerts 86 (not 87 — parts report miscount, §11/تناقض 4).
- Numbering notes carry 88 breaks (#456-#543); history is the canonical
  HISTORY_459 in all 16. Covered clause present in every note (3 covered);
  deferred clause present in every note (2 deferred, #260/#261) — wording
  varies by part («والمداخل المؤجلة بالاسم» / «والمدخلان المؤجلان بالاسم» /
  «والمؤجلان بالاسم» / «مؤجل بالاسم») but every variant names 7361 + #260
  and 7367 + #261; the assembler asserts the common elements, not one wording.
- Tails vary by part: A «والأجسام حية من مسح 458 و459 ونص التقريب حي من
  الشاملة 502 و503», B/C/D «والأجسام حية من مسح 459 ونص التقريب حي من
  الشاملة 503» (A spans both Shamela pages; B-D only 503).
- 7429's chain is built from the hadith isnad (صالح المري <- الهيثم بن
  الربيع <- نصر بن علي الجهضمي) on the 7380 precedent, not from al-Mizzi's
  first shaykh (حماد بن زيد — in the box).
- 7420 «مد» alone is in scope (399 precedent); its full carries brackets
  and colons verbatim from Taqrib (tofu at render level, not a data error).
- 7423's jarh is LITERAL: مطين names the البجلي الخشاب by name in the tail
  of 6646 («وكان غير ثقة») — a named critic's rank-judgment on the man
  himself (437 precedent: «لا أعرفه» from a named critic is literal).
- The 458 blocker from verify459_independent §14 is RESOLVED: 458 is closed
  (live pair _7413, 14,646 pp / 7,323 narrators); assembly of 459 follows it.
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
    with open(os.path.join(ROOT, "tmp", "459", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "459", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7414, 7430)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7414, 7430)}, set(full_lists)

# FIX 2 (verify459_independent §11/تناقض 3): 7423's talmid drops «لزكريا بن
# يحيى» from the live body wording. Rename to the full live-body form in the
# box, the chain, the chain title, the «القائمتان» note and the full list.
OLD_TALMID_7423 = "أحمد بن محمد البغدادي شيخ الساجي"
NEW_TALMID_7423 = "أحمد بن محمد البغدادي شيخ لزكريا بن يحيى الساجي"
_r7423 = [r for r in records if r["n"] == 7423][0]
assert _r7423["chain"][2] == OLD_TALMID_7423, _r7423["chain"]
assert _r7423["chain_title"].endswith(OLD_TALMID_7423), _r7423["chain_title"]
assert [x["name"] for x in _r7423["talamid"]] == [OLD_TALMID_7423], _r7423["talamid"]
_q7423 = [a for a in _r7423["alerts"] if a["name"] == "القائمتان"][0]
assert OLD_TALMID_7423 in _q7423["note"] and _q7423["note"].count(OLD_TALMID_7423) == 1, _q7423["note"]
assert [x["name"] for x in full_lists["7423"]["talamid"]] == [OLD_TALMID_7423], full_lists["7423"]["talamid"]
_r7423["chain"][2] = NEW_TALMID_7423
_r7423["chain_title"] = _r7423["chain_title"].replace(OLD_TALMID_7423, NEW_TALMID_7423)
_r7423["talamid"][0]["name"] = NEW_TALMID_7423
_q7423["note"] = _q7423["note"].replace(OLD_TALMID_7423, NEW_TALMID_7423)
full_lists["7423"]["talamid"][0]["name"] = NEW_TALMID_7423
print("FIX2 7423: talmid renamed to the full live-body form")

# HISTORY_459 = HISTORY_458 (stored) + 2 new sentences (the #260 deferral
# 7361; the #261 deferral 7367 with its effect on the offset).
HISTORY_458_STORED = open(os.path.join(ROOT, "tmp", "458", "HISTORY_458.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7361 = ("ثم في الدفعة 459 المدخل 7361 الهيثم بن حبيب شيخ لمحمد بن رزيق شيخ الطبراني "
                     "تمييز بلا ترجمة مستقلة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا "
                     "فصارت الترجمة تساوي المدخل ناقص 719 من المدخل 7362")
NEW_SENTENCE_7367 = ("ثم المدخل 7367 الهيثم بن خالد بن يزيد أبو صالح الكوفي وراق أبي نعيم "
                     "تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا وإن ذُكر في ذيل ترجمة 6646 "
                     "بوفاته سنة ثمان وسبعين وتلميذيه فحسب وتراجم مجموعة الهيثم بن خالد المرقمة ست "
                     "لسبعة مداخل فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 720 من المدخل 7371")
HISTORY_459 = HISTORY_458_STORED + "\n " + NEW_SENTENCE_7361 + " " + NEW_SENTENCE_7367
HISTORY_459_STORED = open(os.path.join(ROOT, "tmp", "459", "HISTORY_459.txt"), encoding="utf-8").read().strip()
assert HISTORY_459_STORED == HISTORY_459, "HISTORY_459 file must equal HISTORY_458 + the 2 new sentences"
print("HISTORY_459 stored == canonical (HISTORY_458 + 2 new sentences)")

# FIX 2b — canonical fracture clauses from BREAKS_459.json directly
# (FIX 1: #525 already reads «في الجزء ج» in the file, corrected upstream
# before assembly; the drafts' numbering files for A/B normalize the
# stale form at runtime, C/D's do not — the rebuild below fixes C/D's notes).
_spec = importlib.util.spec_from_file_location(
    'num459D', os.path.join(ROOT, "tmp", "459", "D", "numbering459.py"))
num459D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num459D)
dist_phrase = num459D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "459", "BREAKS_459.json"), encoding="utf-8"))
_BREAKS_458 = json.load(open(os.path.join(ROOT, "tmp", "458", "BREAKS_458.json"), encoding="utf-8"))
assert len(_BREAKS) == 88 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 543
assert _BREAKS == _BREAKS_458, "BREAKS_459 must equal BREAKS_458 (no new fracture in 459)"
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], "BREAKS_459['525'] must carry the corrected الجزء ج text (FIX 1)"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written).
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

# Covered clause (3 covered) — identical core in all four parts.
COVERED_CLAUSE = ("المغطاة في الدفعة 7359 الهيثم بن جميل مغطى بالراوي 1325 "
    "و7362 الهيثم بن حميد مغطى بالراوي 1114 و7364 الهيثم بن خارجة مغطى بالراوي 1351")
# Deferred clause (2 deferred, #260/#261) — wording varies by part; the common
# elements asserted below are «7361» + «260» + «7367» + «261» + «مؤجل» in the
# segment between the covered clause and «هذا هو الجديد».
# Tails (459): A spans Shamela 502+503; B/C/D only 503.
TAILS = {"A": "والأجسام حية من مسح 458 و459 ونص التقريب حي من الشاملة 502 و503",
         "B": "والأجسام حية من مسح 459 ونص التقريب حي من الشاملة 503",
         "C": "والأجسام حية من مسح 459 ونص التقريب حي من الشاملة 503",
         "D": "والأجسام حية من مسح 459 ونص التقريب حي من الشاملة 503"}
for rec in records:
    _num = rec["alerts"][0]
    _tail = TAILS[part_of[rec["n"]]]
    assert _tail in _num["note"] and _num["note"].endswith(_tail), (rec["n"], "batch tail missing/wrong")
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

# FIX 8 — covered clause present for all three covered entries in every
# numbering note, and the deferred clause present (2 deferred, #260/#261).
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    _ci = _num["note"].find(COVERED_CLAUSE) + len(COVERED_CLAUSE)
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_ci:_ni]
    assert "مؤجل" in _seg and "7361" in _seg and "260" in _seg and "7367" in _seg and "261" in _seg, (rec["n"], "deferred clause missing/incomplete", _seg)
print("FIX8: covered clause present (3 covered) and deferred clause present (#260/#261) in every note")

# No narrator in this batch narrated from the Prophet: neither «النبي محمد»
# nor «رسول الله» appears as a shaykh anywhere in the batch.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    assert "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7414: (7353, 6635, 7938, 502, 718, 1303), 7415: (7354, 6636, 7939, 502, 718, 1303),
    7416: (7355, 6637, 7940, 502, 718, 1303), 7417: (7356, 6638, 7941, 503, 718, 1303),
    7418: (7357, 6639, 7942, 503, 718, 1303), 7419: (7358, 6640, 7943, 503, 718, 1303),
    7420: (7360, 6642, 7945, 503, 718, 1303), 7421: (7363, 6644, 7947, 503, 719, 1303),
    7422: (7365, 6646, 7949, 503, 719, 1303), 7423: (7366, 6648, 7951, 503, 718, 1303),
    7424: (7368, 6647, 7950, 503, 721, 1303), 7425: (7369, 6650, 7953, 503, 719, 1303),
    7426: (7370, 6649, 7952, 503, 721, 1303), 7427: (7371, 6651, 7954, 503, 720, 1303),
    7428: (7372, 6652, 7955, 503, 720, 1303), 7429: (7373, 6653, 7956, 503, 720, 1303),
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
    # History: the draft history span must be the canonical HISTORY_459.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_459 + " و" or note[s:e].rstrip() == HISTORY_459, (n, "draft history is not canonical HISTORY_459")
    # FIX 2b — rebuild the break span from BREAKS_459.json (canonical
    # cores + distances recomputed for this narrator's entry). This also
    # carries FIX 1 into the part-C/D notes (#525 «الجزء ج»).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_459.json canonical text")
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
    assert NEW_SENTENCE_7361 in note, (n, "no 7361 history sentence")
    assert NEW_SENTENCE_7367 in note, (n, "no 7367 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 88, (n, note.count("الكسر"))
    # covered clause present for all three covered entries; deferred clause present.
    p = part_of[n]
    cov = COVERED_CLAUSE
    assert cov in note, (n, "covered clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[_ci:_ni]
    assert "مؤجل" in _seg and "7361" in _seg and "260" in _seg and "7367" in _seg and "261" in _seg, (rec["n"], "deferred clause missing", _seg)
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

# HISTORY_459 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_459 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_459 + " و" or list(spans)[0].rstrip() == HISTORY_459, "history span is not canonical"
print("HISTORY_459 identical in all 16 (HISTORY_458 + 2 sentences)")

out = os.path.join(ROOT, "data", "batch459.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch459_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE459 OK")

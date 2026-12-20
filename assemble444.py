#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble444.py — assembles data/batch444.json + data/full_lists_archive/batch444_full.json
from the four part drafts (A: 7174-7177, B: 7178-7181, C: 7182-7185, D: 7186-7189).

Composition (tmp/444/survey444.md, coordinator-verified by direct reads +
live heads): entries 7059-7075 (17 named entries) = 16 new (7174-7189)
+ 1 covered (7072 نافع بن جبير بن مطعم <-248, batch16 record 248 + audit16
line 65 «248 ـ نافع بن جبير بن مطعم ـ ت 99 هـ» — read directly by the
surveyor and re-verified by the coordinator) + 0 deferred by name in range
+ 2 new breaks (#518, IW 7636 إحالة نافع بن أبي أنس -> نافع بن مالك <-777,
between entries 7071 and 7072; #519, IW 7638 وهم نافع بن جبير مولى علي ->
نافع مولى ابن عمر <-7 and عبد الله بن حنين <-679, between entries 7072 and
7073; both enter 444's notes first on the #510-#516/439 and #517/443
precedents). Offsets from live heads: TK = entry-711 for 7059-7062, then
-712 from 7063 (7177/7178 share TK 6351), then -713 from 7065 (7179/7180
share TK 6352); IW = TK+1277 to TK 6358, +1278 from TK 6359 (#518),
+1279 from TK 6360 (#519); Shamela 482 (7059), 483 (7060-7070), 484
(7071-7075). Boundary 445 settled in survey444.md §حدودية 445: 20 entries
7076-7095 = 16 new 7190-7205 + 4 covered (7077 <-1032, 7080 <-1063,
7081 <-777, 7086 <-7) + 0 deferred by name.
Deferrals after 444: 250 active, next #253 (250 after 442 + 0 in 443 + 0
in 444; survey443's claim of 251 double-counts #251, already counted in
441's closure — rejected by the coordinator and by the independent
survey444).

Numbering: HISTORY_444 = HISTORY_443 + exactly two new sentences (the
7636/#518 and 7638/#519 sentences — asserted by prefix comparison).
Break clauses rebuilt from tmp/444/BREAKS_444.json directly (FIX 2b, 441
precedent); NO target-text updates this batch: #518's target is نافع بن
مالك <-777 per survey444's direct read of batch48; #519's targets are
نافع مولى ابن عمر <-7 (batch1) and عبد الله بن حنين <-679 per survey444's
direct reads. #476/#480 still carry «لم يكتب بعد» (correct: their target
عبيد الله بن مسلم is a later entry in the ع section, not yet written —
carried verbatim as in delivered 443).
dist_phrase is imported from tmp/444/D/numbering444.py (arwords to 999
with the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies
up to 653 entries before entry 7075; tmp/438/A/numbering.py caps at 599
and MUST NOT be used).

FIX 4 (assembler): box-death fixes — from governing records read directly
by the coordinator in their main batch files (439/440/443 FIX 4 precedent:
box majorities do NOT override the governing record). Filled after the
parts return; see ADJUDICATIONS in the audit.
FIX 5 (assembler): none — no record has 7 alerts (max 6; the loop asserts
<= 6 and that a 6th alert is the generic «وفيات الصناديق»).
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).
FIX 7 (assembler): the numbering-note tail must carry NO slash — '/' is in
the visible-field scan's BAD set (443 FIX 7 precedent: «الشاملة 481/482»
-> «الشاملة 481 و482»). Part C wrote the no-slash tail («الشاملة 482 و483
و484»); unify ALL 16 notes on that no-slash form (any «482/483»-style
slash sequence is replaced by « و » joins); assert afterwards that no '/'
remains in any alert field.
FIX 8 (assembler): the covered clause («والمداخل المغطاة ...») is unified
across all 16 notes on ONE form per the 442/443 convention (part D used
the plural «بعد مدخله» form for 7186 and the singular for 7187-7189);
see the audit for which form was chosen.

Coordinator notes (for the audit, NOT assembly blockers — verify444 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
- Numbering notes carry 64 breaks (#456-#519); history is HISTORY_444
  verbatim in all 16.
- 7177/7178 share the live body IW 7628 (TK 6351) and 7179/7180 share IW
  7629 (TK 6352) — each built from the shared body with the narrators
  distinguished (6644/6645 precedent).
- Adjudication items (decided at assembly, documented in the audit):
  1. Part B: four names in IW 7629 the body never separates (عبد الله بن
     مسعود, وائل بن داود, أبو حسان الأعرج, أبو السفر الهمداني) — assigned
     or left out on evidence outside the body, never guessed.
  2. Part A: 7177's hadith بلا نص (the shared IW 7628 matn حديث البدن
     comes via عروة عن ناجية الخزاعي = 7178's line).
  3. Part C: 7185's trim (عبد الله بن عمر dropped), the الحارث بن يزيد /
     عبيد الله بن المغيرة identifications, and the box death «مات بعد
     التسعين» (الحسن بن يحيى الخشني).
  4. Part D: box deaths عبد الله بن عمرو بن العاص «ت 65 هـ» vs «ت 63 هـ»
     and أبو هريرة «ت 57 هـ» vs «ت 59 هـ».
  5. Tail form unified on the no-slash form (FIX 7).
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
    with open(os.path.join(ROOT, "tmp", "444", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "444", p, "full_lists.json"), encoding="utf-8") as f:
        return json.load(f)

records = []
full_lists = {}
part_of = {}
for p in PARTS:
    draft = load(p)
    assert isinstance(draft, list) and len(draft) == 4, (p, len(draft))
    for r in draft:
        part_of[r["n"]] = p
    records.extend(draft)
    fl = load_full(p)
    for k, v in fl.items():
        assert k not in full_lists, f"duplicate full list {k}"
        full_lists[k] = v

records.sort(key=lambda r: r["n"])
assert [r["n"] for r in records] == list(range(7174, 7190)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7174, 7190)}, set(full_lists)

# Canonical HISTORY_444: HISTORY_443 + exactly two new sentences (7636/#518, 7638/#519).
HISTORY_443 = open(os.path.join(ROOT, "tmp", "443", "HISTORY_443.txt"), encoding="utf-8").read().strip()
HISTORY_444 = open(os.path.join(ROOT, "tmp", "444", "HISTORY_444.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7636 = ("ثم جسم إسلام ويب 7636 إحالة نافع بن أبي أنس بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1278 من الترجمة 6359")
NEW_SENTENCE_7638 = ("ثم جسم إسلام ويب 7638 وهم نافع بن جبير مولى علي بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1279 من الترجمة 6360")
assert HISTORY_444 == HISTORY_443 + " " + NEW_SENTENCE_7636 + " " + NEW_SENTENCE_7638, "HISTORY_444 must be HISTORY_443 + the 7636 and 7638 sentences"
print("HISTORY_444 == HISTORY_443 + 7636 + 7638 sentences verified")

# FIX 2b — canonical fracture clauses from BREAKS_444.json directly
# (no target-text updates this batch: #518 target نافع بن مالك <-777 per
# survey444's direct read of batch48; #519 targets نافع مولى ابن عمر <-7
# and عبد الله بن حنين <-679 per survey444's direct reads).
_spec = importlib.util.spec_from_file_location(
    'num444D', os.path.join(ROOT, "tmp", "444", "D", "numbering444.py"))
num444D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num444D)
dist_phrase = num444D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "444", "BREAKS_444.json"), encoding="utf-8"))
assert len(_BREAKS) == 64 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 519
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _CLAUSE_RE.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 64 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 519

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d'
                     % (num, iw, text, ph, ba, bb))
    return ' '.join(parts)

# FIX 4 — box-death fixes (governing records read directly by the
# coordinator; see docstring). Two qualifier drops found by the
# coordinator's systematic box-death scan (21 apparent mismatches were
# pure «ت»-prefix formatting, settled 440 — no value difference):
#  - 7182 إسحاق بن منصور السلولي: governing 1934 «ت 204 هـ وقيل بعدها»
#    — the part dropped «وقيل بعدها» (440 precedent: never drop a
#    qualifier).
#  - 7187 يعلى بن عطاء: governing 737 «مات سنة 120 هـ أو بعدها» — the
#    part dropped «أو بعدها» (same precedent; compact «ت» form kept).
FIX4 = [
    (7182, "إسحاق بن منصور السلولي", "ت 204 هـ", "ت 204 هـ وقيل بعدها"),
    (7187, "يعلى بن عطاء", "ت 120 هـ", "ت 120 هـ أو بعدها"),
]
def _fix_death(lst, name, old, new, where):
    found = False
    for s in lst:
        if s["name"] == name:
            assert s["death"] == old, (where, name, s["death"], old)
            s["death"] = new
            found = True
    return found
for (n, name, old, new) in FIX4:
    rec = [r for r in records if r["n"] == n][0]
    hit_box = _fix_death(rec["shuyukh"] + rec["talamid"], name, old, new, f"box {n}")
    hit_full = _fix_death(full_lists[str(n)]["shuyukh"] + full_lists[str(n)]["talamid"], name, old, new, f"full {n}")
    assert hit_box or hit_full, (n, name, "not found in box or full list")
    print(f"FIX4 {n} {name}: {old} -> {new} (box={hit_box}, full={hit_full})")

# FIX 5 — none this batch: no record has 7 alerts (max 6; the per-record
# loop below asserts <= 6 and that a 6th alert is the generic
# «وفيات الصناديق»). No merge is performed.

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

# FIX 7 — the numbering-note tail must carry NO slash; '/' is in the
# visible-field scan's BAD set (443 FIX 7 precedent). Part C wrote the
# no-slash tail («الشاملة 482 و483 و484»); unify ALL 16 notes on that
# form: any digit-slash sequence in an alert note is replaced by « و »
# joins. The per-record loop below asserts no '/' remains in any alert.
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

# FIX 8 — unify the covered clause on the 443 singular form («والمدخل
# المغطى في الدفعة» for ONE covered entry; 442's plural was for FOUR
# covered entries). Parts B/C and D-7186 wrote the plural «والمداخل
# المغطاة بعد مدخله في الدفعة»; parts A and D-7187–7189 already use
# the singular 443 form (with the «وهو قبل مدخل هذا الراوي فلا مغطاة
# بعد مدخله في مدى الدفعة» tail for narrators after 7072).
for rec in records:
    _num = rec["alerts"][0]
    if "والمداخل المغطاة بعد مدخله في الدفعة 7072" in _num["note"]:
        _num["note"] = _num["note"].replace(
            "والمداخل المغطاة بعد مدخله في الدفعة 7072",
            "والمدخل المغطى في الدفعة 7072")
        print(f"FIX8 {rec['n']}: covered clause unified to singular 443 form")
    assert "والمدخل المغطى في الدفعة 7072" in _num["note"], (rec["n"], "covered clause not singular")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7174: (7059, 6348, 7625, 482, 711, 1277), 7175: (7060, 6349, 7626, 483, 711, 1277),
    7176: (7061, 6350, 7627, 483, 711, 1277), 7177: (7062, 6351, 7628, 483, 711, 1277),
    7178: (7063, 6351, 7628, 483, 712, 1277), 7179: (7064, 6352, 7629, 483, 712, 1277),
    7180: (7065, 6352, 7629, 483, 713, 1277), 7181: (7066, 6353, 7630, 483, 713, 1277),
    7182: (7067, 6354, 7631, 483, 713, 1277), 7183: (7068, 6355, 7632, 483, 713, 1277),
    7184: (7069, 6356, 7633, 483, 713, 1277), 7185: (7070, 6357, 7634, 483, 713, 1277),
    7186: (7071, 6358, 7635, 484, 713, 1277), 7187: (7073, 6360, 7639, 484, 713, 1279),
    7188: (7074, 6361, 7640, 484, 713, 1279), 7189: (7075, 6362, 7641, 484, 713, 1279),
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
    # History: the draft history span must be HISTORY_444 verbatim.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_444 + " و" or note[s:e].rstrip() == HISTORY_444, (n, "draft history is not HISTORY_444 verbatim")
    # FIX 2b — rebuild the break span from BREAKS_444.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_444.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 520)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 520)), (n, "breaks not sorted after FIX 2c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم المدخل 7022 موسى بن هارون بن عبد الله الحمال بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 711 من المدخل 7023" in note, (n, "no 7022 history sentence")
    assert "ثم جسم إسلام ويب 7596 وهم مؤمل بن عبد الرحمن بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1276 من الترجمة 6321" in note, (n, "no #516 history sentence")
    assert "ثم المدخل 7036 ميزان البصري أبو صالح بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 711 من المدخل 7037" in note, (n, "no 7036 history sentence")
    assert "ثم جسم إسلام ويب 7624 وهم ميمون أبو سهل صاحب السقط بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1277 من الترجمة 6348" in note, (n, "no #517 history sentence")
    assert NEW_SENTENCE_7636 in note, (n, "no #518 history sentence")
    assert NEW_SENTENCE_7638 in note, (n, "no #519 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 64, (n, note.count("الكسر"))
    # covered citations: the 441 local convention — a narrator's covered
    # clause lists only the covered entries AFTER its own entry («بعد
    # مدخله»), or all of them («في الدفعة») for the first/last narrators;
    # so the check is CONDITIONAL (431 refinement, as in audit_checks):
    # if a covered entry is named in the covered clause, its citation
    # «مغطى بالراوي N» must be in the note.
    _COVERED = {7072: 248}
    _cidx = note.find("والمداخل المغطاة")
    _cclause = note[_cidx:] if _cidx >= 0 else ""
    for _ce, _cn in _COVERED.items():
        if str(_ce) in _cclause:
            assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
    assert "مغطى بالراوي 248" in note, (n, "covered citation 7072<-248 missing")
    assert "ولا مؤجل بالاسم في هذه الدفعة" in note, (n, "deferred clause missing")
    # chain head in shuyukh; chain next in talamid; chain ends in boxes.
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    _first, _last = rec["chain"][0], rec["chain"][-1]
    assert _first in _sh or _first == "رسول الله", (n, "chain first not in shuyukh")
    assert _last in _ta or _last == rec["name"] or _last == "رسول الله", (n, "chain last not in talamid")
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

# HISTORY_444 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_444 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_444 + " و" or list(spans)[0].rstrip() == HISTORY_444, "history span is not canonical"
print("HISTORY_444 identical in all 16 (HISTORY_443 + 7636 + 7638 sentences)")

out = os.path.join(ROOT, "data", "batch444.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch444_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE444 OK")

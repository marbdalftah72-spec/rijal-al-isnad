#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble443.py — assembles data/batch443.json + data/full_lists_archive/batch443_full.json
from the four part drafts (A: 7158-7161, B: 7162-7165, C: 7166-7169, D: 7170-7173).

Composition (tmp/443/survey443.md, coordinator-verified by direct reads +
live heads): entries 7042-7058 (17 named entries) = 16 new (7158-7173)
+ 1 covered (7049 ميمون بن مهران <-704, batch44 record 704 + audit44 line
37 «التقريب 7049» صراحةً — read directly by the coordinator) + 0 deferred
by name in range + 1 new break (#517, IW 7624 wahm ميمون أبو سهل -> حاتم
بن ميمون <-2418, between entries 7058 and 7059, enters 443's notes first
on the #510-#516/439 precedent). Offsets from live heads: TK = entry-711
throughout; IW = TK+1276 throughout (break #517 shifts IW to +1277 from
TK 6348, after the range); Shamela 481 (7042), 482 (7043-7058). Boundary
444 settled in survey444.md: 7059 مينا بن أبي مينا new <-7174 (TK 6348/
IW 7625 live); 7072 نافع بن جبير بن مطعم covered <-248 (survey443's
boundary assumed it new — corrected by survey444's direct read).
Deferrals after 443: 250 active, next #253 (250 after 442 + 0 in 443;
survey443's claim of 251 double-counts #251, already counted in 441's
closure — rejected by the coordinator and by the independent survey444).

Numbering: HISTORY_443 = HISTORY_442 + exactly one new sentence (the
7624/#517 sentence — asserted by prefix comparison). Break clauses rebuilt
from tmp/443/BREAKS_443.json directly (FIX 2b, 441 precedent); NO target-text
updates this batch: #516's target is مؤمل بن إسماعيل <-1272 per the 441
verification (live body IW 7596), and #517's target is حاتم بن ميمون
<-2418 per survey443's direct read of batch151 (full «حاتم بن ميمون
الكلابي أبو سهل البصري صاحب السقط»). #476/#480 still carry «لم يكتب بعد»
(correct: their target عبيد الله بن مسلم is a later entry in the ع
section, not yet written — carried verbatim as in delivered 442).
dist_phrase is imported from tmp/443/D/numbering443.py (arwords to 999
with the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies
up to 636 entries before entry 7058; tmp/438/A/numbering.py caps at 599
and MUST NOT be used).

FIX 4 (assembler): box-death fixes — from governing records read directly
by the coordinator in their main batch files (439/440 FIX 4 precedent:
box majorities do NOT override the governing record):
- 7166 عبد الله بن بريدة «ت 115 هـ» -> «ت 105 هـ» (governing record 693,
  batch43: death «مات سنة 105 هـ وقيل سنة 115 هـ» — primary 105; the
  part followed the 39-box majority for the «قيل» variant).
- 7168 الضحاك بن مزاحم «ت 105 هـ» -> «ت 102 هـ» (governing record 675,
  batch42: death «مات سنة 102 هـ وقيل 105 هـ وقيل 106 هـ» — primary 102;
  the part followed the 21-box majority for the first «قيل» variant).
- 7166 زيد بن أرقم «ت 68 هـ» is CORRECT as drafted (governing record 277,
  batch18: death «68 هـ» — the 16 delivered boxes saying 66 do not
  override it); no FIX.
FIX 5 (assembler): none — no record has 7 alerts (max 6; the loop asserts
<= 6 and that a 6th alert is the generic «وفيات الصناديق»).
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).
FIX 7 (assembler): the numbering-note tail «الشاملة 481/482» contains a
slash — '/' is in the visible-field scan's BAD set (it never appears in
any delivered batch's visible fields, and part D deliberately wrote
«481 و482» for that reason). Replace «الشاملة 481/482» with «الشاملة
481 و482» in all 16 numbering notes (parts A and C used the slash form);
assert afterwards that no '/' remains in any alert field.

Coordinator notes (for the audit, NOT assembly blockers — verify443 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
- Numbering notes carry 62 breaks (#456-#517); history is HISTORY_443
  verbatim in all 16.
- 7162's 12 shuyukh are ALL mursal (live body IW 7611: عمرو بن علي «وليس
  عندنا في شيء منه يقول سمعت...» + أبو داود «لم يدرك عائشة» — read
  directly by the coordinator); the box holds the first 6 (mursal too) and
  the 5 dropped mursal (معاذ بن جبل، المغيرة بن شعبة، المقداد بن الأسود،
  أبو ذر الغفاري، عائشة أم المؤمنين) are documented BY NAME with «مرسل»
  in the القائمتان alert — DROPPED_NONTHABIT_OK entries for verify443.
- 7172's full carries Taqrib-verbatim brackets «[القصاب]» and 7162's full
  carries «[قبل المائة]» (live Shamela 482 entries 7057/7046, read
  directly by the coordinator) — BRACKET_OK entries for verify443.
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
    with open(os.path.join(ROOT, "tmp", "443", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "443", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7158, 7174)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7158, 7174)}, set(full_lists)

# Canonical HISTORY_443: HISTORY_442 + exactly one new sentence (7624/#517).
HISTORY_442 = open(os.path.join(ROOT, "tmp", "442", "HISTORY_442.txt"), encoding="utf-8").read().strip()
HISTORY_443 = open(os.path.join(ROOT, "tmp", "443", "HISTORY_443.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7624 = ("ثم جسم إسلام ويب 7624 وهم ميمون أبو سهل صاحب السقط بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1277 من الترجمة 6348")
assert HISTORY_443 == HISTORY_442 + " " + NEW_SENTENCE_7624, "HISTORY_443 must be HISTORY_442 + the single 7624 sentence"
print("HISTORY_443 == HISTORY_442 + 7624 sentence verified")

# FIX 2b — canonical fracture clauses from BREAKS_443.json directly
# (no target-text updates this batch: #512/#513 already written-form,
# #516 target مؤمل بن إسماعيل <-1272 per the 441 verification;
# #517 target حاتم بن ميمون <-2418 per survey443's direct read of batch151).
_spec = importlib.util.spec_from_file_location(
    'num443D', os.path.join(ROOT, "tmp", "443", "D", "numbering443.py"))
num443D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num443D)
dist_phrase = num443D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "443", "BREAKS_443.json"), encoding="utf-8"))
assert len(_BREAKS) == 62 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 517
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
assert len(FRACTURES) == 62 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 517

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
# coordinator; see docstring). Filled after the parts return.
FIX4 = [
    # (coordinator, batch 443): governing records read directly in their
    # main batch files — box majorities do NOT override them (439/440).
    # 693 (batch43) death «مات سنة 105 هـ وقيل سنة 115 هـ» (primary 105);
    # 675 (batch42) death «مات سنة 102 هـ وقيل 105 هـ وقيل 106 هـ» (primary 102).
    (7166, "عبد الله بن بريدة", "ت 115 هـ", "ت 105 هـ"),
    (7168, "الضحاك بن مزاحم", "ت 105 هـ", "ت 102 هـ"),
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

# FIX 7 — the numbering-note tail «الشاملة 481/482» contains a slash; '/'
# is in the visible-field scan's BAD set and never appears in any delivered
# batch's visible fields (part D deliberately wrote «481 و482»). Replace with
# «الشاملة 481 و482» in every numbering note (parts A and C used the slash
# form); the per-record loop below asserts no '/' remains in any alert.
for rec in records:
    _num = rec["alerts"][0]
    assert _num["name"] == "ترقيم تراجم المزي والتقريب", (rec["n"], _num["name"])
    if "الشاملة 481/482" in _num["note"]:
        _num["note"] = _num["note"].replace("الشاملة 481/482", "الشاملة 481 و482")
        print(f"FIX7 {rec['n']}: numbering-note tail «481/482» -> «481 و482»")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7158: (7042, 6331, 7607, 481, 711, 1276), 7159: (7043, 6332, 7608, 482, 711, 1276),
    7160: (7044, 6333, 7609, 482, 711, 1276), 7161: (7045, 6334, 7610, 482, 711, 1276),
    7162: (7046, 6335, 7611, 482, 711, 1276), 7163: (7047, 6336, 7612, 482, 711, 1276),
    7164: (7048, 6337, 7613, 482, 711, 1276), 7165: (7050, 6339, 7615, 482, 711, 1276),
    7166: (7051, 6340, 7616, 482, 711, 1276), 7167: (7052, 6341, 7617, 482, 711, 1276),
    7168: (7053, 6342, 7618, 482, 711, 1276), 7169: (7054, 6343, 7619, 482, 711, 1276),
    7170: (7055, 6344, 7620, 482, 711, 1276), 7171: (7056, 6345, 7621, 482, 711, 1276),
    7172: (7057, 6346, 7622, 482, 711, 1276), 7173: (7058, 6347, 7623, 482, 711, 1276),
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
    # History: the draft history span must be HISTORY_442 verbatim.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_443 + " و" or note[s:e].rstrip() == HISTORY_443, (n, "draft history is not HISTORY_443 verbatim")
    # FIX 2b — rebuild the break span from BREAKS_443.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_443.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 518)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 518)), (n, "breaks not sorted after FIX 2c")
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
    assert NEW_SENTENCE_7624 in note, (n, "no #517 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 62, (n, note.count("الكسر"))
    # covered citations: the 441 local convention — a narrator's covered
    # clause lists only the covered entries AFTER its own entry («بعد
    # مدخله»), or all of them («في الدفعة») for the first/last narrators;
    # so the check is CONDITIONAL (431 refinement, as in audit_checks):
    # if a covered entry is named in the covered clause, its citation
    # «مغطى بالراوي N» must be in the note.
    _COVERED = {7049: 704}
    _cidx = note.find("والمداخل المغطاة")
    _cclause = note[_cidx:] if _cidx >= 0 else ""
    for _ce, _cn in _COVERED.items():
        if str(_ce) in _cclause:
            assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
    assert "مغطى بالراوي 704" in note, (n, "covered citation 7049<-704 missing")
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

# HISTORY_443 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_443 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_443 + " و" or list(spans)[0].rstrip() == HISTORY_443, "history span is not canonical"
print("HISTORY_443 identical in all 16 (HISTORY_442 + 7624 sentence)")

out = os.path.join(ROOT, "data", "batch443.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch443_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE443 OK")

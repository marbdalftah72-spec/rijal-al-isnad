#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble442.py — assembles data/batch442.json + data/full_lists_archive/batch442_full.json
from the four part drafts (A: 7142-7145, B: 7146-7149, C: 7150-7153, D: 7154-7157).

Composition (tmp/442/survey442.md, coordinator-verified by direct reads +
live heads): entries 7020-7041 (22 named entries) = 16 new (7142-7157)
+ 4 covered (7023 موسى بن وردان <-717, batch44 record 717 + audit44 line
121 «التقريب 7023» صراحةً; 7024 موسى بن يسار المطلبي <-715, batch44
record 715 + audit44 line 107 «التقريب 7024» صراحةً; 7029 مؤمل بن
إسماعيل <-1272, batch79 record 1272 + audit79 line 75 «التقريب 7029»
صراحةً; 7030 مؤمل بن إهاب <-1557, batch97 record 1557 + audit97 line 22
«المدخل 7030» صراحةً) + 2 deferred by name in range (#251: 7022 موسى بن
هارون بن عبد الله الحمال, no numbered TK tarjama — counted in 441's
closure; #252: 7036 ميزان البصري أبو صالح, no numbered TK tarjama — NEW
in this survey: IW 7601 is TK 6325 ملازم, IW 7602 is TK 6326 ميسرة بن
حبيب, nothing between; coverage for the name empty) + 0 new breaks
(breaks #456-#516 carried; #510-#516 entered the notes of 441 first).
Offsets from live heads: TK = entry-710 (7020-7021), -711 from 7023
(7022 deferred), -710 from 7029 (TK 6318 shift-body with no entry),
-711 from 7037 (7036 deferred); IW = TK+1269 to TK 6316, +1275 from
TK 6317 (breaks #510-#515), +1276 from TK 6321 (break #516); Shamela
480 (7020-7027), 481 (7028-7041). Boundary 443 settled in survey442.md:
7042 ميمون بن أبان new <-7158 (TK 6331/IW 7607 live).
Deferrals after 442: 250 active, next #253 (249 after 441 + #252 only;
#251 was already counted in 441's 249 — the parallel 443-survey claim of
251 double-counts #251 and is rejected; adjudicated by the coordinator
at assembly from the survey + 441 closure).

Numbering: HISTORY_442 = HISTORY_441 + exactly one new sentence (the
7036 ميزان sentence — asserted by prefix comparison when the survey was
written, and re-asserted here). Break clauses rebuilt from
tmp/442/BREAKS_442.json directly (FIX 2b, 441 precedent); NO target-text
updates this batch: #512/#513 already carry the written form (from
BREAKS_441.json), and #516's target is مؤمل بن إسماعيل <-1272 per the
441 verification (live body IW 7596: the wahm's SUBJECT is مؤمل بن عبد
الرحمن [7148, the tamyiz entry] and it RESOLVES to مؤمل بن إسماعيل) —
the survey's first claim (target 7148) was corrected in 441 and the
frozen text is kept verbatim. #476/#480 still carry «لم يكتب بعد»
(correct: their target عبيد الله بن مسلم is a later entry in the ع
section, not yet written — carried verbatim as in delivered 441).
dist_phrase is imported from tmp/442/D/numbering442.py (arwords to 699
with the «ستمئة» branch — break 456 lies up to 619 entries before
entry 7041; tmp/438/A/numbering.py caps at 599 and MUST NOT be used).

FIX 4 (assembler): box-death fixes — filled after the parts return, only
from governing records read directly by the coordinator in their main
batch files (439/440 FIX 4 precedent: box majorities do NOT override
the governing record).
FIX 5 (assembler): 7144 has 7 alerts — its two identity alerts
(«التمييز عن موسى بن يسار المطلبي» + «يقال موسى بن سيار ويقال إنهما
اثنان») merge into one (7 -> 6), specific-first, generic «وفيات
الصناديق» last (441 precedent). The part's «nothing hides under the
[:5] cap» claim is rejected: the cap hides alerts 6-7 on the details
page and 4-7 on the map page.
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).

Coordinator notes (for the audit, NOT assembly blockers — verify442 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
- Numbering notes carry 61 breaks (#456-#516); history is HISTORY_442
  verbatim in all 16.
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
    with open(os.path.join(ROOT, "tmp", "442", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "442", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7142, 7158)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7142, 7158)}, set(full_lists)

# Canonical HISTORY_442: HISTORY_441 + exactly one new sentence (7036).
HISTORY_441 = open(os.path.join(ROOT, "tmp", "441", "HISTORY_441.txt"), encoding="utf-8").read().strip()
HISTORY_442 = open(os.path.join(ROOT, "tmp", "442", "HISTORY_442.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7036 = ("ثم المدخل 7036 ميزان البصري أبو صالح بلا ترجمة مرقمة في تهذيب الكمال "
                     "فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 711 من المدخل 7037")
assert HISTORY_442 == HISTORY_441 + " " + NEW_SENTENCE_7036, "HISTORY_442 must be HISTORY_441 + the single 7036 sentence"
print("HISTORY_442 == HISTORY_441 + 7036 sentence verified")

# FIX 2b — canonical fracture clauses from BREAKS_442.json directly
# (no target-text updates this batch: #512/#513 already written-form,
# #516 target مؤمل بن إسماعيل <-1272 per the 441 verification).
_spec = importlib.util.spec_from_file_location(
    'num442D', os.path.join(ROOT, "tmp", "442", "D", "numbering442.py"))
num442D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num442D)
dist_phrase = num442D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "442", "BREAKS_442.json"), encoding="utf-8"))
assert len(_BREAKS) == 61 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 516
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
assert len(FRACTURES) == 61 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 516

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
FIX4 = []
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

# FIX 5 — merge two identity alerts into one if a record has 7 alerts
# (441 precedent: 7139's two تمييز alerts merged). Here 7144 has 7:
# numbering + القائمتان + التمييز عن موسى بن يسار المطلبي + يقال موسى بن
# سيار ويقال إنهما اثنان + صحب مكحولا أربع عشرة سنة + سنة الوفاة +
# وفيات الصناديق. The two identity alerts (both concern the narrator's
# identity) merge into one — no content dropped, specific-first, generic
# «وفيات الصناديق» last (382 convention). The part's claim that «nothing
# essential hides under the [:5] cap» is rejected: the cap hides alerts
# 6-7 on the details page (سنة الوفاة + وفيات الصناديق) and 4-7 on the
# map page, so the merge is required.
for rec in records:
    if len(rec["alerts"]) == 7:
        assert rec["n"] == 7144, (rec["n"], "unexpected 7-alert record")
        _a = [a for a in rec["alerts"] if a["name"] == "التمييز عن موسى بن يسار المطلبي"][0]
        _b = [a for a in rec["alerts"] if a["name"] == "يقال موسى بن سيار ويقال إنهما اثنان"][0]
        _merged = {"name": "التمييز عن موسى بن يسار المطلبي ويقال موسى بن سيار ويقال إنهما اثنان",
                   "note": _a["note"] + " " + _b["note"]}
        _new = []
        for a in rec["alerts"]:
            if a is _a:
                _new.append(_merged)
            elif a is _b:
                continue
            else:
                _new.append(a)
        rec["alerts"] = _new
        assert len(rec["alerts"]) == 6, (rec["n"], len(rec["alerts"]))
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق"
        print(f"FIX5 {rec['n']}: two identity alerts merged into one (7 -> 6 alerts)")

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

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7142: (7020, 6310, 7579, 480, 710, 1269), 7143: (7021, 6311, 7580, 480, 710, 1269),
    7144: (7025, 6314, 7583, 480, 711, 1269), 7145: (7026, 6315, 7584, 480, 711, 1269),
    7146: (7027, 6316, 7585, 480, 711, 1269), 7147: (7028, 6317, 7592, 481, 711, 1275),
    7148: (7031, 6321, 7597, 481, 710, 1276), 7149: (7032, 6322, 7598, 481, 710, 1276),
    7150: (7033, 6323, 7599, 481, 710, 1276), 7151: (7034, 6324, 7600, 481, 710, 1276),
    7152: (7035, 6325, 7601, 481, 710, 1276), 7153: (7037, 6326, 7602, 481, 711, 1276),
    7154: (7038, 6327, 7603, 481, 711, 1276), 7155: (7039, 6328, 7604, 481, 711, 1276),
    7156: (7040, 6329, 7605, 481, 711, 1276), 7157: (7041, 6330, 7606, 481, 711, 1276),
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
    assert note[s:e].rstrip() == HISTORY_442 + " و" or note[s:e].rstrip() == HISTORY_442, (n, "draft history is not HISTORY_442 verbatim")
    # FIX 2b — rebuild the break span from BREAKS_442.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_442.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 517)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 517)), (n, "breaks not sorted after FIX 2c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم المدخل 7022 موسى بن هارون بن عبد الله الحمال بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 711 من المدخل 7023" in note, (n, "no 7022 history sentence")
    assert "ثم جسم إسلام ويب 7596 وهم مؤمل بن عبد الرحمن بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1276 من الترجمة 6321" in note, (n, "no #516 history sentence")
    assert NEW_SENTENCE_7036 in note, (n, "no 7036 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 61, (n, note.count("الكسر"))
    # covered citations: the 441 local convention — a narrator's covered
    # clause lists only the covered entries AFTER its own entry («بعد
    # مدخله»), or all of them («في الدفعة») for the first/last narrators;
    # so the check is CONDITIONAL (431 refinement, as in audit_checks):
    # if a covered entry is named in the covered clause, its citation
    # «مغطى بالراوي N» must be in the note.
    _COVERED = {7023: 717, 7024: 715, 7029: 1272, 7030: 1557}
    _cidx = note.find("والمداخل المغطاة")
    _cclause = note[_cidx:] if _cidx >= 0 else ""
    for _ce, _cn in _COVERED.items():
        if str(_ce) in _cclause:
            assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
    assert "المؤجل 251" in note and "المؤجل 252" in note, (n, "deferred clause missing")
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
            assert "=" not in v and "#" not in v, (n, a["name"], field)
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

# HISTORY_442 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_442 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_442 + " و" or list(spans)[0].rstrip() == HISTORY_442, "history span is not canonical"
print("HISTORY_442 identical in all 16 (HISTORY_441 + 7036 sentence)")

out = os.path.join(ROOT, "data", "batch442.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch442_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE442 OK")

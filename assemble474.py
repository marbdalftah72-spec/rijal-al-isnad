#!/usr/bin/env python3
"""assemble474.py — assembles data/batch474.json + data/full_lists_archive/batch474_full.json
from the four part drafts (A: 7654-7657, B: 7658-7661, C: 7662-7665, D: 7666-7669).
Composition (tmp/474/survey474.md): entries 7668-7690 (23) + entry 7627
out of sequence = 16 new (7654-7669) + 6 covered (7668<-99, 7678<-633,
7679<-1116, 7680<-1408, 7684<-1006, 7686<-661) + 2 deferred by name
(7669 #271 remaining, 7689 #272 new); deferred 262 (entry 7502) closed
covered by 7657, deferred 270 (entry 7627) closed new as 7663 between
entries 7681/7682; 269 active, next 273.
Offsets: TK entry-726 (7654-7662), TK 6956 late for 7663 (entry 7627),
entry-725 (7664-7668), entry-726 (7669); IW TK+1336 (7654-7662),
+1338 (7663-7664), +1339 (7665-7669); Shamela 524 (7654-7661),
525 (7662,7664-7669), entry 7627 on 521 for 7663.
Breaks 581 (IW 8325), 582 (IW 8335), 583 (IW 8343) recorded in 474,
positions in the 475/476 range (128 total 456-583).
GATE: batch 473 assembled (data/batch473.json present; no render/merge here).
STEP 0: BREAKS_474.json still carries break 525 stale «في الجزء ب»
(correct «في الجزء ج»); drafts already carry «ج». Normalised IN MEMORY.
BREAKS_474 = BREAKS_473 + breaks 581,582,583 exactly.
STEP 0b: HISTORY_474.txt carries two hash signs (#270 inherited, #262 new)
and «(TK 6947)» with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Part A normalised «(TK 6947)» as
«ترجمته 6947», parts B/C/D as «برقم الترجمة 6947» — FIX 1 unifies
part A to the B/C/D form in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in part A (7654-7657)
«ترجمة المدخل 7673 ترجمته 6947» -> «ترجمة المدخل 7673 برقم الترجمة 6947»
(the B/C/D canonical form), so HISTORY_474 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_474.json with distances recomputed
per narrator using part D dist_phrase (genitive tens «قبل خمسين»);
parts A/B/C drafts with nominative tens are unified (documented in audit).
Chain ends: 7662 (0/0, chain ends at his son Abd Allah ibn Yahya) and
7664 (talamid 0, chain ends at Ibrahim al-Nakha'i) have implicit
isnad relations documented in their القائمتان alerts, not in boxes —
chain-end asserts exempt exactly these two documented ends.
Expected tallies: jarh 9 literal / 1 formulated / 6 unmentioned;
hadith 8 text / 3 topic / 5 none (survey summary line 7/3/6 is wrong:
7664 hadith is verbatim in live body IW 8295, per part C notes);
deaths 3 numeric / 1 textual / 12 none;
relations full 82 shuyukh / 182 talamid, boxes 45 / 52, dropped 37 / 130;
alerts 80 (5 each). No non-thabit relations at all in 474.
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 474 is built only after 473 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch473.json")), \
    "GATE: data/batch473.json missing — 473 must be assembled before 474 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "474", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "474", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7654, 7670)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7654, 7670)}, set(full_lists)

# FIX 1 (coordinator): part A history variant «ترجمته 6947» unified to
# the B/C/D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] == "A":
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: part A history variant ترجمته 6947 -> برقم الترجمة 6947 (7654-7657)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 6-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7668", "99", "7678", "633", "7679", "1116", "7680", "1408", "7684", "1006", "7686", "661", "7669", "271", "7689", "272", "7502", "262", "7627", "270", "269", "273"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 6 covered (7668<-99, 7678<-633, 7679<-1116, 7680<-1408, 7684<-1006, 7686<-661) + deferred 271 remaining / 272 new / 262 closed covered / 270 closed new, in all 16 notes")

# HISTORY_474 = HISTORY_473 (stored, hash normalised) + the new survey
# sentences (entry 7689 deferral, deferred 262 closure, breaks 581/582/583),
# with the stored file's two hash signs and «(TK 6947)» normalised away
# in memory (STEP 0b; drafts already carry the normalised form, part A
# unified by FIX 1 above).
HISTORY_473_STORED = open(os.path.join(ROOT, "tmp", "473", "HISTORY_473.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_474 = 'ثم في الدفعة 474 المدخل 7689 يزيد بن أمية آخر تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 726 من المدخل 7690 ثم في الدفعة 474 أغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي ترجمة المدخل 7673 برقم الترجمة 6947 فلم يزح شيئا ثم جسم إسلام ويب 8325 إحالة يزيد بن ركانة في ترجمة ركانة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1340 من الترجمة 6986 ثم جسم إسلام ويب 8335 إحالة يزيد بن سفيان أبو المهزم يأتي في الكنى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1341 من الترجمة 6995 ثم جسم إسلام ويب 8343 إحالة يزيد بن الشخير هو ابن عبد الله بن الشخير يأتي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1342 من الترجمة 7002'
HISTORY_474 = HISTORY_473_STORED.replace("المؤجل #270", "المؤجل 270") + " " + NEW_SENTENCES_474
HISTORY_474_STORED = open(os.path.join(ROOT, "tmp", "474", "HISTORY_474.txt"), encoding="utf-8").read().strip()
assert HISTORY_474_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_474_STORED and "المؤجل #262" in HISTORY_474_STORED and "(TK 6947)" in HISTORY_474_STORED, "STEP 0b: stored HISTORY_474 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_474_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_474, "HISTORY_474 file (normalised) must equal HISTORY_473 (normalised) + the new sentences"
print("HISTORY_474 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_473 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_474.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering474.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num474D', os.path.join(ROOT, "tmp", "474", "D", "numbering474.py"))
num474D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num474D)
dist_phrase = num474D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "474", "BREAKS_474.json"), encoding="utf-8"))
_BREAKS_473 = json.load(open(os.path.join(ROOT, "tmp", "473", "BREAKS_473.json"), encoding="utf-8"))
assert len(_BREAKS) == 128 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 583
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_474['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 580} == _BREAKS_473, \
    "BREAKS_474 must extend BREAKS_473 with exactly breaks 581, 582 and 583"
assert "صفحة إسلام ويب 8325" in _BREAKS["581"] and "صفحة إسلام ويب 8335" in _BREAKS["582"] and "صفحة إسلام ويب 8343" in _BREAKS["583"]
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised ب->ج in memory (BREAKS_474.json left untouched)")
# «لم يكتب بعد» survives ONLY in breaks 476, 480 and 520 (as in 473).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 128 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 583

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

# Covered clause (6 covered) + deferred clause (271 remaining, 272 new,
# 262 closed covered, 270 closed new; 269 active, next 273) — exact per part.
PART_CLAUSE = {
    'A': 'والمداخل المغطاة في الدفعة 7668 يحيى بن يحيى بن بكر مغطى بالراوي 99 و7678 يحيى بن يعمر مغطى بالراوي 633 و7679 يحيى بن يمان مغطى بالراوي 1116 و7680 يحيى بن يوسف الزمي مغطى بالراوي 1408 و7684 يزيد بن إبراهيم التستري مغطى بالراوي 1006 و7686 يزيد بن الأصم مغطى بالراوي 661 والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 جديد في الدفعة وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 269 والتالي 273',
    'B': 'والمداخل المغطاة في الدفعة ستة المدخل 7668 يحيى بن يحيى بن بكر النيسابوري مغطى بالراوي 99 والمدخل 7678 يحيى بن يعمر مغطى بالراوي 633 والمدخل 7679 يحيى بن يمان مغطى بالراوي 1116 والمدخل 7680 يحيى بن يوسف الزمي مغطى بالراوي 1408 والمدخل 7684 يزيد بن إبراهيم التستري مغطى بالراوي 1006 والمدخل 7686 يزيد بن الأصم مغطى بالراوي 661 والجديد السادس عشر المدخل 7690 يزيد بن أبي أمية الأعور مكتوب بالراوي 7669 في الجزء د والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق والمؤجل 272 المدخل 7689 يزيد بن أمية آخر جديد في هذه الدفعة والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في الجزء ج في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعالون 269 والمؤجل التالي 273',
    'C': 'والمغطاة في مدى الدفعة ستة المدخل 7668 يحيى بن يحيى بن بكر النيسابوري مغطى بالراوي 99 والمدخل 7678 يحيى بن يعمر مغطى بالراوي 633 والمدخل 7679 يحيى بن يمان مغطى بالراوي 1116 والمدخل 7680 يحيى بن يوسف الزمي مغطى بالراوي 1408 والمدخل 7684 يزيد بن إبراهيم التستري مغطى بالراوي 1006 والمدخل 7686 يزيد بن الأصم مغطى بالراوي 661 والمؤجلون بالاسم في الدفعة 474 مؤجلان المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي المؤجل 271 باقيا والمدخل 7689 يزيد بن أمية آخر المؤجل 272 جديدا والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 يحيى بن يزيد الهنائي والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعّالون 269 والتالي 273',
    'D': 'والمداخل المغطاة في الدفعة المدخل 7668 يحيى بن يحيى بن بكر النيسابوري مغطى بالراوي 99 وهو غير الراوي 7668 يزيد بن أمية القرشي الجديد في هذا الجزء والمدخل 7678 يحيى بن يعمر مغطى بالراوي 633 والمدخل 7679 يحيى بن يمان مغطى بالراوي 1116 والمدخل 7680 يحيى بن يوسف الزمي مغطى بالراوي 1408 والمدخل 7684 يزيد بن إبراهيم التستري مغطى بالراوي 1006 والمدخل 7686 يزيد بن الأصم مغطى بالراوي 661 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال وهو غير الراوي 7669 يزيد بن أبي أمية الأعور الجديد السادس عشر في هذا الجزء والمؤجل 272 المدخل 7689 يزيد بن أمية آخر جديد بالاسم في هذا المدى بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 269 والتالي 273',
}
TAIL_BY_N = {
    7654: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7655: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7656: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7657: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7658: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7659: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7660: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7661: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 524',
    7662: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
    7663: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525 ومدخل 7627 من الشاملة 521',
    7664: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
    7665: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
    7666: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
    7667: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
    7668: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
    7669: 'والأجسام حية من مسح 473 و474 ونص التقريب حي من الشاملة 525',
}
ORDINAL = {
    7654: 'الأول',
    7655: 'الثاني',
    7656: 'الثالث',
    7657: 'الرابع',
    7658: 'الخامس',
    7659: 'السادس',
    7660: 'السابع',
    7661: 'الثامن',
    7662: 'التاسع',
    7663: 'العاشر',
    7664: 'الحادي عشر',
    7665: 'الثاني عشر',
    7666: 'الثالث عشر',
    7667: 'الرابع عشر',
    7668: 'الخامس عشر',
    7669: 'السادس عشر',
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
    assert "269" in _seg and "273" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (6 covered) + deferred clause (271 remaining, 272 new, 262 closed covered, 270 closed new; 269 active, next 273) in all 16 notes")

# النبي محمد is shaykh of none of 7654-7669.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset); 7663 TK-offset
# None (late TK 6956 for entry 7627, no entry offset — position 7681/7682)
MAP = {
    7654: (7670, 6944, 8280, 524, 726, 1336),
    7655: (7671, 6945, 8281, 524, 726, 1336),
    7656: (7672, 6946, 8282, 524, 726, 1336),
    7657: (7673, 6947, 8283, 524, 726, 1336),
    7658: (7674, 6948, 8284, 524, 726, 1336),
    7659: (7675, 6949, 8285, 524, 726, 1336),
    7660: (7676, 6950, 8286, 524, 726, 1336),
    7661: (7677, 6951, 8287, 524, 726, 1336),
    7662: (7681, 6955, 8291, 525, 726, 1336),
    7663: (7627, 6956, 8294, 521, None, 1338),
    7664: (7682, 6957, 8295, 525, 725, 1338),
    7665: (7683, 6958, 8297, 525, 725, 1339),
    7666: (7685, 6960, 8299, 525, 725, 1339),
    7667: (7687, 6962, 8301, 525, 725, 1339),
    7668: (7688, 6963, 8302, 525, 725, 1339),
    7669: (7690, 6964, 8303, 525, 726, 1339),
}

# FIX 1 above; SPAN unification expected (tens grammar, see docstring);
# no other assemble fix unless BOX-ORDER/DESLASH prints (documented in audit).

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert (off is None or entry - off == tk) and tk + iwoff == iw, (n, "offset arithmetic")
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
    assert note[s:e].rstrip() == HISTORY_474 + " و" or note[s:e].rstrip() == HISTORY_474, (n, "draft history is not canonical HISTORY_474")
    # Rebuild the break span from BREAKS_474.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_474.json canonical text")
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
    assert sorted(_nums) == list(range(456, 584)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 584)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_474 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 128, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "269" in _seg and "273" in _seg, (n, "deferred clause missing", _seg)
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله" or prev == "النبي محمد", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        # 7662/7664: implicit isnad talmid documented in القائمتان, no box
        assert rec["chain"][rec["hi"] + 1] in _ta or n in (7662, 7664), (n, "chain next not in talamid")
    _first, _last = rec["chain"][0], rec["chain"][-1]
    assert _first in _sh or _first == "رسول الله" or _first == "النبي محمد" or _first == rec["name"], (n, "chain first not in shuyukh")
    assert _last in _ta or _last == rec["name"] or _last == "رسول الله" or _last == "النبي محمد" or n in (7662, 7664), (n, "chain last not in talamid")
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
assert len(spans) == 1, f"HISTORY_474 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_474 + " و" or list(spans)[0].rstrip() == HISTORY_474, "history span is not canonical"
print("HISTORY_474 identical in all 16 (HISTORY_473 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7654, 7657, 7658, 7659, 7660, 7661, 7663, 7665, 7667}
JARH_FORMULATED = {7668}  # Ibn Hibban alone
JARH_UNKNOWN = {7655, 7656, 7662, 7664, 7666, 7669}
HADITH_TEXT = {7655, 7657, 7658, 7664, 7665, 7667, 7668, 7669}
HADITH_TOPIC = {7654, 7662, 7666}
HADITH_NONE = set(range(7654, 7670)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7654, 7659, 7660}
DEATH_TEXTUAL = {7665}
DEATH_UNKNOWN = set(range(7654, 7670)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 9/1/6)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 8/3/5)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 3/1/12)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 82/182, boxes 45/52, dropped 37/130)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (9, 1, 6), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (8, 3, 5), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (3, 1, 12), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (82, 182, 45, 52), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch474.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch474_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE474 OK")

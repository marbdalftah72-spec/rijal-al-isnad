#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble453.py — assembles data/batch453.json + data/full_lists_archive/batch453_full.json
from the four part drafts (A: 7318-7321, B: 7322-7325, C: 7326-7329, D: 7330-7333).

Composition (tmp/453/survey453.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7228-7246 (19 named entries)
= 16 new (7318-7333) + 2 covered (7235 هارون بن عبد الله بن مروان الحمال
<-1522; 7242 هارون بن معروف <-1433) + 1 deferred by name #255 (7240 هارون
بن مسلم بن هرمز العجلي صاحب الحناء).
Offsets from live heads: TK = entry-715 for entries 7228-7240, then -716
from entry 7241 (deferred 7240); IW = TK+1286 to TK 6516, then +1287 from
TK 6517 (break #527); Shamela 494 (7228-7234), 495 (7235-7246).
One new break in 453: #527 (IW 7803, وهم هارون بن سليمان — target هارون
بن إسحاق الهمداني 1525, covered in 452). Live IW heads 7799-7817
consecutive TK 6513-6530 apart from that break page, no NONE/BLOCKED.
Boundary 454 settled in survey453.md (survey454.md already written): 16
entries 7247-7262 = 16 new 7334-7349 + 0 covered + 0 deferred by name
(first estimate; coverage of 7248-7262 checked in survey 454).
Deferrals after 453: 253 active, next #256 (252 after 452 + #255 here).

Numbering: HISTORY_453 = HISTORY_452 + 2 sentences (break #527; deferred
7240; stored file tmp/453/HISTORY_453.txt asserted byte-identical to the
constructed text). Break clauses rebuilt from tmp/453/BREAKS_453.json
directly (FIX 2b, 441 precedent); the file extends BREAKS_452.json with
exactly #527 (72 items, keys 456-527). «لم يكتب بعد» survives only in
#476/#480/#520 (correct, carried verbatim); #526's target is new in this
batch (7331), #527's target is covered (1525), so neither carries
«لم يكتب بعد».
dist_phrase is imported from tmp/453/D/numbering453.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 824
entries before entry 7246). D's numbering453.py asserts the CORRECTED #525
clause («في الجزء ج»); the assembler rebuilds break clauses from the JSON
directly, so the corrected text reaches all 16 notes.

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/453/boxdeath_check453.py, mains-only universe): 2 mismatches, both
pure «ت»-prefix formatting (7327 النسائي «ت 303 هـ» vs governing 61 «303 هـ»;
7329 أبو حاتم الرازي «ت 277 هـ» vs governing 63 «277 هـ»); 0 ambiguous;
34 no-record hits, ALL verified correct by direct reads (18 by subsequence
match to a governing record with the same death; 16 famous non-Taqrib
figures — critics/authors — confirmed by direct record reads and by the
overwhelming-majority box forms documented in the part notes, incl. عمرو
بن مرة «116 هـ» 70 vs «118 هـ» 34). 452 precedent, no value difference.

FIX 13 (assembler): ONE data addition, decided by the coordinator before
assembly (assembly_notes_coord.md §2.4): 7328's kunya question — the isnad
of his hadith in al-Mizzi says «هارون أبو مسلم», but neither the Taqrib
entry nor the TK head gives him a kunya (field «غير مذكورة»). A new alert
«كنيته» is inserted before the generic last alert with the sentence
«وفي إسناد حديثه عند المزي هارون أبو مسلم ولم تذكر له كنية في مدخل
التقريب ولا في رأس الترجمة» — written in the book's plain alert style
(no em dash, no guillemets: U+2014 is tofu in visible fields, and the
part drafts carry no «» anywhere). 7328 now has 6 alerts, the 6th still
the generic «وفيات الصناديق».
FIX 8 (assembler): parts B/C/D omitted the deferred clause from their
numbering notes (only part A wrote it — the coordinator's "present in every
note" was verified on part A only); the assembler inserts DEFERRED_CLAUSE
after the covered clause in all 12 notes, in part A's exact position.
FIX 10 (assembler): NOT needed this batch — HISTORY_453.txt is HISTORY_452
+ 2 sentences; the assembler asserts the stored file equals the
constructed text.

Coordinator notes (for the audit, NOT assembly blockers — verify453 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson). SETTLED AT ASSEMBLY, to be confirmed at audit:
  bare «ذكره ابن حبان في كتاب الثقات» with no other critic is FORMULATED —
  so 7319, 7323, 7326 are FORMULATED. 7324's jarh stays «غير مذكور».
  Expected audit tallies (from full field reads): jarh 12 literal / 3
  formulated / 1 not mentioned; hadith 3 with text (7321, 7322, 7328) /
  2 by topic (7323, 7329) / 11 without; deaths 5 numeric (7320: 253,
  7322: قبل 220, 7325: 142, 7331: 248, 7332: 253) / 0 textual / 11 not
  mentioned.
- Numbering notes carry 72 breaks (#456-#527); history is the canonical
  HISTORY_453 in all 16. Covered clause present in every note (7235
  <-1522, 7242 <-1433); deferred clause present in every note (7240
  #255); «مغطى» occurs in the covered clause and inside break #527's
  clause (target 1525).
- 7320's city «مصر» kept (Taqrib «نزيل مصر»); 7328's kunya «غير مذكورة»
  kept + FIX 13 alert; «الحسن بن قيس الرازيون» already singular
  «الحسن بن قيس الرازي» in part D's draft (verified: 0 occurrences of
  «الرازيون» in all four drafts); 7330 المروزي/الرازي documented; 7324
  kunya follows the body (أبو موسى) with the Taqrib split (أبو محمد) in
  its own alert; 7329 «وزير المهدي» is the father's, in its own alert.
- Survey corrections (coordinator-verified from live bodies): 7320
  talamid 30 not «نحو 29»; 7325 talamid 23 not 24; 7322 talamid 3 not 4;
  7332 talamid 39 not «نحو 40»; 7333 shuyukh 28 / talamid 29 (not 29/31).
- Tail form: the survey-literal tail («والأجسام حية من مسح 453 ونص التقريب
  حي من الشاملة 494 و495») in all 16 notes (Shamela page varies 494 /
  494 و495 / 495 by narrator).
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
    with open(os.path.join(ROOT, "tmp", "453", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "453", p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
    # FIX 9 — none this batch: all four parts wrote full_lists.json as DICTS
    # (verified by the coordinator before assembly — batch 445 FIX 9). A bare
    # string item here is a hard failure, not something to normalize.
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
assert [r["n"] for r in records] == list(range(7318, 7334)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7318, 7334)}, set(full_lists)

# Canonical HISTORY_452 = HISTORY_451 + the 7781 + 7789 + 7795 sentences.
# Reconstructed as HISTORY_445 + corrected 7675 sentence (1281) +
# the 7688 sentence + the 7694 sentence + the 7163 sentence + the three
# new 452 sentences — identical to HISTORY_451 + 3 sentences by
# construction; the stored file is asserted equal.
HISTORY_445 = open(os.path.join(ROOT, "tmp", "445", "HISTORY_445.txt"), encoding="utf-8").read().strip()
HISTORY_448_STORED = open(os.path.join(ROOT, "tmp", "448", "HISTORY_448.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7087 = ("ثم المدخل 7087 نافع مولى عامر بن سعد بلا ترجمة مرقمة في تهذيب الكمال "
                     "فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 714 من المدخل 7088")
NEW_SENTENCE_7654 = ("ثم جسم إسلام ويب 7654 إحالة نافع ويقال رافع أبو غالب بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6375")
NEW_SENTENCE_7675 = ("ثم جسم إسلام ويب 7675 إحالة نصر بن حزن ويقال عبدة بن حزن بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1281 من الترجمة 6395")
NEW_SENTENCE_7688 = ("ثم جسم إسلام ويب 7688 وهم نصر بن علي الكوفي بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1282 من الترجمة 6407")
NEW_SENTENCE_7694 = ("ثم جسم إسلام ويب 7694 إحالة نصر المجدر هو ابن زيد بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1283 من الترجمة 6412")
NEW_SENTENCE_7675_STORED_WRONG = ("ثم جسم إسلام ويب 7675 إحالة نصر بن حزن ويقال عبدة بن حزن بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6395")
HISTORY_448 = HISTORY_445 + " " + NEW_SENTENCE_7675 + " " + NEW_SENTENCE_7688 + " " + NEW_SENTENCE_7694
assert HISTORY_448_STORED == HISTORY_448, "HISTORY_448 file must equal HISTORY_445 + corrected 7675 + 7688 + 7694 sentences"
assert NEW_SENTENCE_7675_STORED_WRONG not in HISTORY_448_STORED, "uncorrected 1280 sentence in HISTORY_448 file"
print("HISTORY_448 stored == canonical (HISTORY_445 + corrected 7675 + 7688 + 7694)")
NEW_SENTENCE_7163 = ("ثم في الدفعة 449 المدخل 7163 النعمان بن عمرو بن مقرن بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 715 من المدخل 7164")
HISTORY_449 = HISTORY_448 + " " + NEW_SENTENCE_7163
HISTORY_449_STORED = open(os.path.join(ROOT, "tmp", "449", "HISTORY_449.txt"), encoding="utf-8").read().strip()
assert HISTORY_449_STORED == HISTORY_449, "HISTORY_449 file must equal HISTORY_448 + the 7163 sentence"
print("HISTORY_449 stored == canonical (HISTORY_448 + the 7163 sentence)")
HISTORY_450 = HISTORY_449
HISTORY_451 = HISTORY_450
NEW_SENTENCE_7781 = ("ثم جسم إسلام ويب 7781 إحالة نوح غير منسوب عن أبي إسحاق بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1284 من الترجمة 6498")
NEW_SENTENCE_7789 = ("ثم جسم إسلام ويب 7789 وهم نيار عن عروة عن عائشة بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1285 من الترجمة 6505")
NEW_SENTENCE_7795 = ("ثم جسم إسلام ويب 7795 إحالة هارون بن حيان هو هارون بن موسى بن حيان بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1286 من الترجمة 6510")
HISTORY_452 = HISTORY_451 + " " + NEW_SENTENCE_7781 + " " + NEW_SENTENCE_7789 + " " + NEW_SENTENCE_7795
HISTORY_452_STORED = open(os.path.join(ROOT, "tmp", "452", "HISTORY_452.txt"), encoding="utf-8").read().strip()
assert HISTORY_452_STORED == HISTORY_452, "HISTORY_452 file must equal HISTORY_451 + the 7781 + 7789 + 7795 sentences"
print("HISTORY_452 stored == HISTORY_451 + 3 new break sentences")
NEW_SENTENCE_7803 = ("ثم جسم إسلام ويب 7803 وهم هارون بن سليمان بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1287 من الترجمة 6517")
NEW_SENTENCE_7240 = ("ثم في الدفعة 453 المدخل 7240 هارون بن مسلم بن هرمز العجلي صاحب الحناء تمييز بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 716 من المدخل 7241")
HISTORY_453 = HISTORY_452 + " " + NEW_SENTENCE_7803 + " " + NEW_SENTENCE_7240
HISTORY_453_STORED = open(os.path.join(ROOT, "tmp", "453", "HISTORY_453.txt"), encoding="utf-8").read().strip()
assert HISTORY_453_STORED == HISTORY_453, "HISTORY_453 file must equal HISTORY_452 + the 7803 + 7240 sentences"
print("HISTORY_453 stored == HISTORY_452 + 2 new sentences")

# FIX 13 — 7328's kunya alert (coordinator decision, assembly_notes_coord.md
# §2.4): the isnad of his hadith in al-Mizzi says «هارون أبو مسلم», but
# neither the Taqrib entry nor the TK head gives him a kunya (field
# «غير مذكورة»). Insert a new alert «كنيته» before the generic last alert
# with the plain-style sentence (no em dash, no guillemets — U+2014 is tofu
# in visible fields). 7328 goes from 5 alerts to 6; the 6th stays generic.
for rec in records:
    if rec["n"] == 7328:
        assert rec["kunya"] == "غير مذكورة", rec["kunya"]
        assert len(rec["alerts"]) == 5, [a["name"] for a in rec["alerts"]]
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق"
        rec["alerts"].insert(-1, {"name": "كنيته",
            "note": "وفي إسناد حديثه عند المزي هارون أبو مسلم ولم تذكر له كنية في مدخل التقريب ولا في رأس الترجمة"})
        print("FIX13 7328: kunya alert inserted (5 -> 6 alerts, generic still last)")
# No record in 453 has النبي محمد / رسول الله as a shaykh (verified by the
# coordinator before assembly) — the 452 FIX 12 precedent does not apply.
for rec in records:
    assert "النبي محمد" not in [x["name"] for x in rec["shuyukh"]], (rec["n"], rec["shuyukh"])
    assert "رسول الله" not in [x["name"] for x in rec["shuyukh"]], (rec["n"], rec["shuyukh"])
# FIX 2b — canonical fracture clauses from BREAKS_453.json directly
# (no target-text updates this batch: #522 target is new in 447
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num453D', os.path.join(ROOT, "tmp", "453", "D", "numbering453.py"))
num453D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num453D)
dist_phrase = num453D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "453", "BREAKS_453.json"), encoding="utf-8"))
_BREAKS_452 = json.load(open(os.path.join(ROOT, "tmp", "452", "BREAKS_452.json"), encoding="utf-8"))
assert len(_BREAKS) == 72 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 527
assert {k: v for k, v in _BREAKS.items() if int(k) <= 526} == _BREAKS_452, "BREAKS_453 must extend BREAKS_452 with exactly #527"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #524's target
# is new in 451 (7297) and #525's target is new in 452 (7311); #526's
# target is new in this batch (7331) and #527's target is covered (1525),
# so none of the four carries «لم يكتب بعد».
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
_CLAUSE_RE_520 = re.compile(
    r'^والكسر 520 صفحة إسلام ويب 7654 (.*) يقع بعد مئة وسبعة مداخل '
    r'بين المدخلين 7088 و7089$')
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    if num == 520:
        m = _CLAUSE_RE_520.match(_BREAKS[key])
        assert m, 'unparsable fracture 520'
        FRACTURES.append((520, 7654, m.group(1), 7088, 7089))
        continue
    m = _CLAUSE_RE.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 72 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 527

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

# FIX 4 — NONE this batch (see header docstring: 2 mismatches, both pure
# «ت»-prefix formatting; 0 ambiguous; 34 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 2 mismatches, pure «ت»-prefix; 0 ambiguous; 34 no-record hits all verified correct by direct reads)")

# FIX 5 — none this batch: no record has 7 alerts (max 6: 7318/7321/7325/
# 7328 (after FIX 13)/7330/7331/7333; the per-record loop below asserts <= 6
# and that a 6th alert is the generic «وفيات الصناديق»). No merge is performed.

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
# visible-field scan's BAD set (443 FIX 7 precedent). All 16 notes already
# use the no-slash tail («الشاملة 491 و492»); the deslash pass is a guard.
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

# FIX 8 — covered clause present for BOTH covered entries (7235 <-1522,
# 7242 <-1433) in every numbering note; deferred clause present for the
# ONE deferred entry (7240 #255) in every numbering note.
COVERED_CLAUSE = ("المداخل المغطاة في الدفعة 7235 هارون بن عبد الله بن مروان الحمال "
                  "مغطى بالراوي 1522 و7242 هارون بن معروف مغطى بالراوي 1433")
DEFERRED_CLAUSE = ("والمؤجل بالاسم في الدفعة 7240 هارون بن مسلم بن هرمز العجلي "
                   "صاحب الحناء المؤجل 255")
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    if DEFERRED_CLAUSE not in _num["note"]:
        # FIX 8 — parts B/C/D omitted the deferred clause (only part A
        # wrote it); insert it after the covered clause, in part A's
        # position (covered + " و" + deferred + " و" + new-narrator sentence).
        _old = COVERED_CLAUSE + " و"
        assert _num["note"].count(_old) == 1, (rec["n"], "covered clause + separator not found once")
        _num["note"] = _num["note"].replace(_old, _old + DEFERRED_CLAUSE + " و", 1)
        print(f"FIX8 {rec['n']}: deferred clause inserted after covered clause")
    assert DEFERRED_CLAUSE in _num["note"], (rec["n"], "deferred clause missing")
print("FIX8: covered clause present (7235 <-1522, 7242 <-1433) and deferred clause present (7240 #255) in every note")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7318: (7228, 6513, 7799, 494, 715, 1286), 7319: (7229, 6514, 7800, 494, 715, 1286),
    7320: (7230, 6515, 7801, 494, 715, 1286), 7321: (7231, 6516, 7802, 494, 715, 1286),
    7322: (7232, 6517, 7804, 494, 715, 1287), 7323: (7233, 6518, 7805, 494, 715, 1287),
    7324: (7234, 6519, 7806, 494, 715, 1287), 7325: (7236, 6521, 7808, 495, 715, 1287),
    7326: (7237, 6522, 7809, 495, 715, 1287), 7327: (7238, 6523, 7810, 495, 715, 1287),
    7328: (7239, 6524, 7811, 495, 715, 1287), 7329: (7241, 6525, 7812, 495, 716, 1287),
    7330: (7243, 6527, 7814, 495, 716, 1287), 7331: (7244, 6528, 7815, 495, 716, 1287),
    7332: (7245, 6529, 7816, 495, 716, 1287), 7333: (7246, 6530, 7817, 495, 716, 1287),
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
    # History: the draft history span must be the canonical HISTORY_453.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_453 + " و" or note[s:e].rstrip() == HISTORY_453, (n, "draft history is not canonical HISTORY_453")
    # FIX 2b — rebuild the break span from BREAKS_453.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_453.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 528)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 528)), (n, "breaks not sorted after FIX 2c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم جسم إسلام ويب 7624 وهم ميمون أبو سهل صاحب السقط بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1277 من الترجمة 6348" in note, (n, "no #517 history sentence")
    assert NEW_SENTENCE_7087 in note, (n, "no 7087 history sentence")
    assert NEW_SENTENCE_7654 in note, (n, "no #520 history sentence")
    assert NEW_SENTENCE_7675 in note, (n, "no #521 history sentence (corrected 1281)")
    assert NEW_SENTENCE_7688 in note, (n, "no #522 history sentence")
    assert NEW_SENTENCE_7694 in note, (n, "no #523 history sentence")
    assert NEW_SENTENCE_7163 in note, (n, "no 7163 history sentence")
    assert NEW_SENTENCE_7781 in note, (n, "no #524 history sentence")
    assert NEW_SENTENCE_7789 in note, (n, "no #525 history sentence")
    assert NEW_SENTENCE_7795 in note, (n, "no #526 history sentence")
    assert NEW_SENTENCE_7803 in note, (n, "no #527 history sentence")
    assert NEW_SENTENCE_7240 in note, (n, "no 7240 deferred history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 72, (n, note.count("الكسر"))
    # covered clause present for BOTH covered entries (7235 <-1522,
    # 7242 <-1433); deferred clause present for the ONE deferred entry
    # (7240 #255).
    assert COVERED_CLAUSE in note, (n, "covered clause missing")
    assert DEFERRED_CLAUSE in note, (n, "deferred clause missing")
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

# HISTORY_453 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_453 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_453 + " و" or list(spans)[0].rstrip() == HISTORY_453, "history span is not canonical"
print("HISTORY_453 identical in all 16 (HISTORY_452 + 2 sentences)")

out = os.path.join(ROOT, "data", "batch453.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch453_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE453 OK")

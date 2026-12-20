#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble452.py — assembles data/batch452.json + data/full_lists_archive/batch452_full.json
from the four part drafts (A: 7302-7305, B: 7306-7309, C: 7310-7313, D: 7314-7317).

Composition (tmp/452/survey452.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7210-7227 (18 named entries)
= 16 new (7302-7317) + 2 covered (7221 هارون بن إسحاق بن محمد الهمداني
<-1525; 7225 هارون بن رئاب <-773) + 0 deferred by name.
Offsets from live heads: TK = entry-715 throughout; IW = TK+1283 to TK 6497,
then +1284 from TK 6498 (break #524), +1285 from TK 6505 (break #525),
+1286 from TK 6510 (break #526); Shamela 493 (7210-7219), 494 (7220-7227).
Three new breaks in 452: #524 (IW 7781, إحالة نوح غير منسوب عن أبي إسحاق),
#525 (IW 7789, وهم نيار عن عروة عن عائشة), #526 (IW 7795, إحالة هارون بن
حيان هو هارون بن موسى بن حيان). Live IW heads 7778-7798 consecutive TK
6495-6512 apart from those three break pages, no NONE/BLOCKED.
Boundary 453 settled in survey452.md (survey453.md already written): 19
entries 7228-7246 = 16 new 7318-7333 + 2 covered (7235 <-1522, 7242 <-1433)
+ 1 deferred #255 (7240 هارون بن مسلم بن هرمز العجلي); 1 new break #527.
Deferrals after 452: 252 active, next #255 (252 after 451, no change).

Numbering: HISTORY_452 = HISTORY_451 + 3 sentences (breaks #524-#526;
stored file tmp/452/HISTORY_452.txt asserted byte-identical to the
constructed text). Break clauses rebuilt from tmp/452/BREAKS_452.json
directly (FIX 2b, 441 precedent); the file extends BREAKS_451.json with
exactly #524/#525/#526 (71 items, keys 456-526). «لم يكتب بعد» survives
only in #476/#480/#520 (correct, carried verbatim); #524's target is new
in 451 (7297), #525's target is new in this batch (7311), #526's target
is a future entry (clause says «يأتي», not «لم يكتب بعد»).
dist_phrase is imported from tmp/452/D/numbering452.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 787
entries before entry 7227). D's numbering452.py asserts the CORRECTED #525
clause («في الجزء ج»); the assembler rebuilds break clauses from the JSON
directly, so the corrected text reaches all 16 notes.

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/452/boxdeath_check452.py, mains-only universe): 0 mismatches;
0 ambiguous; 35 no-governing-record hits, ALL verified correct by direct
reads (25 by subsequence match to a governing record with the same death;
10 by direct record reads: أبو حنيفة = 44 «150»؛ نوح بن ميمون المضروب =
7303 itself «218»؛ أبو عصمة نوح بن أبي مريم = 7302 itself «173»؛ محمد بن
مسلم بن وارة = 1635 «ت 270»؛ أبو إسحاق الهمداني = 75 السبيعي «129»؛
أبو عاصم الضحاك بن مخلد = 1239 «ت 212»؛ إبراهيم بن يعقوب الجوزجاني =
1843 «259»؛ أبو موسى محمد بن المثنى = 103 «252»؛ سعيد بن المغيرة الصياد
= 3574 «في حدود 220» (not 3575 الموصلي)؛ سلمان أبو حازم الأشجعي = 683
«مات قريبا من سنة 100»). 451 precedent, no value difference.

FIX 12 (assembler): ONE data correction, decided by the coordinator before
assembly and verified by direct read:
  7311's chain: remove «النبي محمد» as shaykh — body IW 7788 has NO
  «روى عن النبي» line (its isnad is «عروة عن نيار» about Abu Bakr's bet,
  not a Prophetic narration; the 7309 precedent does not apply — 7309's
  body says «روى عن النبي وحده»). Correct: shuyukh=[], chain=[نيار بن
  مكرم, عروة بن الزبير], hi=0, chain_title «سلسلة روايته إلى عروة بن
  الزبير», and alert[1] rewritten to the no-shaykh form (precedents
  7306/6320). 7310 keeps النبي (isnad «عن أبيه عن النبي»); 7307 keeps it
  (body «روى عن النبي مرسلًا»); 7309 keeps it (body «روى عن النبي وحده»).
  7317's «وهو من أقرانه» after سليمان الأعمش is NOT touched — it is
  verbatim from al-Mizzi's own body (IW 7798: «وسليمان الأعمش - وهو من
  أقرانه -» in the «روى عن» list).
FIX 10 (assembler): NOT needed this batch — HISTORY_452.txt is HISTORY_451
+ 3 sentences; the assembler asserts the stored file equals the
constructed text.

Coordinator notes (for the audit, NOT assembly blockers — verify452 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
  SETTLED AT ASSEMBLY, to be confirmed at audit by reading the fields:
  bare «ذكره ابن حبان في كتاب الثقات» with no other critic is FORMULATED
  (447/448/449/450/451 precedents) — so 7306 (counted LITERAL by part B)
  is FORMULATED. 7305's jarh stays «غير مذكور» (its two descriptions are
  from non-critics, documented in its own alert). Expected audit tallies
  (from full field reads, parts corrected): jarh 11 literal / 1 formulated
  / 4 not mentioned; hadith 3 with text / 5 by topic / 8 without; deaths
  5 numeric / 3 textual / 8 not mentioned.
- Numbering notes carry 71 breaks (#456-#526); history is the canonical
  HISTORY_452 in all 16. Covered clause present in every note (7221
  <-1525, 7225 <-773); NO deferred clause (0 deferred by name); «مغطى»
  occurs in the covered clause and inside break #523's clause.
- 7308's death 74 kept with «وفيما قاله نظر» in alert[4]; 7309's death
  conflict (يزيد vs معاوية) documented with «قال غيره» in alert[4];
  7314/7315 kunya split (TK أبو عمران/أبو أحمد vs Taqrib أبو محمد)
  documented in alerts; 7316's death «مات بعد سنة 250 هـ» justified in
  alert[4] («إذ الرجل من العاشرة», 447 precedent); 7311's #525 question
  («which Abd Allah ibn Yazid?») left OPEN in alert[3] (body says
  «عبد الله بن يزيد أو زيد» with doubt); 7317's ميمون أبو عبد الله
  unidentified among 7166/7167/7168, recorded bare, dropped by trim.
- Survey corrections (coordinator-verified from live bodies): 7302 shuyukh
  30 / talamid 25 (survey said ~13); 7303 talamid 10 not 11; 7304 talamid
  10 not 11; 7312 talamid 15 not 17; 7313 talamid 18 not 19; 7315 talamid
  12 not 13.
- Tail form: the survey-literal tail («والأجسام حية من مسح 452 ونص التقريب
  حي من الشاملة 493 و494») in all 16 notes (Shamela page varies 493 /
  493 و494 / 494 by narrator).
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
    with open(os.path.join(ROOT, "tmp", "452", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "452", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7302, 7318)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7302, 7318)}, set(full_lists)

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

# FIX 12 — 7311's chain: remove «النبي محمد» as shaykh (coordinator
# decision, verified by direct read: body IW 7788 has NO «روى عن النبي»
# line — its isnad is «عروة عن نيار» about Abu Bakr's bet, not a Prophetic
# narration; the 7309 precedent does not apply). Correct: shuyukh=[], a
# 2-node chain [نيار بن مكرم, عروة بن الزبير] with hi=0, chain_title
# «سلسلة روايته إلى عروة بن الزبير», and alert[1] rewritten to the
# no-shaykh form (precedents 7306/6320). Applied to `records` before the
# per-record loop. 7310/7307/7309 keep النبي (bodies support it).
for rec in records:
    if rec["n"] == 7311:
        assert [x["name"] for x in rec["shuyukh"]] == ["النبي محمد"], rec["shuyukh"]
        assert rec["chain"] == ["النبي محمد", "نيار بن مكرم", "عروة بن الزبير"], rec["chain"]
        assert rec["hi"] == 1
        rec["shuyukh"] = []
        rec["chain"] = ["نيار بن مكرم", "عروة بن الزبير"]
        rec["hi"] = 0
        rec["chain_title"] = "سلسلة روايته إلى عروة بن الزبير"
        q = [a for a in rec["alerts"] if a["name"] == "القائمتان"][0]
        assert "فأدرجنا الشيخ النبي محمد" in q["note"], q["note"]
        q["note"] = ("جسم إسلام ويب 7788 بلا قائمة شيوخ وتلميذان عروة بن الزبير "
                     "وعبد الله بن نيار بن مكرم فأدرجنا التلميذين وحدهما بلا قطع "
                     "والكامل في الأرشيف قبل القطع")
        print("FIX12 7311: النبي removed as shaykh; chain now 2-node hi=0 [نيار, عروة]; القائمتان rewritten")
        # The full shaykh list is al-Mizzi's «روى عن» section — the body has
        # none, so النبي محمد leaves shuyukh_full too (else the assembler
        # would count him as a trim-dropped name). 7306 precedent: empty
        # full shuyukh list for a body with no shaykh section.
        assert [x["name"] for x in full_lists["7311"]["shuyukh"]] == ["النبي محمد"], full_lists["7311"]["shuyukh"]
        full_lists["7311"]["shuyukh"] = []
        print("FIX12 7311: النبي removed from shuyukh_full (body has no «روى عن» section)")
# After the fix, النبي محمد remains a shaykh only in 7307, 7309, 7310
# (bodies verified by the coordinator).
for rec in records:
    if "النبي محمد" in [x["name"] for x in rec["shuyukh"]]:
        assert rec["n"] in (7307, 7309, 7310), (rec["n"], rec["shuyukh"])

# FIX 2b — canonical fracture clauses from BREAKS_452.json directly
# (no target-text updates this batch: #522 target is new in 447
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num452D', os.path.join(ROOT, "tmp", "452", "D", "numbering452.py"))
num452D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num452D)
dist_phrase = num452D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "452", "BREAKS_452.json"), encoding="utf-8"))
_BREAKS_451 = json.load(open(os.path.join(ROOT, "tmp", "451", "BREAKS_451.json"), encoding="utf-8"))
assert len(_BREAKS) == 71 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 526
assert {k: v for k, v in _BREAKS.items() if int(k) <= 523} == _BREAKS_451, "BREAKS_452 must extend BREAKS_451 with exactly #524-#526"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #524's target
# is new in 451 (7297) and #525's target is new in this batch (7311), so
# neither carries «لم يكتب بعد»; #526's target is a future entry whose
# clause says «يأتي», not «لم يكتب بعد».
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
assert len(FRACTURES) == 71 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 526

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

# FIX 4 — NONE this batch (see header docstring: 9 mismatches all pure
# «ت»-prefix formatting; 0 ambiguous; 12 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 0 mismatches; 0 ambiguous; 35 no-record hits all verified correct by direct reads)")

# FIX 5 — none this batch: no record has 7 alerts (max 6: 7304/7305/7307/7308/
# 7309/7310/7311/7314/7315/7316/7317; the per-record loop below asserts <= 6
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

# FIX 8 — covered clause present for BOTH covered entries (7221 <-1525,
# 7225 <-773) in every numbering note; NO deferred clause this batch
# (0 deferred by name in 452).
COVERED_CLAUSE = ("المداخل المغطاة في الدفعة 7221 هارون بن إسحاق بن محمد الهمداني "
                  "مغطى بالراوي 1525 و7225 هارون بن رئاب مغطى بالراوي 773")
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    assert "مؤجل" not in _num["note"], (rec["n"], "deferred clause present")
print("FIX8: covered clause present (7221 <-1525, 7225 <-773) and no deferred clause in any note")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7302: (7210, 6495, 7778, 493, 715, 1283), 7303: (7211, 6496, 7779, 493, 715, 1283),
    7304: (7212, 6497, 7780, 493, 715, 1283), 7305: (7213, 6498, 7782, 493, 715, 1284),
    7306: (7214, 6499, 7783, 493, 715, 1284), 7307: (7215, 6500, 7784, 493, 715, 1284),
    7308: (7216, 6501, 7785, 493, 715, 1284), 7309: (7217, 6502, 7786, 493, 715, 1284),
    7310: (7218, 6503, 7787, 493, 715, 1284), 7311: (7219, 6504, 7788, 493, 715, 1284),
    7312: (7220, 6505, 7790, 494, 715, 1285), 7313: (7222, 6507, 7792, 494, 715, 1285),
    7314: (7223, 6508, 7793, 494, 715, 1285), 7315: (7224, 6509, 7794, 494, 715, 1285),
    7316: (7226, 6511, 7797, 494, 715, 1286), 7317: (7227, 6512, 7798, 494, 715, 1286),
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
    # FIX 12 — applied above: 7311's chain is now 2-node hi=0 with no
    # shaykh (the Prophet removed; body has no «روى عن النبي» line).
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_452.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_452 + " و" or note[s:e].rstrip() == HISTORY_452, (n, "draft history is not canonical HISTORY_452")
    # FIX 2b — rebuild the break span from BREAKS_452.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_452.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 527)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 527)), (n, "breaks not sorted after FIX 2c")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 71, (n, note.count("الكسر"))
    # covered clause present for BOTH covered entries (7221 <-1525,
    # 7225 <-773); no deferred clause this batch (0 deferred by name).
    assert COVERED_CLAUSE in note, (n, "covered clause missing")
    assert "مؤجل" not in note, (n, "deferred clause present")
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

# HISTORY_452 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_452 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_452 + " و" or list(spans)[0].rstrip() == HISTORY_452, "history span is not canonical"
print("HISTORY_452 identical in all 16 (HISTORY_451 + 3 sentences)")

out = os.path.join(ROOT, "data", "batch452.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch452_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE452 OK")

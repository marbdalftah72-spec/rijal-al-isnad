#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble447.py — assembles data/batch447.json + data/full_lists_archive/batch447_full.json
from the four part drafts (A: 7222-7225, B: 7226-7229, C: 7230-7233, D: 7234-7237).

Composition (tmp/447/survey447.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7114-7132 (19 named entries)
= 16 new (7222-7237) + 3 covered (7119 نصر بن علي بن صهبان الكبير <-1528,
batch95 record 1528 + audit95 line 126, read directly by the surveyor; 7120
نصر بن علي بن نصر الصغير <-181, batch12 record 181 + audit95 line 126;
7122 نصر بن عمران أبو جمرة <-760, batch47 record 760 + audit47 line 79)
+ 0 deferred by name + 2 new breaks (#522, IW 7688 وهم نصر بن علي الكوفي ->
نصر بن عبد الرحمن الوشاء <-7223, between TK 6406 and 6407; #523, IW 7694
إحالة نصر المجدر هو ابن زيد -> نصر بن زيد المجدر <-7219 in 446, between TK
6411 and 6412; both enter 447's notes first). Offsets from live heads: TK =
entry-714 throughout; IW = TK+1281 to TK 6406, +1282 from TK 6407 (#522),
+1283 from TK 6412 (#523); Shamela 486 (7114-7118), 487 (7119-7132).
Boundary 448 settled in survey447.md: 16 entries 7133-7148 = 16 new 7238-7253
+ 0 covered + 0 deferred (coverage 7133-7148 to be checked in survey 448);
no new break in IW 7702-7716; 7142 «يحتمل أن يكون هو الذي قبله» has an
independent numbered tarjama (IW 7711 TK 6428) so it is numbered.
Deferrals after 447: 251 active, next #254 (251 after 445 + 0 in 446 + 0 in 447).

Numbering: HISTORY_447 = HISTORY_446 (canonical, with the 7675 sentence
corrected to 1281) + exactly two new sentences (7688/#522, 7694/#523) — the
stored file tmp/447/HISTORY_447.txt is already correct (unlike HISTORY_446,
whose stored file carried the 1280 typo); the assembler asserts the file
equals the canonical reconstruction and that every part embedded it verbatim.
Break clauses rebuilt from tmp/447/BREAKS_447.json directly (FIX 2b, 441
precedent); #522's stored clause uses «مدخلا» (139 = «مئة وتسعة وثلاثين
مدخلا») and #523's uses «مدخلا» (144) so both match the general clause
regex — unlike #520, which needs its own regex for the plural «مداخل».
NO target-text updates this batch: #522's target is new in this batch
(7223); #523's target is covered <-7219; #476/#480/#520 still carry
«لم يكتب بعد» (correct, carried verbatim).
dist_phrase is imported from tmp/447/D/numbering447.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 702
entries before entry 7132).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/447/boxdeath_check447.py, mains-only universe): 19 apparent
mismatches — ALL pure «ت»-prefix formatting with identical values (7230
سفيان بن عيينة «ت 198 هـ» vs governing 51 «198 هـ»; 7230 عبد الصمد بن عبد
الوارث «ت 207 هـ» vs 201 «207 هـ»; 7230/7233 يزيد بن هارون «ت 206 هـ» vs 79
«206 هـ»; 7231 حبيب بن أبي ثابت «ت 119 هـ» vs 227 «119 هـ»; 7231 سماك بن
حرب «ت 123 هـ» vs 230 «123 هـ»; 7231 شعبة بن الحجاج «ت 160 هـ» vs 46 «160
هـ»; 7231 أبو إسحاق السبيعي «ت 129 هـ» vs 75 «129 هـ»; 7231 إسرائيل بن يونس
«ت 160 هـ» vs 160 «160 هـ»; 7231 أبو نعيم الفضل بن دكين «ت 218 هـ» vs 80
«218 هـ»; 7231 أبو بكر بن عياش «ت 193 هـ» vs 205 «193 هـ»; 7233 محمد بن بشر
العبدي «ت 203 هـ» vs 173 «203 هـ»; 7233 يعلى بن عبيد الطنافسي «ت 209 هـ» vs
176 «209 هـ»; 7233 النسائي «ت 303 هـ» vs 61 «303 هـ»; 7233 أبو حاتم الرازي
«ت 277 هـ» vs 63 «277 هـ»; 7233 أبو زرعة الرازي «ت 264 هـ» vs 64 «264 هـ»;
7234 أبو ذر الغفاري «ت 32 هـ» vs 269 «32 هـ»; 7236 قتادة بن دعامة «ت 117
هـ» vs 8 «117 هـ») — 440/446 precedent, no value difference; 0 ambiguous;
and 36 no-governing-record hits, ALL verified correct by the coordinator's
direct reads in the main batch files (7226 جبير بن نفير governing 536
«ت 80 هـ» — the 38 boxes saying «ت 75 هـ» are the old inconsistency,
governing wins; 7231 أبو إسحاق السبيعي governing 75 «129 هـ»; 7230 عمر بن
عبيد الطنافسي governing 1108 «عمر بن عبيد» «ت 185 هـ»; 7231 أبو نعيم الفضل
بن دكين governing 80 «218 هـ»; 7231 عثمان بن عبد الله بن موهب governing 730
«مات بعد سنة 120 هـ»; 7223 حكام بن سلم الرازي الكناني governing 2811 «190
هـ» — 1154 حكام بن سالم is a different man, same year; 7233 محمد بن القاسم
الأسدي كاو governing 6543 «ت 207 هـ» — 6544 الآخر is a different man; 7224
ثور بن يزيد الكلاعي governing 927 «ثلاث وخمسين ومائة»; 7225 معاذ القرشي =
معاذ بن الحارث governing 452 «في خلافة علي» (break #490); 7222 الوليد بن
مسلم الدمشقي governing 140 «195 هـ»; 7222/7230/7233 أبو داود السجستاني
governing 16 «275 هـ»; the remaining hits are fuller-name variants of the
same men — e.g. 7222 أبو ضمرة أنس بن عياض الليثي = أنس بن عياش, 7223 أبو قطن
عمرو بن الهيثم البصري, 7235 أبو بردة بريد بن عبد الله بن أبي بردة, 7237
الجراح بن مخلد القزاز). No box-death edits.
FIX 5 (assembler): none — no record has 7 alerts (max 6; the loop asserts
the 6th is the generic «وفيات الصناديق»); no merge is performed.
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).
FIX 7 (assembler): the numbering-note tail must carry NO slash — '/' is in
the visible-field scan's BAD set (443 FIX 7 precedent). The deslash pass is
retained as a guard and the per-record loop asserts no '/' remains in any
alert.
FIX 8 (assembler): the covered clause is UNIFIED already — all 16 notes
carry the survey's literal three-entry clause («والمداخل المغطاة في الدفعة
7119 نصر بن علي بن صهبان مغطى بالراوي 1528 و7120 نصر بن علي بن نصر مغطى
بالراوي 181 و7122 نصر بن عمران مغطى بالراوي 760»); the loop asserts all
three citations in every note. There is NO deferred clause in this batch
(0 deferred) — the loop asserts no «والمؤجل بالاسم في هذه الدفعة» appears.
FIX 9 (assembler): none — all four parts wrote full_lists.json as DICTS
(verified by the coordinator before assembly); the loader asserts no bare
string items.
FIX 10 (assembler): NOT needed this batch — HISTORY_447.txt is already
correct (the 7675 sentence reads 1281); the assembler asserts the stored
file equals HISTORY_445 + the corrected 7675 sentence + the 7688 and 7694
sentences, and that every part's history span equals it verbatim.
FIX 11 (assembler): none — the coordinator's pre-assembly neighbour check
found all 16 neighbour clauses correct (immediate Taqrib entries, covered
entries named where immediate: 7226 بعده 7119, 7227 قبله 7120 وبعده 7122,
7228 قبله 7122 — 445 convention).
FIX 12 (assembler): part B wrote 7227's chain [نصر بن عمرو, النسائي] with
hi=1, which would put the centre on النسائي — corrected to hi=0 at assembly
(precedent 6320/6591/6076/6165: no-shaykh narrators carry a 2-node chain with
hi=0). The chain-first check below also allows the chain to start at the
narrator himself (7227) and at «النبي محمد» (7234, 1876 delivered records)
besides «رسول الله».

Coordinator notes (for the audit, NOT assembly blockers — verify447 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
- Numbering notes carry 68 breaks (#456-#523); history is the canonical
  HISTORY_447 in all 16.
- 7225's full carries Taqrib-verbatim brackets (bracketed entry) — add
  BRACKET_OK = {(7225, 'full')} to verify447.py (446 precedent 7218).
- 7224's shaykh box carries «رجل» (unnamed shaykh) — verify447's sequence
  flags may fire; adjudicate at audit (body: «روى عن: رجل (د)، عن عتبة بن
  عبد السلمي»; dedicated alert «شيخه رجل غير مسمى»).
- 7227 has NO shaykh — chain [نصر بن عمرو, النسائي], hi=0 after FIX 12.
- Adjudication items (decided at assembly, documented in the audit):
  1. Part A: 7222 trim keeps محمد بن شعيب بن شابور over سعيد بن سالم
     القداح / مسكين بن بكير الحراني / محمد بن سلمة الحراني (same-generation
     9th-tabaqa men; close call, keep); 7223 talamid are 22, not 23 — the
     survey's «23» is a slip, recounted twice from the live body;
     7225's grandfather معاذ القرشي = معاذ بن الحارث (452, «في خلافة
     علي») per break #490, box uses معاذ القرشي with a dedicated alert;
     عثمان بن خرزاذ الأنطاكي has no governing record — 1660 is his
     grandson — so his death is «غير مذكورة».
  2. Part B: 7228 jarh «غير مذكور» — al-Bukhari's «موضوع» judges the
     hadith, carried verbatim in the hadith field (by topic); recount at
     audit. الوضين بن عطاء stays «غير مذكورة» (no governing record; the
     «ت 149 هـ» in delivered boxes is not a governing record).
     7229 lineage: Taqrib «ابن سليمان بن أبي ضمرة وقد ينسب لجد أبيه» and
     TK «ابن سليمان بن أبي قرة ... أبو القاسم بن أبي ضمرة» quoted side by
     side, no invented lineage.
  3. Part C: 7231 شعبة بن الحجاج in BOTH boxes (the live body lists him
     among shuyukh and talamid with the قرين qualification) with a
     dedicated alert; 7231 أبو إسحاق السبيعي «ت 129 هـ» from governing 75;
     7230 عمر بن عبيد الطنافسي «ت 185 هـ» from governing 1108; 7231 عثمان
     بن عبد الله بن موهب «مات بعد سنة 120 هـ» from governing 730; 7233
     محمد بن القاسم الأسدي كاو 6543 «ت 207 هـ» (6544 الآخر is a different
     man); 7233's bracketed note after 7128 («نصير ويقال بفتح أوله وكسر
     ثانيه ابن القاسم تقدم في نصر») is a note, NOT a break (no IW page).
  4. Part D: 7234 أبو ذر الغفاري mursal (Taqrib: «وقد أرسل عن النبي صلى
     الله عليه وسلم وعن أبي ذر») — both relations mursal; 7236 عبد الله بن
     عباس stays thabit (no «مرسل» marker in the live body; the
     chronological tension is a reservation, not a status change); 7237
     «وقال العتكي» — full follows Taqrib verbatim; 7235's jarh (15 critic
     statements) will be cut by the details-page 7-line cap (render
     defect, data complete); 7232 «أمه» is a shaykh from the live body
     («روى عن أبيه وأمه») with a dedicated alert.
  5. Tail form: the survey-literal tail («والأجسام حية من مسوح 445 و446
     و447 ونص التقريب حي من الشاملة 486 و487») in all 16 notes.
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
    with open(os.path.join(ROOT, "tmp", "447", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "447", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7222, 7238)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7222, 7238)}, set(full_lists)

# Canonical HISTORY_447: HISTORY_445 + corrected 7675 sentence (1281) +
# the 7688 sentence + the 7694 sentence. The stored file is already correct
# (FIX 10 not needed this batch); assert it equals the reconstruction.
HISTORY_445 = open(os.path.join(ROOT, "tmp", "445", "HISTORY_445.txt"), encoding="utf-8").read().strip()
HISTORY_447_STORED = open(os.path.join(ROOT, "tmp", "447", "HISTORY_447.txt"), encoding="utf-8").read().strip()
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
HISTORY_447 = HISTORY_445 + " " + NEW_SENTENCE_7675 + " " + NEW_SENTENCE_7688 + " " + NEW_SENTENCE_7694
assert HISTORY_447_STORED == HISTORY_447, "HISTORY_447 file must equal HISTORY_445 + corrected 7675 + 7688 + 7694 sentences"
assert NEW_SENTENCE_7675_STORED_WRONG not in HISTORY_447_STORED, "uncorrected 1280 sentence in HISTORY_447 file"
print("HISTORY_447 stored == canonical (HISTORY_445 + corrected 7675 + 7688 + 7694)")

# FIX 2b — canonical fracture clauses from BREAKS_447.json directly
# (no target-text updates this batch: #522 target is new in this batch
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num447D', os.path.join(ROOT, "tmp", "447", "D", "numbering447.py"))
num447D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num447D)
dist_phrase = num447D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "447", "BREAKS_447.json"), encoding="utf-8"))
assert len(_BREAKS) == 68 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 523
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #522's target
# is new in this batch (7223) and #523's target is covered <-7219, so
# neither carries «لم يكتب بعد».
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
assert len(FRACTURES) == 68 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 523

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

# FIX 4 — NONE this batch (see header docstring: 19 mismatches all pure
# «ت»-prefix formatting; 0 ambiguous; 36 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 19 mismatches all formatting; 0 ambiguous; 36 no-record hits all verified by direct reads)")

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
# visible-field scan's BAD set (443 FIX 7 precedent). All 16 notes already
# use the no-slash tail («الشاملة 486 و487»); the deslash pass is a guard.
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

# FIX 8 — the covered clause is already unified on the survey's literal
# three-entry form in all 16 notes; assert all three citations in every
# note. There is NO deferred clause in this batch (0 deferred) — asserted
# absent in the per-record loop below.
for rec in records:
    _num = rec["alerts"][0]
    assert "مغطى بالراوي 1528" in _num["note"], (rec["n"], "covered citation 1528 missing")
    assert "مغطى بالراوي 181" in _num["note"], (rec["n"], "covered citation 181 missing")
    assert "مغطى بالراوي 760" in _num["note"], (rec["n"], "covered citation 760 missing")
print("FIX8: covered clause (7119 <- 1528, 7120 <- 181, 7122 <- 760) present in all 16 notes")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7222: (7114, 6400, 7681, 486, 714, 1281), 7223: (7115, 6401, 7682, 486, 714, 1281),
    7224: (7116, 6402, 7683, 486, 714, 1281), 7225: (7117, 6403, 7684, 486, 714, 1281),
    7226: (7118, 6404, 7685, 486, 714, 1281), 7227: (7121, 6407, 7689, 487, 714, 1282),
    7228: (7123, 6409, 7691, 487, 714, 1282), 7229: (7124, 6410, 7692, 487, 714, 1282),
    7230: (7125, 6411, 7693, 487, 714, 1282), 7231: (7126, 6412, 7695, 487, 714, 1283),
    7232: (7127, 6413, 7696, 487, 714, 1283), 7233: (7128, 6414, 7697, 487, 714, 1283),
    7234: (7129, 6415, 7698, 487, 714, 1283), 7235: (7130, 6416, 7699, 487, 714, 1283),
    7236: (7131, 6417, 7700, 487, 714, 1283), 7237: (7132, 6418, 7701, 487, 714, 1283),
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
    # FIX 12 — 7227's chain [نصر بن عمرو, النسائي] was written with hi=1;
    # a no-shaykh narrator carries hi=0 (precedent 6320/6591/6076/6165).
    if n == 7227:
        assert rec["hi"] == 1 and rec["chain"] == ["نصر بن عمرو", "النسائي"], (n, "7227 chain unexpected")
        rec["hi"] = 0
        print("FIX12 7227: hi corrected 1 -> 0 (no-shaykh 2-node chain, precedent 6320)")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_447.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_447 + " و" or note[s:e].rstrip() == HISTORY_447, (n, "draft history is not canonical HISTORY_447")
    # FIX 2b — rebuild the break span from BREAKS_447.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_447.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 524)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 524)), (n, "breaks not sorted after FIX 2c")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 68, (n, note.count("الكسر"))
    # covered citations: the three covered entries named for every narrator
    # (survey447 literal clause); NO deferred clause in this batch (0 deferred).
    assert "مغطى بالراوي 1528" in note, (n, "covered citation missing", 7119, 1528)
    assert "مغطى بالراوي 181" in note, (n, "covered citation missing", 7120, 181)
    assert "مغطى بالراوي 760" in note, (n, "covered citation missing", 7122, 760)
    assert "والمؤجل بالاسم في هذه الدفعة" not in note, (n, "deferred clause present but 0 deferred")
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

# HISTORY_447 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_447 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_447 + " و" or list(spans)[0].rstrip() == HISTORY_447, "history span is not canonical"
print("HISTORY_447 identical in all 16 (HISTORY_445 + corrected 7675 + 7688 + 7694)")

out = os.path.join(ROOT, "data", "batch447.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch447_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE447 OK")

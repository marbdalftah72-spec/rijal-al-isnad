#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble456.py — assembles data/batch456.json + data/full_lists_archive/batch456_full.json
from the four part drafts (A: 7366-7369, B: 7370-7373, C: 7374-7377, D: 7378-7381).

Composition (tmp/456/survey456.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7285-7311 (27 named entries)
= 16 new (7366-7381) + 10 covered (7289 هشام بن حسان <-151; 7290 هشام بن
حكيم <-474; 7294 هشام بن سعد <-1037; 7299 هشام بن أبي عبد الله الدستوائي
<-114; 7300 هشام بن عبد الملك اليزني <-1573; 7301 هشام بن عبد الملك الباهلي
<-84; 7302 هشام بن عروة <-41; 7303 هشام بن عمار <-1463; 7305 هشام بن الغاز
<-960; 7309 هشام بن يوسف الصنعاني <-1270) + 1 deferred by name (#258
هشام بن أبي يعلى 7308).
Offsets from live heads: TK = entry-717 for 7285-7306, -716 for 7307 only
(6590 هشام بن أبي الوليد بلا مدخل), -717 from 7309 (7308 deferred cancels
the 6590 shift); IW = TK+1291 to TK 6579, then +1292 from TK 6580 (break
#532), then +1293 from TK 6582 (break #533), then +1294 from TK 6592 (break
#534); Shamela 498 (7285-7296), 499 (7297-7310), 500 (7311).
Three new breaks in 456: #532 (IW 7871, وهم هشام بن طلحة في ترجمة كامل بن
طلحة — target كامل بن طلحة الجحدري 1421, batch 88); #533 (IW 7874, إحالة
هشام بن عبد الله بن كنانة هو هشام بن إسحاق — target هشام بن إسحاق 7365,
batch 455); #534 (IW 7885, وهم هشام بن أبي يعلى — the man himself is entry
7308, deferred by name #258). Live IW heads 7859-7888 consecutive
TK 6568-6594 apart from those break pages, no NONE/BLOCKED.
Boundary 457 (survey456.md, preliminary — survey 457 adjudicates): entries
7312-7327 = 16 new 7382-7397 expected; 7312 هشيم بن بشير first — BUT part D
flagged that delivered record 78 in data/batch5.json IS «هشيم بن بشير»
(هشيم بن بشير بن القاسم السلمي الواسطي, d. 183) — survey 457 must adjudicate
7312 vs record 78 by direct read before any numbering.
Deferrals after 456: 256 active, next #259 (255 after 455 + #258 here).

Numbering: HISTORY_456 = HISTORY_455 + 5 sentences (7871 وهم هشام بن طلحة؛
7874 إحالة هشام بن عبد الله بن كنانة؛ 6590 هشام بن أبي الوليد بلا مدخل؛
7308 هشام بن أبي يعلى المؤجل #258؛ 7885 وهم هشام بن أبي يعلى) — stored file
tmp/456/HISTORY_456.txt asserted byte-identical to the constructed text.
Break clauses rebuilt from tmp/456/BREAKS_456.json directly (FIX 2b, 441
precedent); the file extends BREAKS_455.json with exactly #532/#533/#534
(79 items, keys 456-534). «لم يكتب بعد» survives only in #476/#480/#520
(correct, carried verbatim); #532's target is covered (1421), #533's target
is written (7365), #534's target is the deferred #258 — none carries
«لم يكتب بعد».
dist_phrase is imported from tmp/456/D/numbering456.py (arwords to 999 —
break 456 lies up to ~882 entries before entry 7304). Parts A/B/C arwords
agree with D's on their shared ranges (verified by the coordinator before
assembly: NONE on 3..899, A==D on 900..999); the assembler rebuilds every
span with D's dist_phrase, so the canonical text reaches all 16 notes.

FIX 1 (coordinator, before assembly): BREAKS_456.json #525 corrected
upstream «في الجزء ب» -> «في الجزء ج» (7311 نيار بن مكرم is in part C of
batch 452, tmp/452/C/draft.json holds 7310-7313; BREAKS_455.json already
correct). All four numbering456.py files normalize the stale form at
runtime; C and D asserted the stale form at import and their asserts were
patched to accept either form (455 FIX 5 precedent — helper scripts only,
draft data untouched).
FIX 2b: see above. No data FIXes this batch: no city fix, no box-death fix,
no deferred-clause fix — all four parts already carry the covered-10 clause
and the deferred-#258 clause in every numbering note (wording varies by
part — A «والمداخل المؤجلة بالاسم في الدفعة 7308 هشام بن أبي يعلى المؤجل
258», B «والمدخل المؤجل بالاسم في الدفعة ... المؤجل 258», C «والمؤجل بالاسم
في الدفعة ... المؤجل بالاسم 258», D «والمدخل المؤجل بالاسم في الدفعة ...
مؤجل بالاسم رقم 258» — all left untouched; FIX 8 asserts presence
tolerantly). Part B's covered clause drops «الدستوائي» after 7299 (kept as
written — the man's full name is in his own record's full field and in the
covered record 114).

Coordinator notes (for the audit, NOT assembly blockers — verify456 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson). Expected audit tallies (from the part notes'
  §4/§1 counts, to be re-counted by the coordinator): jarh 12 literal /
  2 formulated (7378, 7379 — Ibn Hibban in al-Thiqat alone) / 2 not
  mentioned (7367, 7375); hadith 5 with text (7367, 7375, 7377, 7378, 7380)
  / 1 by topic (7379) / 10 without; deaths 3 numeric (7366: 216 — قيل 217,
  7370: 249, 7381: 252) / 1 textual (7375: مات بالبصرة) / 12 not mentioned.
- Numbering notes carry 79 breaks (#456-#534); history is the canonical
  HISTORY_456 in all 16. Covered clause present in every note (10 covered);
  deferred clause present in every note (#258).
- 7375's chain is [النبي محمد، هشام بن عامر، معاذة العدوية] hi=1 (7375 is a
  Sahabi who narrated from the Prophet; audit450 FIX 11 precedent). No
  other record carries النبي محمد as a shaykh. 7380's chain follows the
  quoted-matn isnad [عبد الله بن بسر، هشام بن يوسف، هشيم بن بشير], not the
  first talmid at al-Mizzi (سفيان بن حسين — the «لا أعرفه» link).
- Non-thabit box members (all IN the boxes, none dropped): 7375 أبو قلابة
  mukhtalaf; 7376 ابن عمر mursal; 7379 محمد بن راشد mukhtalaf («وفيه نظر»);
  7380 عوف بن مالك mursal.
- 7377's full carries the Taqrib symbol ٤ where live Shamela shows ع
  (print corruption — «تحرير تقريب التهذيب» says the printed ٤ corrupted to
  ع; body head is (4) and body says «روى له الأربعة»); verify456 needs a
  LIVE_ENTRIES override (7129 precedent in 447).
- Survey corrections (coordinator-verified from live bodies): 7368 shuyukh
  15 not 16, talamid 23 not 24; 7370 talamid 32 not 33; 7371 talamid 36 not
  40; 7373 talamid 7 not 8 (the «(بخ)» attaches to محمد بن يوسف البيكندي).
- Tail form: all 16 notes carry the batch tail «والأجسام حية من مسح 456
  ونص التقريب حي من الشاملة ...» with part suffixes — A appends «والأجسام
  7859 و7860 مستخرجة من مسح 455», B «498 و499 و500», C «498 و499»,
  D «499 و500» (per survey456.md line ~112).
- 7312 هشيم بن بشير: NOT numbered here; survey 457 adjudicates vs
  delivered record 78 (batch 5, pre-v3) by direct read.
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
    with open(os.path.join(ROOT, "tmp", "456", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "456", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7366, 7382)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7366, 7382)}, set(full_lists)

# Canonical HISTORY_455 = HISTORY_454 + 5 sentences (6557؛ 7846+7847؛ 7275؛
# 7850؛ 7277) — reconstruction copied verbatim from assemble455.py (proven).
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
print("HISTORY_452 stored == canonical (HISTORY_451 + 3 new break sentences)")
NEW_SENTENCE_7803 = ("ثم جسم إسلام ويب 7803 وهم هارون بن سليمان بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1287 من الترجمة 6517")
NEW_SENTENCE_7240 = ("ثم في الدفعة 453 المدخل 7240 هارون بن مسلم بن هرمز العجلي صاحب الحناء تمييز بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 716 من المدخل 7241")
HISTORY_453 = HISTORY_452 + " " + NEW_SENTENCE_7803 + " " + NEW_SENTENCE_7240
HISTORY_453_STORED = open(os.path.join(ROOT, "tmp", "453", "HISTORY_453.txt"), encoding="utf-8").read().strip()
assert HISTORY_453_STORED == HISTORY_453, "HISTORY_453 file must equal HISTORY_452 + the 7803 + 7240 sentences"
print("HISTORY_453 stored == canonical (HISTORY_452 + 2 new sentences)")
NEW_SENTENCE_7835 = ("ثم جسم إسلام ويب 7835 إحالة هانئ بن نيار أبو بردة إلى الكنى بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1288 من الترجمة 6548")
HISTORY_454 = HISTORY_453 + " " + NEW_SENTENCE_7835
HISTORY_454_STORED = open(os.path.join(ROOT, "tmp", "454", "HISTORY_454.txt"), encoding="utf-8").read().strip()
assert HISTORY_454_STORED == HISTORY_454, "HISTORY_454 file must equal HISTORY_453 + the 7835 sentence"
print("HISTORY_454 stored == canonical (HISTORY_453 + 1 new sentence)")
NEW_SENTENCE_6557 = ("ثم الترجمة 6557 هرم بن خنبش بلا مدخل تقريب فأزاحت الترجمة مدخلا واحدا "
                     "فصارت الترجمة تساوي المدخل ناقص 715 من المدخل 7273")
NEW_SENTENCE_7846_7847 = ("ثم جسما إسلام ويب 7846 و7847 إحالتا هرم أبو زرعة بن عمرو بن جرير "
                          "وهرم بن نسيب أبو العجفاء السلمي إلى الكنى بلا رقمي ترجمة فأزاحا "
                          "إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1290 من الترجمة 6558")
NEW_SENTENCE_7275 = ("ثم في الدفعة 455 المدخل 7275 الهرمزان بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 716 من المدخل 7276")
NEW_SENTENCE_7850 = ("ثم جسم إسلام ويب 7850 إحالة هرمز ويقال هرم أبو خالد الوالبي إلى الكنى بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1291 من الترجمة 6560")
NEW_SENTENCE_7277 = ("ثم المدخل 7277 هرمي بن عبد الله بن رفاعة الأنصاري الواقفي تمييز بلا ترجمة مستقلة "
                     "في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 717 من المدخل 7278")
HISTORY_455 = HISTORY_454 + " " + NEW_SENTENCE_6557 + " " + NEW_SENTENCE_7846_7847 + " " + NEW_SENTENCE_7275 + " " + NEW_SENTENCE_7850 + " " + NEW_SENTENCE_7277
HISTORY_455_STORED = open(os.path.join(ROOT, "tmp", "455", "HISTORY_455.txt"), encoding="utf-8").read().strip()
assert HISTORY_455_STORED == HISTORY_455, "HISTORY_455 file must equal HISTORY_454 + the 5 new sentences"
print("HISTORY_455 stored == canonical (HISTORY_454 + 5 new sentences)")
NEW_SENTENCE_7871 = ("ثم جسم إسلام ويب 7871 وهم هشام بن طلحة بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1292 من الترجمة 6580")
NEW_SENTENCE_7874 = ("ثم جسم إسلام ويب 7874 إحالة هشام بن عبد الله بن كنانة بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1293 من الترجمة 6582")
NEW_SENTENCE_6590 = ("ثم الترجمة 6590 هشام بن أبي الوليد بلا مدخل تقريب فأزاحت الترجمة مدخلا واحدا "
                     "فصارت الترجمة تساوي المدخل ناقص 716 من المدخل 7307")
NEW_SENTENCE_7308 = ("ثم في الدفعة 456 المدخل 7308 هشام بن أبي يعلى بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 717 من المدخل 7309")
NEW_SENTENCE_7885 = ("ثم جسم إسلام ويب 7885 وهم هشام بن أبي يعلى بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1294 من الترجمة 6592")
HISTORY_456 = HISTORY_455 + " " + NEW_SENTENCE_7871 + " " + NEW_SENTENCE_7874 + " " + NEW_SENTENCE_6590 + " " + NEW_SENTENCE_7308 + " " + NEW_SENTENCE_7885
HISTORY_456_STORED = open(os.path.join(ROOT, "tmp", "456", "HISTORY_456.txt"), encoding="utf-8").read().strip()
assert HISTORY_456_STORED == HISTORY_456, "HISTORY_456 file must equal HISTORY_455 + the 5 new sentences"
print("HISTORY_456 stored == canonical (HISTORY_455 + 5 new sentences)")

# FIX 2b — canonical fracture clauses from BREAKS_456.json directly
# (FIX 1: #525 carries the corrected «في الجزء ج» text in the JSON,
# corrected upstream before assembly; the drafts' numbering files normalize
# the stale form at runtime. No target-text updates this batch: #532's
# target is covered (1421); #533's target is written (7365); #534's target
# is the deferred #258; #476/#480/#520 still «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num456D', os.path.join(ROOT, "tmp", "456", "D", "numbering456.py"))
num456D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num456D)
dist_phrase = num456D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "456", "BREAKS_456.json"), encoding="utf-8"))
_BREAKS_455 = json.load(open(os.path.join(ROOT, "tmp", "455", "BREAKS_455.json"), encoding="utf-8"))
assert len(_BREAKS) == 79 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 534
assert {k: v for k, v in _BREAKS.items() if int(k) <= 531} == _BREAKS_455, "BREAKS_456 must extend BREAKS_455 with exactly #532/#533/#534"
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], "BREAKS_456['525'] must carry the corrected الجزء ج text (FIX 1)"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #532's target
# is covered (1421), #533's target is written (7365), #534's target is the
# deferred #258, so none of them carries «لم يكتب بعد».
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
assert len(FRACTURES) == 79 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 534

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

# Covered clause (10 covered) — A/C/D wording vs B wording (B drops
# «الدستوائي» after 7299 هشام بن أبي عبد الله; kept as written).
COVERED_CLAUSE_ACD = ("والمداخل المغطاة في الدفعة 7289 هشام بن حسان مغطى بالراوي 151 "
    "و7290 هشام بن حكيم مغطى بالراوي 474 و7294 هشام بن سعد مغطى بالراوي 1037 "
    "و7299 هشام بن أبي عبد الله الدستوائي مغطى بالراوي 114 و7300 هشام بن عبد الملك اليزني مغطى بالراوي 1573 "
    "و7301 هشام بن عبد الملك الباهلي مغطى بالراوي 84 و7302 هشام بن عروة مغطى بالراوي 41 "
    "و7303 هشام بن عمار مغطى بالراوي 1463 و7305 هشام بن الغاز مغطى بالراوي 960 "
    "و7309 هشام بن يوسف الصنعاني مغطى بالراوي 1270")
COVERED_CLAUSE_B = COVERED_CLAUSE_ACD.replace("و7299 هشام بن أبي عبد الله الدستوائي مغطى بالراوي 114",
                                              "و7299 هشام بن أبي عبد الله مغطى بالراوي 114")
# Deferred clause (#258) — wording varies by part; all four carry it.
# Asserted tolerantly in FIX 8: the segment between the covered clause and
# «هذا هو الجديد» must name 7308 هشام بن أبي يعلى and the number 258.

# Tails (456): every note carries the batch tail «والأجسام حية من مسح 456
# ونص التقريب حي من الشاملة ...» with part suffixes — A appends «والأجسام
# 7859 و7860 مستخرجة من مسح 455», B «498 و499 و500», C «498 و499»,
# D «499 و500» (survey456.md line ~112).
for rec in records:
    _num = rec["alerts"][0]
    assert "والأجسام حية من مسح 456 ونص التقريب حي من الشاملة" in _num["note"], (rec["n"], "batch tail missing")
    p = part_of[rec["n"]]
    if p == "A":
        assert _num["note"].endswith("والأجسام 7859 و7860 مستخرجة من مسح 455"), (rec["n"], "part A tail suffix")
    elif p == "B":
        assert "الشاملة 498 و499 و500" in _num["note"], (rec["n"], "part B tail suffix")
    elif p == "C":
        assert "الشاملة 498 و499" in _num["note"], (rec["n"], "part C tail suffix")
    elif p == "D":
        assert "الشاملة 499 و500" in _num["note"], (rec["n"], "part D tail suffix")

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

# FIX 8 — covered clause present for all TEN covered entries in every
# numbering note, and the deferred clause (#258) present in every note.
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    cov = COVERED_CLAUSE_B if p == "B" else COVERED_CLAUSE_ACD
    assert cov in _num["note"], (rec["n"], "covered clause missing")
    _ci = _num["note"].find(cov) + len(cov)
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_ci:_ni]
    assert "7308" in _seg and "هشام بن أبي يعلى" in _seg and "258" in _seg, (rec["n"], "deferred clause missing", _seg)
print("FIX8: covered clause present (10 covered) and deferred clause #258 present in every note")

# النبي محمد as a shaykh: ONLY 7375 carries him, thabit (coordinator §1 —
# a Sahabi who narrated from the Prophet; audit450 FIX 11 precedent).
# No other record has him, and no record has رسول الله as a shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    if rec["n"] == 7375:
        _hits = [x for x in rec["shuyukh"] if x["name"] == "النبي محمد"]
        assert len(_hits) == 1 and _hits[0]["status"] == "thabit", (rec["n"], _hits)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7366: (7285, 6568, 7859, 498, 717, 1291), 7367: (7286, 6569, 7860, 498, 717, 1291),
    7368: (7287, 6570, 7861, 498, 717, 1291), 7369: (7288, 6571, 7862, 498, 717, 1291),
    7370: (7291, 6574, 7865, 498, 717, 1291), 7371: (7292, 6575, 7866, 498, 717, 1291),
    7372: (7293, 6576, 7867, 498, 717, 1291), 7373: (7295, 6578, 7869, 498, 717, 1291),
    7374: (7296, 6579, 7870, 498, 717, 1291), 7375: (7297, 6580, 7872, 499, 717, 1292),
    7376: (7298, 6581, 7873, 499, 717, 1292), 7377: (7304, 6587, 7880, 499, 717, 1293),
    7378: (7306, 6589, 7882, 499, 717, 1293), 7379: (7307, 6591, 7884, 499, 716, 1293),
    7380: (7310, 6593, 7887, 499, 717, 1294), 7381: (7311, 6594, 7888, 500, 717, 1294),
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
    # History: the draft history span must be the canonical HISTORY_456.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_456 + " و" or note[s:e].rstrip() == HISTORY_456, (n, "draft history is not canonical HISTORY_456")
    # FIX 2b — rebuild the break span from BREAKS_456.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_456.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 535)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 535)), (n, "breaks not sorted after FIX 2c")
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
    assert NEW_SENTENCE_6557 in note, (n, "no 6557 history sentence")
    assert NEW_SENTENCE_7846_7847 in note, (n, "no #529/#530 history sentence")
    assert NEW_SENTENCE_7275 in note, (n, "no #256 history sentence")
    assert NEW_SENTENCE_7850 in note, (n, "no #531 history sentence")
    assert NEW_SENTENCE_7277 in note, (n, "no #257 history sentence")
    assert NEW_SENTENCE_7871 in note, (n, "no #532 history sentence")
    assert NEW_SENTENCE_7874 in note, (n, "no #533 history sentence")
    assert NEW_SENTENCE_6590 in note, (n, "no 6590 history sentence")
    assert NEW_SENTENCE_7308 in note, (n, "no #258 history sentence")
    assert NEW_SENTENCE_7885 in note, (n, "no #534 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 79, (n, note.count("الكسر"))
    # covered clause present for all TEN covered entries; deferred #258 present.
    p = part_of[n]
    cov = COVERED_CLAUSE_B if p == "B" else COVERED_CLAUSE_ACD
    assert cov in note, (n, "covered clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[_ci:_ni]
    assert "7308" in _seg and "هشام بن أبي يعلى" in _seg and "258" in _seg, (n, "deferred clause missing")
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

# HISTORY_456 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_456 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_456 + " و" or list(spans)[0].rstrip() == HISTORY_456, "history span is not canonical"
print("HISTORY_456 identical in all 16 (HISTORY_455 + 5 sentences)")

out = os.path.join(ROOT, "data", "batch456.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch456_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE456 OK")

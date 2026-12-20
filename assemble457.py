#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble457.py — assembles data/batch457.json + data/full_lists_archive/batch457_full.json
from the four part drafts (A: 7382-7385, B: 7386-7389, C: 7390-7393, D: 7394-7397).

Composition (tmp/457/survey457.md as CORRECTED by tmp/458/survey458.md, section
تصحيح تكوين 457 — adjudicated by the coordinator from the live bodies before
assembly): entries 7312-7333 (22 named entries) = 16 new (7382-7397) + 6 covered
(7312 هشيم بن بشير <-78; 7316 همام بن الحارث <-593; 7317 همام بن منبه <-70;
7319 همام بن يحيى <-1009; 7320 هناد بن السري <-104; 7327 هوذة بن خليفة <-1275)
+ 0 deferred by name.
THE 7328 CORRECTION (survey 458, coordinator-verified live): entry 7328 هلال بن
أسامة الفهري is a NEW narrator 7392 (his numbered tarjama TK 6627, live IW 7924:
«هلال بن أسامة الفهري، مدني أيضا. يروي عن عبد الله بن عمر. ويروي عنه أسامة بن
زيد الليثي، ولم يرو عنه غيره... ذكرناه للتمييز بينهما. وقد جمع بعضهم بينهما
فجعلهما واحدا، والصواب التفريق» — al-Mizzi himself separates him from 775 هلال بن
علي بن أسامة, whose record (batch48) contradicts 7328 on every element: ثقة /
الخامسة / بضع وعشرين ومائة / 6 talamid with no أسامة بن زيد, vs 7328's شيخ مجهول /
الرابعة / أسامة بن زيد وحده). Survey 457's «مغطًّى ←775» verdict is REJECTED.
Consequence: parts C/D were REBUILT on the corrected composition (7392 = 7328 new;
7329-7333 shift +1 to 7393-7397; 7334 هلال بن خباب leaves 457 for 458/7398); parts
A/B records are unchanged, only their numbering-note texts are fixed at assembly
(FIX A/B). Offsets from live heads: TK = entry-717 for 7313-7326, -701 for 7328
alone (6627), -718 for 7329-7333; IW = TK+1295 for TK 6596-6598, +1296 from TK
6601, +1297 from TK 6611; Shamela 500 (7313-7323), 501 (7324-7333).
Three new breaks in 457: #535 (IW 7890, وهم هشيم بن المعتمر — target سهم بن
المعتمر 3774, batch 231); #536 (IW 7894, إحالة هلقام بن التلب — target ملقام بن
التلب 7025, batch 434); #537 (IW 7907, إحالة هلال بن أسامة — target هلال بن علي
775, batch 48; the referral is for the bare name, NOT entry 7328 — corrected
text). Live IW heads 7891-7913 consecutive TK 6596-6616 apart from those break
pages, no NONE/BLOCKED.
Boundary 458 (survey458.md): entries 7334-7352 = 16 new 7398-7413 + 2 covered
(7344 <-775, 7346 <-1658) + 1 deferred by name (#259 هلال بن أبي هلال البصري
7350). Deferrals after 457: 256 active, next #259 (unchanged — 0 new deferred
in 457).

Numbering: HISTORY_457 = HISTORY_456 + 4 sentences (7890 وهم هشيم بن المعتمر؛
7894 إحالة هلقام بن التلب؛ 7328 هلال بن أسامة الفهري ترجمته المرقمة 6627 في
موضع متأخر؛ 7907 إحالة هلال بن أسامة) — stored file tmp/457/HISTORY_457.txt
asserted byte-identical to the constructed text (the file was corrected to the
6627 sentence by the parallel run at 03:15 UTC; the parts' notes still carry
the OLD «بلا ترجمة مرقمة» sentence — FIX A). Break clauses rebuilt from
tmp/457/BREAKS_457.json directly (FIX 2b, 441 precedent); the file extends
BREAKS_456.json with exactly #535/#536/#537 (82 items, keys 456-537).
«لم يكتب بعد» survives only in #476/#480/#520 (correct, carried verbatim);
#535's target is covered (3774), #536's target is covered (7025), #537's
target is covered (775) — none carries «لم يكتب بعد». The fracture regex is
numbering457.py's _BRX (it handles the dist-0 «قبل هذا المدخل مباشرة» and
dist-2 «بعد مدخلين» forms that assemble456.py's _CLAUSE_RE rejects);
dist_phrase is imported from tmp/457/D/numbering457.py (arwords to 999 —
break 456 lies up to ~912 entries before entry 7334). Parts A/B/C arwords
agree with D's on their shared ranges (verified by the coordinator before
assembly: NONE on 3..899, A==D on 900..999); the assembler rebuilds every
span with D's dist_phrase, so the canonical text reaches all 16 notes.

FIX 1 (coordinator, before assembly): BREAKS_457.json #537 corrected upstream
«والرجل نفسه المدخل 7328 مغطى به» -> «والإحالة لصيغة الاسم المجرد لا للمدخل
7328 هلال بن أسامة الفهري فهو رجل آخر ترجمته المرقمة 6627 جديد 7392 في الدفعة
457» (verbatim from BREAKS_458.json #537, itself verified against the live IW
7924 body); #525 already reads «في الجزء ج» in the file (fixed by the parallel
run at 03:19 UTC). All four numbering457.py files normalize the stale #525 form
at runtime; the rebuilt C/D scripts assert the corrected #537 text.
FIX A (coordinator, at assembly): the OLD 7328 history sentence («...بلا ترجمة
مرقمة في تهذيب الكمال صفحته إحالة إلى هلال بن علي بن أسامة...») still in all 16
draft numbering notes is replaced by the canonical HISTORY_457 sentence
(«...ترجمته المرقمة 6627 في موضع متأخر...»); the old sentence must be absent
from every note after the fix. (The parts' numbering457.py files were written
before the file correction and embed the old sentence; HISTORY_457.txt itself is
canonical and is never reverted.)
FIX B (coordinator, at assembly): the covered clause in the draft notes lists
SEVEN covered (incl. «7328 هلال بن أسامة مغطى بالراوي 775»); it is replaced by
the SIX-covered clause below in every note. No deferred clause exists in 457 (0
deferred by name); the segment between the covered clause and «هذا هو الجديد»
must name no deferred narrator.
FIX 2b: see above. No data FIXes beyond A/B: no city fix, no box-death fix —
the parts already carry the covered-6 clause (after FIX B) and no deferred
clause; the 7392 record is built fresh in the rebuilt part C with its own
alerts.

Coordinator notes (for the audit, NOT assembly blockers — verify457 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full field
  reads (438 lesson). Expected audit tallies (corrected composition; the new
  7392's jarh/hadith are rebuild decisions to verify): jarh 7 literal / 5
  formulated / 4 not mentioned (7384، 7390، 7391 + 7392 if «غير مذكور»); hadith
  3 with text (7382، 7389، 7393) / 5 by topic / 8 without; deaths 3 numeric
  (7383: 179، 7386: 331، 7393: 246) / 2 textual (7387 قتل يوم الجمل بقيل، 7389
  قتل دون المائة قبل الثمانين) / 11 not mentioned.
- Numbering notes carry 82 breaks (#456-#537); history is the canonical
  HISTORY_457 in all 16. Covered clause present in every note (6 covered); no
  deferred clause.
- 7384's chain is [النبي محمد، هلب الطائي، قبيصة بن هلب] hi=1 (7384 is a Sahabi
  who narrated from the Prophet; audit450 FIX 11 precedent). No other record
  carries النبي محمد as a shaykh. 7387 has NO shuyukh: chain [هند بن أبي هالة
  التميمي، الحسن بن علي] hi=0 (2-node chain, 447 precedent 6320/6591/6076/6165).
  7387's fourth talmid «هند بن أبي هالة» is his SON of the same name (body IW
  7901: «وابنه هند بن أبي هالة») — not a duplicate of the narrator.
- Adjudicated at assembly from the live bodies: 7397 (old 7396) حجاج بن أرطاة
  964 dropped by the 6+6 trim although relatively famous — the six kept
  (إسرائيل، سفيان بن عيينة، شريك، شعبة، مسعر، أبو عوانة) are all more famous;
  حجاج is the most famous of the dropped, documented by name in «القائمتان».
  7398 (old 7397, خباب — now 458/7398) زاذان الكندي kept among the shuyukh —
  reviewed, the six kept are at least as famous as the dropped. أبو عاصم الضحاك
  بن مخلد has two governing records (89 «أبو عاصم النبيل» and 1239 «الضحاك بن
  مخلد»), both d. 212 — «ت 212 هـ» attested from 1239. 7387 rank «صحابي» /
  «الطبقة الأولى ـ الصحابة» (precedent 483, ربيبة النبي) and 7388 «صحابي» /
  «الثانية» (precedent 3894; entry «مذكور في الصحابة وقيل من الثانية»). The
  abbreviated names in bodies 7901/7902 (الحسن/الحسين بن علي، حفصة بنت عمر،
  عائشة أم المؤمنين) are certain appointments from the bodies' own context
  («وهو خال الحسن والحسين»، «زوجي النبي»).
- 7388's name follows the Taqrib entry («هنيدة بن خالد») with the TK head form
  («هنيد») documented in an alert. 7389's full carries the Taqrib brackets
  «[دون المائة]» verbatim (tofu exception, render-level defect). 7382's full
  carries «[باللام]» and 7383's «[ومائة]» (Taqrib verbatim, same exception).
- 7395 (old 7394) has NO «روى له» in any source (head TK 6613 without symbol,
  entry 7331 without symbol, body without a روى له line — 4988 precedent
  formula). 7396 (old 7395) symbol «س» alone (live Shamela 501: «س»; the head
  «سي» expands to al-Nasa'i in al-Yawm wa-al-Layla, documented in the hadith
  field).
- Tail form: all 16 notes carry the batch tail «والأجسام حية من مسح 457 ونص
  التقريب حي من الشاملة ...» — A ends «الشاملة 500», B ends «الشاملة 500 و501»,
  C ends «الشاملة 501», D ends «الشاملة 501».
- 7328 هلال بن أسامة الفهري: NOT covered; the 457 survey's covered-7 verdict
  is rejected (see the correction above). The 458 survey's boundary (7334 خباب
  -> 458/7398) is the corrected composition.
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
    with open(os.path.join(ROOT, "tmp", "457", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "457", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7382, 7398)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7382, 7398)}, set(full_lists)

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
NEW_SENTENCE_7890 = ("ثم جسم إسلام ويب 7890 وهم هشيم بن المعتمر بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1295 من الترجمة 6596")
NEW_SENTENCE_7894 = ("ثم جسم إسلام ويب 7894 إحالة هلقام بن التلب بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1296 من الترجمة 6599")
NEW_SENTENCE_7328 = ("ثم في الدفعة 457 المدخل 7328 هلال بن أسامة الفهري ترجمته المرقمة 6627 في موضع متأخر "
                     "من تهذيب الكمال بعد الترجمة 6626 فلم تسهم في تسلسل المداخل عند موضعها فأزاح الترجمة "
                     "مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 718 من المدخل 7329")
NEW_SENTENCE_7907 = ("ثم جسم إسلام ويب 7907 إحالة هلال بن أسامة إلى هلال بن علي بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1297 من الترجمة 6611")
HISTORY_457 = HISTORY_456 + " " + NEW_SENTENCE_7890 + " " + NEW_SENTENCE_7894 + " " + NEW_SENTENCE_7328 + " " + NEW_SENTENCE_7907
HISTORY_457_STORED = open(os.path.join(ROOT, "tmp", "457", "HISTORY_457.txt"), encoding="utf-8").read().strip()
assert HISTORY_457_STORED == HISTORY_457, "HISTORY_457 file must equal HISTORY_456 + the 4 new sentences"
print("HISTORY_457 stored == canonical (HISTORY_456 + 4 new sentences)")
# The OLD 7328 sentence (survey 457's rejected «بلا ترجمة مرقمة» wording) must
# not survive in the file — and FIX A below removes it from the draft notes.
OLD_SENTENCE_7328 = ("ثم في الدفعة 457 المدخل 7328 هلال بن أسامة بلا ترجمة مرقمة في تهذيب الكمال "
                     "صفحته إحالة إلى هلال بن علي بن أسامة فأزاح الترجمة مدخلا واحدا "
                     "فصارت الترجمة تساوي المدخل ناقص 718 من المدخل 7329")
assert OLD_SENTENCE_7328 not in HISTORY_457_STORED, "stale 7328 sentence in HISTORY_457 file"
assert NEW_SENTENCE_7328 in HISTORY_457_STORED, "canonical 7328 sentence missing from HISTORY_457 file"

# FIX 2b — canonical fracture clauses from BREAKS_456.json directly
# (FIX 1: #525 carries the corrected «في الجزء ج» text in the JSON,
# corrected upstream before assembly; the drafts' numbering files normalize
# the stale form at runtime. No target-text updates this batch: #532's
# target is covered (1421); #533's target is written (7365); #534's target
# is the deferred #258; #476/#480/#520 still «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num457D', os.path.join(ROOT, "tmp", "457", "D", "numbering457.py"))
num457D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num457D)
dist_phrase = num457D.dist_phrase
# Fracture clauses parsed with numbering457.py's _BRX (it handles the dist-0
# «قبل هذا المدخل مباشرة» and dist-2 «بعد مدخلين» forms in #535/#536, which
# assemble456.py's _CLAUSE_RE rejects; it also parses #520's «بعد مئة وسبعة
# مداخل» form, so no special case is needed).
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "457", "BREAKS_457.json"), encoding="utf-8"))
_BREAKS_456 = json.load(open(os.path.join(ROOT, "tmp", "456", "BREAKS_456.json"), encoding="utf-8"))
_BREAKS_458 = json.load(open(os.path.join(ROOT, "tmp", "458", "BREAKS_458.json"), encoding="utf-8"))
assert len(_BREAKS) == 82 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 537
assert {k: v for k, v in _BREAKS.items() if int(k) <= 534} == _BREAKS_456, "BREAKS_457 must extend BREAKS_456 with exactly #535/#536/#537"
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], "BREAKS_457['525'] must carry the corrected الجزء ج text"
assert _BREAKS["537"] == _BREAKS_458["537"], "BREAKS_457['537'] must equal the corrected BREAKS_458 text (FIX 1)"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #535's target
# is covered (3774), #536's target is covered (7025), #537's target is
# covered (775), so none of them carries «لم يكتب بعد».
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 82 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 537

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        elif entry < bb:
            # Entry lies strictly between the break's recorded entries (ba, bb):
            # the break page sits immediately before this entry in Taqrib order.
            # In 457 this happens only for #537 at entry 7328 (7392) — the
            # referral line «[] هلال بن أسامة هو ابن علي» stands immediately
            # before entry 7328; part C writes «يقع قبل هذا المدخل مباشرة»
            # (dist_phrase('قبل', 0)) and the coordinator verified it.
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

# Covered clause (6 covered) — identical in all four parts (verified by the
# coordinator before assembly: the rebuilt C/D notes and the A/B notes all
# carry this text after FIX B).
COVERED_CLAUSE = ("والمداخل المغطاة في الدفعة 7312 هشيم بن بشير مغطى بالراوي 78 "
    "و7316 همام بن الحارث مغطى بالراوي 593 و7317 همام بن منبه مغطى بالراوي 70 "
    "و7319 همام بن يحيى مغطى بالراوي 1009 و7320 هناد بن السري مغطى بالراوي 104 "
    "و7327 هوذة بن خليفة مغطى بالراوي 1275")
# No deferred clause in 457 (0 deferred by name): the segment between the
# covered clause and «هذا هو الجديد» must name no deferred narrator.
# FIX A — the OLD 7328 history sentence (survey 457's rejected «بلا ترجمة
# مرقمة» wording) still in the draft notes is replaced by the canonical
# HISTORY_457 sentence. FIX B — the SEVEN-covered clause (incl. 7328 <-775)
# is replaced by the SIX-covered clause. Both fixes run on the draft records
# before any assert below.
OLD_COVERED_CLAUSE_7 = ("والمداخل المغطاة في الدفعة 7312 هشيم بن بشير مغطى بالراوي 78 "
    "و7316 همام بن الحارث مغطى بالراوي 593 و7317 همام بن منبه مغطى بالراوي 70 "
    "و7319 همام بن يحيى مغطى بالراوي 1009 و7320 هناد بن السري مغطى بالراوي 104 "
    "و7327 هوذة بن خليفة مغطى بالراوي 1275 و7328 هلال بن أسامة مغطى بالراوي 775")
for rec in records:
    n = rec["n"]
    note = rec["alerts"][0]["note"]
    if OLD_SENTENCE_7328 in note:
        assert note.count(OLD_SENTENCE_7328) == 1, (n, "old 7328 sentence count")
        note = note.replace(OLD_SENTENCE_7328, NEW_SENTENCE_7328)
        print(f"FIXA {n}: 7328 history sentence replaced by the canonical 6627 sentence")
    assert OLD_SENTENCE_7328 not in note, (n, "old 7328 sentence survives")
    assert NEW_SENTENCE_7328 in note, (n, "canonical 7328 sentence missing")
    if OLD_COVERED_CLAUSE_7 in note:
        assert note.count(OLD_COVERED_CLAUSE_7) == 1, (n, "old covered-7 clause count")
        note = note.replace(OLD_COVERED_CLAUSE_7, COVERED_CLAUSE)
        print(f"FIXB {n}: covered clause corrected 7 -> 6 (7328 removed)")
    assert OLD_COVERED_CLAUSE_7 not in note, (n, "old covered-7 clause survives")
    rec["alerts"][0]["note"] = note

# Tails (457): every note carries the batch tail «والأجسام حية من مسح 457
# ونص التقريب حي من الشاملة ...» — A ends «الشاملة 500», B ends «الشاملة
# 500 و501», C ends «الشاملة 501», D ends «الشاملة 501» (corrected
# composition: C/D tails follow the entry's Shamela page, 501 throughout).
for rec in records:
    _num = rec["alerts"][0]
    assert "والأجسام حية من مسح 457 ونص التقريب حي من الشاملة" in _num["note"], (rec["n"], "batch tail missing")
    p = part_of[rec["n"]]
    if p == "A":
        assert _num["note"].endswith("والأجسام حية من مسح 457 ونص التقريب حي من الشاملة 500"), (rec["n"], "part A tail suffix")
    elif p == "B":
        assert _num["note"].endswith("والأجسام حية من مسح 457 ونص التقريب حي من الشاملة 500 و501"), (rec["n"], "part B tail suffix")
    elif p == "C":
        assert _num["note"].endswith("والأجسام حية من مسح 457 ونص التقريب حي من الشاملة 501"), (rec["n"], "part C tail suffix")
    elif p == "D":
        assert _num["note"].endswith("والأجسام حية من مسح 457 ونص التقريب حي من الشاملة 501"), (rec["n"], "part D tail suffix")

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

# FIX 8 — covered clause present for all SIX covered entries in every
# numbering note, and NO deferred clause (457 has 0 deferred by name).
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    _ci = _num["note"].find(COVERED_CLAUSE) + len(COVERED_CLAUSE)
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_ci:_ni]
    assert "مؤجل" not in _seg, (rec["n"], "deferred clause present but 457 has 0 deferred", _seg)
print("FIX8: covered clause present (6 covered) and no deferred clause in any note")

# النبي محمد as a shaykh: ONLY 7384 carries him, thabit (coordinator §1 —
# a Sahabi who narrated from the Prophet; audit450 FIX 11 precedent).
# No other record has him, and no record has رسول الله as a shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    if rec["n"] == 7384:
        _hits = [x for x in rec["shuyukh"] if x["name"] == "النبي محمد"]
        assert len(_hits) == 1 and _hits[0]["status"] == "thabit", (rec["n"], _hits)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
# Corrected composition: 7328 = 7392 (TK 6627, IW 7924, offsets -701/+1297 —
# the numbered tarjama sits late in TK after 6626); 7329-7333 shift +1.
MAP = {
    7382: (7313, 6596, 7891, 500, 717, 1295), 7383: (7314, 6597, 7892, 500, 717, 1295),
    7384: (7315, 6598, 7893, 500, 717, 1295), 7385: (7318, 6601, 7897, 500, 717, 1296),
    7386: (7321, 6604, 7900, 500, 717, 1296), 7387: (7322, 6605, 7901, 500, 717, 1296),
    7388: (7323, 6606, 7902, 500, 717, 1296), 7389: (7324, 6607, 7903, 501, 717, 1296),
    7390: (7325, 6608, 7904, 501, 717, 1296), 7391: (7326, 6609, 7905, 501, 717, 1296),
    7392: (7328, 6627, 7924, 501, 701, 1297), 7393: (7329, 6611, 7908, 501, 718, 1297),
    7394: (7330, 6612, 7909, 501, 718, 1297), 7395: (7331, 6613, 7910, 501, 718, 1297),
    7396: (7332, 6614, 7911, 501, 718, 1297), 7397: (7333, 6615, 7912, 501, 718, 1297),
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
    # History: the draft history span must be the canonical HISTORY_457.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_457 + " و" or note[s:e].rstrip() == HISTORY_457, (n, "draft history is not canonical HISTORY_457")
    # FIX 2b — rebuild the break span from BREAKS_457.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_457.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 538)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 538)), (n, "breaks not sorted after FIX 2c")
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
    assert NEW_SENTENCE_7890 in note, (n, "no #535 history sentence")
    assert NEW_SENTENCE_7894 in note, (n, "no #536 history sentence")
    assert NEW_SENTENCE_7328 in note, (n, "no 7328 history sentence")
    assert NEW_SENTENCE_7907 in note, (n, "no #537 history sentence")
    assert OLD_SENTENCE_7328 not in note, (n, "uncorrected 7328 sentence survives")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 82, (n, note.count("الكسر"))
    # covered clause present for all SIX covered entries; no deferred clause.
    p = part_of[n]
    cov = COVERED_CLAUSE
    assert cov in note, (n, "covered clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[_ci:_ni]
    assert "مؤجل" not in _seg, (n, "deferred clause present but 457 has 0 deferred", _seg)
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

# HISTORY_457 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_457 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_457 + " و" or list(spans)[0].rstrip() == HISTORY_457, "history span is not canonical"
print("HISTORY_457 identical in all 16 (HISTORY_456 + 4 sentences)")

out = os.path.join(ROOT, "data", "batch457.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch457_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE457 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble455.py — assembles data/batch455.json + data/full_lists_archive/batch455_full.json
from the four part drafts (A: 7350-7353, B: 7354-7357, C: 7358-7361, D: 7362-7365).

Composition (tmp/455/survey455.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7265-7284 (20 named entries)
= 16 new (7350-7365) + 2 covered (7269 هدبة بن خالد <-220; 7274 الهرماس بن
زياد <-502) + 2 deferred by name (#256 الهرمزان 7275; #257 هرمي بن عبد الله
بن رفاعة الواقفي 7277).
Offsets from live heads: TK = entry-716 for 7265-7272, -715 for 7273-7274
(6557 هرم بن خنبش بلا مدخل), -716 for 7276, -717 from 7278 (7277 تمييز بلا
ترجمة مستقلة); IW = TK+1288 to TK 6557, then +1290 from TK 6558 (breaks
#529/#530), then +1291 from TK 6560 (break #531); Shamela 496 (7265-7268),
497 (7269-7279), 498 (7280-7284).
Three new breaks in 455: #529 (IW 7846, إحالة هرم أبو زرعة إلى الكنى —
target أبو زرعة بن عمرو بن جرير 684, covered batch 42); #530 (IW 7847,
إحالة هرم بن نسيب أبو العجفاء إلى الكنى — target أبو العجفاء، يأتي في
الكنى); #531 (IW 7850, إحالة هرمز/هرم أبو خالد الوالبي إلى الكنى — target
أبو خالد الوالبي، يأتي في الكنى). Live IW heads 7837-7858 consecutive
TK 6549-6567 apart from those break pages, no NONE/BLOCKED.
Boundary 456 settled in survey455.md (survey456.md already written): 16
entries 7285-7300 first estimate; survey 456 corrected to 27 entries
7285-7311 = 16 new 7366-7381 + 10 covered + 1 deferred #258.
Deferrals after 455: 255 active, next #258 (253 after 454 + #256/#257 here).

Numbering: HISTORY_455 = HISTORY_454 + 5 sentences (6557 هرم بن خنبش بلا
مدخل؛ 7846+7847 إحالتا هرم إلى الكنى؛ 7275 الهرمزان؛ 7850 إحالة هرمز؛
7277 هرمي الواقفي تمييز) — stored file tmp/455/HISTORY_455.txt asserted
byte-identical to the constructed text.
Break clauses rebuilt from tmp/455/BREAKS_455.json directly (FIX 2b, 441
precedent); the file extends BREAKS_454.json with exactly #529/#530/#531
(76 items, keys 456-531). «لم يكتب بعد» survives only in #476/#480/#520
(correct, carried verbatim); #529's target is covered (684), #530/#531
targets «يأتي في الكنى» — none carries «لم يكتب بعد».
dist_phrase is imported from tmp/455/D/numbering455.py (arwords to 999 —
break 456 lies up to ~756 entries before entry 7265). Parts A/B/C arwords
agree with D's on their shared ranges (verified by the coordinator before
assembly); the assembler rebuilds every span with D's dist_phrase, so the
canonical text reaches all 16 notes.

FIX 2 (assembler): city of 7363 هزال بن يزيد «المدينة» -> «غير مذكورة»
(coordinator §1: body IW 7856 and Taqrib entry 7282 name no city; «المدينة»
was inferred from his son's delivered record 7270 «صحابي نزل المدينة» —
a description of the son, not the father; precedent 7337).
FIX 3 (assembler): box death of مسلم in 7361's talamid «غير مذكورة» ->
«261 هـ» (governing delivered record 15, مسلم بن الحجاج, batch 1; the
body names him bare «مسلم» first among the talamid and he is unmistakably
the author of al-Sahih; applied to BOTH the trimmed box entry and the
full-list entry).
FIX 4 (assembler): the deferred clause (part-A wording) is added to the
numbering notes of 7358-7365 (parts C/D lack it; parts A/B carry it — B in
its own «والمدخلان المؤجلان» wording, left untouched per coordinator §6):
«والمداخل المؤجلة بالاسم في الدفعة 7275 الهرمزان المؤجل 256 و7277 هرمي بن
عبد الله بن رفاعة المؤجل 257» inserted after the covered clause and before
«و<name> هذا هو الجديد».

Coordinator notes (for the audit, NOT assembly blockers — verify455 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson). Expected audit tallies (from full field reads):
  jarh 8 literal / 5 formulated (7352, 7358, 7361, 7362, 7364 — Ibn Hibban
  in al-Thiqat alone) / 3 not mentioned (7350, 7356, 7363); hadith 5 with
  text (7350, 7351, 7352, 7355, 7357) / 2 by topic (7358, 7363) / 9
  without; deaths 3 numeric (7353: 66, 7354: 241, 7361: 235) / 0 textual /
  13 not mentioned.
- Numbering notes carry 76 breaks (#456-#531); history is the canonical
  HISTORY_455 in all 16. Covered clause present in every note (7269 <-220,
  7274 <-502); deferred clause present in every note (A-form in A/C/D,
  B-form in B).
- 7350's chain is [النبي محمد، هانئ بن يزيد، يزيد بن المقدام] hi=1
  (7350 has the Prophet as a thabit shaykh — audit450 FIX 11 precedent:
  a Sahabi who narrated from the Prophet); 7363 likewise carries النبي
  محمد as a thabit shaykh. 7356's chain is the 2-node [7356, الصبي بن
  معبد] hi=0 (no shaykh — 6320/6591/6076/6165 precedent).
- Survey corrections (coordinator-verified from live bodies): 7351
  talamid 2 not 3 (سليمان/عمر بن يثربي one man); 7354 talamid 23 not 24;
  7358 talamid 8 not 9; 7360 shuyukh 23 not 24, talamid 13 not 14; 7361
  talamid 15 named + a group of unnamed Isbahanis, not 17; 7364 shuyukh
  14 not 15, talamid 7 not 8.
- Tail form: all 16 notes carry the batch tail «والأجسام حية من مسح 455
  ونص التقريب حي من الشاملة 496 و497 و498» (part A appends «والأجسام
  7837 و7838 مستخرجة من مسح 454»; part B's 7356 appends the four
  bracketed referrals of entry 7272) — per survey455.md line 112.
- 7337's distinction vs هانئ البربري (delivered batch 454) cites ENTRY
  7266 only («المدخل 7266 في الدفعة 455»); the narrator number is 7351
  (survey 455). NOT corrected here: delivered batches are never modified;
  the entry reference is unambiguous (entry 7266 IS هانئ البربري = 7351)
  and is recorded as such in audit_batch455.md section 7.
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
    with open(os.path.join(ROOT, "tmp", "455", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "455", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7350, 7366)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7350, 7366)}, set(full_lists)

# Canonical HISTORY_453 = HISTORY_452 + 2 sentences (7803 + 7240) — the
# reconstruction below is copied verbatim from assemble453.py (proven).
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

# FIX 2 — city of 7363 هزال بن يزيد «المدينة» -> «غير مذكورة» (coordinator §1:
# body IW 7856 and Taqrib entry 7282 name no city; «المدينة» was inferred
# from his son's delivered record 7270 «صحابي نزل المدينة» — a description
# of the son, not the father; precedent 7337).
_rec63 = [r for r in records if r["n"] == 7363][0]
assert _rec63.get("city") == "المدينة", ("7363 city", _rec63.get("city"))
_rec63["city"] = "غير مذكورة"
print("FIX2 7363: city المدينة -> غير مذكورة")

# FIX 3 — box death of مسلم in 7361's talamid «غير مذكورة» -> «261 هـ»
# (governing delivered record 15, مسلم بن الحجاج, batch 1; applied to BOTH
# the trimmed box entry and the full-list entry).
_rec61 = [r for r in records if r["n"] == 7361][0]
_box61 = [x for x in _rec61["talamid"] if x["name"] == "مسلم"]
assert len(_box61) == 1 and _box61[0]["death"] == "غير مذكورة", (7361, _box61)
_box61[0]["death"] = "261 هـ"
_fl61 = [x for x in full_lists["7361"]["talamid"] if x["name"] == "مسلم"]
assert len(_fl61) == 1 and _fl61[0]["death"] == "غير مذكورة", (7361, _fl61)
_fl61[0]["death"] = "261 هـ"
print("FIX3 7361 talamid مسلم: death غير مذكورة -> 261 هـ (box + full list)")

# FIX 4 — the deferred clause (part-A wording) is added to the numbering
# notes of 7358-7365 (parts C/D lack it; parts A/B carry it — B in its own
# «والمدخلان المؤجلان» wording, left untouched per coordinator §6).
COVERED_CLAUSE = ("والمداخل المغطاة في الدفعة 7269 هدبة بن خالد مغطى بالراوي 220 "
                  "و7274 الهرماس بن زياد مغطى بالراوي 502")
DEFERRED_CLAUSE_A = ("والمداخل المؤجلة بالاسم في الدفعة 7275 الهرمزان المؤجل 256 "
                     "و7277 هرمي بن عبد الله بن رفاعة المؤجل 257")
DEFERRED_CLAUSE_B = ("والمدخلان المؤجلان بالاسم في الدفعة 7275 الهرمزان المؤجل 256 "
                     "و7277 هرمي بن عبد الله بن رفاعة المؤجل 257")
for rec in records:
    _num = rec["alerts"][0]
    if rec["n"] in range(7358, 7366):
        assert DEFERRED_CLAUSE_A not in _num["note"] and DEFERRED_CLAUSE_B not in _num["note"], (rec["n"], "deferred clause already present")
        assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing for FIX4")
        _num["note"] = _num["note"].replace(COVERED_CLAUSE, COVERED_CLAUSE + " " + DEFERRED_CLAUSE_A, 1)
        print(f"FIX4 {rec['n']}: deferred clause added to numbering note")

# النبي محمد as a shaykh: ONLY 7350 and 7363 carry him, both thabit
# (coordinator §1/§3 — both are Sahabis who narrated from the Prophet;
# audit450 FIX 11 precedent). No other record has him, and no record has
# رسول الله as a shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "رسول الله" not in _names, (rec["n"], _names)
    if rec["n"] in (7350, 7363):
        _hits = [x for x in rec["shuyukh"] if x["name"] == "النبي محمد"]
        assert len(_hits) == 1 and _hits[0]["status"] == "thabit", (rec["n"], _hits)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)
# FIX 2b — canonical fracture clauses from BREAKS_455.json directly
# (FIX 1, 454: #525 carries the corrected «في الجزء ج» text in the JSON; the
# drafts still carry «في الجزء ب», so FIX 2b rewrites every span. No
# target-text updates this batch: #529's target is covered (684); #530/#531
# targets «يأتي في الكنى»; #476/#480/#520 still «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num455D', os.path.join(ROOT, "tmp", "455", "D", "numbering455.py"))
num455D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num455D)
dist_phrase = num455D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "455", "BREAKS_455.json"), encoding="utf-8"))
_BREAKS_454 = json.load(open(os.path.join(ROOT, "tmp", "454", "BREAKS_454.json"), encoding="utf-8"))
assert len(_BREAKS) == 76 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 531
assert {k: v for k, v in _BREAKS.items() if int(k) <= 528} == _BREAKS_454, "BREAKS_455 must extend BREAKS_454 with exactly #529/#530/#531"
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], "BREAKS_455['525'] must carry the corrected الجزء ج text (FIX 1, 454)"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #529's target
# is covered (684), #530/#531 targets «يأتي في الكنى», so none of them
# carries «لم يكتب بعد».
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
assert len(FRACTURES) == 76 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 531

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

# Tails (455): every note carries the batch tail «والأجسام حية من مسح 455
# ونص التقريب حي من الشاملة 496 و497 و498» (survey455.md line 112); part A
# appends «والأجسام 7837 و7838 مستخرجة من مسح 454» and part B's 7356
# appends the four bracketed referrals of entry 7272 — both kept as written.
for rec in records:
    _num = rec["alerts"][0]
    assert "والأجسام حية من مسح 455 ونص التقريب حي من الشاملة 496 و497 و498" in _num["note"], (rec["n"], "batch tail missing")
    if rec["n"] in range(7350, 7354):
        assert _num["note"].endswith("والأجسام 7837 و7838 مستخرجة من مسح 454"), (rec["n"], "part A tail suffix")
    elif rec["n"] == 7356:
        assert "وفي مدخل التقريب نفسه أربع إحالات معقوفة" in _num["note"], (rec["n"], "part B 7356 tail suffix")

# FIX 7 — the numbering-note tail must carry NO slash; '/' is in the
# visible-field scan's BAD set (443 FIX 7 precedent). All 16 notes already
# use the no-slash tail («الشاملة 495» / «495 و496» / «496»); the deslash
# pass is a guard.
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

# FIX 8 — covered clause present for BOTH covered entries (7269 <-220,
# 7274 <-502) in every numbering note, and the deferred clause present in
# every note (A-form in A/C/D, B-form in B — B's wording left untouched).
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    assert DEFERRED_CLAUSE_A in _num["note"] or DEFERRED_CLAUSE_B in _num["note"], (rec["n"], "deferred clause missing")
print("FIX8: covered clause present (7269 <-220, 7274 <-502) and deferred clause present in every note")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7350: (7265, 6549, 7837, 496, 716, 1288), 7351: (7266, 6550, 7838, 496, 716, 1288),
    7352: (7267, 6551, 7839, 496, 716, 1288), 7353: (7268, 6552, 7840, 496, 716, 1288),
    7354: (7270, 6554, 7842, 497, 716, 1288), 7355: (7271, 6555, 7843, 497, 716, 1288),
    7356: (7272, 6556, 7844, 497, 716, 1288), 7357: (7273, 6558, 7848, 497, 715, 1290),
    7358: (7276, 6560, 7851, 497, 716, 1291), 7359: (7278, 6561, 7852, 497, 717, 1291),
    7360: (7279, 6562, 7853, 497, 717, 1291), 7361: (7280, 6563, 7854, 498, 717, 1291),
    7362: (7281, 6564, 7855, 498, 717, 1291), 7363: (7282, 6565, 7856, 498, 717, 1291),
    7364: (7283, 6566, 7857, 498, 717, 1291), 7365: (7284, 6567, 7858, 498, 717, 1291),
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
    # History: the draft history span must be the canonical HISTORY_454.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_455 + " و" or note[s:e].rstrip() == HISTORY_455, (n, "draft history is not canonical HISTORY_455")
    # FIX 2b — rebuild the break span from BREAKS_454.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_454.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 532)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 532)), (n, "breaks not sorted after FIX 2c")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 76, (n, note.count("الكسر"))
    # covered clause present for BOTH covered entries (7256 <-1266,
    # 7258 <-894); no deferred clause in this batch.
    assert COVERED_CLAUSE in note, (n, "covered clause missing")
    assert DEFERRED_CLAUSE_A in note or DEFERRED_CLAUSE_B in note, (n, "deferred clause missing")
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

# HISTORY_454 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_454 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_455 + " و" or list(spans)[0].rstrip() == HISTORY_455, "history span is not canonical"
print("HISTORY_455 identical in all 16 (HISTORY_454 + 5 sentences)")

out = os.path.join(ROOT, "data", "batch455.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch455_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE455 OK")

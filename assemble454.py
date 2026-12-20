#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble454.py — assembles data/batch454.json + data/full_lists_archive/batch454_full.json
from the four part drafts (A: 7334-7337, B: 7338-7341, C: 7342-7345, D: 7346-7349).

Composition (tmp/454/survey454.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7247-7264 (18 named entries)
= 16 new (7334-7349) + 2 covered (7256 هاشم بن القاسم أبو النضر <-1266;
7258 هاشم بن هاشم <-894) + 0 deferred by name.
Offsets from live heads: TK = entry-716 throughout; IW = TK+1287 to TK 6547,
then +1288 from TK 6548 (break #528); Shamela 495 (7247-7251), 496 (7252-7264).
One new break in 454: #528 (IW 7835, إحالة هانئ بن نيار أبو بردة إلى الكنى —
target أبو بردة بن نيار 439, covered in batch 27). Live IW heads 7818-7836
consecutive TK 6531-6548 apart from that break page, no NONE/BLOCKED.
Boundary 455 settled in survey454.md (survey455.md already written): 16
entries 7265-7280 = 16 new 7350-7365 + 2 covered + 2 deferred by name
(first estimate; coverage of 7267-7280 checked in survey 455).
Deferrals after 454: 253 active, next #256 (unchanged — 0 deferred here).

Numbering: HISTORY_454 = HISTORY_453 + 1 sentence (break #528; stored file
tmp/454/HISTORY_454.txt asserted byte-identical to the constructed text).
Break clauses rebuilt from tmp/454/BREAKS_454.json directly (FIX 2b, 441
precedent); the file extends BREAKS_453.json with exactly #528 (73 items,
keys 456-528). «لم يكتب بعد» survives only in #476/#480/#520 (correct,
carried verbatim); #528's target is covered (439), so it carries no
«لم يكتب بعد». FIX 1 (coordinator, before assembly): BREAKS_454.json['525']
was corrected upstream («في الجزء ب» -> «في الجزء ج», 7311 in tmp/452/C);
the assembler rebuilds break clauses from the JSON directly, so the
corrected text reaches all 16 notes (the drafts still carry «الجزء ب» —
FIX 2b prints for every record).
dist_phrase is imported from tmp/454/D/numbering454.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 842
entries before entry 7264). Parts A/B/C arwords stop at 828/832/839
(respectively) but agree with D's on their shared ranges (verified by the
coordinator before assembly: B/C/D agree 3-832, no disagreements); the
assembler rebuilds every span with D's dist_phrase, so the canonical text
reaches all 16 notes.

FIX 4 (assembler): ELEVEN box-death corrections, all by DIRECT READ of the
governing delivered record (tmp/454/coverage403_check.py + subsequence
resolution; exact-name matching alone missed them — 379/382 lesson):
 7342 shuyukh بشر بن بكر التنيسي «غير مذكورة» -> «ت 205 هـ» (gov 1254,
 full «بشر بن بكر البجلي أبو عبد الله التنيسي», unique in the universe);
 7342 shuyukh عتاب بن بشير «غير مذكورة» -> «ت 190 هـ» (gov 5153,
 full «عتاب ابن بشير ... الجزري», unique; CAVEAT: 5153's own 22 talamid
 do not reciprocate هاشم بن القاسم بن شيبة — no nisba conflict, era fits,
 accepted on the unique-name rule, recorded here);
 7342 talamid ابن ماجه «غير مذكورة» -> «273 هـ» (gov 62 — the 455-notes
 FIX 2, coordinator-confirmed);
 7342 talamid عبد الله بن محمد بن أبي الدنيا «غير مذكورة» -> «ت 281 هـ»
 (gov 1662, full «... ابن عبيد ابن أبي الدنيا ... صاحب التصانيف المشهورة»,
 unique; box drops «بن عبيد»);
 7343 shuyukh أبو عصمة نوح بن أبي مريم «غير مذكورة» -> «173 هـ» (gov 7302,
 batch 452 — the open issue (2); record 7302 was not delivered when part C
 was written);
 7343 shuyukh شبل بن عباد «غير مذكورة» -> «148 هـ وقيل بعد ذلك» (gov 3825,
 reciprocal TRUE: هاشم بن مخلد in 3825's talamid);
 7343 shuyukh طلحة بن عمرو «غير مذكورة» -> «سنة 152 هـ» (gov 4053,
 reciprocal TRUE: هاشم بن مخلد in 4053's talamid);
 7343 talamid أحمد بن محمد بن شبويه «غير مذكورة» -> «ت 230 هـ» (gov 1410,
 full «أحمد بن محمد بن ثابت بن عثمان الخزاعي المروزي», record name itself
 carries «ابن شبويه»; unique);
 7345 talamid أبو بشر جعفر بن أبي وحشية «غير مذكورة» -> «125 هـ» (gov 157,
 kunya أبو بشر matches the box name; unique);
 7346 talamid محمد بن ربيعة الكلابي «غير مذكورة» -> «ت بعد 190 هـ» (gov 6273,
 full «محمد ابن ربيعة الكلابي الكوفي ابن عم وكيع», unique; CAVEAT: 6273's
 own 25 shuyukh do not reciprocate هانئ بن عثمان — no nisba conflict, era
 fits, accepted on the unique-name rule, recorded here);
 7347 talamid سالم الأفطس «غير مذكورة» -> «ت 132 هـ» (gov 3404, reciprocal
 TRUE via subsequence: هانئ بن قيس in 3404's shuyukh).
NOT fixed (adjudicated, documented): 7339 الربيع بن بدر الجعفي — the only
 delivered الربيع بن بدر is 3168 السعدي (ت 178 هـ), but the body says
 الجعفي (nisba CONFLICT) and 3168's own shuyukh/talamid contain no هاشم بن
 البريد at all — identity unproven, death stays «غير مذكورة»; 7339 محمد بن
 كثير الكوفي — delivered محمد بن كثير records are 1319 الصنعاني (ت 216 هـ)
 and 1320 العبدي (ت 223 هـ), neither الكوفي, and «محمد بن كثير الكوفي»
 occurs elsewhere only as a box name with death «غير مذكورة» — no governing
 record, death stays «غير مذكورة»; 7340 سابق بن ناجية — gov 3393 exists but
 its death field is None (empty), so «غير مذكورة» is correct; 7345 عبد الله
 بن الشخير — gov 317 says «غير مذكورة في الترجمة», same meaning, unified
 form kept; 7343 محمد بن مقاتل / محمد بن موسى — ambiguous (two / many
 candidates), stay «غير مذكورة»; 7343 عبد العزيز بن مسلم — stays DROPPED
 from the boxes (open issue (1): two possible records 1080/4914, unproven
 identity; documented in القائمتان).
Each fix is applied to BOTH the trimmed box entry and the full-list entry.

FIX 6b (assembler — tail unification, open issue (6)): parts C and D wrote the
batch-level tail «ونص التقريب حي من الشاملة 495 و496», but their entries lie
wholly on Shamela 496 (C: 7255/7257/7259/7260; D: 7261-7264) — on the 453
precedent (tails follow the part's entry range: A 494, B 494 و495, C/D 495)
the tail is corrected to «ونص التقريب حي من الشاملة 496» for 7342-7349.
Part A keeps «والأجسام حية من مسح 453 و454 ونص التقريب حي من الشاملة 495»
(body 7818 was fetched live in survey 453 — part A §10: not shortened);
part B keeps «والأجسام حية من مسح 454 ونص التقريب حي من الشاملة 495 و496»
(its entries span both pages: 7251 on 495, 7252-7254 on 496).

Coordinator notes (for the audit, NOT assembly blockers — verify454 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson). Expected audit tallies (from full field reads):
  jarh 9 literal / 5 formulated (7344, 7345, 7346, 7347, 7348 — Ibn Hibban
  in al-Thiqat alone) / 2 not mentioned (7335, 7338); hadith 4 with text
  (7336, 7338, 7345, 7346) / 1 by topic (7347) / 11 without; deaths 1
  numeric (7342: 260) / 1 textual (7348: «مات على رأس المائة») / 14 not
  mentioned.
- Numbering notes carry 73 breaks (#456-#528); history is the canonical
  HISTORY_454 in all 16. Covered clause present in every note (7256 <-1266,
  7258 <-894); NO deferred clause in any note (0 deferred in 454).
- 7335's chain is the 2-node [7335, البخاري] hi=0 (no shaykh — 6320/6591/
  6076/6165 precedent). 7337's distinction vs هانئ البربري is cited by
  ENTRY number 7266 only (part A §4) — the narrator number (7351, survey
  455) is reviewed at 455 assembly, not here. 7348's talmid يحيى بن أبي
  عمرو السيباني carries the «إن كان محفوظا» qualifier in its القائمتان
  note (part D §2).
- Survey corrections (coordinator-verified from live bodies): 7339 talamid
  16 not 17; 7342 talamid 18 not 19.
- Tail form after FIX 6b: A «من مسح 453 و454 ... الشاملة 495»; B «من مسح
  454 ... الشاملة 495 و496»; C/D «من مسح 454 ... الشاملة 496».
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
    with open(os.path.join(ROOT, "tmp", "454", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "454", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7334, 7350)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7334, 7350)}, set(full_lists)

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

# FIX 4 — eleven box-death corrections (see header docstring for the direct-read
# evidence of each). Applied to BOTH the trimmed box entry and the full-list entry.
FIX4 = {
    (7342, "shuyukh", "بشر بن بكر التنيسي"): "ت 205 هـ",
    (7342, "shuyukh", "عتاب بن بشير"): "ت 190 هـ",
    (7342, "talamid", "ابن ماجه"): "273 هـ",
    (7342, "talamid", "عبد الله بن محمد بن أبي الدنيا"): "ت 281 هـ",
    (7343, "shuyukh", "أبو عصمة نوح بن أبي مريم"): "173 هـ",
    (7343, "shuyukh", "شبل بن عباد"): "148 هـ وقيل بعد ذلك",
    (7343, "shuyukh", "طلحة بن عمرو"): "سنة 152 هـ",
    (7343, "talamid", "أحمد بن محمد بن شبويه"): "ت 230 هـ",
    (7345, "talamid", "أبو بشر جعفر بن أبي وحشية"): "125 هـ",
    (7346, "talamid", "محمد بن ربيعة الكلابي"): "ت بعد 190 هـ",
    (7347, "talamid", "سالم الأفطس"): "ت 132 هـ",
}
for (n, kind, name), new_death in sorted(FIX4.items()):
    rec = [r for r in records if r["n"] == n][0]
    box_hits = [x for x in rec[kind] if x["name"] == name]
    assert len(box_hits) == 1, (n, kind, name, "box hits", len(box_hits))
    assert box_hits[0]["death"] == "غير مذكورة", (n, kind, name, "box death already set", box_hits[0]["death"])
    box_hits[0]["death"] = new_death
    fl_hits = [x for x in full_lists[str(n)][kind] if x["name"] == name]
    assert len(fl_hits) == 1, (n, kind, name, "full-list hits", len(fl_hits))
    assert fl_hits[0]["death"] == "غير مذكورة", (n, kind, name, "full-list death already set", fl_hits[0]["death"])
    fl_hits[0]["death"] = new_death
    print(f"FIX4 {n} {kind} {name}: death غير مذكورة -> {new_death}")
print(f"FIX4: {len(FIX4)} box deaths corrected (box + full list)")

# No record in 454 has النبي محمد / رسول الله as a shaykh (verified by the
# coordinator before assembly) — the 452 FIX 12 precedent does not apply.
for rec in records:
    assert "النبي محمد" not in [x["name"] for x in rec["shuyukh"]], (rec["n"], rec["shuyukh"])
    assert "رسول الله" not in [x["name"] for x in rec["shuyukh"]], (rec["n"], rec["shuyukh"])
# FIX 2b — canonical fracture clauses from BREAKS_454.json directly
# (FIX 1: #525 carries the corrected «في الجزء ج» text in the JSON; the
# drafts still carry «في الجزء ب», so FIX 2b rewrites every span. No
# target-text updates this batch: #528's target is covered (439);
# #476/#480/#520 still «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num454D', os.path.join(ROOT, "tmp", "454", "D", "numbering454.py"))
num454D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num454D)
dist_phrase = num454D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "454", "BREAKS_454.json"), encoding="utf-8"))
_BREAKS_453 = json.load(open(os.path.join(ROOT, "tmp", "453", "BREAKS_453.json"), encoding="utf-8"))
assert len(_BREAKS) == 73 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 528
assert {k: v for k, v in _BREAKS.items() if int(k) <= 527} == _BREAKS_453, "BREAKS_454 must extend BREAKS_453 with exactly #528"
assert "في الجزء ج" in _BREAKS["525"] and "في الجزء ب" not in _BREAKS["525"], "BREAKS_454['525'] must carry the corrected الجزء ج text (FIX 1)"
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #528's target
# is covered (439), so it carries no «لم يكتب بعد».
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
assert len(FRACTURES) == 73 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 528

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

# FIX 6b — tail unification (open issue (6)): parts C and D wrote the
# batch-level tail «ونص التقريب حي من الشاملة 495 و496», but their entries
# lie wholly on Shamela 496 — corrected to «ونص التقريب حي من الشاملة 496».
# Part A keeps «من مسح 453 و454 ... الشاملة 495»; part B keeps «من مسح 454
# ... الشاملة 495 و496» (its entries span both pages).
for rec in records:
    _num = rec["alerts"][0]
    if rec["n"] in range(7342, 7350):
        _old = "ونص التقريب حي من الشاملة 495 و496"
        assert _num["note"].count(_old) == 1, (rec["n"], "C/D tail not found once")
        _num["note"] = _num["note"].replace(_old, "ونص التقريب حي من الشاملة 496", 1)
        print(f"FIX6b {rec['n']}: tail Shamela 495 و496 -> 496")
    elif rec["n"] in range(7334, 7338):
        assert "والأجسام حية من مسح 453 و454 ونص التقريب حي من الشاملة 495" in _num["note"], (rec["n"], "part A tail")
    else:
        assert "والأجسام حية من مسح 454 ونص التقريب حي من الشاملة 495 و496" in _num["note"], (rec["n"], "part B tail")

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

# FIX 8 — covered clause present for BOTH covered entries (7256 <-1266,
# 7258 <-894) in every numbering note. NO deferred clause in this batch
# (0 deferred by name in 454): assert the deferred-clause form is absent.
COVERED_CLAUSE = ("المداخل المغطاة في الدفعة 7256 هاشم بن القاسم أبو النضر "
                  "مغطى بالراوي 1266 و7258 هاشم بن هاشم مغطى بالراوي 894")
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    assert "والمؤجل بالاسم في الدفعة" not in _num["note"], (rec["n"], "unexpected deferred clause")
print("FIX8: covered clause present (7256 <-1266, 7258 <-894) and no deferred clause in every note")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7334: (7247, 6531, 7818, 495, 716, 1287), 7335: (7248, 6532, 7819, 495, 716, 1287),
    7336: (7249, 6533, 7820, 495, 716, 1287), 7337: (7250, 6534, 7821, 495, 716, 1287),
    7338: (7251, 6535, 7822, 495, 716, 1287), 7339: (7252, 6536, 7823, 496, 716, 1287),
    7340: (7253, 6537, 7824, 496, 716, 1287), 7341: (7254, 6538, 7825, 496, 716, 1287),
    7342: (7255, 6539, 7826, 496, 716, 1287), 7343: (7257, 6541, 7828, 496, 716, 1287),
    7344: (7259, 6543, 7830, 496, 716, 1287), 7345: (7260, 6544, 7831, 496, 716, 1287),
    7346: (7261, 6545, 7832, 496, 716, 1287), 7347: (7262, 6546, 7833, 496, 716, 1287),
    7348: (7263, 6547, 7834, 496, 716, 1287), 7349: (7264, 6548, 7836, 496, 716, 1288),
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
    assert note[s:e].rstrip() == HISTORY_454 + " و" or note[s:e].rstrip() == HISTORY_454, (n, "draft history is not canonical HISTORY_454")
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
    assert sorted(_nums) == list(range(456, 529)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 529)), (n, "breaks not sorted after FIX 2c")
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
    assert NEW_SENTENCE_7835 in note, (n, "no #528 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 73, (n, note.count("الكسر"))
    # covered clause present for BOTH covered entries (7256 <-1266,
    # 7258 <-894); no deferred clause in this batch.
    assert COVERED_CLAUSE in note, (n, "covered clause missing")
    assert "والمؤجل بالاسم في الدفعة" not in note, (n, "unexpected deferred clause")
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
assert list(spans)[0].rstrip() == HISTORY_454 + " و" or list(spans)[0].rstrip() == HISTORY_454, "history span is not canonical"
print("HISTORY_454 identical in all 16 (HISTORY_453 + 1 sentence)")

out = os.path.join(ROOT, "data", "batch454.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch454_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE454 OK")

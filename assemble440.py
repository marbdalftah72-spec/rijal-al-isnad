#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble440.py — assembles data/batch440.json + data/full_lists_archive/batch440_full.json
from the four part drafts (A: 7110-7113, B: 7114-7117, C: 7118-7121, D: 7122-7125).

Composition (tmp/440/survey440.md, verified independently by the survey
coordinator with direct reads): entries 6982-7000 = 16 new (7110-7125)
+ 2 covered (6992 موسى بن عقبة بن أبي عياش الأسدي مولى آل الزبير <-235,
batch15 record 235 + audit15 line 63; 6994 موسى بن علي بن رباح اللخمي
أبو عبد الرحمن المصري <-1054, batch65 record 1054 + audit65 line 102
«التقريب 6994» صراحةً) + 1 deferred by name (#250: 6991 موسى بن أبي عثمان
الكوفي, no numbered TK tarjama — IW 7550 is TK 6281 التبان, IW 7551 is
TK 6282 عقبة, nothing between; coverage found no record). No new break
inside the range; the numbering notes carry breaks #456-#509 (54).
Offsets from live heads: TK = entry-709 through 6990, then entry-710
from 6992 (6991 has no tarjama); IW = TK+1269 throughout the batch;
Shamela 478 (6982-6992), 479 (6993-7000).

Numbering: HISTORY_440 as drafted is the CUMULATIVE file (HISTORY_439 +
5 new sentences: 6991 deferral, 7022 deferral, breaks #510-#515,
translation 6318 without entry, break #516) — but the BINDING dating
decision for batch 440 (coordinator, survey440.md + assembly task) is
that the notes carry ONLY the new sentence inside this batch's range:
the 6991 deferral. The 7022 / #510-#515 / 6318 / #516 sentences concern
entries AFTER this batch's range (7022-7031) and enter the notes of the
batch that reaches them (441), on the delivered 439 precedent (its
history carried #509 and 6973 only). FIX 2 below strips the four
out-of-range sentences from all 16 notes and unifies the history to the
canonical HISTORY_439 + 6991 sentence. Break clauses are rebuilt from
tmp/440/BREAKS_439.json directly (not from the parts' numbering.py
FRACTURES lists — delivered 439 notes match BREAKS_439.json, not those
lists, per part-D note); FIX 2b unifies part C's #500/#501 variants to
the canonical clauses.

FIX 2 (assembler, dating decision): strip the four out-of-range history
sentences (7022 deferral; IW 7586-7591 breaks #510-#515; TK 6318
without entry; IW 7596 break #516) from all 16 numbering notes.
FIX 2b (assembler): part C drafted #500/#501 in the 439 C/D variants
(#500 «إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان هدفه يأتي في
ترجمة عبد الملك بن قتادة» / #501 drops «في الجزء أ») — unified to the
canonical BREAKS_439.json clauses by rebuilding the whole break span
from the template (A/B/D already match it exactly, 0 diffs).
FIX 2c (assembler, defensive): break clauses sorted numerically
(439 precedent — part D had swapped #509 before #508; here all 16
were already sorted, verified before assembly).
FIX 4 (assembler, box-death fixes — governing records read directly by
the coordinator in their main batch files; box majorities do NOT
override the governing record, 439 FIX 4 precedent):
  - 7113 عيسى بن يونس (box+full): «غير مذكورة» -> «ت 187 هـ» (governing
    166, batch11 — عيسى بن يونس بن أبي إسحاق السبيعي الكوفي؛ the other
    two عيسى بن يونس records are chronologically impossible as this
    talmid: الطرسوسي 5835, 11th tabaqa; ابن أبان 1598, d. 264 — the
    talmid of a man who died 144 can only be the السبيعي).
  - 7113 عون بن عبد الله بن عتبة بن مسعود (full): «غير مذكورة» ->
    «مات قبل سنة عشرين ومائة» (governing 711, batch44).
  - 7113 عبد الرحمن بن عبد الله المسعودي (full): «غير مذكورة» ->
    «ت 160 هـ» (governing 973, batch60 — عبد الرحمن بن عبد الله بن
    عتبة المسعودي).
  - 7113 عبد الرحمن بن محمد المحاربي (full): «غير مذكورة» ->
    «ت 195 هـ» (governing 1159, batch71).
  - 7113 أبو زهير عبد الرحمن بن مغراء (full): «غير مذكورة» ->
    «ت بضع وتسعين ومائة» (governing 1179, batch72 — full confirms
    the kunya أبو زهير).
  - 7113 عمر بن علي بن مقدم (full): «غير مذكورة» -> «ت 190 هـ»
    (governing 1136, batch70 — عمر بن علي بن عطاء بن مقدم المقدمي).
  - 7113 مبارك بن سعيد الثوري (full): «غير مذكورة» -> «ت 180 هـ»
    (governing 1131, batch70 — مبارك بن سعيد بن مسروق الثوري).
  - 7113 مندل بن علي (full): «غير مذكورة» ->
    «مات سنة سبع أو ثمان وستين ومائة» (governing 7029, batch433).
  - 7112 عبد الله بن عيسى بن عبد الرحمن بن أبي ليلى (full):
    «غير مذكورة» -> «مات سنة 130» (governing 4428, batch272 —
    confirmed by 4428's shuyukh including موسى بن عبد الله بن يزيد
    الخطمي himself).
  - 7117 أبو حازم سلمة بن دينار (box+full): «ت 140 هـ» -> «ت 133 هـ»
    (governing 831, batch52 — سلمة بن دينار أبو حازم الأعرج؛ the
    86-box majority for 140 does NOT override the governing record,
    on the سليمان بن بلال (177 vs 47x 172) and الدراوردي (187 vs 90x
    186) precedents of 439 FIX 4).
  - 7117 إبراهيم بن عبد الله بن حنين (full): «غير مذكورة» ->
    «مات بعد المائة وقيل سنة بضع عشرة ومائة» (governing 680, batch42
    — part B quoted this death then chose «غير مذكورة» from the box
    count; the governing record governs).
  - 7117 موسى بن أعين الجزري (full): «ت 177 هـ» ->
    «ت 175 أو 177 هـ» (governing 1097, batch68 — the disjunctive
    qualifier may not be dropped, same class as هشام بن سعد below).
  - 7117 أبان بن صالح (full): «غير مذكورة» -> «ت في حدود 110 هـ»
    (governing 1741, batch107).
  - 7117 عمر بن الحكم بن ثوبان (full): «غير مذكورة» -> «ت 117 هـ»
    (governing 5485, batch338 — confirmed by 5485's talamid
    including موسى بن عبيدة الربذي).
  - 7117 علي بن مجاهد (full): «غير مذكورة» -> «ت بعد 180 هـ»
    (governing 5415, batch334 — confirmed by 5415's shuyukh
    including موسى بن عبيدة الربذي).
  - 7119 هشام بن سعد المدني (box+full): «ت 160 هـ» ->
    «ت 160 هـ أو قبلها» (governing 1037, batch64 — the «أو قبلها»
    qualifier may not be dropped).
  Verified correct, no fix: 7112 خيثمة الأسدي «مات بعد سنة 80 هـ وقيل
  85 هـ» (governing 600 verbatim; الأسدي/الجعفي nisba difference
  documented in part-A notes); 7117 محمد بن كعب القرظي «ت 120 هـ»
  (governing 700 «مات سنة 120 هـ وقيل قبل ذلك» — same year, the
  book's established rendering, 67x); 7117 محمد بن عمرو بن عطاء
  «ت نحو 120 هـ» (governing 750 «مات في حدود سنة 120 هـ» — نحو =
  في حدود, 19x); 7117 إياس بن سلمة «ت 119 هـ» (governing 762 «مات
  سنة 119 هـ وهو ابن سبع وسبعين سنة» — the age clause is not a death
  qualifier); 7117 عبد الرحمن بن أبي سعيد «ت 112 هـ» (governing 4721
  «مات سنة اثنتي عشرة ومائة» — same year); 7117 علقمة بن مرثد
  «ت 120 هـ» (governing 742 «مات سنة 120 هـ»); 7117 محمد بن القاسم
  الأسدي «ت 207 هـ» (governing 6543 كاو — confirmed by 6543's
  shuyukh including موسى بن عبيدة; the الآخر 6544 is a different
  man); 7117 عبد الله بن رافع «غير مذكورة» (governing 4265 المخزومي
  — confirmed by 4265's talamid including موسى بن عبيدة; the
  الحضرمي 4266 is a different man); 7122 إسحاق بن كعب البغدادي
  «غير مذكورة» (governing 1931 is إسحاق بن كعب بن عجرة, killed at
  al-Harra 63 — a different man); 7124 مفضل بن يونس «مات سنة ثمان
  وسبعين ومائة» (governing 7017 الجعفي verbatim — the body gives no
  nisba; the الكناني 7018 is a tamyiz «مقبول» entry, so the famous
  thiqa الجعفي is the referent); 7114 عبد الله بن محمد بن وهب
  الدينوري «غير مذكورة» (no governing record; 30x غير مذكورة vs 8x
  308 — majority, not tie as part B counted); 7114 محمد بن الحسن بن
  قتيبة «غير مذكورة» (no governing record; plurality 14x, no
  majority); 7113 القاسم بن عبد الرحمن بن عبد الله بن مسعود
  «غير مذكورة» (the fuzzy candidate 734 is القاسم بن عبد الرحمن
  الدمشقي مولى آل أبي سفيان — a DIFFERENT man; no governing record
  for the Kufi grandson of Ibn Mas'ud); 7122 محمد بن عبيد المحاربي
  «غير مذكورة» (the fuzzy candidate 6456 النخاس narrated from موسى
  بن عمير العنبري 7121, not القرشي — a different relation); 7117
  علي بن صالح «غير مذكورة» (ambiguous between 1041 بن حي, 151, and
  5388 المكي العابد, غير مذكورة — the body gives no nisba, so the
  conservative default stands).

Coordinator notes (for the audit, NOT assembly blockers — verify440 will check):
- 7110: 1+1, no cut; jarh «غير مذكور» (240-char body, no critic);
  hadith بلا نص (his hadith is in his brother Mus'ab's tarjama);
  no death; distinction from 7109 in an alert.
- 7111: 6+5, no cut; jarh ملفوظ (النسائي «لا بأس به»); hadith بلا نص;
  father among shuyukh; aunt Ruqayya among shuyukh.
- 7112: 6+6 (full 10+12); jarh ملفوظ (ابن معين «ثقة», العجلي,
  الدارقطني); hadith بلا نص; father 312 covered; خيثمة FIX 4 note.
- 7113: 6+6 (full 12+22); jarh ملفوظ (ابن المديني/أحمد/ابن معين/
  العجلي/أبو زرعة/أبو حاتم/النسائي); hadith بلا نص; death 144;
  «ويقال ابن عبد الرحمن» in an alert; target of break #510 (NOT in
  440 notes — enters the batch that reaches entry 7027).
- 7114: 6+6 (full 7+11); jarh ملفوظ (أبو حاتم «صدوق», النسائي
  «لا بأس به»); «يغرب» is descriptive per the settled rule (alert);
  hadith بلا نص; father is the Halabi al-Antaki, NOT 945/4711.
- 7115: 6+6 (full 20+31); jarh ملفوظ (النسائي «ثقة»/«لا بأس به»,
  ابن أبي حاتم «صدوق ثقة»); hadith بلا نص; death 258; father among
  shuyukh; shaykh مؤمل بن إسماعيل covered <-1272.
- 7116: 1+3, no cut; jarh ملفوظ (ابن معين «لا أرى به بأسا»,
  النسائي «ليس به بأس»); hadith بنصه (tasbih hadith, full text) +
  second hadith by topic (thunder); death 175.
- 7117: 6+6 (full 34+32); jarh ملفوظ (mass condemnation: القطان/
  أحمد/البخاري/ابن معين/ابن المديني/أبو زرعة/أبو حاتم/الترمذي/
  النسائي); hadith بنصه (four short matns); death 153 (alert
  documents al-Haytham 152); «ولا سيما في عبد الله بن دينار» alert;
  irsal from Jabir via his brother is an alert, not a box status.
- 7118: 6+4, no cut; jarh مصوغ (أبو حاتم «كوفي شيخ», سفيان «نعم
  الشيخ كان», ابن حبان — no rank word; cf. 7104/439); hadith بلا نص;
  distinction from deferred 6991 (#250) in an alert; his father
  «أبو عثمان» is a shaykh box.
- 7119: 2+1, no cut; jarh «غير مذكور» (311-char body, no critic);
  hadith بلا نص; 6 alerts (at the cap); his son Harun his only talmid.
- 7120: 1+1 from the hadith chain itself (no «روى عن/عنه» lists in
  the body — documented in the القائمتان alert); jarh مصوغ (ابن حبان
  + al-Tirmidhi grading the HADITH حسن غريب مرسل, not the narrator);
  hadith بنصه («ما نحل والد ولدا أفضل من أدب حسن»); father 501,
  grandfather 500, son 254 all covered.
- 7121: 4+5, no cut; jarh ملفوظ (ابن معين/أبو حاتم/ابن نمير/الخطيب
  «ثقة», أبو زرعة «لا بأس به»); hadith بنصه (Wa'il ibn Hujr);
  distinction from 7122/7123 in an alert.
- 7122: 6+6 (full 9+11); jarh ملفوظ (ابن معين «ليس بشيء», ابن نمير/
  أبو زرعة/الدارقطني «ضعيف», أبو حاتم «ذاهب الحديث كذاب», النسائي
  «ليس بثقة»); hadith بلا نص; tamyiz distinction in an alert.
- 7123: 1+1, no cut; jarh «غير مذكور» (122-char body, no critic);
  hadith بلا نص; shaykh «أبوه» (no name in the body) on delivered
  precedent batch121 #1944 (box shaykh «أبوه»).
- 7124: 2+5, no cut; jarh ملفوظ (الحضرمي «وكان ثقة»); hadith بنصه
  (Maymuna's hadith, full isnad + matn); death 183; target of break
  #514 (NOT in 440 notes); مفضل بن يونس = الجعفي (FIX 4 note).
- 7125: 6+5 (full 8+5); jarh ملفوظ (النسائي «ثقة», ابن معين
  identification); hadith بلا نص; target of break #511 (NOT in 440
  notes); the bracketed «موسى ابن فروان» after his entry is NOT a
  break (no IW page) — documented in an alert without brackets.
- Preliminary coordinator recount (verify at audit by full reads):
  jarh ملفوظ 11 (7111, 7112, 7113, 7114, 7115, 7116, 7117, 7121,
  7122, 7124, 7125) / مصوغ 2 (7118, 7120) / غير مذكور 3 (7110,
  7119, 7123). Hadith بنصه 5 (7116, 7117, 7120, 7121, 7124) /
  بموضوعه 0 / بلا نص 11. Deaths بسنة 5 (7113 ت 144، 7115 ت 258،
  7116 ت 175، 7117 ت 153، 7124 ت 183) / نصية 0 / غير مذكورة 11.
- ALERTS: 80 total (A 19, B 21, C 20, D 20); 7115, 7117, 7119, 7125
  have 6 alerts, the 6th is the generic «وفيات الصناديق» boilerplate
  (381/382 convention).
- Numbering notes carry 54 breaks (#456-#509); history carries the
  6991 sentence only (FIX 2).
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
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
    with open(os.path.join(ROOT, "tmp", "440", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "440", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7110, 7126)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7110, 7126)}, set(full_lists)

# Canonical HISTORY_440 for the notes: HISTORY_439 + the 6991 sentence
# ONLY (FIX 2 — the binding dating decision: sentences about entries
# after this batch's range do not enter this batch's notes).
HISTORY_439 = open(os.path.join(ROOT, "tmp", "439", "HISTORY_439.txt"), encoding="utf-8").read().strip()
HISTORY_440_FILE = open(os.path.join(ROOT, "tmp", "440", "HISTORY_440.txt"), encoding="utf-8").read().strip()
OUT_OF_RANGE = [
    " ثم المدخل 7022 موسى بن هارون بن عبد الله الحمال بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 711 من المدخل 7023",
    " ثم أجسام إسلام ويب 7586 و7587 و7588 و7589 و7590 و7591 إحالات موسى الجهني وموسى الحناط وموسى الصغير وموسى الكبير وموسى القارئ وموسى عن شبل بن عباد المكي بلا أرقام تراجم فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1275 من الترجمة 6317",
    " ثم الترجمة 6318 موسى بلا مدخل تقريب فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 710 من المدخل 7029",
    " ثم جسم إسلام ويب 7596 وهم مؤمل بن عبد الرحمن بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1276 من الترجمة 6321",
]
HISTORY_440 = HISTORY_440_FILE
for s in OUT_OF_RANGE:
    assert HISTORY_440.count(s) == 1, ("out-of-range sentence not found exactly once", s[:60])
    HISTORY_440 = HISTORY_440.replace(s, "")
assert HISTORY_440 == HISTORY_439 + " ثم المدخل 6991 موسى بن أبي عثمان الكوفي بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 710 من المدخل 6992", "HISTORY_440 canonical mismatch"
assert "7022" not in HISTORY_440 and "6318" not in HISTORY_440 and "7596" not in HISTORY_440 and "7586" not in HISTORY_440
assert "ثم المدخل 6991 موسى بن أبي عثمان الكوفي" in HISTORY_440
print("FIX2: canonical HISTORY_440 = HISTORY_439 + 6991 sentence only (4 out-of-range sentences stripped)")

# FIX 2b — canonical fracture clauses from BREAKS_439.json directly.
_spec = importlib.util.spec_from_file_location(
    'num438', os.path.join(ROOT, "tmp", "438", "A", "numbering.py"))
num438 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num438)
dist_phrase = num438.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "440", "BREAKS_439.json"), encoding="utf-8"))
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    if num > 509:
        continue
    m = _CLAUSE_RE.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 54 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 509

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
# coordinator; see docstring). Applied to the box AND the full list.
FIX4 = [
    (7113, "عيسى بن يونس", "غير مذكورة", "ت 187 هـ"),
    (7113, "عون بن عبد الله بن عتبة بن مسعود", "غير مذكورة", "مات قبل سنة عشرين ومائة"),
    (7113, "عبد الرحمن بن عبد الله المسعودي", "غير مذكورة", "ت 160 هـ"),
    (7113, "عبد الرحمن بن محمد المحاربي", "غير مذكورة", "ت 195 هـ"),
    (7113, "أبو زهير عبد الرحمن بن مغراء", "غير مذكورة", "ت بضع وتسعين ومائة"),
    (7113, "عمر بن علي بن مقدم", "غير مذكورة", "ت 190 هـ"),
    (7113, "مبارك بن سعيد الثوري", "غير مذكورة", "ت 180 هـ"),
    (7113, "مندل بن علي", "غير مذكورة", "مات سنة سبع أو ثمان وستين ومائة"),
    (7112, "عبد الله بن عيسى بن عبد الرحمن بن أبي ليلى", "غير مذكورة", "مات سنة 130"),
    (7117, "أبو حازم سلمة بن دينار", "ت 140 هـ", "ت 133 هـ"),
    (7117, "إبراهيم بن عبد الله بن حنين", "غير مذكورة", "مات بعد المائة وقيل سنة بضع عشرة ومائة"),
    (7117, "موسى بن أعين الجزري", "ت 177 هـ", "ت 175 أو 177 هـ"),
    (7117, "أبان بن صالح", "غير مذكورة", "ت في حدود 110 هـ"),
    (7117, "عمر بن الحكم بن ثوبان", "غير مذكورة", "ت 117 هـ"),
    (7117, "علي بن مجاهد", "غير مذكورة", "ت بعد 180 هـ"),
    (7119, "هشام بن سعد المدني", "ت 160 هـ", "ت 160 هـ أو قبلها"),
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

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7110: (6982, 6273, 7542, 478, 709, 1269), 7111: (6983, 6274, 7543, 478, 709, 1269),
    7112: (6984, 6275, 7544, 478, 709, 1269), 7113: (6985, 6276, 7545, 478, 709, 1269),
    7114: (6986, 6277, 7546, 478, 709, 1269), 7115: (6987, 6278, 7547, 478, 709, 1269),
    7116: (6988, 6279, 7548, 478, 709, 1269), 7117: (6989, 6280, 7549, 478, 709, 1269),
    7118: (6990, 6281, 7550, 478, 709, 1269), 7119: (6993, 6283, 7552, 479, 710, 1269),
    7120: (6995, 6285, 7554, 479, 710, 1269), 7121: (6996, 6286, 7555, 479, 710, 1269),
    7122: (6997, 6287, 7556, 479, 710, 1269), 7123: (6998, 6288, 7557, 479, 710, 1269),
    7124: (6999, 6289, 7558, 479, 710, 1269), 7125: (7000, 6290, 7559, 479, 710, 1269),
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
    # FIX 2 — unify HISTORY to the canonical HISTORY_440 (439 + 6991 only).
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    # the draft history span must be the full cumulative file (all 5 new
    # sentences) — anything else means a part rewrote the history.
    # (e points at «الكسر 456», so the span ends with the joining « و».)
    assert note[s:e].rstrip() == HISTORY_440_FILE + " و" or note[s:e].rstrip() == HISTORY_440_FILE, (n, "draft history is not HISTORY_440 verbatim")
    note = note[:s] + HISTORY_440 + " و" + note[e:]
    # FIX 2b — rebuild the break span from BREAKS_439.json (canonical
    # cores + distances recomputed for this narrator's entry). This
    # unifies part C's #500/#501 variants to the canonical clauses.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_439.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 510)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 510)), (n, "breaks not sorted after FIX 2c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم المدخل 6991 موسى بن أبي عثمان الكوفي بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 710 من المدخل 6992" in note, (n, "no 6991 history sentence")
    # out-of-range history sentences must be gone from the whole note
    assert "7022" not in note and "6318" not in note and "7596" not in note and "7586" not in note, (n, "out-of-range history sentence survived")
    assert not re.search(r"الكسر 51[0-6]\b", note), (n, "break 510-516 in note")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 54, (n, note.count("الكسر"))
    # chain head in shuyukh (or the Prophet for the no-shuyukh abbreviation,
    # delivered precedent 1699: chain ['رسول الله', name], hi=1, shuyukh []).
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    # chain ends stay in the boxes (396 rule): first node in shuyukh,
    # last node in talamid, unless it is the centre itself or رسول الله.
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

# HISTORY_440 (canonical: HISTORY_439 + 6991 sentence only) identical in
# all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_440 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_440 + " و" or list(spans)[0].rstrip() == HISTORY_440, "history span is not canonical"
print("HISTORY_440 identical in all 16 (HISTORY_439 + 6991 sentence only)")

out = os.path.join(ROOT, "data", "batch440.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch440_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE440 OK")

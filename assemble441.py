#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble441.py — assembles data/batch441.json + data/full_lists_archive/batch441_full.json
from the four part drafts (A: 7126-7129, B: 7130-7133, C: 7134-7137, D: 7138-7141).

Composition (tmp/441/survey441.md, verified by the coordinator with direct
reads + live heads): entries 7001-7019 = 16 new (7126-7141) + 3 covered
(7002 موسى بن قريش بن نافع <-1638, batch102 record 1638 + audit102 lines
23/44 «مدخل 7002» صراحةً; 7010 موسى بن مسعود النهدي <-1279, batch79
record 1279 + audit79 line 124 «التقريب 7010» صراحةً; 7018 موسى بن نافع
الأسدي أبو شهاب الحناط الأكبر <-1089, batch68 record 1089 + audit68
lines 17-18/30 «التقريب 7018» صراحةً) + 0 deferred by name in range +
1 deferred by name AFTER the range (#251: 7022 موسى بن هارون بن عبد الله
الحمال, no numbered TK tarjama — IW 7580 is TK 6311 البردي <-7021,
IW 7581 is TK 6312 وردان <-7023, nothing between; coverage found no
record). No new break inside the range; the numbering notes carry breaks
#456-#516 (61) — #510-#516 enter the notes of this batch first, on the
delivered 439 precedent (#509 entered 439, not 438) and the explicit
survey440.md decision. Offsets from live heads: TK = entry-710 throughout
the batch; IW = TK+1269 throughout; Shamela 479 (7001-7009), 480
(7011-7019). IW 7597 head verified LIVE in survey 441: TK 6321 [تمييز]
مؤمل بن عبد الرحمن (rule 389).

Numbering: HISTORY_441 = HISTORY_440 verbatim (no new sentence in this
batch's range — asserted by cmp when the survey was written); the parts'
drafts already carry it verbatim. No FIX 2 stripping is needed in 441
(the 440 FIX 2 decision applied to 440 only: its four out-of-range
sentences are IN range for 441's notes because breaks #510-#516 enter
441's notes and the 7022 sentence explains the offset change at 7023).

FIX 2b (assembler): break clauses rebuilt from tmp/441/BREAKS_440.json
directly (not from the parts' numbering.py FRACTURES lists — delivered
440 notes match BREAKS_439.json, not those lists, per part-D note in 440);
with the #512/#513 target texts UPDATED to the written form, on the
delivered 439 precedent (its #507 clause was updated in the delivered
439 notes from «جديد متوقع في الدفعة 439» to «جديد في الدفعة 439 مكتوب
بالراوي 7095 في الجزء أ»): #512 «... وهو المدخل 7013 جديد في الدفعة
441 مكتوب بالراوي 7136 في الجزء د» (part A already did this; parts B/C/D
kept the file's «لم يكتب بعد» verbatim); #513 «... وهو المدخل 7004 جديد
في الدفعة 441 مكتوب بالراوي 7128 في الجزء أ» (part A already did this).
BREAKS_441.json is written with the two updated clauses for later batches.
FIX 2c (assembler, defensive): break clauses sorted numerically.

FIX 4 (assembler, box-death fixes — governing records read directly by
the coordinator in their main batch files; box majorities do NOT
override the governing record, 439/440 FIX 4 precedent):
  - 7137 عمر بن علي بن مقدم (full only): «غير مذكورة» -> «ت 190 هـ»
    (governing 1136, batch70 — عمر بن علي بن عطاء بن مقدم المقدمي;
    the SAME name was already fixed to ت 190 هـ in 440 FIX 4 for
    7113's full list; part C cited record 4398 «غير مذكورة» for it,
    but 4398 is عبد الله بن عقيل أبو عقيل الثقفي — the agent conflated
    the two dropped names in one sentence).
  - 7139 نعيم المجمر (box+full): «غير مذكورة» -> «عاش إلى قريب سنة
    120 هـ» (governing 752, batch47 — نعيم بن عبد الله المجمر, death
    «عاش إلى قريب سنة 120 هـ»; the 3194 boxes already render it this
    way, the 4 «غير مذكورة» boxes do not override the governing
    record).
  Verified correct, no fix (coordinator direct reads): 7138 أبو موسى
  الأشعري «ت 50 هـ» (governing 21 «50 هـ» — the 30 boxes with ت 42
  do not override); 7139 أبو أويس المدني «ت 167 هـ» (governing 4341
  «ت 167 هـ» — the single 169 box in record 995 does not override);
  7139 سعيد بن أبي هند «مات سنة 116 هـ وقيل بعدها» (governing 687
  verbatim); 7139 ثور بن زيد «ت 135 هـ» (governing 2310 «135 هـ»);
  7139 أبو بكر بن أبي سبرة «ت 162 هـ» (governing 1028); 7133 عيسى بن
  يونس «ت 187 هـ» (governing 166 السبيعي — 1598 ابن أبان d. 264 and
  5835 الطرسوسي 11th tabaqa are too late to be shaykh of a man d.
  246; same ruling as 440 FIX 4 for 7113); 7133 عطاء بن مسلم
  «ت 190 هـ» (governing 5293 عطاء بن مسلم الخفاف «نزيل حلب»);
  7133 يحيى بن سعيد العطار «قبل 198 هـ» (governing 1237 verbatim);
  7130 محمد بن طلحة التيمي «ت 180 هـ» (governing 6354 التيمي —
  6353 is the other محمد بن طلحة, «بعد المائة»); 7136 حفص بن سليمان
  الغاضري «ت 180 هـ» (governing 2787 القارئ الغاضري — 2788 المنقري
  is ت 130, a different man); 7137 عبدة بن سليمان «ت 188 هـ»
  (governing 172 الكلابي — 5030 المروزي 239, 5031 البصري 273);
  7137 شهر بن حوشب «مات سنة 112 هـ» (governing 623); 7127 عطية
  العوفي «ت 111 هـ» (governing 795 عطية بن سعد العوفي); 7127 مسلم
  البطين «غير مذكورة» (governing 6849 «غير مذكورة»); 7128 أبو سنان
  الشيباني «سنة 132 هـ» (governing 4012 ضرار بن مرة أبو سنان);
  7128 شريك بن عبد الله «177 هـ» (governing 138 النخعي); 7135
  أسامة بن زيد «ت ثلاث وخمسين ومائة هـ» (governing 926 «ثلاث وخمسين
  ومائة» — the ت/هـ wrapper is the book's established rendering);
  7136 إبراهيم التيمي «مات سنة 92 هـ وقيل 93 هـ وقيل 95 هـ»
  (governing 696 verbatim); 7133 أبو داود «ت 275 هـ» (governing 16
  أبو داود السجستاني «275 هـ»); 7133 أبو حاتم «ت 277 هـ» (governing
  63 أبو حاتم الرازي «277 هـ»); 7136 أبو أسامة حماد بن أسامة
  «ت 201 هـ» (no delivered record; 3 delivered boxes 1602/1611/1614
  all render ت 201 هـ); 7137 أبو عوانة «ت 176 هـ» (governing 240
  الوضاح بن عبد الله اليشكري «176 هـ»); 7134 أبو الزبير «ت 126 هـ»
  (governing 71 أبو الزبير المكي «126 هـ»); 7130 إسماعيل بن أبي حكيم
  «ت 130 هـ» (governing 1973); 7130 عقبة بن خالد «ت 188 هـ»
  (governing 5321 عقبة بن خالد بن عقبة السكوني — 2992 is his father
  خالد بن عقبة); 7133 الوليد بن مسلم «ت 195 هـ» (governing 140);
  7136 الوليد بن القاسم «ت 183 هـ» (governing 1231 — 5969 is his son
  القاسم بن الوليد); 7133 أبو المليح «ت 181 هـ» (governing 2648
  «مات سنة 181 هـ وقد جاوز التسعين» — same year, age clause dropped
  per the 440 إياس بن سلمة precedent); 7139 طلحة بن عبيد الله بن
  كريز «غير مذكورة» (governing 4051 «غير مذكورة»); 7137 أبو عقيل
  عبد الله بن عقيل «غير مذكورة» (governing 4398 «غير مذكورة»);
  7136 عبد الملك بن ميسرة «غير مذكورة» (governing 4986 «غير
  مذكورة»); 7136 هلال بن يساف / 7133 بقي بن مخلد / 7139 أبو مرة
  مولى عقيل / 7126 مطر بن حمران / 7126 محمد بن سليمان اليمامي /
  7130 عيسى بن سبرة / 7130 زياد بن علاثة / 7130 عاصم بن سويد —
  «غير مذكورة», no governing record found (3317/4077 also «غير
  مذكورة»); 7130 عبد الرحمن بن أبان «ت 108 هـ» (governing 688 «مات
  سنة 108 هـ»); 7130 ابن أبي ذئب «ت 159 هـ» (governing 110 «159 هـ»);
  7131 الواقدي «ت 207 هـ» (governing 1236); 7133 محمد بن حرب
  «ت 194 هـ» (governing 1150); 7133 شعيب بن إسحاق «ت 189 هـ»
  (governing 1155); 7133 عمر بن أيوب الموصلي «ت 188 هـ» (governing
  5472); 7133 أحمد بن سليمان الرهاوي «ت 261 هـ» (governing 1609);
  7133 القاسم بن الليث «ت 304 هـ» (governing 1679); 7133 محمد بن
  علي بن ميمون «ت 268 هـ» (governing 6488); 7133 أبو الأحوص محمد بن
  الهيثم «ت 279 هـ» (governing 1649); 7133 أحمد بن سيار «ت 268 هـ»
  (governing 1626); 7136 عبد الرحمن بن سابط «مات سنة ثماني عشرة
  ومائة» (governing 4714 verbatim); 7136 مروان بن معاوية «ت 193 هـ»
  (governing 169 «193 هـ»); 7136 يعلى بن عبيد «ت 209 هـ» (governing
  176 «209 هـ»); 7141 محمد بن كثير المصيصي «ت 216 هـ» (governing
  1319); 7140 مالك بن دينار «ت 130 هـ» (governing 797); 7138 عبد
  الله بن عباس «ت 68 هـ» (governing 17 «68 هـ»); 7140 أنس بن مالك
  «ت 93 هـ» (governing 4 «93 هـ»). Prefix-only «ت» differences
  (draft «ت 187 هـ» vs governing «187 هـ», etc.) are the book's
  established rendering, not errors (440 FIX 4).

FIX 5 (assembler): 7139 has SEVEN alerts (numbering + القائمتان + 2
تمييز + خال ثور + سنة الوفاة + وفيات الصناديق) — the render [:5] cap
would hide the 6th (سنة الوفاة) and 7th (وفيات الصناديق). Merge the
two تمييز alerts into ONE alert «التمييز عن موسى بن ميسرة العبدي
وموسى بن نافع المدني» (both notes kept verbatim, joined) → 6 alerts,
specific-first, generic «وفيات الصناديق» last (382 convention). No
content is dropped.

FIX 6 (assembler): part C ordered two boxes by fame, not by al-Mizzi
order — the book's convention (assemble440.py assert: box order follows
al-Mizzi order). 7136 shuyukh box [النخعي, عكرمة, سلمة, عبيد الله,
التيمي, عون] and talamid box [سفيان, يحيى, أبو معاوية, شريك, ابن نمير,
أبو أسامة] are reordered to full-list order; 7137 talamid box swaps
محمد بن فضيل / محمد بن عجلان to full-list order. The kept-names
enumerations in the «القائمتان» notes are reordered to match (the
dropped-names enumerations are already in full-list order).

Coordinator notes (for the audit, NOT assembly blockers — verify441 will check):
- 7126: 3+3, no cut; jarh «غير مذكور» (255-char body, no critic);
  hadith بلا نص (روى له ابن ماجه وحده).
- 7127: 6+6 (full 7+9); jarh ملفوظ; لقب عصفور الجنة; التمييز عن 7128.
- 7128: 5+6 (full 5+12); jarh ملفوظ (mass: ابن سعد/ابن المديني/ابن
  معين/أبو زرعة/البخاري/أبو حاتم/يعقوب بن سفيان/ابن عمار/ابن عيينة);
  hadith بنصه (حديث الحيس ونزول آية الحجاب); target of break #513.
- 7129: 1+1, no cut; jarh «غير مذكور» (303-char body); hadith بنصه
  (سؤال متى تنقطع معرفة العبد); شيخه محمد بن قيس بلا نسبة (6 سجلات
  بهذا الاسم كلها «غير مذكورة» — لا أثر للتعيين).
- 7130: 4+6 (full 4+9); jarh ملفوظ; أبوه محمد بن إبراهيم التيمي
  ←244 (survey said «جدّه» by slip — corrected by part B from the
  body «وأبيه محمد بن إبراهيم التيمي»); التمييز عن 7131/7132.
- 7131: 2+1, no cut; jarh «غير مذكور» (195-char tamyiz body);
  «تمييز» في full وحده لا في الاسم (سابقة 2694/2698/2733).
- 7132: 1+1, no cut; jarh «غير مذكور» (164-char body); hadith
  «روى له النسائي حديثا واحدا».
- 7133: 6+6 (full 21+31); jarh مصوغ (ابن حبان وحده «ذكره ابن حبان
  في كتاب الثقات» — no rank word; cf. 7118/440 مصوغ); death ت 246
  مع قول «أربعين» في تنبيه; city الرقة (سكنها ومات بها).
- 7134: 1+1, no cut; jarh ملفوظ (أبو داود «أخطأ يزيد بن هارون في
  اسمه» + الترمذي?) — recount at audit; تصحيح الاسم (الصواب صالح
  بن مسلم بن رومان) في تنبيه; حديث الصداق موقوف/مرفوع في تنبيه.
- 7135: 1+1, no cut; jarh مصوغ (ابن حبان + رواية البخاري في الأدب
  — no rank word); رمز «بخ» وحده في تنبيه.
- 7136: 6+6 (full 9+12); jarh ملفوظ; target of break #512; death
  «مات وهو ساجد» (بلا سنة — حرفية التقريب); الأعمش قرين في صندوق
  التلاميذ (في قائمة روى عنه عند المزي).
- 7137: 4+6 (full 4+11); jarh ملفوظ (أحمد/ابن معين/أبو حاتم +
  التقريب «صدوق لا يلتفت إلى الأزدي في تضعيفه»); التردد في اسم أبيه
  (المسيب أو السائب) في تنبيه.
- 7138: 2+2, no cut; jarh مصوغ (ابن حبان وحده «ذكره ابن حبان في
  الثقات»); hadith بنصه (حديث الباكية كاملًا + قول الترمذي حسن
  غريب); أبوه أبو موسى الأشعري شيخه.
- 7139: 6+5, no cut; jarh ملفوظ (ابن معين «ثقة»/النسائي/أبو حاتم
  «لا بأس به»/ابن حبان); death «ت بعد 130 هـ» من «مات بعد الثلاثين»
  (سابقة 5292/5363/6497); خال ثور بن زيد الديلي.
- 7140: 2+3, no cut; jarh «غير مذكور» (233-char tamyiz body);
  «ذكرناه للتمييز بينهما» في الجسم.
- 7141: 1+1, no cut; jarh مصوغ («ذكره ابن أبي حاتم في كتابه» —
  ذكر موثق على سابقة إثبات ذكر ابن حبان في الثقات); شيخه «أبوه» بلا
  اسم (سابقة 1944/121 و7123/440).
- Preliminary coordinator recount (verify at audit by full reads):
  jarh: ملفوظ 7134?/7127/7128/7136/7137/7139 + مصوغ 7133/7135/7138/
  7141 + غير مذكور 7126/7129/7131/7132/7140 — recount at audit.
  Hadith بنصه: 7128/7129/7138 (+7136?/7137?) — recount at audit.
  Deaths بسنة: 7130 ت 151، 7133 ت 246، 7139 ت بعد 130 — +7136 «مات
  وهو ساجد» نصية بلا سنة — recount at audit.
- ALERTS: total to count at assembly; 7134/7136/7137 have 6, 7139
  has 6 after FIX 5, the 6th is the generic «وفيات الصناديق»
  boilerplate (381/382 convention).
- Numbering notes carry 61 breaks (#456-#516); history is HISTORY_441
  (= HISTORY_440) verbatim in all 16.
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
    with open(os.path.join(ROOT, "tmp", "441", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "441", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7126, 7142)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7126, 7142)}, set(full_lists)

# Canonical HISTORY_441 for the notes: HISTORY_440 verbatim (no new
# sentence in this batch's range — asserted by cmp at survey time).
HISTORY_440 = open(os.path.join(ROOT, "tmp", "440", "HISTORY_440.txt"), encoding="utf-8").read().strip()
HISTORY_441 = open(os.path.join(ROOT, "tmp", "441", "HISTORY_441.txt"), encoding="utf-8").read().strip()
assert HISTORY_441 == HISTORY_440, "HISTORY_441 must equal HISTORY_440 (no new sentence in 441)"
print("HISTORY_441 == HISTORY_440 verified (no new sentence)")

# FIX 2b — canonical fracture clauses from BREAKS_440.json directly,
# with #512/#513 target texts updated to the written form (439 precedent).
_spec = importlib.util.spec_from_file_location(
    'num438', os.path.join(ROOT, "tmp", "438", "A", "numbering.py"))
num438 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num438)
dist_phrase = num438.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "441", "BREAKS_440.json"), encoding="utf-8"))
assert len(_BREAKS) == 61 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 516
_UPDATED = {
    512: 'إحالة موسى الصغير هدفه موسى بن مسلم الكوفي أبو عيسى الطحان وهو المدخل 7013 جديد في الدفعة 441 مكتوب بالراوي 7136 في الجزء د',
    513: 'إحالة موسى الكبير هدفه موسى بن أبي كثير الأنصاري وهو المدخل 7004 جديد في الدفعة 441 مكتوب بالراوي 7128 في الجزء أ',
}
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _CLAUSE_RE.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    text = _UPDATED.get(num, m.group(3))
    if num in _UPDATED:
        assert 'لم يكتب بعد' in m.group(3), (num, 'expected unwritten tail in template')
    FRACTURES.append((num, int(m.group(2)), text, int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 61 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 516
# write BREAKS_441.json (updated #512/#513) for later batches
_BREAKS_441 = dict(_BREAKS)
for num, text in _UPDATED.items():
    old = _BREAKS_441[str(num)]
    _BREAKS_441[str(num)] = old.replace('لم يكتب بعد', 'جديد في الدفعة 441 مكتوب بالراوي %d في الجزء %s' % (7136 if num == 512 else 7128, 'د' if num == 512 else 'أ'))
with open(os.path.join(ROOT, "tmp", "441", "BREAKS_441.json"), "w", encoding="utf-8") as f:
    json.dump(_BREAKS_441, f, ensure_ascii=False, indent=1)
print("WROTE tmp/441/BREAKS_441.json (#512/#513 updated to written form)")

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
    (7137, "عمر بن علي بن مقدم", "غير مذكورة", "ت 190 هـ"),
    (7139, "نعيم المجمر", "غير مذكورة", "عاش إلى قريب سنة 120 هـ"),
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

# FIX 5 — merge 7139's two تمييز alerts into one (7 -> 6 alerts).
rec7139 = [r for r in records if r["n"] == 7139][0]
assert len(rec7139["alerts"]) == 7, len(rec7139["alerts"])
_a = [a for a in rec7139["alerts"] if a["name"] == "التمييز عن موسى بن ميسرة العبدي"][0]
_b = [a for a in rec7139["alerts"] if a["name"] == "التمييز عن موسى بن نافع المدني"][0]
_merged = {"name": "التمييز عن موسى بن ميسرة العبدي وموسى بن نافع المدني",
           "note": _a["note"] + " " + _b["note"]}
_new_alerts = []
for a in rec7139["alerts"]:
    if a["name"] == "التمييز عن موسى بن ميسرة العبدي":
        _new_alerts.append(_merged)
    elif a["name"] == "التمييز عن موسى بن نافع المدني":
        continue
    else:
        _new_alerts.append(a)
rec7139["alerts"] = _new_alerts
assert len(rec7139["alerts"]) == 6, len(rec7139["alerts"])
assert rec7139["alerts"][-1]["name"] == "وفيات الصناديق"
print("FIX5 7139: two تمييز alerts merged into one (7 -> 6 alerts)")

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
    7126: (7001, 6291, 7560, 479, 710, 1269), 7127: (7003, 6293, 7562, 479, 710, 1269),
    7128: (7004, 6294, 7563, 479, 710, 1269), 7129: (7005, 6295, 7564, 479, 710, 1269),
    7130: (7006, 6296, 7565, 479, 710, 1269), 7131: (7007, 6297, 7566, 479, 710, 1269),
    7132: (7008, 6298, 7567, 479, 710, 1269), 7133: (7009, 6299, 7568, 479, 710, 1269),
    7134: (7011, 6301, 7570, 480, 710, 1269), 7135: (7012, 6302, 7571, 480, 710, 1269),
    7136: (7013, 6303, 7572, 480, 710, 1269), 7137: (7014, 6304, 7573, 480, 710, 1269),
    7138: (7015, 6305, 7574, 480, 710, 1269), 7139: (7016, 6306, 7575, 480, 710, 1269),
    7140: (7017, 6307, 7576, 480, 710, 1269), 7141: (7019, 6309, 7578, 480, 710, 1269),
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
    # History: the draft history span must be HISTORY_441 verbatim.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_441 + " و" or note[s:e].rstrip() == HISTORY_441, (n, "draft history is not HISTORY_441 verbatim")
    # FIX 2b — rebuild the break span from BREAKS_440.json (canonical
    # cores + distances recomputed for this narrator's entry, with
    # #512/#513 updated to the written form). This unifies parts B/C/D.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_440.json canonical text (+#512/#513 written form)")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 61, (n, note.count("الكسر"))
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

# HISTORY_441 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_441 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_441 + " و" or list(spans)[0].rstrip() == HISTORY_441, "history span is not canonical"
print("HISTORY_441 identical in all 16 (HISTORY_440 verbatim)")

out = os.path.join(ROOT, "data", "batch441.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch441_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE441 OK")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble439.py — assembles data/batch439.json + data/full_lists_archive/batch439_full.json
from the four part drafts (A: 7094-7097, B: 7098-7101, C: 7102-7105, D: 7106-7109).

Composition (tmp/439/survey439.md, verified independently by the survey
coordinator with direct reads): entries 6961-6981 = 16 new (7094-7109)
+ 4 covered (6972 موسى بن سهل بن قادم <-1554, batch97 record 1554 +
audit97 line 19 «الترجمة 6264 ... — المدخل 6972»; 6977 موسى بن طارق
اليماني <-1198, batch74 record 1198 + audit74 line 115 «التقريب 6977»;
6978 موسى بن طلحة بن عبيد الله <-616, batch38 record 616 + audit38
line 146 «التقريب 6978» + line 196 TK 6269; 6980 موسى بن أبي عائشة
الهمداني <-866, batch54 record 866 + audit54 line 18 «التقريب 6980»)
+ 1 deferred by name (#249: 6973 موسى بن سهل بن كثير البغدادي الوشاء,
no numbered TK tarjama — IW 7533 is TK 6264 قادم, IW 7534 is TK 6265
شيبة الحضرمي, nothing between; coverage found no record for كثير).
The covered entries CORRECT the 438 survey's boundary prediction that
6980 was the 16th new — the 16th new is 6981 موسى بن عبد الله بن إسحاق
<-7109. 6991 موسى بن أبي عثمان الكوفي is a deferral candidate #250 for
440 (no TK tarjama: IW 7550 TK 6281 التبان, IW 7551 TK 6282 عقبة);
6992 موسى بن عقبة is covered <-235 (batch15, direct read).
Offsets from live heads: TK = entry-708 through 6972, then entry-709
from 6974 (6973 has no tarjama); IW = TK+1268 until TK 6256 (IW 7524),
+1269 from TK 6257 (break #509); Shamela 476 (6961-6962), 477
(6963-6978), 478 (6979-6981).
New break #509 (IW 7525, referral موسى بن سروان, target موسى بن ثروان
= 6952 <-7087 in-batch 438). Break #507's target is now written here:
موسى بن سالم أبو جهضم = 6962 <-7095 (part A).

Numbering: HISTORY_439 identical across all 16 notes after FIX 2 below
(HISTORY_438 chain + 2 new sentences: #509 shift, 6973 shift).
54 fractures (#456-#509); arnum() must carry the 500-forms.

FIX 2 (assembler, before assembly): HISTORY_439 is NOT identical across
the four parts as drafted — part D's numbering.py carries a «cleaned»
wording that differs slightly from the canonical file
(tmp/439/HISTORY_439.txt, extracted verbatim from delivered 7078's note
+ the 2 new sentences; e.g. the cleaned version rewrites «رأسها الترجمة
6118»). All 16 notes are unified to the canonical file text; the facts
are identical. Asserted identical after assembly.
FIX 2b (assembler): the fracture clauses differ across parts (same class
as 438 FIX 2b — each part inherited a different delivered-438 phrasing):
  - #500: A/B «إحالة ملحان هدفه يأتي في ترجمة عبد الملك بن قتادة بن
    ملحان» / C/D «إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان هدفه
    يأتي في ترجمة عبد الملك بن قتادة». Unified to A/B (7078 canonical).
  - #501: A/B/D «...مكتوب بالراوي 7047 في الجزء أ» / C drops «في الجزء
    أ». Unified to the full form.
  - #502: A/B/D «هدفه عبد الملك بن قتادة بن ملحان مغطى بالراوي 4971» /
    C drops «بن ملحان». Unified to the full form.
  - #503: A/B/C «وهم منية هدفه منية أم يعلى بن منية والوهم تسميتها
    أباه» / D «...وأبو يعلى أمية ومنية أمه». Unified to A/B/C.
  - #504: A/B/C canonical / D carries the longer «جد محمد بن مسلم بن
    مهران في ترجمة مسلم بن المثنى» variant (same as 438 FIX 2b).
    Unified to canonical.
  - #506: A short (no variants) / B/C canonical (variants + «جديد في
    الدفعة 438 مكتوب بالراوي 7080 في الجزء أ») / D variants + «مغطى
    بالراوي 7080». Unified to B/C (438 FIX 2b canonical).
  - #508: A «مغطى بالراوي 7080 في هذه الدفعة» / B/C canonical / D
    «مغطى بالراوي 7080». Unified to B/C.
  - #505, #507, #509 are identical across all four parts — asserted,
    not changed. #507's target phrase is already updated to «جديد في
    الدفعة 439 مكتوب بالراوي 7095 في الجزء أ» in all parts.
FIX 5 (assembler, alert-count fix — part A drafted 7095 with SEVEN
alerts; the book's hard cap is 6, the 6th being the generic «وفيات
الصناديق», and the render cap [:5] would hide the 7th entirely):
  - 7095's weakest alert «عطاء بن السائب من أقرانه» («قال المزي عن عطاء
    بن السائب وهو من أقرانه») is DROPPED as an alert and its fact moved
    into the record's `aqran` field — the structurally correct place
    (render.py draws aqran as side boxes on the map page and a line on
    the details page; the field was empty in 7095's draft and unused in
    batch 438). All six load-bearing alerts stay: ترقيم، القائمتان، هدف
    الكسر 507، روايته عن ابن عباس مرسلة، تصحيح عبد الله بن عبيد الله بن
    عباس، وفيات الصناديق (last).
coordinator's direct read of the governing record in its main batch
file; the drafts' values are wrong per the governing records):
  - 7098 سعيد بن أبي هلال: draft «ت 135 هـ» -> «بعد الثلاثين ومائة»
    (governing record 912, batch56 — the 26-box majority for 135 does
    not override the governing record; 438 precedent: عفان 220).
  - 7108 الوليد بن مسلم: draft «ت 194 هـ» -> «ت 195 هـ» (governing
    record 140, batch9, death «195 هـ»).
  - 7107 محمد بن الحسن بن زبالة المخزومي: draft «ت 199 هـ» -> «قبل
    200 هـ» (governing record 6225, batch384; in the box AND the full
    list).
  - 7108 محمد بن الفيض الغساني: draft «ت 270 هـ» -> «غير مذكورة» (no
    governing record exists; archive+parts carry «غير مذكورة» 4x and no
    box anywhere carries 270 — 438 precedent: no majority -> «غير
    مذكورة», cf. سليم بن عامر / يعلى بن أمية).
  Verified correct, no fix: 7109 إسحاق بن عبد الله بن أبي طلحة «ت 132
  هـ» (governing 825, batch51); 7107 إبراهيم بن حمزة الزبيري «ت 230 هـ»
  (box majority 11 vs 2 vs 1, no governing record); 7100 العباس بن الوليد
  النرسي «غير مذكورة» (tie 1-1, full list only); 7100 عمر بن حفص بن غياث
  «ت 222 هـ» (governing 1376, batch85; full list only).

Coordinator notes (for the audit, NOT assembly blockers — verify439 will check):
- 7094: 2+1; 4 alerts; jarh ابن حبان وحده (مصوغ); hadith بلا نص
  («روى له النسائي» + حديثه في ترجمة جده); no death.
- 7095: 5+6 (full 5+10); 7 alerts; jarh ملفوظ (أحمد «ثقة»، ابن معين
  وأبو زرعة «ثقة»، أبو حاتم «صالح الحديث صدوق»); hadith بلا نص; target
  of break #507; mursal عن ابن عباس in the body.
- 7096: 2+3; 5 alerts; jarh ملفوظ (أحمد «ثقة» مرتين، أبو داود «لا بأس
  به»); hadith بنصه («من وجد عين ماله فهو أحق به...»); bracketed
  Shamela referral «يأتي في ابن المسيب» is NOT a break (no IW page).
- 7097: 2+2; 4 alerts; jarh «غير مذكور»; hadith بنصه (سكرات الموت);
  no death; do not confuse سرجس with سروان/ثروان.
- 7098: 6+4 (full 7+4); 5 alerts; jarh ابن حبان وحده (مصوغ); hadith
  بلا نص; FIX 4 سعيد بن أبي هلال.
- 7099: 1+1; 5 alerts; jarh ملفوظ (أبو حاتم «مجهول وأبوه مجهول»);
  hadith «روى له البخاري في الأدب» only (بلا نص); أبوه سعد مولى آل أبي
  بكر <-3465 (not 3464 الصحابي).
- 7100: 6+6 (full 27+9); 5 alerts; jarh ملفوظ (النسائي «لا بأس به»);
  hadith «روى له النسائي» only (بلا نص); no death.
- 7101: 1+3; 5 alerts; jarh ملفوظ (أبو زرعة «ثقة»); hadith بلا نص.
- 7102: 6+3 (full 8+3); 4 alerts; jarh مصوغ (ابن حبان + ابن يونس
  «قديم الموت...» descriptive); hadith بلا نص; death 163.
- 7103: 2+2; 5 alerts; jarh ملفوظ (النسائي «صالح الحديث»); «مستقيم
  الحديث إذا روى عن بقية» is descriptive per precedents 3607/221 but
  النسائي's rank-judgment already makes it ملفوظ; hadith بلا نص.
- 7104: 1+2; 5 alerts; jarh مصوغ (أبو حاتم وأبو زرعة «شيخ... لا يعلم
  روى عنه غيره» — classification, no rank-judgment; cf. 7065/437);
  hadith بنصه («من أصاب مالا من مأثم...»); city «بيروت» per 7089 precedent.
- 7105: 2+1; 5 alerts; jarh مصوغ (ابن حبان + ابن يونس «لم يروه...
  إلا ابن وهب» descriptive); hadith بنصه («تعوذوا بالله من الفقر...»).
- 7106: 0+1; 5 alerts; jarh ملفوظ (أحمد «أحاديث مناكير» — substantive
  judgment on his narrations, cf. 6633/410); hadith بنصه («من بدا أكثر
  من شهرين فهي أعرابية»); NO «روى عن» list in the body — chain is the
  2-node abbreviation [رسول الله, 7106] on delivered precedent 1699.
- 7107: 3+6; 5 alerts; jarh ملفوظ (أحمد «أحاديثه مناكير»، أبو حاتم
  «صالح الحديث»); hadith بلا نص; FIX 4 ابن زبالة.
- 7108: 6+6 (full 9+18); 6 alerts; jarh ملفوظ (أبو داود «لا يحدث
  عنه» — substantive; ابن عدي descriptive); hadith بلا نص; death 255;
  FIX 4 الوليد بن مسلم + محمد بن الفيض.
- 7109: 4+2; 5 alerts; jarh ابن حبان وحده (مصوغ); hadith بلا نص;
  16th new in the batch.
- Preliminary coordinator recount (verify at audit by full reads):
  jarh ملفوظ 9 (7095, 7096, 7099, 7100, 7101, 7103, 7106, 7107, 7108)
  / مصوغ 6 (7094, 7098, 7102, 7104, 7105, 7109) / غير مذكور 1 (7097).
  Hadith بنصه 5 (7096, 7097, 7104, 7105, 7106) / بموضوعه 0 / بلا نص 11.
  Deaths بسنة 2 (7102 ت 163، 7108 ت 255) / بلا سنة 0 / غير مذكورة 14.
- ALERTS: 80 total (A 20, B 20, C 19, D 21); 7108 has 6 alerts, the
  6th is the generic «وفيات الصناديق» boilerplate (381/382 convention).
- Numbering notes carry 54 breaks (#456-#509).
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "439", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "439", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7094, 7110)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7094, 7110)}, set(full_lists)

# FIX 5 — 7095: 7 alerts is over the hard cap of 6. The weakest alert
# («عطاء بن السائب من أقرانه») is dropped and its fact moved into the
# record's `aqran` field (rendered as side boxes on the map page and a
# line on the details page; the field was empty in the draft).
_r7095 = [r for r in records if r["n"] == 7095][0]
assert _r7095["aqran"] == [], _r7095["aqran"]
_peer = [a for a in _r7095["alerts"] if a["name"] == "عطاء بن السائب من أقرانه"]
assert len(_peer) == 1, _r7095["alerts"]
assert _peer[0]["note"].startswith("قال المزي عن عطاء بن السائب وهو من أقرانه")
_r7095["alerts"] = [a for a in _r7095["alerts"] if a["name"] != "عطاء بن السائب من أقرانه"]
_r7095["aqran"] = ["عطاء بن السائب"]
print("FIX5 7095: peer alert -> aqran ['عطاء بن السائب']; alerts now", len(_r7095["alerts"]))

# FIX 4 — box-death fixes (governing records read directly by the
# coordinator; see docstring). Applied to the box AND the full list.
FIX4 = [
    (7098, "سعيد بن أبي هلال", "ت 135 هـ", "بعد الثلاثين ومائة"),
    (7108, "الوليد بن مسلم", "ت 194 هـ", "ت 195 هـ"),
    (7107, "محمد بن الحسن بن زبالة المخزومي", "ت 199 هـ", "قبل 200 هـ"),
    (7108, "محمد بن الفيض الغساني", "ت 270 هـ", "غير مذكورة"),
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

# Canonical HISTORY_439 (verbatim file, extracted from delivered 7078's
# note + the 2 new sentences) — FIX 2.
with open(os.path.join(ROOT, "tmp", "439", "HISTORY_439.txt"), encoding="utf-8") as f:
    HISTORY_439 = f.read()
assert HISTORY_439.startswith("وكان في أول الدفعة 417"), "HISTORY_439 head"
assert "ثم جسم إسلام ويب 7525 إحالة موسى بن سروان في ترجمة موسى بن ثروان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1269 من الترجمة 6257" in HISTORY_439
assert "ثم المدخل 6973 موسى بن سهل بن كثير البغدادي الوشاء بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 709 من المدخل 6974" in HISTORY_439
assert "ثم جسم إسلام ويب 7516 إحالة موسى بن حمزة بن أنس بن مالك بلا رقم ترجمة" in HISTORY_439

# FIX 2b — canonical fracture clauses (#500-#504, #506, #508).
F500_CANON = "إحالة ملحان هدفه يأتي في ترجمة عبد الملك بن قتادة بن ملحان"
F500_CD = "إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان هدفه يأتي في ترجمة عبد الملك بن قتادة"
F501_CANON = "إحالة منصور بن صفية هدفه منصور بن عبد الرحمن الحجبي وهو المدخل 6904 جديد في الدفعة 436 مكتوب بالراوي 7047 في الجزء أ"
F501_C = "إحالة منصور بن صفية هدفه منصور بن عبد الرحمن الحجبي وهو المدخل 6904 جديد في الدفعة 436 مكتوب بالراوي 7047"
F502_CANON = "إحالة المنهال في ترجمة عبد الملك بن قتادة هدفه عبد الملك بن قتادة بن ملحان مغطى بالراوي 4971"
F502_C = "إحالة المنهال في ترجمة عبد الملك بن قتادة هدفه عبد الملك بن قتادة مغطى بالراوي 4971"
F503_CANON = "وهم منية هدفه منية أم يعلى بن منية والوهم تسميتها أباه"
F503_D = "وهم منية هدفه منية أم يعلى بن منية وأبو يعلى أمية ومنية أمه"
F504_CANON = "إحالة مهران أبو المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853"
F504_D = "إحالة مهران أبو المثنى جد محمد بن مسلم بن مهران في ترجمة مسلم بن المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853"
F505_CANON = "إحالة مهند بن عبد الرحمن تقدم في مهدي هدفه مهدي بن عبد الرحمن وهو المدخل 6931 جديد في الدفعة 437 مكتوب بالراوي 7071 في الجزء ج"
F506_CANON = "إحالة موسى بن أنس بن مالك ويقال موسى بن فلان بن أنس بن مالك ويقال موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ"
F506_A = "إحالة موسى بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ"
F506_D = "إحالة موسى بن أنس بن مالك ويقال موسى بن فلان بن أنس بن مالك ويقال موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى بالراوي 7080"
F507_CANON = "وهم موسى بن جهضم هدفه موسى بن سالم أبو جهضم وهو المدخل 6962 جديد في الدفعة 439 مكتوب بالراوي 7095 في الجزء أ"
F508_CANON = "إحالة موسى بن حمزة بن أنس بن مالك في ترجمة موسى بن فلان بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ"
F508_A = "إحالة موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى بالراوي 7080 في هذه الدفعة"
F508_D = "إحالة موسى بن حمزة بن أنس بن مالك في ترجمة موسى بن فلان بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى بالراوي 7080"
F509_CANON = "إحالة موسى بن سروان هدفه موسى بن ثروان وهو المدخل 6952 جديد في الدفعة 438 مكتوب بالراوي 7087 في الجزء ب"

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7094: (6961, 6253, 7521, 476, 708, 1268), 7095: (6962, 6254, 7522, 476, 708, 1268),
    7096: (6963, 6255, 7523, 477, 708, 1268), 7097: (6964, 6256, 7524, 477, 708, 1268),
    7098: (6965, 6257, 7526, 477, 708, 1269), 7099: (6966, 6258, 7527, 477, 708, 1269),
    7100: (6967, 6259, 7528, 477, 708, 1269), 7101: (6968, 6260, 7529, 477, 708, 1269),
    7102: (6969, 6261, 7530, 477, 708, 1269), 7103: (6970, 6262, 7531, 477, 708, 1269),
    7104: (6971, 6263, 7532, 477, 708, 1269), 7105: (6974, 6265, 7534, 477, 709, 1269),
    7106: (6975, 6266, 7535, 477, 709, 1269), 7107: (6976, 6267, 7536, 477, 709, 1269),
    7108: (6979, 6270, 7539, 478, 709, 1269), 7109: (6981, 6272, 7541, 478, 709, 1269),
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
    # FIX 2 — unify HISTORY_439 to the canonical file text.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_439 + " و" + note[e:]
    # FIX 2b — unify fracture clauses #500-#504, #506, #508.
    # (assembler, batch 439): each variant is replaced ONLY when the
    # canonical clause is absent — F501_C is a PREFIX of F501_CANON, so
    # an unguarded replace duplicates «في الجزء أ» in notes that already
    # carry the canonical form (caught by the coordinator's post-assembly
    # read: 12 records carried «في الجزء أ في الجزء أ»).
    p = part_of[n]
    if F500_CANON not in note and F500_CD in note:
        note = note.replace(F500_CD, F500_CANON)
    assert F500_CANON in note, (n, "#500 clause missing or variant")
    if F501_CANON not in note and F501_C in note:
        note = note.replace(F501_C, F501_CANON)
    assert F501_CANON in note, (n, "#501 clause missing or variant")
    assert "في الجزء أ في الجزء أ" not in note, (n, "#501 duplicated")
    if F502_CANON not in note and F502_C in note:
        note = note.replace(F502_C, F502_CANON)
    assert F502_CANON in note, (n, "#502 clause missing or variant")
    if F503_CANON not in note and F503_D in note:
        note = note.replace(F503_D, F503_CANON)
    assert F503_CANON in note, (n, "#503 clause missing or variant")
    if F504_CANON not in note and F504_D in note:
        note = note.replace(F504_D, F504_CANON)
    assert F504_CANON in note, (n, "#504 clause missing or variant")
    assert F505_CANON in note, (n, "#505 clause missing or variant")
    if F506_CANON in note:
        pass
    elif p == "A" and F506_A in note:
        note = note.replace(F506_A, F506_CANON)
    elif p == "D" and F506_D in note:
        note = note.replace(F506_D, F506_CANON)
    else:
        raise AssertionError((n, "#506 clause missing or variant"))
    assert F506_CANON in note, (n, "#506 canonical not applied")
    assert F507_CANON in note, (n, "#507 clause missing or variant (target must be 7095)")
    assert "جديد متوقع في الدفعة 439" not in note, (n, "#507 still carries the old 'متوقع' wording")
    if F508_CANON in note:
        pass
    elif p == "A" and F508_A in note:
        note = note.replace(F508_A, F508_CANON)
    elif p == "D" and F508_D in note:
        note = note.replace(F508_D, F508_CANON)
    else:
        raise AssertionError((n, "#508 clause missing or variant"))
    assert F508_CANON in note, (n, "#508 canonical not applied")
    assert F509_CANON in note, (n, "#509 clause missing or variant")
    # FIX 2c — break clauses in numeric order. Part D drafted #509 before
    # #508 (7106-7109); the numbering note must list the breaks 456->509
    # in order. Sort the clause span (first «والكسر 456» to «والمدخل قبله»)
    # by break number; the tail (neighbours/covered/deferred) stays after.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 510)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 510)), (n, "breaks not sorted after FIX 2c")
    assert "مغطى بالراوي 7080" not in note, (n, "#506/#508 still use مغطى for the in-batch target")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم جسم إسلام ويب 7525 إحالة موسى بن سروان في ترجمة موسى بن ثروان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1269 من الترجمة 6257" in note, (n, "no #509 history sentence")
    assert "ثم المدخل 6973 موسى بن سهل بن كثير البغدادي الوشاء بلا ترجمة مرقمة في تهذيب الكمال فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 709 من المدخل 6974" in note, (n, "no 6973 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 54, (n, note.count("الكسر"))
    assert "بين المدخلين 6964 و6965" in note, (n, "no #509 (6964, 6965) brackets")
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

# HISTORY_439 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_439 differs across records: {len(spans)} variants"
print("HISTORY_439 identical in all 16 (canonical file wording)")

out = os.path.join(ROOT, "data", "batch439.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch439_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE439 OK")

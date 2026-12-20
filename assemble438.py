#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble438.py — assembles data/batch438.json + data/full_lists_archive/batch438_full.json
from the four part drafts (A: 7078-7081, B: 7082-7085, C: 7086-7089, D: 7090-7093).

Composition (tmp/438/survey438.md, verified independently by the survey
coordinator with direct reads): entries 6940-6960 = 16 new (7078-7093)
+ 5 covered (6940 مورق بن مشمرج <-610; 6943 موسى بن إسماعيل المنقري
<-124; 6944 موسى بن أعين <-1097; 6955 موسى بن جعفر الكاظم <-905,
batch56 record 905 + audit56 line 52; 6959 موسى بن داود الضبي <-1278,
batch79 record 1278 + audit79 line 117 «التقريب 6959») + 0 deferred by
name + 3 new breaks (#506 IW 7503 referral of موسى بن أنس variants,
target 6945 new in this batch <-7080; #507 IW 7514 wahm موسى بن جهضم,
target موسى بن سالم أبو جهضم = entry 6962, new in 439; #508 IW 7516
referral of موسى بن حمزة, target 6945 new in this batch <-7080).
The last two covered entries CORRECT the 437 survey's prediction that
6958 was the 16th new — the 16th new is 6960 موسى بن دهقان <-7093.
Offsets from live heads: TK = entry-708 throughout (6941->6233 ...
6960->6252); IW = TK+1265 until TK 6237 (IW 7502), +1266 from TK 6238
(break #506), +1267 from TK 6248 (break #507), +1268 from TK 6249
(break #508); Shamela 475 (6940-6946), 476 (6947-6960).
Break #509 (IW 7525, referral موسى بن سروان, target موسى بن ثروان
= 6952 <-7087 in-batch 438) sits between TK 6256/6257, beyond 438's
range — belongs to 439's numbering history, noted for 439's survey.

Numbering: HISTORY identical across all 16 notes after FIX 2 below;
fracture bodies identical after normalising per-narrator distance phrases.
53 fractures (#456-#508); arwords extended to 600 in C (break 456 is
532 entries before 6954) — audit_checks438.py arnum() must carry the
500-forms (3-538 clean on the 437 arnum).

FIX 2 (assembler, before assembly): HISTORY_438 is NOT identical across
the four parts as drafted — the inherited HISTORY_437 wording differs
(same class as 437 FIX 2: e.g. B/C drop «الترجمة» after «رأسها» in the
6823 clause and drop «في ترجمة منصور بن عبد الرحمن الحجبي» from the
7454 clause; B adds «مولى ابن عمر» to the 6915 clause; B/C/D write the
7473 wahm as «وهم منية ... مدخلا واحدا» where A writes «وهم منية أم
يعلى بن منية ... مدخلا آخر»; D rewrites the 6830/6831 and 7378/7379
clauses; and D appends a covered-entries clause «ثم المداخل المغطاة
في الدفعة 438 هي ...» at the end of HISTORY, duplicating the
per-narrator tail clause). All 16 notes are unified to Part A's
canonical wording (tmp/438/A/numbering.py HISTORY_438); the facts are
identical in all wordings (A's wording is the delivered-437 canonical).
Asserted identical after assembly.
FIX 2b (assembler): the new FRACTURE clauses differ across parts:
  - #504: D carries the longer «جد محمد بن مسلم بن مهران في ترجمة
    مسلم بن المثنى» variant (same as 437 FIX 2b); unified to the
    canonical «إحالة مهران أبو المثنى هدفه مسلم بن المثنى مغطى
    بالراوي 6853».
  - #506: A «إحالة موسى بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو
    المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ» /
    B/D add the «ويقال موسى بن فلان ... ويقال موسى بن حمزة ...» variants
    but end «مغطى (في هذه الدفعة) بالراوي 7080» / C carries both the
    variants AND the «جديد في الدفعة 438 مكتوب بالراوي 7080» pattern.
    Unified to C's wording — the most complete, and the only one
    following the #505 precedent («جديد في الدفعة ... مكتوب بالراوي»)
    for an in-batch target; «مغطى بالراوي» is the book's phrasing for
    targets covered by EARLIER batches, not for a record written here.
  - #508: A/B/D end «مغطى بالراوي 7080 (في هذه الدفعة)» for the SAME
    in-batch target; C writes «وهو المدخل 6945 جديد في الدفعة 438
    مكتوب بالراوي 7080 في الجزء أ» with the «في ترجمة موسى بن فلان
    بن أنس بن مالك» detail. Unified to C's wording.
  - #505 and #507 are identical across all four parts (verified by
    direct read of the four numbering.py files); asserted, not changed.
NO FIX 4 (no box-death fix): every disputed box death was verified by
the coordinator's direct read of the governing record in its main batch
file and is already the correct value in the drafts:
  - عبد العزيز بن محمد الدراوردي ت 187 هـ (record 195; majority said
    186, 90 vs 17)
  - سليمان بن بلال ت 177 هـ (record 1059; majority said 172, 47 vs 20)
  - عامر بن يحيى المعافري «مات قبل سنة عشرين ومائة» (record 4118)
  - إبراهيم بن سعيد الجوهري «ت في حدود 250 هـ» (record 1531; majority
    said 249, 12)
  - مسلمة بن عبد الملك «مات سنة 120 هـ أو بعدها» (record 6867)
  - صفوان بن عمرو الحمصي الصغير «غير مذكورة» (record 3978 — NOT the
    الكبير 937 ت 155 هـ; the الصغير sits in 7082's full list, dropped
    by trim, documented in «القائمتان»)
  - أبو المتوكل الناجي ت 108 هـ (record 685 «مات سنة 108 هـ وقيل قبل
    ذلك»; majority said 102, 5 vs 1)
  - بكر بن مضر «ت 173 أو 174 هـ» (record 1084; majority said 173, 13)
  - يحيى بن أبي كثير ت 129 هـ (record 113; majority said 132, 60 vs 31)
  - عفان بن مسلم ت 220 هـ (record 82; majority said 219, 26 vs 47 —
    the D agent's «59 صندوقًا لـ219» count is wrong, immaterial: the
    governing record says 220 and the majority favours 220 anyway)
  - أبان بن صالح «غير مذكورة» (mains-only majority 4 vs 1 for 115 —
    the D agent's «9 مقابل 3» count is wrong, immaterial)
  - سليم بن عامر الخبائري «غير مذكورة» (tie 4-4, no governing record)
  - يعلى بن أمية «غير مذكورة» (tie 1-1-1, no governing record)
  - 7078 jarh: أبو داود's «موسى ضعيف» and Ahmad's dislike belong to
    موسى بن محمد بن إبراهيم (a different man), documented in a
    dedicated alert — the jarh field keeps them verbatim per protocol;
    the audit recounts 7078 as مصوغ (Ibn Hibban's mention only, for
    7078 himself) under the settled «وصف لا حكم رتبة» rule.

Coordinator notes (for the audit, NOT assembly blockers — verify438 will check):
- 7078: 2+3; 4 alerts; jarh: ابن حبان mention + أبو داود/Ahmad statements
  about ANOTHER موسى (see FIX 4 note above) — audit recounts as مصوغ;
  hadith بنصه («زره ولو لم تجد إلا شوكة»); no death.
- 7079: 2+6 (full 2+13); 3 alerts; jarh ابن حبان وحده (مصوغ);
  hadith بلا نص; no death.
- 7080: 3+6 (full 3+23); 5 alerts; jarh ملفوظ (ابن سعد «ثقة قليل
  الحديث»); hadith بلا نص; death «مات بعد أخيه النضر» بلا سنة; target
  of breaks #506 and #508.
- 7081: 6+6 (full 8+9); 5 alerts; jarh ملفوظ (ابن معين وأبو داود
  «ثقة»); hadith بلا نص; death 153; mursal عقبة بن عامر الجهني KEPT
  in the box (precedent 437: 7064).
- 7082: 6+6 (full 23+24); 6 alerts; jarh ملفوظ (العجلي «ثقة»، أبو حاتم
  «صدوق»); hadith «روى له أبو داود والنسائي» only (بلا نص); no death.
- 7083: 6+2 (full 7+2); 6 alerts; jarh ملفوظ (ابن معين «ثقة»، العجلي
  «شامي ثقة»، أبو حاتم «صالح»); hadith بنصه (long معاوية/الروم hadith);
  mursal معاذ بن جبل KEPT in the box; no death.
- 7084: 2+1; 5 alerts; jarh: «أخطأ البخاري في هذا» — a correction of
  the ascription (مسلم بن باذان vs موسى بن باذان), NOT a rank judgment
  — audit recounts as مصوغ; hadith with a matn fragment («احتكار
  الطعام في الحرم إلحاد فيه») — audit decides بنصه vs مختصر by full
  read; no death.
- 7085: 6+3; 4 alerts; jarh ابن حبان وحده (مصوغ); hadith «روى له
  البخاري في الأدب» only (بلا نص); death 230.
- 7086: 1+3; 3 alerts; jarh ملفوظ (أبو حاتم «ثقة ليس به بأس»); hadith
  بنصه («الدينار بالدينار والدرهم بالدرهم لا فضل بينهما»); no death.
- 7087: 6+6 (full 7+10); 5 alerts; jarh ملفوظ (ابن معين «ثقة»);
  hadith بلا نص; no death; break #509's target (dedicated alert) and
  the ثروان/سروان/فروان name-variation alert.
- 7088: 4+6 (full 4+8); 5 alerts; jarh: ابن حبان mention + الدارقطني
  «روى عن الشافعي حديثا كثيرا» (descriptive, not a rank judgment) —
  audit recounts as مصوغ; hadith بلا نص; no death; الساجي excluded
  from talamid (رواية بواسطة, dedicated alert).
- 7089: 6+6 (full 8+8); 5 alerts; jarh: ابن حبان mention + ابن يونس
  «قدم مصر وأقام بها» (descriptive) — audit recounts as مصوغ; hadith
  بلا نص; no death; full keeps «[جبير]» verbatim (Taqrib-verbatim
  tofu); shaykh corrected to عباس بن عبيد الله بن عباس (body: «وهو
  الصحيح», dedicated alert).
- 7090: 6+6 (full 13+9); 5 alerts; jarh ملفوظ (النسائي «ثقة»، الترمذي
  «الرجل الصالح»); hadith بلا نص; death «بعد 250 هـ».
- 7091: 5+3; 5 alerts; jarh «غير مذكور»; hadith بنصه (long Ibn Umar
  dream hadith, via مسلم); no death; «ختن أبي إسحاق الفزاري» (Taqrib)
  vs «ختن الفريابي» (TK head) — Taqrib kept, alerted.
- 7092: 6+6 (full 14+11); 6 alerts; jarh ملفوظ (ابن معين «ليس به
  بأس»، أبو حاتم «صالح الحديث»); hadith بلا نص; no death; mursal
  سعيد بن يسار DROPPED by trim (documented in «القائمتان» + dedicated
  alert — the only dropped non-thabit in 438); son خلف بن موسى (3045)
  distinguished by direct read of batch186.
- 7093: 4+5; 6 alerts; jarh ملفوظ (يحيى القطان «أفسدوه بأخرة»، ابن
  معين «ليس ...» — verify by full read at audit); hadith بلا نص;
  death «قبل 50 هـ»; shaykh «الربيع بن كعب بن عجرة» chosen over
  «الربيع بن أبي ابن كعب» with alert.
- ALERTS: 7082, 7083, 7092, 7093 have 6 alerts; the 6th is the generic
  «وفيات الصناديق» boilerplate, which the render [:5] cap hides — all
  load-bearing alerts sit within the first 5 (381/382 convention).
  Max 6 elsewhere.
- Numbering notes carry 53 breaks (#456-#508).
- Part agents' jarh counts are WRONG per the settled rule (A claimed
  4/4 literal — 7079 is مصوغ, 7078 is مصوغ; B claimed 4/4 literal —
  7084 and 7085 are مصوغ; C claimed 4/4 literal — 7088 and 7089 are
  مصوغ). Preliminary coordinator recount (verify at audit by full
  reads): ملفوظ 9 (7080, 7081, 7082, 7083, 7086, 7087, 7090, 7092,
  7093) / مصوغ 6 (7078, 7079, 7084, 7085, 7088, 7089) / غير مذكور 1
  (7091). Hadith preliminary: بنصه 4 (7078, 7083, 7086, 7091) + 7084
  pending / 11 بلا نص. Deaths: بسنة 4 (7081, 7085, 7090, 7093) /
  بلا سنة 1 (7080) / غير مذكورة 11.
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "438", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p):
    with open(os.path.join(ROOT, "tmp", "438", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7078, 7094)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7078, 7094)}, set(full_lists)

# Canonical HISTORY_438 (Part A wording) — FIX 2.
sys.path.insert(0, os.path.join(ROOT, "tmp", "438", "A"))
import numbering as numA
HISTORY_438 = numA.HISTORY_438
assert HISTORY_438.startswith("وكان في أول الدفعة 417"), "HISTORY_438 head"
assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in HISTORY_438
assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in HISTORY_438
assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in HISTORY_438
assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in HISTORY_438
assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in HISTORY_438
assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in HISTORY_438
assert "ثم جسم إسلام ويب 7454 إحالة منصور بن صفية في ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة" in HISTORY_438
assert "ثم المدخل 6915 منقذ بن قيس المدني بلا ترجمة مستقلة في تهذيب الكمال أصلا" in HISTORY_438
assert "ثم جسم إسلام ويب 7470 إحالة المنهال في ترجمة عبد الملك بن قتادة بلا رقم ترجمة" in HISTORY_438
assert "ثم جسم إسلام ويب 7473 وهم منية أم يعلى بن منية بلا رقم ترجمة" in HISTORY_438
assert "ثم صفحتا إسلام ويب 7485 و7486 تتمة جسم الترجمة 6223 بلا رقم ترجمة فأزاحتا إسلام ويب مدخلين" in HISTORY_438
assert "ثم جسم إسلام ويب 7490 إحالة مهران أبو المثنى في ترجمة مسلم بن المثنى بلا رقم ترجمة" in HISTORY_438
assert "ثم جسم إسلام ويب 7495 إحالة مهند بن عبد الرحمن تقدم في مهدي بلا رقم ترجمة" in HISTORY_438
assert "ثم جسم إسلام ويب 7503 إحالة موسى بن أنس بن مالك بلا رقم ترجمة" in HISTORY_438
assert "ثم جسم إسلام ويب 7514 وهم موسى بن جهضم بلا رقم ترجمة" in HISTORY_438
assert "ثم جسم إسلام ويب 7516 إحالة موسى بن حمزة بن أنس بن مالك بلا رقم ترجمة" in HISTORY_438

# FIX 2b — canonical #504/#506/#508 fracture clauses.
# #504 (Part A wording, as in 437): D carries the longer «جد محمد بن
# مسلم بن مهران في ترجمة مسلم بن المثنى» variant.
F504_CANON = "إحالة مهران أبو المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853"
F504_D = "إحالة مهران أبو المثنى جد محمد بن مسلم بن مهران في ترجمة مسلم بن المثنى هدفه مسلم بن المثنى مغطى بالراوي 6853"
# #505 is identical across all four parts — asserted, not changed.
F505_CANON = "إحالة مهند بن عبد الرحمن تقدم في مهدي هدفه مهدي بن عبد الرحمن وهو المدخل 6931 جديد في الدفعة 437 مكتوب بالراوي 7071 في الجزء ج"
# #506/#508 canonical = Part C wording (variants + «جديد في الدفعة 438
# مكتوب بالراوي 7080» pattern for the in-batch target; A/B/D end
# «مغطى بالراوي 7080 (في هذه الدفعة)» — the book's phrasing for targets
# covered by EARLIER batches, wrong for a record written here).
F506_CANON = "إحالة موسى بن أنس بن مالك ويقال موسى بن فلان بن أنس بن مالك ويقال موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ"
F506_A = "إحالة موسى بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ"
F506_B = "إحالة موسى بن أنس بن مالك ويقال موسى بن فلان بن أنس بن مالك ويقال موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى في هذه الدفعة بالراوي 7080"
F506_D = "إحالة موسى بن أنس بن مالك ويقال موسى بن فلان بن أنس بن مالك ويقال موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى بالراوي 7080"
F508_CANON = "إحالة موسى بن حمزة بن أنس بن مالك في ترجمة موسى بن فلان بن أنس بن مالك هدفه موسى بن أنس بن مالك وهو المدخل 6945 جديد في الدفعة 438 مكتوب بالراوي 7080 في الجزء أ"
F508_A = "إحالة موسى بن حمزة بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى بالراوي 7080 في هذه الدفعة"
F508_B = "إحالة موسى بن حمزة بن أنس بن مالك في ترجمة موسى بن فلان بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى في هذه الدفعة بالراوي 7080"
F508_D = "إحالة موسى بن حمزة بن أنس بن مالك في ترجمة موسى بن فلان بن أنس بن مالك هدفه موسى بن أنس بن مالك مغطى بالراوي 7080"

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7078: (6941, 6233, 7498, 475, 708, 1265), 7079: (6942, 6234, 7499, 475, 708, 1265),
    7080: (6945, 6237, 7502, 475, 708, 1265), 7081: (6946, 6238, 7504, 475, 708, 1266),
    7082: (6947, 6239, 7505, 476, 708, 1266), 7083: (6948, 6240, 7506, 476, 708, 1266),
    7084: (6949, 6241, 7507, 476, 708, 1266), 7085: (6950, 6242, 7508, 476, 708, 1266),
    7086: (6951, 6243, 7509, 476, 708, 1266), 7087: (6952, 6244, 7510, 476, 708, 1266),
    7088: (6953, 6245, 7511, 476, 708, 1266), 7089: (6954, 6246, 7512, 476, 708, 1266),
    7090: (6956, 6248, 7515, 476, 708, 1267), 7091: (6957, 6249, 7517, 476, 708, 1268),
    7092: (6958, 6250, 7518, 476, 708, 1268), 7093: (6960, 6252, 7520, 476, 708, 1268),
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
    # FIX 2 — unify HISTORY_438 to Part A's canonical wording.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    note = note[:s] + HISTORY_438 + " و" + note[e:]
    # FIX 2b — unify the #504/#506/#508 fracture clauses to canonical
    # wording. (#504: D carries the longer «جد محمد بن مسلم بن مهران»
    # variant; #506/#508: canonical is Part C's wording — variants +
    # «جديد في الدفعة 438 مكتوب بالراوي 7080» for the in-batch target.
    # #505 and #507 are identical across all four parts — asserted,
    # not changed.)
    p = part_of[n]
    if p == "D":
        assert F504_D in note and F504_CANON not in note, (n, "D #504 variant not found")
        note = note.replace(F504_D, F504_CANON)
    else:
        assert F504_CANON in note, (n, "canonical #504 clause missing")
    assert F505_CANON in note, (n, "#505 clause missing or variant")
    if F506_CANON in note:
        pass
    elif p == "A" and F506_A in note:
        note = note.replace(F506_A, F506_CANON)
    elif p == "B" and F506_B in note:
        note = note.replace(F506_B, F506_CANON)
    elif p == "D" and F506_D in note:
        note = note.replace(F506_D, F506_CANON)
    else:
        raise AssertionError((n, "#506 clause missing or variant"))
    assert F506_CANON in note, (n, "#506 canonical not applied")
    if F508_CANON in note:
        pass
    elif p == "A" and F508_A in note:
        note = note.replace(F508_A, F508_CANON)
    elif p == "B" and F508_B in note:
        note = note.replace(F508_B, F508_CANON)
    elif p == "D" and F508_D in note:
        note = note.replace(F508_D, F508_CANON)
    else:
        raise AssertionError((n, "#508 clause missing or variant"))
    assert F508_CANON in note, (n, "#508 canonical not applied")
    assert "مغطى بالراوي 7080" not in note, (n, "#506/#508 still use مغطى for the in-batch target")
    num["note"] = note
    # numbering alert: first, contains all five numbers + يساوي/تساوي, no '=' or '#'
    assert tk is not None, (n, "438 has no TK-less record")
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم المدخل 6824 معن بن يزيد أو أبو يزيد" in note, (n, "no 6824 history sentence")
    assert "ثم المدخلان 6830 و6831 يشتركان في رقم الترجمة 6123 بصيغتي باء وجيم" in note, (n, "no 6830/6831 history sentence")
    assert "ثم صفحتا إسلام ويب 7378 و7379 ترجمتا التمييز باء وجيم" in note, (n, "no 7378/7379 history sentence")
    assert "ثم جسم إسلام ويب 7402 إحالة المغيرة أبو الوليد" in note, (n, "no 7402 history sentence")
    assert "ثم الترجمة 6146 المغيرة الأزدي بلا مدخل تقريب" in note, (n, "no 6146 history sentence")
    assert "ثم جسم إسلام ويب 7428 إحالة ملحان في ترجمة عبد الملك بن قتادة بن ملحان بلا رقم ترجمة" in note, (n, "no 7428 history sentence")
    assert "ثم جسم إسلام ويب 7454 إحالة منصور بن صفية في ترجمة منصور بن عبد الرحمن الحجبي بلا رقم ترجمة" in note, (n, "no 7454 history sentence")
    assert "ثم المدخل 6915 منقذ بن قيس المدني بلا ترجمة مستقلة في تهذيب الكمال أصلا" in note, (n, "no 6915 history sentence")
    assert "ثم جسم إسلام ويب 7470 إحالة المنهال في ترجمة عبد الملك بن قتادة بلا رقم ترجمة" in note, (n, "no 7470 history sentence")
    assert "ثم جسم إسلام ويب 7473 وهم منية أم يعلى بن منية بلا رقم ترجمة" in note, (n, "no 7473 history sentence")
    assert "ثم صفحتا إسلام ويب 7485 و7486 تتمة جسم الترجمة 6223 بلا رقم ترجمة فأزاحتا إسلام ويب مدخلين" in note, (n, "no 7485/7486 history sentence")
    assert "ثم جسم إسلام ويب 7490 إحالة مهران أبو المثنى في ترجمة مسلم بن المثنى بلا رقم ترجمة" in note, (n, "no 7490 history sentence")
    assert "ثم جسم إسلام ويب 7495 إحالة مهند بن عبد الرحمن تقدم في مهدي بلا رقم ترجمة" in note, (n, "no 7495 history sentence")
    assert "ثم جسم إسلام ويب 7503 إحالة موسى بن أنس بن مالك بلا رقم ترجمة" in note, (n, "no 7503 history sentence")
    assert "ثم جسم إسلام ويب 7514 وهم موسى بن جهضم بلا رقم ترجمة" in note, (n, "no 7514 history sentence")
    assert "ثم جسم إسلام ويب 7516 إحالة موسى بن حمزة بن أنس بن مالك بلا رقم ترجمة" in note, (n, "no 7516 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 53, (n, note.count("الكسر"))
    assert "بين المدخلين 6902 و6903" in note, (n, "no #501 (6902, 6903) brackets")
    assert "بين المدخلين 6918 و6919" in note, (n, "no #502 (6918, 6919) brackets")
    assert "بين المدخلين 6920 و6921" in note, (n, "no #503 (6920, 6921) brackets")
    assert "بين المدخلين 6934 و6935" in note, (n, "no #504 (6934, 6935) brackets")
    assert "بين المدخلين 6938 و6939" in note, (n, "no #505 (6938, 6939) brackets")
    assert "بين المدخلين 6945 و6946" in note, (n, "no #506 (6945, 6946) brackets")
    assert "بين المدخلين 6955 و6956" in note, (n, "no #507 (6955, 6956) brackets")
    assert "بين المدخلين 6956 و6957" in note, (n, "no #508 (6956, 6957) brackets")
    # chain head in shuyukh (or the Prophet), next link in talamid.
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or (prev == "رسول الله" and "النبي محمد" in _sh), (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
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
    # ASSEMBLE NOTE (no data change): a dropped non-thabit name is
    # permitted when the dispute is documented — the name must appear in
    # the «القائمتان» note (asserted below for every dropped name) and,
    # where a sama' dispute exists, in a dedicated alert. Precedents in
    # delivered batches: 2908 (mukhtalaf), 2926 (mukhtalaf), 2930
    # (mursal), 2934 (mukhtalaf x2), 2944 (mukhtalaf), 3974 (mursal),
    # 4297 (mukhtalaf). In 438: 7092 drops the mursal سعيد بن يسار
    # (documented in the «القائمتان» note and a dedicated alert); the
    # other two non-thabit names (عقبة بن عامر الجهني at 7081, معاذ بن
    # جبل at 7083) are KEPT in their boxes.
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
    # word-boundary check: «أبان» (ibn Aban, a proper name) contains the
    # substring أبا but is not the accusative kunya — the boundary version
    # still catches every real standalone «أبا» (6809 was fixed in the data)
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

# HISTORY_438 identical in all 16 after FIX 2 (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_438 differs across records: {len(spans)} variants"
print("HISTORY_438 identical in all 16 (canonical Part A wording)")

out = os.path.join(ROOT, "data", "batch438.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch438_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE438 OK")

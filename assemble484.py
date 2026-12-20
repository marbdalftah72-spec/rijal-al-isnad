#!/usr/bin/env python3
"""assemble484.py — assembles data/batch484.json + data/full_lists_archive/batch484_full.json
from the four part drafts (A: 7814-7817, B: 7818-7821, C: 7822-7825, D: 7826-7829).
Composition (tmp/484/survey484.md): entries 7877-7898 (22) = 16 new
(7814-7829) + 5 covered (7878<-701, 7887<-1546, 7892<-1509, 7893<-1664,
7895<-1122) + 1 deferred by name (7890 Yusuf ibn Maymun al-Kufi tamyiz
276, no body between TK 7161 and 7162); 273 active, next 277.
Offsets: TK entry-728 to 7889 then -729 from 7891; IW TK+1370 at 7814
then +1371 from TK 7150 (break 613); Shamela 537 (7814-7817),
538 (7818-7829), printed = link + 74.
Breaks 1055-1169 recorded in 484, positions in the 503-507 range
(714 total 456-1169); break 613 inside the range recorded earlier.
GATE: the four part drafts of 484 are complete (draft + full_lists +
notes in tmp/484/A-D); no prior-batch closure gate (482/483 assemble in
parallel; assembly/audit only here, no render/merge).
STEP 0: BREAKS_484.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_484 = BREAKS_483 + breaks 1055-1169 exactly. Breaks 615, 643,
651, 720-730, 739, 740, 743, 744, 756, 848-852, 946-948, 1014, 1015,
1054, 1068, 1069 and 1162-1165 carry a tail after their two entries
(deferred/covered entry between them) — preserved.
STEP 0b: HISTORY_484.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7814-7825)
unified to the D canonical form, so HISTORY_484 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_484.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite break 613 by number after the span
(inside the covered clause); the span itself is 456-1169 in all 16.
All relations thabit; no non-thabit in this batch.
Expected tallies: jarh 13 literal / 2 formulated / 1 unmentioned;
hadith 5 text / 0 topic / 11 none;
deaths 5 numeric / 0 textual / 11 none;
relations full 121 shuyukh / 132 talamid, boxes 60 / 67, dropped 61 / 65;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: the four part drafts of 484 are complete (no prior-batch closure
# gate — 482/483 assemble in parallel; assembly/audit only here).
for _p in PARTS:
    for _f in ("draft.json", "full_lists.json", "notes.md"):
        assert os.path.exists(os.path.join(ROOT, "tmp", "484", _p, _f)), \
            f"GATE: tmp/484/{_p}/{_f} missing — part {_p} of 484 is not complete"
def load(p):
    with open(os.path.join(ROOT, "tmp", "484", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "484", p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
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
assert [r["n"] for r in records] == list(range(7814, 7830)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7814, 7830)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7814-7825)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 5-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7878", "701", "7887", "1546", "7892", "1509", "7893", "1664", "7895", "1122", "7890", "276", "273", "277"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 5 covered + 1 deferred in range (7890/276) / 273 active, next 277, in all 16 notes")

# HISTORY_484 = HISTORY_483 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 1055-1169 in the fetched range), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_483_STORED_BASE = open(os.path.join(ROOT, "tmp", "484", "HISTORY_483.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_484 = 'ثم جسم إسلام ويب 9301 إحالة أبي عبيدة بن معن عبد الملك بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1803 من الترجمة 7499 ثم أجسام إسلام ويب 9303 و9304 و9305 و9306 و9307 و9308 إحالات أبي عبيدة الحداد عبد الواحد بن واصل وأبي عبيدة ابن أبي السفر وأبي عبيدة شيخ سهيل الوهم وأبي العبيدين معاوية بن سبرة وأبي عتاب سهل بن حماد وأبي عتبة أحمد بن الفرج بلا أرقام ترجمة فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1809 من الترجمة 7500 ثم جسم إسلام ويب 9311 وهم أبي عثمان بن نصر الوهم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1810 من الترجمة 7502 ثم جسم إسلام ويب 9314 إحالة أبي عثمان الجعد بن دينار بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1811 من الترجمة 7504 ثم أجسام إسلام ويب 9317 و9318 و9319 إحالات أبي عثمان الصنعاني شراحيل بن مرثد وأبي عثمان مسلم بن يسار الطنبذي وأبي عثمان النهدي عبد الرحمن بن مل بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1814 من الترجمة 7506 ثم ترجمة تهذيب الكمال 7508 أبو عثمان عن أنس وعنه إبراهيم بن طهمان هو الجعد بن دينار بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8244 ثم المدخل 8245 أبو عثمان شيخ الأوزاعي هو جسر بن الحسن المغطى بالراوي 2358 بلا ترجمة مستقلة مرقمة في تهذيب الكمال في الكنى فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8246 ثم جسم إسلام ويب 9324 إحالة أبي عثمان شيخ الأوزاعي جسر بن الحسن بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1815 من الترجمة 7510 ثم المدخل 8248 أبو العدبس الأصغر تبيع بن سليمان المغطى بالراوي 2256 بلا ترجمة مستقلة مرقمة في تهذيب الكمال في الكنى فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 737 من المدخل 8249 ثم جسم إسلام ويب 9327 إحالة أبي العدبس الأصغر تبيع بن سليمان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1816 من الترجمة 7512 ثم أجسام إسلام ويب 9330 و9331 و9332 إحالات أبي العريان الهيثم بن الأسود وأبي عزة يسار بن عبد وأبي عشانة حيي بن يؤمن بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1819 من الترجمة 7514 ثم جسم إسلام ويب 9335 إحالة أبي عصمة نوح بن أبي مريم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1820 من الترجمة 7516 ثم المدخل 8254 أبو عطية الوادعي آخر عمرو بن أبي جندب تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 738 من المدخل 8255 ثم جسم إسلام ويب 9338 إحالة أبي عقال هلال بن زيد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1821 من الترجمة 7518 ثم أجسام إسلام ويب 9342 و9343 و9344 و9345 و9346 و9347 إحالات أبي عقيل الثقفي عبد الله بن عقيل وأبي عقيل الجمال يحيى بن حبيب وأبي عقيل الدمشقي هاشم بن بلال وأبي عقيل الدورقي بشير بن عقبة وأبي عقيل يحيى بن المتوكل صاحب بهية وأبي عقيل زهرة بن معبد بلا أرقام ترجمة فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1827 من الترجمة 7521 ثم جسم إسلام ويب 9350 إحالة أبي علقمة الفروي الكبير بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1828 من الترجمة 7523 ثم جسم إسلام ويب 9353 وهم أبي علقمة مولى بني أمية الوهم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1829 من الترجمة 7525 ثم أجسام إسلام ويب 9356 و9357 و9358 و9359 و9360 و9361 و9362 و9363 و9364 و9365 و9366 و9367 إحالات أبي علي الأصبحي ثمامة بن شفي وأبي علي الجنبي عمرو بن مالك وأبي علي الحنفي عبيد الله بن عبد المجيد وأبي علي الرحبي حسين بن قيس وأبي عمار الدمشقي شداد بن عبد الله وأبي عمار المروزي حسين بن حريث وأبي عمار الهمداني عريب بن حميد وأبي عمارة الأنصاري قيس وأبي عمر البزار دينار بن عمر وأبي عمر البزاز حفص بن سليمان وأبي عمر البهراني يحيى بن عبيد وأبي عمر الحوضي حفص بن عمر بلا أرقام ترجمة فأزاحت إسلام ويب اثني عشر مداخل فصارت إسلام ويب تساوي الترجمة زائد 1841 من الترجمة 7527 ثم جسما إسلام ويب 9369 و9370 إحالتا أبي عمر الدوري حفص بن عمر وأبي عمر حماد بن واقد الصفار بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1843 من الترجمة 7528 ثم جسما إسلام ويب 9372 و9373 إحالتا أبي عمر الضرير حفص بن عمر وأبي عمر الضرير الجماعة بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1845 من الترجمة 7529 ثم جسم إسلام ويب 9375 إحالة أبي عمر زاذان الكندي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1846 من الترجمة 7530 ثم جسم إسلام ويب 9377 إحالة أبي عمر مولى أسماء عبد الله بن كيسان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1847 من الترجمة 7531 ثم جسم إسلام ويب 9379 إحالة أبي عمرو بن حفص عبد الله بن حفص بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1848 من الترجمة 7532 ثم جسم إسلام ويب 9383 إحالة أبي عمرو الأوزاعي عبد الرحمن بن عمرو بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1849 من الترجمة 7535 ثم جسما إسلام ويب 9386 و9387 إحالتا أبي عمرو الشعبي عامر بن شراحيل وأبي عمرو الشيباني سعد بن إياس بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1851 من الترجمة 7537 ثم أجسام إسلام ويب 9389 و9390 و9391 إحالات أبي عمرو القاص محمد بن عبد الرحمن بن خالد وأبي عمرو الندبي بشر بن حرب وأبي عمرو ذكوان مولى عائشة بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1854 من الترجمة 7538 ثم ترجمة تهذيب الكمال 7538 أبو عمرو عن رجل عن يعلى بن مرة في النهي عن الخلوق هدفه عبد الله بن حفص بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 737 من المدخل 8276 ثم جسم إسلام ويب 9394 إحالة أبي عمران الجوني عبد الملك بن حبيب بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1855 من الترجمة 7540 ثم ترجمة تهذيب الكمال 7542 أبو عمرة عن زيد بن خالد صوابه عن ابن أبي عمرة واسمه عبد الرحمن بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8279 ثم أجسام إسلام ويب 9401 و9402 و9403 إحالات أبي عمير الحارث بن عمير وأبي العميس عتبة بن عبد الله وأبي العنبس عبد الله بن صهبان بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1858 من الترجمة 7546 ثم جسم إسلام ويب 9407 إحالة أبي العنبس الأصغر سعيد بن كثير بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1859 من الترجمة 7549 ثم أجسام إسلام ويب 9410 و9411 و9412 و9413 إحالات أبي العوام عبد العزيز بن الربيع وأبي العوام الجزار فائد بن كيسان وأبي العوام القطان عمران بن داور وأبي عوانة الوضاح بن عبد الله بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1863 من الترجمة 7551 ثم أجسام إسلام ويب 9415 و9416 و9417 و9418 و9419 و9420 و9421 إحالات أبي عون الثقفي محمد بن عبيد الله بن سعيد وأبي العلاء يزيد بن عبد الله بن الشخير وأبي العلاء بن اللجلاج وأبي العلاء داود بن عبد الله الأودي وأبي العلاء سعد بن طريف وأبي العلاء الخفاف خالد بن طهمان وأبي العلاء برد بن سنان بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1870 من الترجمة 7552 ثم أجسام إسلام ويب 9423 و9424 و9425 إحالات أبي العلاء هلال بن خباب وأبي العلاء القصاب أيوب بن مسكين وأبي العلاء حيان بن عمير بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1873 من الترجمة 7553 ثم ترجمة تهذيب الكمال 7555 أبو عياش وقيل ابن أبي عياش وهو أبو عياش الزرقي السابق بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8292 ثم المدخل 8290 أبو العلانية المرئي الكوفي تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 737 من المدخل 8291 ثم جسم إسلام ويب 9429 إحالة أبي عياش زيد بن عياش بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1874 من الترجمة 7556 ثم جسم إسلام ويب 9431 إحالة أبي عياض عمرو بن الأسود بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1875 من الترجمة 7557 ثم المدخل 8296 أبو عيسى الخراساني آخر هارون بن زياد تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 737 من المدخل 8297 ثم جسم إسلام ويب 9436 إحالة أبي غالب ديلم بن غزوان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1876 من الترجمة 7561 ثم أجسام إسلام ويب 9440 و9441 و9442 و9443 و9444 و9445 و9446 و9447 و9448 و9449 و9450 إحالات أبي غانم يونس بن نافع وأبي غرارة محمد بن عبد الرحمن بن أبي مليكة وأبي الغريف عبيد الله بن خليفة وأبي غسان يوسف بن موسى التستري وأبي غسان محمد بن عمرو بن بكر زنيج وأبي غسان يحيى بن كثير العنبري وأبي غسان محمد بن يحيى بن علي الكناني وأبي غسان محمد بن مطرف وأبي غسان المسمعي مالك بن عبد الواحد وأبي غسان مالك بن إسماعيل النهدي وأبي الغصن ثابت بن قيس بلا أرقام ترجمة فأزاحت إسلام ويب أحد عشر مداخل فصارت إسلام ويب تساوي الترجمة زائد 1887 من الترجمة 7564 ثم جسم إسلام ويب 9454 إحالة أبي غفار المثنى بن سعد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1888 من الترجمة 7567 ثم أجسام إسلام ويب 9456 و9457 و9458 و9459 إحالات أبي غلاب يونس بن جبير وأبي الغيث سالم مولى ابن مطيع وأبي الغيث عطية بن سليمان وأبي فاختة سعيد بن علاقة بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1892 من الترجمة 7568 ثم أجسام إسلام ويب 9462 و9463 و9464 و9465 و9466 و9467 و9468 إحالات أبي فراس يزيد بن رباح وأبي فروة الأشجعي الوهم وأبي فروة الجزري يزيد بن سنان وأبي فروة مسلم بن سالم وأبي فروة عروة بن الحارث وأبي فروة عن أبي خلاد وأبي فزارة راشد بن كيسان بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1899 من الترجمة 7570 ثم جسما إسلام ويب 9471 و9472 إحالتا أبي الفيض موسى بن أيوب وأبي الفيض عن أبي ذر بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1901 من الترجمة 7572 ثم جسما إسلام ويب 9475 و9476 إحالتا أبي القاسم حسين بن الحارث وأبي قبيل حيي بن هانئ بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1903 من الترجمة 7574 ثم جسم إسلام ويب 9478 إحالة أبي قتادة الحراني عبد الله بن واقد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1904 من الترجمة 7575 ثم جسم إسلام ويب 9480 إحالة أبي قتيبة سلم بن قتيبة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1905 من الترجمة 7576 ثم المدخل 8314 أبو قدامة المروزي حصين بن عبد الحكيم تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 738 من المدخل 8315 ثم أجسام إسلام ويب 9482 و9483 و9484 و9485 إحالات أبي قتيلة مرثد بن عبد الله وأبي قدامة الحارث بن عبيد وأبي قدامة عبيد الله بن سعيد وأبي قرصافة جندرة بن خيشنة بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1909 من الترجمة 7577 ثم أجسام إسلام ويب 9487 و9488 و9489 و9490 إحالات أبي قرة موسى بن طارق وأبي قزعة سويد بن حجير وأبي قطن عمرو بن الهيثم وأبي القلوص حصين بن أبي الحر بلا أرقام ترجمة في آخر المجلوب فتزيد إزاحة إسلام ويب أربعة مداخل بعد الترجمة 7577'
HISTORY_484 = HISTORY_483_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_484
HISTORY_484_STORED = open(os.path.join(ROOT, "tmp", "484", "HISTORY_484.txt"), encoding="utf-8").read().strip()
assert HISTORY_484_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_484_STORED and "المؤجل #262" in HISTORY_484_STORED and "(TK 6947)" in HISTORY_484_STORED, "STEP 0b: stored HISTORY_484 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_484_STORED.startswith(HISTORY_483_STORED_BASE), "HISTORY_484 must start with HISTORY_483 verbatim"
assert HISTORY_484_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_484, "HISTORY_484 file (normalised) must equal canonical HISTORY_484"
print("HISTORY_484 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_483 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
 # Canonical fracture clauses from BREAKS_484.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num484D', os.path.join(ROOT, "tmp", "484", "D", "numbering484.py"))
num484D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num484D)
dist_phrase = num484D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ (?:مؤجل|مغطى) بينهما)?$')  # deferred/covered tails preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "484", "BREAKS_484.json"), encoding="utf-8"))
_BREAKS_483 = json.load(open(os.path.join(ROOT, "tmp", "484", "BREAKS_483.json"), encoding="utf-8"))
assert len(_BREAKS) == 714 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 1169
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_484['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 1054} == _BREAKS_483, \
    "BREAKS_484 must extend BREAKS_483 with exactly breaks 1055-1169"
assert "صفحة إسلام ويب 9301" in _BREAKS["1055"] and "صفحة إسلام ويب 9303" in _BREAKS["1056"] and "صفحة إسلام ويب 9304" in _BREAKS["1057"] and "صفحة إسلام ويب 9305" in _BREAKS["1058"] and "صفحة إسلام ويب 9306" in _BREAKS["1059"] and "صفحة إسلام ويب 9307" in _BREAKS["1060"] and "صفحة إسلام ويب 9308" in _BREAKS["1061"] and "صفحة إسلام ويب 9311" in _BREAKS["1062"] and "صفحة إسلام ويب 9314" in _BREAKS["1063"] and "صفحة إسلام ويب 9317" in _BREAKS["1064"] and "صفحة إسلام ويب 9318" in _BREAKS["1065"] and "صفحة إسلام ويب 9319" in _BREAKS["1066"] and "صفحة إسلام ويب 9322" in _BREAKS["1067"] and "صفحة إسلام ويب 9324" in _BREAKS["1068"] and "صفحة إسلام ويب 9327" in _BREAKS["1069"] and "صفحة إسلام ويب 9330" in _BREAKS["1070"] and "صفحة إسلام ويب 9331" in _BREAKS["1071"] and "صفحة إسلام ويب 9332" in _BREAKS["1072"] and "صفحة إسلام ويب 9335" in _BREAKS["1073"] and "صفحة إسلام ويب 9338" in _BREAKS["1074"] and "صفحة إسلام ويب 9342" in _BREAKS["1075"] and "صفحة إسلام ويب 9343" in _BREAKS["1076"] and "صفحة إسلام ويب 9344" in _BREAKS["1077"] and "صفحة إسلام ويب 9345" in _BREAKS["1078"] and "صفحة إسلام ويب 9346" in _BREAKS["1079"] and "صفحة إسلام ويب 9347" in _BREAKS["1080"] and "صفحة إسلام ويب 9350" in _BREAKS["1081"] and "صفحة إسلام ويب 9353" in _BREAKS["1082"] and "صفحة إسلام ويب 9356" in _BREAKS["1083"] and "صفحة إسلام ويب 9357" in _BREAKS["1084"] and "صفحة إسلام ويب 9358" in _BREAKS["1085"] and "صفحة إسلام ويب 9359" in _BREAKS["1086"] and "صفحة إسلام ويب 9360" in _BREAKS["1087"] and "صفحة إسلام ويب 9361" in _BREAKS["1088"] and "صفحة إسلام ويب 9362" in _BREAKS["1089"] and "صفحة إسلام ويب 9363" in _BREAKS["1090"] and "صفحة إسلام ويب 9364" in _BREAKS["1091"] and "صفحة إسلام ويب 9365" in _BREAKS["1092"] and "صفحة إسلام ويب 9366" in _BREAKS["1093"] and "صفحة إسلام ويب 9367" in _BREAKS["1094"] and "صفحة إسلام ويب 9369" in _BREAKS["1095"] and "صفحة إسلام ويب 9370" in _BREAKS["1096"] and "صفحة إسلام ويب 9372" in _BREAKS["1097"] and "صفحة إسلام ويب 9373" in _BREAKS["1098"] and "صفحة إسلام ويب 9375" in _BREAKS["1099"] and "صفحة إسلام ويب 9377" in _BREAKS["1100"] and "صفحة إسلام ويب 9379" in _BREAKS["1101"] and "صفحة إسلام ويب 9383" in _BREAKS["1102"] and "صفحة إسلام ويب 9386" in _BREAKS["1103"] and "صفحة إسلام ويب 9387" in _BREAKS["1104"] and "صفحة إسلام ويب 9389" in _BREAKS["1105"] and "صفحة إسلام ويب 9390" in _BREAKS["1106"] and "صفحة إسلام ويب 9391" in _BREAKS["1107"] and "صفحة إسلام ويب 9392" in _BREAKS["1108"] and "صفحة إسلام ويب 9394" in _BREAKS["1109"] and "صفحة إسلام ويب 9397" in _BREAKS["1110"] and "صفحة إسلام ويب 9401" in _BREAKS["1111"] and "صفحة إسلام ويب 9402" in _BREAKS["1112"] and "صفحة إسلام ويب 9403" in _BREAKS["1113"] and "صفحة إسلام ويب 9407" in _BREAKS["1114"] and "صفحة إسلام ويب 9410" in _BREAKS["1115"] and "صفحة إسلام ويب 9411" in _BREAKS["1116"] and "صفحة إسلام ويب 9412" in _BREAKS["1117"] and "صفحة إسلام ويب 9413" in _BREAKS["1118"] and "صفحة إسلام ويب 9415" in _BREAKS["1119"] and "صفحة إسلام ويب 9416" in _BREAKS["1120"] and "صفحة إسلام ويب 9417" in _BREAKS["1121"] and "صفحة إسلام ويب 9418" in _BREAKS["1122"] and "صفحة إسلام ويب 9419" in _BREAKS["1123"] and "صفحة إسلام ويب 9420" in _BREAKS["1124"] and "صفحة إسلام ويب 9421" in _BREAKS["1125"] and "صفحة إسلام ويب 9423" in _BREAKS["1126"] and "صفحة إسلام ويب 9424" in _BREAKS["1127"] and "صفحة إسلام ويب 9425" in _BREAKS["1128"] and "صفحة إسلام ويب 9428" in _BREAKS["1129"] and "صفحة إسلام ويب 9429" in _BREAKS["1130"] and "صفحة إسلام ويب 9431" in _BREAKS["1131"] and "صفحة إسلام ويب 9436" in _BREAKS["1132"] and "صفحة إسلام ويب 9440" in _BREAKS["1133"] and "صفحة إسلام ويب 9441" in _BREAKS["1134"] and "صفحة إسلام ويب 9442" in _BREAKS["1135"] and "صفحة إسلام ويب 9443" in _BREAKS["1136"] and "صفحة إسلام ويب 9444" in _BREAKS["1137"] and "صفحة إسلام ويب 9445" in _BREAKS["1138"] and "صفحة إسلام ويب 9446" in _BREAKS["1139"] and "صفحة إسلام ويب 9447" in _BREAKS["1140"] and "صفحة إسلام ويب 9448" in _BREAKS["1141"] and "صفحة إسلام ويب 9449" in _BREAKS["1142"] and "صفحة إسلام ويب 9450" in _BREAKS["1143"] and "صفحة إسلام ويب 9454" in _BREAKS["1144"] and "صفحة إسلام ويب 9456" in _BREAKS["1145"] and "صفحة إسلام ويب 9457" in _BREAKS["1146"] and "صفحة إسلام ويب 9458" in _BREAKS["1147"] and "صفحة إسلام ويب 9459" in _BREAKS["1148"] and "صفحة إسلام ويب 9462" in _BREAKS["1149"] and "صفحة إسلام ويب 9463" in _BREAKS["1150"] and "صفحة إسلام ويب 9464" in _BREAKS["1151"] and "صفحة إسلام ويب 9465" in _BREAKS["1152"] and "صفحة إسلام ويب 9466" in _BREAKS["1153"] and "صفحة إسلام ويب 9467" in _BREAKS["1154"] and "صفحة إسلام ويب 9468" in _BREAKS["1155"] and "صفحة إسلام ويب 9471" in _BREAKS["1156"] and "صفحة إسلام ويب 9472" in _BREAKS["1157"] and "صفحة إسلام ويب 9475" in _BREAKS["1158"] and "صفحة إسلام ويب 9476" in _BREAKS["1159"] and "صفحة إسلام ويب 9478" in _BREAKS["1160"] and "صفحة إسلام ويب 9480" in _BREAKS["1161"] and "صفحة إسلام ويب 9482" in _BREAKS["1162"] and "صفحة إسلام ويب 9483" in _BREAKS["1163"] and "صفحة إسلام ويب 9484" in _BREAKS["1164"] and "صفحة إسلام ويب 9485" in _BREAKS["1165"] and "صفحة إسلام ويب 9487" in _BREAKS["1166"] and "صفحة إسلام ويب 9488" in _BREAKS["1167"] and "صفحة إسلام ويب 9489" in _BREAKS["1168"] and "صفحة إسلام ويب 9490" in _BREAKS["1169"]
assert _BREAKS["615"].endswith('والمدخل 7915 مؤجل بينهما'), "615 tail"
assert _BREAKS["643"].endswith('والمدخل 7937 مؤجل بينهما'), "643 tail"
assert _BREAKS["651"].endswith('والمدخل 7941 مؤجل بينهما'), "651 tail"
assert _BREAKS["720"].endswith('والمدخل 8005 مؤجل بينهما'), "720 tail"
assert _BREAKS["721"].endswith('والمدخل 8005 مؤجل بينهما'), "721 tail"
assert _BREAKS["722"].endswith('والمدخل 8005 مؤجل بينهما'), "722 tail"
assert _BREAKS["723"].endswith('والمدخل 8005 مؤجل بينهما'), "723 tail"
assert _BREAKS["724"].endswith('والمدخل 8005 مؤجل بينهما'), "724 tail"
assert _BREAKS["725"].endswith('والمدخل 8005 مؤجل بينهما'), "725 tail"
assert _BREAKS["726"].endswith('والمدخل 8005 مؤجل بينهما'), "726 tail"
assert _BREAKS["727"].endswith('والمدخل 8005 مؤجل بينهما'), "727 tail"
assert _BREAKS["728"].endswith('والمدخل 8005 مؤجل بينهما'), "728 tail"
assert _BREAKS["729"].endswith('والمدخل 8005 مؤجل بينهما'), "729 tail"
assert _BREAKS["730"].endswith('والمدخل 8005 مؤجل بينهما'), "730 tail"
assert _BREAKS["739"].endswith('والمدخل 8018 مؤجل بينهما'), "739 tail"
assert _BREAKS["740"].endswith('والمدخل 8018 مؤجل بينهما'), "740 tail"
assert _BREAKS["743"].endswith('والمدخل 8023 مؤجل بينهما'), "743 tail"
assert _BREAKS["744"].endswith('والمدخل 8023 مؤجل بينهما'), "744 tail"
assert _BREAKS["756"].endswith('والمدخل 8028 مؤجل بينهما'), "756 tail"
assert _BREAKS["848"].endswith('والمدخل 8094 مؤجل بينهما'), "848 tail"
assert _BREAKS["849"].endswith('والمدخل 8094 مؤجل بينهما'), "849 tail"
assert _BREAKS["850"].endswith('والمدخل 8094 مؤجل بينهما'), "850 tail"
assert _BREAKS["851"].endswith('والمدخل 8094 مؤجل بينهما'), "851 tail"
assert _BREAKS["852"].endswith('والمدخل 8094 مؤجل بينهما'), "852 tail"
assert _BREAKS["946"].endswith('والمدخل 8155 مغطى بينهما'), "946 tail"
assert _BREAKS["947"].endswith('والمدخل 8155 مغطى بينهما'), "947 tail"
assert _BREAKS["948"].endswith('والمدخل 8155 مغطى بينهما'), "948 tail"
assert _BREAKS["1014"].endswith('والمدخل 8199 مؤجل بينهما'), "1014 tail"
assert _BREAKS["1015"].endswith('والمدخل 8199 مؤجل بينهما'), "1015 tail"
assert _BREAKS["1054"].endswith('والمدخل 8231 مغطى بينهما'), "1054 tail"
assert _BREAKS["1068"].endswith('والمدخل 8245 مغطى بينهما'), "1068 tail"
assert _BREAKS["1069"].endswith('والمدخل 8248 مغطى بينهما'), "1069 tail"
assert _BREAKS["1162"].endswith('والمدخل 8314 مؤجل بينهما'), "1162 tail"
assert _BREAKS["1163"].endswith('والمدخل 8314 مؤجل بينهما'), "1163 tail"
assert _BREAKS["1164"].endswith('والمدخل 8314 مؤجل بينهما'), "1164 tail"
assert _BREAKS["1165"].endswith('والمدخل 8314 مؤجل بينهما'), "1165 tail"
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_484.json left untouched)")
# unwritten clauses survive ONLY in breaks 476, 480 and 520 (as in 480).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 714 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 1169

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb, tail in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        elif entry < bb:
            ph = dist_phrase('قبل', 0)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d%s'
                     % (num, iw, text, ph, ba, bb, tail))
    return ' '.join(parts)

# Box-order step (458 FIX 6): reorder boxes to al-Mizzi (full-list)
# order where a part ordered them by fame; patch the kept-names
# enumerations in the «القائمتان» note to match.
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
            print(f"BOX-ORDER {n} {kind}: box reordered to al-Mizzi order")
            q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
            assert q, (n, "no القائمتان alert for box-order fix")
            qnote = q[0]["note"]
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert qnote.count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = qnote.replace(old_join, new_join)
            print(f"BOX-ORDER {n} {kind}: القائمتان kept-names enumeration reordered to match")

# Covered clause (5 covered, 1 deferred 7890/276 in range) + deferred clause (273 active, next 277) — exact per part.
PART_CLAUSE = {'A': 'والمداخل المغطاة في الدفعة 7878 يوسف بن ماهك بن بهزاد مغطى بالراوي 701 و7887 يوسف بن موسى القطان مغطى بالراوي 1546 و7892 يوسف بن يحيى البويطي مغطى بالراوي 1509 و7893 يوسف بن يزيد القراطيسي مغطى بالراوي 1664 و7895 يوسف بن يعقوب الماجشون مغطى بالراوي 1122 والمؤجلة في المدى 7890 يوسف بن ميمون الكوفي تمييز مؤجلة بالاسم 276 والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق والمؤجلون الفعالون 273 والتالي 277', 'B': 'والمغطاة في الدفعة خمسة مداخل من 7877 إلى 7898 وهي وبين 7877 و7878 الكسر 613 صفحة إسلام ويب 8520 إحالة يوسف بن مازن في ترجمة يوسف بن سعد و7878 يوسف بن ماهك بن بهزاد مغطى بالراوي 701 و7887 يوسف بن موسى القطان مغطى بالراوي 1546 و7892 يوسف بن يحيى البويطي مغطى بالراوي 1509 و7893 يوسف بن يزيد القراطيسي مغطى بالراوي 1664 و7895 يوسف بن يعقوب الماجشون مغطى بالراوي 1122 والجديد السادس عشر المدخل 7898 يوسف القرشي الأموي المدني مكتوب بالراوي 7829 في الجزء د والمؤجل بالاسم في مدى الدفعة من 7877 إلى 7898 مدخل واحد وهو 7890 يوسف بن ميمون الكوفي تمييز مؤجل بالاسم 276 والمؤجلون النشطون 273 والمؤجل التالي 277', 'C': 'والمغطاة في مدى الدفعة من المدخل 7877 إلى المدخل 7898 خمسة المدخل 7878 يوسف بن ماهك بن بهزاد مغطى بالراوي 701 والمدخل 7887 يوسف بن موسى القطان مغطى بالراوي 1546 والمدخل 7892 يوسف بن يحيى البويطي مغطى بالراوي 1509 والمدخل 7893 يوسف بن يزيد القراطيسي مغطى بالراوي 1664 والمدخل 7895 يوسف بن يعقوب الماجشون مغطى بالراوي 1122 والمؤجل بالاسم في المدى المدخل 7890 يوسف بن ميمون الكوفي تمييز المؤجل 276 والمؤجلون الفعّالون 273 والتالي 277', 'D': 'والمغطاة في مدى الدفعة خمسة المدخل 7878 يوسف بن ماهك بن بهزاد مغطى بالراوي 701 والمدخل 7887 يوسف بن موسى القطان مغطى بالراوي 1546 والمدخل 7892 يوسف بن يحيى البويطي مغطى بالراوي 1509 والمدخل 7893 يوسف بن يزيد القراطيسي مغطى بالراوي 1664 والمدخل 7895 يوسف بن يعقوب الماجشون مغطى بالراوي 1122 والكسر 613 داخل المدى بين المدخلين 7877 و7878 قبل المغطى 7878 فالمداخل 7877 إلى 7898 اثنان وعشرون مدخلا ستة عشر جديدا وخمسة مغطاة ومؤجل واحد بالاسم والمؤجل بالاسم في مدى الدفعة واحد المؤجل 276 المدخل 7890 يوسف بن ميمون الكوفي تمييز باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 273 والتالي 277'}
TAIL_BY_N = {7814: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 537', 7815: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 537', 7816: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 537', 7817: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 537', 7818: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7819: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7820: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7821: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7822: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7823: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7824: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7825: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7826: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7827: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7828: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538', 7829: 'والأجسام حية من مسحي 483 و484 ونص التقريب حي من الشاملة 538'}
ORDINAL = {7814: 'الأول', 7815: 'الثاني', 7816: 'الثالث', 7817: 'الرابع', 7818: 'الخامس', 7819: 'السادس', 7820: 'السابع', 7821: 'الثامن', 7822: 'التاسع', 7823: 'العاشر', 7824: 'الحادي عشر', 7825: 'الثاني عشر', 7826: 'الثالث عشر', 7827: 'الرابع عشر', 7828: 'الخامس عشر', 7829: 'السادس عشر'}
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert TAIL_BY_N[rec["n"]] in _num["note"] and _num["note"].endswith(TAIL_BY_N[rec["n"]]), \
        (rec["n"], "batch tail missing/wrong")
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    assert "هذا هو الجديد %s في الدفعة" % ORDINAL[rec["n"]] in _num["note"], \
        (rec["n"], "ordinal marker wrong")

# Deslash guard (458 FIX 7).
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
        print(f"DESLASH {rec['n']}: numbering-note tail deslashed")

# Covered/deferred clauses present in every note.
for rec in records:
    _num = rec["alerts"][0]
    p = part_of[rec["n"]]
    assert PART_CLAUSE[p] in _num["note"], (rec["n"], "covered/deferred clause missing")
    _ci = _num["note"].find(PART_CLAUSE[p]) + len(PART_CLAUSE[p])
    _ni = _num["note"].find("هذا هو الجديد", _ci)
    assert _ni > _ci, (rec["n"], "new-number marker missing after covered clause")
    _seg = _num["note"][_num["note"].find(PART_CLAUSE[p]):_ni]
    assert "273" in _seg and "277" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (5 covered, 1 deferred 7890/276 in range) + deferred clause (273 active, next 277) in all 16 notes")

# No Prophet in any shaykh box in 484 (all 16 are later narrators).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7814: (7877, 7149, 8519, 537, 728, 1370), 7815: (7879, 7151, 8522, 537, 728, 1371), 7816: (7880, 7152, 8523, 537, 728, 1371), 7817: (7881, 7153, 8524, 537, 728, 1371), 7818: (7882, 7154, 8525, 538, 728, 1371), 7819: (7883, 7155, 8526, 538, 728, 1371), 7820: (7884, 7156, 8527, 538, 728, 1371), 7821: (7885, 7157, 8528, 538, 728, 1371), 7822: (7886, 7158, 8529, 538, 728, 1371), 7823: (7888, 7160, 8531, 538, 728, 1371), 7824: (7889, 7161, 8532, 538, 728, 1371), 7825: (7891, 7162, 8533, 538, 729, 1371), 7826: (7894, 7165, 8536, 538, 729, 1371), 7827: (7896, 7167, 8538, 538, 729, 1371), 7828: (7897, 7168, 8539, 538, 729, 1371), 7829: (7898, 7169, 8540, 538, 729, 1371)}

# FIX 1 above; SPAN unification expected (tens grammar, see docstring);
# no other assemble fix unless BOX-ORDER/DESLASH prints (documented in audit).

trimmed, full = [], []
for rec0 in records:
    rec = copy.deepcopy(rec0)
    n = rec["n"]
    entry, tk, iw, sh, off = MAP[n][0], MAP[n][1], MAP[n][2], MAP[n][3], MAP[n][4]
    iwoff = MAP[n][5]
    assert (off is None or entry - off == tk) and tk + iwoff == iw, (n, "offset arithmetic")
    assert rec["gauge"] == 0, (n, "gauge")
    assert len(rec["shuyukh"]) <= 6 and len(rec["talamid"]) <= 6, (n, "box > 6")
    assert len(rec["alerts"]) == 5, (n, "alerts != 5")
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_484 + " و" or note[s:e].rstrip() == HISTORY_484, (n, "draft history is not canonical HISTORY_484")
    # Rebuild the break span from BREAKS_484.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_484.json canonical text")
    note = _head + _new_span + _tail
    assert "مكتوب بالراوي 7311 في الجزء ب" not in note, (n, "stale 525 الجزء ب survives")
    assert "مكتوب بالراوي 7311 في الجزء ج" in note, (n, "525 الجزء ج missing")
    # Break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 1170)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 1170)) + ([613] if part_of[n] == "B" else []), (n, "breaks not sorted (part B cites 613 again in covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_484 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 714 + (1 if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "273" in _seg and "277" in _seg, (n, "deferred clause missing", _seg)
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
    q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
    assert q, (n, "no القائمتان alert")
    qnote = q[0]["note"]
    if len(full_sh) >= 2 and len(full_ta) >= 2:
        assert str(len(full_sh)) in qnote and str(len(full_ta)) in qnote, (n, "counts missing in القائمتان")
    for x in drop_sh + drop_ta:
        assert x in qnote, (n, "dropped name not documented:", x)
    assert not re.search(r"أبا(?![\u0600-\u06FF])", qnote), (n, "أبا in القائمتان")
    for a in rec["alerts"]:
        for field in ("name", "note"):
            v = a[field]
            assert "=" not in v and "#" not in v and "/" not in v, (n, a["name"], field)
        assert a["name"] and a["note"], (n, "empty alert")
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

def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_484 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_484 + " و" or list(spans)[0].rstrip() == HISTORY_484, "history span is not canonical"
print("HISTORY_484 identical in all 16 (HISTORY_483 + the new sentences, hashes normalised)")

# Visible-field scan: no equals sign and no hash sign in any string value.
def _scan(o, path):
    if isinstance(o, str):
        assert "=" not in o and "#" not in o, (path, o[:120])
    elif isinstance(o, dict):
        for k, v in o.items():
            _scan(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            _scan(v, "%s[%d]" % (path, i))
for r in trimmed + full:
    _scan(r, str(r["n"]))
print("SCAN: no equals sign and no hash sign in any string value of the 16 records")

# Tallies against the survey expectation (printed, and asserted here so a
# silent drift cannot pass assembly).
_jarh = {"literal": 0, "formulated": 0, "unmentioned": 0}
_hadith = {"text": 0, "topic": 0, "none": 0}
_deaths = {"numeric": 0, "textual": 0, "none": 0}
JARH_LITERAL = {7816, 7817, 7818, 7819, 7821, 7822, 7823, 7824, 7825, 7826, 7827, 7828, 7829}
JARH_FORMULATED = {7815, 7820}
JARH_UNKNOWN = {7814}
HADITH_TEXT = {7817, 7820, 7821, 7822, 7824}
HADITH_TOPIC = set()
HADITH_NONE = set(range(7814, 7830)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7819, 7821, 7825, 7827, 7828}
DEATH_TEXTUAL = set()
DEATH_UNKNOWN = set(range(7814, 7830)) - DEATH_NUMERIC - DEATH_TEXTUAL
for r in trimmed:
    if r["n"] in JARH_UNKNOWN:
        assert r["jarh"].startswith("غير مذكور"), r["n"]
        _jarh["unmentioned"] += 1
    elif r["n"] in JARH_FORMULATED:
        _jarh["formulated"] += 1
    else:
        assert r["n"] in JARH_LITERAL, r["n"]
        _jarh["literal"] += 1
    if r["n"] in HADITH_NONE:
        assert r["hadith"].startswith("لم يرد في ترجمته عند المزي حديث"), (r["n"], r["hadith"][:80])
        _hadith["none"] += 1
    elif r["n"] in HADITH_TOPIC:
        _hadith["topic"] += 1
    else:
        assert r["n"] in HADITH_TEXT, r["n"]
        _hadith["text"] += 1
    if r["n"] in DEATH_UNKNOWN:
        assert r["death"] == "غير مذكورة", (r["n"], r["death"])
        _deaths["none"] += 1
    elif r["n"] in DEATH_NUMERIC:
        assert re.search(r"\d", r["death"]), (r["n"], r["death"])
        _deaths["numeric"] += 1
    else:
        _deaths["textual"] += 1
_full_sh = sum(len(r["shuyukh"]) for r in full)
_full_ta = sum(len(r["talamid"]) for r in full)
_box_sh = sum(len(r["shuyukh"]) for r in trimmed)
_box_ta = sum(len(r["talamid"]) for r in trimmed)
_alerts = sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 13/2/1)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 5/0/11)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 5/0/11)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 121/132, boxes 60/67, dropped 61/65)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (13, 2, 1), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (5, 0, 11), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (5, 0, 11), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (121, 132, 60, 67), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch484.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch484_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE484 OK")

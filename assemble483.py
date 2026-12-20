#!/usr/bin/env python3
"""assemble483.py — assembles data/batch483.json + data/full_lists_archive/batch483_full.json
from the four part drafts (A: 7798-7801, B: 7802-7805, C: 7806-7809, D: 7810-7813).
Composition (tmp/483/survey483.md; audit_batch482 boundary confirmed verbatim):
entries 7858-7876 (19) = 16 new (7798-7813) + 3 covered (7866<-1630,
7870<-398, 7872<-1353) + 0 deferred by name; deferred 271/272/273/274/275
remaining, 262/270 closed in 474; 272 active, next 276.
Offsets: TK entry-729 at 7858 then entry-728 from 7859 (TK 7130 tarjama with
no Taqrib entry, break 611); IW TK+1368 at 7798, +1369 (7799-7808), +1370
(7809-7813, after break 612); Shamela 536 (7798-7804), 537 (7805-7813).
Breaks 967-1054 recorded in 483, positions in the 499-503 range
(599 total 456-1054); breaks 610/611/612 inside the range recorded earlier.
GATE: the four part drafts of 483 complete (draft.json + full_lists.json +
notes.md in tmp/483/A|B|C|D); no prior-batch closing gate (482 and 484 are
assembled in parallel; merge order is not this script's concern).
STEP 0: BREAKS_483.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_483 = BREAKS_482 + breaks 967-1054 exactly. Breaks 615, 643, 651,
720-730, 739, 740, 743, 744, 756, 848-852, 1014, 1015 carry a deferred-entry
tail after their two entries and breaks 946, 947, 948, 1054 a covered-entry
tail — preserved.
STEP 0b: HISTORY_483.txt (= HISTORY_482 + the new survey sentences, breaks
967-1054 + deferrals 8185/8199/8213 + covered 8231 + TK 7473/7491 tarjamas)
carries two inherited hash signs (#270, #262) and (TK 6947) with parens/Latin,
all tofu in visible fields (343 lesson); drafts carry them normalised.
Parts A/B/C normalised it as one wording, part D as another — FIX 1 unifies
parts A/B/C to the D form in memory; stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7798-7809)
unified to the D canonical form, so HISTORY_483 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_483.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite breaks 610/611/612 by number after the span
(inside the covered clause); the span itself is 456-1054 in all 16.
Non-thabit 0 (all 351 relations thabit).
Expected tallies: jarh 14 literal / 1 formulated / 1 unmentioned;
hadith 4 text / 1 topic / 11 none;
deaths 6 numeric / 1 textual / 9 none;
relations full 136 shuyukh / 215 talamid, boxes 81 / 82, dropped 55 / 133
(survey483 total line said 216/134 — its own per-narrator counts sum to
215/133; the recomputed figures govern);
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: the four part drafts of 483 are complete (no prior-batch closing
# gate — 482/484 assemble in parallel; merge order is not decided here).
for _p in PARTS:
    for _f in ("draft.json", "full_lists.json", "notes.md"):
        assert os.path.exists(os.path.join(ROOT, "tmp", "483", _p, _f)), \
            ("GATE: part file missing", _p, _f)
def load(p):
    with open(os.path.join(ROOT, "tmp", "483", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "483", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7798, 7814)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7798, 7814)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7798-7809)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 3-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7866", "1630", "7870", "398", "7872", "1353", "272", "276"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 3 covered + 0 deferred in range / 272 active, next 276, in all 16 notes")

# HISTORY_483 = HISTORY_482 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 967-1054 + deferrals 8185/8199/8213 + covered 8231 +
# TK 7473/7491 tarjamas with no Taqrib entry), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_482_STORED_BASE = open(os.path.join(ROOT, "tmp", "483", "HISTORY_482.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_483 = 'ثم جسم إسلام ويب 9152 إحالة أبي صالح كاتب الليث بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1717 من الترجمة 7436 ثم جسما إسلام ويب 9154 و9155 إحالتا أبي صالح عبد الغفار بن داود وأبي صالح الحنفي عبد الرحمن بن قيس بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1719 من الترجمة 7437 ثم أجسام إسلام ويب 9158 و9159 و9160 و9161 إحالات أبي صالح السمان ذكوان وأبي صالح الغفاري وأبي صالح محمد بن زنبور وأبي صالح مولى التوأمة نبهان بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1723 من الترجمة 7439 ثم جسم إسلام ويب 9164 إحالة أبي صالح ميسرة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1724 من الترجمة 7441 ثم أجسام إسلام ويب 9166 و9167 و9168 و9169 و9170 و9171 و9172 و9173 و9174 و9175 و9176 إحالات أبي صالح مولى أم هانئ باذام وأبي صالح رجل من همدان الوهم وأبي الصباح الأيلي وأبي الصباح سليمان بن يسير وأبي الصباح محمد بن شمير وأبي صخر الأيلي وأبي صخر حميد بن زياد وأبي صخرة جامع بن شداد وأبي صدقة العجلي وأبي صدقة مولى أنس توبة وأبي الصديق الناجي بلا أرقام ترجمة فأزاحت إسلام ويب أحد عشر مداخل فصارت إسلام ويب تساوي الترجمة زائد 1735 من الترجمة 7442 ثم أجسام إسلام ويب 9178 و9179 و9180 و9181 إحالات أبي الصعبة عبد العزيز وأبي صفوان بن عميرة وأبي صفوان الأموي وأبي صفوان مهران بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1739 من الترجمة 7443 ثم جسم إسلام ويب 9184 إحالة أبي الصلت عبد السلام بن صالح بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1740 من الترجمة 7445 ثم جسم إسلام ويب 9186 إحالة أبي الصهباء صهيب بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1741 من الترجمة 7446 ثم جسما إسلام ويب 9188 و9189 إحالتا أبي صيفي بشير بن ميمون وأبي الضحى مسلم بن صبيح بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1743 من الترجمة 7447 ثم جسم إسلام ويب 9191 إحالة أبي ضمرة أنس بن عياض بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1744 من الترجمة 7448 ثم جسم إسلام ويب 9193 إحالة أبي طالب زيد بن أخزم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1745 من الترجمة 7449 ثم جسما إسلام ويب 9195 و9196 إحالتا أبي طالوت عبد السلام بن أبي حازم وأبي الطاهر أحمد بن عمرو بن السرح بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1747 من الترجمة 7450 ثم المدخل 8185 أبو طريف آخر صحابي هذلي تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8186 ثم جسم إسلام ويب 9200 إحالة أبي الطفيل عامر بن واثلة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1748 من الترجمة 7453 ثم جسما إسلام ويب 9202 و9203 إحالتا أبي طلحة الأنصاري زيد بن سهل وأبي طلحة نعيم بن زياد بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1750 من الترجمة 7454 ثم أجسام إسلام ويب 9206 و9207 و9208 و9209 و9210 و9211 إحالات أبي طلحة شداد بن سعيد وأبي طهفة الغفاري الوهم وأبي طوالة عبد الله بن عبد الرحمن بن معمر وأبي طيبة الكلاعي وأبي طيبة المروزي عبد الله بن مسلم وأبي ظبيان الجنبي حصين بن جندب بلا أرقام ترجمة فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1756 من الترجمة 7456 ثم جسما إسلام ويب 9214 و9215 إحالتا أبي ظفر عبد السلام بن مطهر وأبي ظلال هلال بن أبي هلال بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1758 من الترجمة 7458 ثم جسما إسلام ويب 9218 و9219 إحالتا أبي عاصم محمد بن أبي أيوب وأبي عاصم أحمد بن جواس بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1760 من الترجمة 7460 ثم جسما إسلام ويب 9222 و9223 إحالتا أبي عاصم النبيل الضحاك بن مخلد وأبي عاصم خشيش بن أصرم بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1762 من الترجمة 7462 ثم جسم إسلام ويب 9225 إحالة أبي العالية الرياحي رفيع بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1763 من الترجمة 7463 ثم المدخل 8199 أبو عامر الأشعري صحابي آخر عم أبي موسى تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8200 ثم جسما إسلام ويب 9227 و9228 إحالتا أبي عامر الألهاني عبد الله بن غابر وأبي عامر الأوصابي لقمان بن عامر بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1765 من الترجمة 7464 ثم أجسام إسلام ويب 9230 و9231 و9232 إحالات أبي عامر الخزاز صالح بن رستم وأبي عامر العقدي عبد الملك بن عمرو وأبي عامر الهوزني عبد الله بن لحي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1768 من الترجمة 7465 ثم جسما إسلام ويب 9235 و9236 إحالتا أبي عباد يحيى بن عباد الضبعي وأبي عبادة الزرقي عيسى بن عبد الرحمن بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1770 من الترجمة 7467 ثم جسم إسلام ويب 9238 إحالة أبي العباس الشاعر السائب بن فروخ بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1771 من الترجمة 7468 ثم أجسام إسلام ويب 9241 و9242 و9243 و9244 إحالات أبي عبد الله سلمان الأغر وأبي عبد الله زريق الألهاني وأبي عبد الله سالم البراد وأبي عبد الله ميمون البصري بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1775 من الترجمة 7470 ثم جسم إسلام ويب 9247 إحالة أبي عبد الله الجسري حميري بن بشير بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1776 من الترجمة 7472 ثم ترجمة تهذيب الكمال 7473 أبو عبد الله الدوسي ابن عم أبي هريرة بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8209 ثم أجسام إسلام ويب 9251 و9252 و9253 إحالات أبي عبد الله الشقري سلمة بن تمام وأبي عبد الله الصنابحي عبد الرحمن بن عسيلة وأبي عبد الله القراظ دينار بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1779 من الترجمة 7475 ثم المدخل 8213 أبو عبد الله رجل له صحبة وحديث في الصوم بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8214 ثم جسم إسلام ويب 9258 إحالة أبي عبد الله مولى شداد سالم النصري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1780 من الترجمة 7479 ثم جسم إسلام ويب 9264 إحالة أبي عبد الرحمن الأفريقي عبد الله بن عمر بن غانم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1781 من الترجمة 7484 ثم أجسام إسلام ويب 9267 و9268 و9269 و9270 إحالات أبي عبد الرحمن الحبلي عبد الله بن يزيد وأبي عبد الرحمن إسحاق بن أسيد وأبي عبد الرحمن السلمي عبد الله بن حبيب وأبي عبد الرحمن النضر بن منصور بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1785 من الترجمة 7486 ثم جسم إسلام ويب 9272 إحالة أبي عبد الرحمن المقرئ عبد الله بن يزيد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1786 من الترجمة 7487 ثم أجسام إسلام ويب 9274 و9275 و9276 و9277 إحالات أبي عبد الرحيم خالد بن أبي يزيد وأبي عبد السلام صالح بن رستم الدمشقي وأبي عبد الصمد عبد العزيز بن عبد الصمد وأبي عبد العزيز يحيى بن عبد العزيز الأردني بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1790 من الترجمة 7488 ثم أجسام إسلام ويب 9281 و9282 و9283 و9284 و9285 و9286 و9287 و9288 إحالات أبي عبلة الوهم وأبي عبيد الله معاوية بن صالح الأشعري وأبي عبيد الله مسلم بن مشكم وأبي عبيد الله سعيد بن عبد الرحمن المخزومي وأبي عبيد الله أحمد بن عبد الرحمن بن وهب وأبي عبيد الله المكي سليم وأبي عبيد الله حماد بن الحسن الوراق وأبي عبيد القاسم بن سلام بلا أرقام ترجمة فأزاحت إسلام ويب ثمانية مداخل فصارت إسلام ويب تساوي الترجمة زائد 1798 من الترجمة 7491 ثم ترجمة تهذيب الكمال 7491 أبو عبيد الزرقي ويقال أبو عبد الله بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8227 ثم جسما إسلام ويب 9292 و9293 إحالتا أبي عبيد مولى ابن أزهر سعد بن عبيد وأبي عبيدة بن الجراح عامر بن عبد الله بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1800 من الترجمة 7494 ثم جسم إسلام ويب 9295 إحالة أبي عبيدة بن أبي السفر أحمد بن عبد الله بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1801 من الترجمة 7495 ثم المدخل 8231 أبو عبيدة بن عبد الله بن مسعود هو عامر المغطى بالراوي 615 بلا ترجمة مستقلة مرقمة في تهذيب الكمال في الكنى فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8232 ثم جسم إسلام ويب 9297 إحالة أبي عبيدة بن عبد الله بن مسعود عامر بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1802 من الترجمة 7496'
HISTORY_483 = HISTORY_482_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_483  # stored separator is a newline (drafts preserve it)
HISTORY_483_STORED = open(os.path.join(ROOT, "tmp", "483", "HISTORY_483.txt"), encoding="utf-8").read().strip()
assert HISTORY_483_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_483_STORED and "المؤجل #262" in HISTORY_483_STORED and "(TK 6947)" in HISTORY_483_STORED, "STEP 0b: stored HISTORY_483 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_483_STORED.startswith(HISTORY_482_STORED_BASE), "HISTORY_483 must start with HISTORY_482 verbatim"
assert HISTORY_483_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_483, "HISTORY_483 file (normalised) must equal HISTORY_482 (normalised) + the new sentences"
print("HISTORY_483 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_482 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
 # Canonical fracture clauses from BREAKS_483.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num483D', os.path.join(ROOT, "tmp", "483", "D", "numbering483.py"))
num483D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num483D)
dist_phrase = num483D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ (?:مؤجل|مغطى) بينهما)?$')  # 615 deferred tail + 946 covered tail preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "483", "BREAKS_483.json"), encoding="utf-8"))
_BREAKS_482 = json.load(open(os.path.join(ROOT, "tmp", "483", "BREAKS_482.json"), encoding="utf-8"))
assert len(_BREAKS) == 599 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 1054
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_483['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 966} == _BREAKS_482, \
    "BREAKS_483 must extend BREAKS_482 with exactly breaks 967-1054"
assert "صفحة إسلام ويب 9152" in _BREAKS["967"] and "صفحة إسلام ويب 9154" in _BREAKS["968"] and "صفحة إسلام ويب 9155" in _BREAKS["969"] and "صفحة إسلام ويب 9249" in _BREAKS["1027"] and "صفحة إسلام ويب 9289" in _BREAKS["1050"] and "صفحة إسلام ويب 9297" in _BREAKS["1054"]
assert _BREAKS["615"].endswith('والمدخل 7915 مؤجل بينهما'), "615 tail"
assert _BREAKS["643"].endswith('والمدخل 7937 مؤجل بينهما'), "643 tail"
assert _BREAKS["651"].endswith('والمدخل 7941 مؤجل بينهما'), "651 tail"
for _k in ("720", "721", "722", "723", "724", "725", "726", "727", "728", "729", "730"):
    assert _BREAKS[_k].endswith('والمدخل 8005 مؤجل بينهما'), (_k, "tail")
for _k in ("739", "740"):
    assert _BREAKS[_k].endswith('والمدخل 8018 مؤجل بينهما'), (_k, "tail")
for _k in ("743", "744"):
    assert _BREAKS[_k].endswith('والمدخل 8023 مؤجل بينهما'), (_k, "tail")
assert _BREAKS["756"].endswith('والمدخل 8028 مؤجل بينهما'), "756 tail"
for _k in ("848", "849", "850", "851", "852"):
    assert _BREAKS[_k].endswith('والمدخل 8094 مؤجل بينهما'), (_k, "tail")
for _k in ("946", "947", "948"):
    assert _BREAKS[_k].endswith('والمدخل 8155 مغطى بينهما'), (_k, "covered tail")
for _k in ("1014", "1015"):
    assert _BREAKS[_k].endswith('والمدخل 8199 مؤجل بينهما'), (_k, "tail")
assert _BREAKS["1054"].endswith('والمدخل 8231 مغطى بينهما'), "1054 covered tail"
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_483.json left untouched)")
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
assert len(FRACTURES) == 599 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 1054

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

# Covered clause (3 covered, 0 deferred in range) + deferred clause (272 active, next 276) — exact per part.
PART_CLAUSE = {'A': 'والمداخل المغطاة في الدفعة 7866 يوسف بن سعيد المصيصي مغطى بالراوي 1630 و7870 يوسف بن عبد الله بن سلام مغطى بالراوي 398 و7872 يوسف بن عدي مغطى بالراوي 1353 ولا مؤجل جديد في المدى والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 272 والتالي 276', 'B': 'والمغطاة في الدفعة ثلاثة مداخل من 7858 إلى 7876 وهي وبين 7858 و7859 الكسر 610 صفحة إسلام ويب 8498 وهم يوسف بن ثابت وبين 7858 و7859 الكسر 611 صفحة إسلام ويب 8499 ترجمة يوسف بن الحكم بن أبي سفيان بلا مدخل تقريب و7866 يوسف بن سعيد بن مسلم المصيصي مغطى بالراوي 1630 و7870 يوسف بن عبد الله بن سلام مغطى بالراوي 398 وبين 7870 و7871 الكسر 612 صفحة إسلام ويب 8512 إحالة يوسف بن عبد الله بن نجيد في ترجمة أبيه عبد الله بن نجيد و7872 يوسف بن عدي مغطى بالراوي 1353 والجديد السادس عشر المدخل 7876 يوسف بن عيسى بن دينار الزهري مكتوب بالراوي 7813 في الجزء د ولا مؤجل بالاسم في مدى الدفعة من 7858 إلى 7876 والمؤجلون النشطون 272 والمؤجل التالي 276', 'C': 'والمغطاة في مدى الدفعة من المدخل 7858 إلى المدخل 7876 ثلاثة المدخل 7866 يوسف بن سعيد المصيصي مغطى بالراوي 1630 والمدخل 7870 يوسف بن عبد الله بن سلام مغطى بالراوي 398 والمدخل 7872 يوسف بن عدي مغطى بالراوي 1353 ولا مؤجل بالاسم في المدى والمؤجلون الفعّالون 272 والتالي 276', 'D': 'والمغطاة في مدى الدفعة ثلاثة المدخل 7866 يوسف بن سعيد المصيصي مغطى بالراوي 1630 والمدخل 7870 يوسف بن عبد الله بن سلام مغطى بالراوي 398 والمدخل 7872 يوسف بن عدي مغطى بالراوي 1353 والكسور 610 إلى 612 داخل المدى بين المغطاة والجدد والكسر 612 بين المدخلين 7870 و7871 قبل الراوي 7809 فالمداخل 7858 إلى 7876 تسعة عشر مدخلا ستة عشر جديدا وثلاثة مغطاة ولا مؤجل بالاسم في مدى الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 272 والتالي 276'}
TAIL_BY_N = {7798: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7799: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7800: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7801: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7802: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7803: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7804: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 536', 7805: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7806: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7807: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7808: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7809: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7810: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7811: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7812: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537', 7813: 'والأجسام حية من مسحي 482 و483 ونص التقريب حي من الشاملة 537'}
ORDINAL = {7798: 'الأول', 7799: 'الثاني', 7800: 'الثالث', 7801: 'الرابع', 7802: 'الخامس', 7803: 'السادس', 7804: 'السابع', 7805: 'الثامن', 7806: 'التاسع', 7807: 'العاشر', 7808: 'الحادي عشر', 7809: 'الثاني عشر', 7810: 'الثالث عشر', 7811: 'الرابع عشر', 7812: 'الخامس عشر', 7813: 'السادس عشر'}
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
    assert "272" in _seg and "276" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (3 covered, 0 deferred in range) + deferred clause (272 active, next 276) in all 16 notes")

# No Prophet in any shaykh box in 483 (all 16 are later narrators).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7798: (7858, 7129, 8497, 536, 729, 1368), 7799: (7859, 7131, 8500, 536, 728, 1369), 7800: (7860, 7132, 8501, 536, 728, 1369), 7801: (7861, 7133, 8502, 536, 728, 1369), 7802: (7862, 7134, 8503, 536, 728, 1369), 7803: (7863, 7135, 8504, 536, 728, 1369), 7804: (7864, 7136, 8505, 536, 728, 1369), 7805: (7865, 7137, 8506, 537, 728, 1369), 7806: (7867, 7139, 8508, 537, 728, 1369), 7807: (7868, 7140, 8509, 537, 728, 1369), 7808: (7869, 7141, 8510, 537, 728, 1369), 7809: (7871, 7143, 8513, 537, 728, 1370), 7810: (7873, 7145, 8515, 537, 728, 1370), 7811: (7874, 7146, 8516, 537, 728, 1370), 7812: (7875, 7147, 8517, 537, 728, 1370), 7813: (7876, 7148, 8518, 537, 728, 1370)}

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
    assert note[s:e].rstrip() == HISTORY_483 + " و" or note[s:e].rstrip() == HISTORY_483, (n, "draft history is not canonical HISTORY_483")
    # Rebuild the break span from BREAKS_483.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_483.json canonical text")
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
    assert sorted(_nums) == list(range(456, 1055)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 1055)) + ([610, 611, 612] if part_of[n] == "B" else []), (n, "breaks not sorted (part B cites 610/611/612 again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_483 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 599 + (3 if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "272" in _seg and "276" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_483 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_483 + " و" or list(spans)[0].rstrip() == HISTORY_483, "history span is not canonical"
print("HISTORY_483 identical in all 16 (HISTORY_482 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7798, 7799, 7800, 7801, 7802, 7805, 7806, 7807, 7808, 7809, 7810, 7811, 7812, 7813}
JARH_FORMULATED = {7803}
JARH_UNKNOWN = {7804}
HADITH_TEXT = {7799, 7803, 7804, 7805}
HADITH_TOPIC = {7810}
HADITH_NONE = set(range(7798, 7814)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7798, 7800, 7802, 7810, 7812, 7813}
DEATH_TEXTUAL = {7801}
DEATH_UNKNOWN = set(range(7798, 7814)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 14/1/1)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 4/1/11)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 6/1/9)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 136/215, boxes 81/82, dropped 55/133)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (14, 1, 1), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (4, 1, 11), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (6, 1, 9), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (136, 215, 81, 82), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch483.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch483_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE483 OK")

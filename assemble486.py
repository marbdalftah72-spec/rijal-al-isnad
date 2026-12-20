#!/usr/bin/env python3
"""assemble486.py — assembles data/batch486.json + data/full_lists_archive/batch486_full.json
from the four part drafts (A: 7846-7849, B: 7850-7853, C: 7854-7857, D: 7858-7861).
Composition (tmp/486/survey486.md; audit_batch485 boundary confirmed verbatim):
entries 7924-7942 (19) = 16 new (7846-7861) + 1 covered (7940<-541)
+ 2 deferred by name (7937 #279, 7941 #280 — wahm whose sawab 464 was read
directly, so deferred not covered); 277 active, next 281.
Offsets: TK entry-731 (7924-7925), entry-730 (7926-7936), entry-731
(7938-7940), entry-732 (7942); IW TK+1377 rising to TK+1408;
Shamela 542 (7846-7850), 543 (7851-7859), 544 (7860-7861).
Breaks 1282-1453 recorded in 486, positions in the 512-515 range
(998 total 456-1453); breaks 620-651 inside the range recorded earlier.
GATE: the four parts of 486 are complete (draft + full_lists + notes in
tmp/486/A..D); no prior-batch closure is required for assembly here
(no render/merge in this work).
STEP 0: BREAKS_486.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_486 = BREAKS_485 + breaks 1282-1453 exactly. 68 breaks carry a tail
after their two entries (deferred/covered entry between them) — preserved.
STEP 0b: HISTORY_486.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7846-7857)
unified to the D canonical form, so HISTORY_486 is identical in all 16.
FIX 2 (coordinator): 7861 numbering note named prev entry 7940 (covered)
skipping deferred 7941; corrected in memory to prev entry 7941 deferred
#280 (part D notes.md itself places 7942 after 7941; covered 7940 remains
cited in the covered clause and break 651). Drafts untouched.
SPAN: break spans rebuilt from BREAKS_486.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite breaks 620-651 by number after the span
(inside the covered clause); the span itself is 456-1453 in all 16.
Non-thabit 0 (all 50 relations thabit, all displayed, dropped 0/0);
the Prophet is in the shaykh boxes of 7846 and 7853 only.
Expected tallies: jarh 5 literal / 1 formulated / 10 unmentioned;
hadith 9 text / 2 topic / 5 none;
deaths 0 numeric / 1 textual / 15 none;
relations full 24 shuyukh / 26 talamid, boxes 24 / 26, dropped 0 / 0;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: parts of 486 complete (no prior-batch closure gate for assembly).
for _p in PARTS:
    for _f in ("draft.json", "full_lists.json", "notes.md"):
        assert os.path.exists(os.path.join(ROOT, "tmp", "486", _p, _f)), \
            ("GATE: part file missing", _p, _f)
def load(p):
    with open(os.path.join(ROOT, "tmp", "486", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "486", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7846, 7862)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7846, 7862)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7846-7857)")

# FIX 2 (coordinator): 7861 prev-entry correction (see docstring).
_r7861 = next(r for r in records if r["n"] == 7861)
_note7861 = _r7861["alerts"][0]["note"]
assert _note7861.count("والمدخل قبله 7940 أبو الأسود الديلي مغطى بالراوي 541") == 1
_r7861["alerts"][0]["note"] = _note7861.replace(
    "والمدخل قبله 7940 أبو الأسود الديلي مغطى بالراوي 541",
    "والمدخل قبله 7941 أبو الأسود السلمي مؤجل بالاسم رقم 280")
print("FIX 2: 7861 prev entry corrected 7940 covered -> 7941 deferred 280")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 1-covered + 2-deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7940", "541", "7937", "279", "7941", "280", "277", "281"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 1 covered + 2 deferred in range / 277 active, next 281, in all 16 notes")

# HISTORY_486 = HISTORY_485 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 1282-1453 + deferrals 8404/8407/8422/8436/8448/8457 in
# the fetched range), with the stored file's two hash signs and «(TK 6947)»
# normalised away in memory (STEP 0b; drafts already carry the normalised
# form, parts A/B/C unified by FIX 1 above).
HISTORY_485_STORED_BASE = open(os.path.join(ROOT, "tmp", "486", "HISTORY_485.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_486 = 'ثم المدخل 8404 أبو موسى عن وهب بن منبه مجهول ووهم من قال إنه إسرائيل بن موسى بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 743 من المدخل 8405 ثم المدخل 8407 أبو ميمون عن رافع بن خديج مجهول وجسمه الوحيد وهم بلا رقم قال النسائي أبو ميمون لا أعرفه بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 744 من المدخل 8408 ثم جسما إسلام ويب 9683 و9684 إحالتا أبي ميسرة عمرو بن شرحبيل وأبي ميمون عن رافع بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2021 من الترجمة 7664 ثم جسما إسلام ويب 9686 و9687 إحالتا أبي نباتة يونس بن يحيى وأبي النجاشي عطاء بن صهيب بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2023 من الترجمة 7665 ثم جسما إسلام ويب 9689 و9690 إحالتا أبي نجيح السلمي عمرو بن عبسة والعرباض بن سارية وأبي نجيح يسار المكي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2025 من الترجمة 7666 ثم جسما إسلام ويب 9693 و9694 إحالتا أبي نصر عبد الملك بن عبد العزيز التمار وأبي نصر عبد الله بن عبد الرحمن الضبي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2027 من الترجمة 7668 ثم جسما إسلام ويب 9697 و9698 إحالتا أبي نصر خيثمة بن أبي خيثمة وأبي نصر حميد بن هلال بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2029 من الترجمة 7670 ثم أجسام إسلام ويب 9700 و9701 و9702 و9703 و9704 إحالات أبي النضر هاشم بن القاسم وأبي النضر إسحاق بن إبراهيم الفراديسي وأبي النضر سالم بن أبي أمية وأبي نضرة المنذر بن مالك وأبي نعامة قيس بن عباية بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2034 من الترجمة 7671 ثم جسما إسلام ويب 9706 و9707 إحالتا أبي نعامة عمرو بن عيسى وأبي النعمان محمد بن الفضل عارم بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2036 من الترجمة 7672 ثم جسما إسلام ويب 9709 و9710 إحالتا أبي نعيم الفضل بن دكين وأبي نعيم عبد الرحمن بن هانئ الصغير بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2038 من الترجمة 7673 ثم جسما إسلام ويب 9712 و9713 إحالتا أبي نعيم ضرار بن صرد وأبي نعيم عبيد بن هشام الحلبي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2040 من الترجمة 7674 ثم جسم إسلام ويب 9715 إحالة أبي نهار عقبة بن عبد الغافر بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2041 من الترجمة 7675 ثم جسم إسلام ويب 9718 إحالة أبي نوح عبد الرحمن بن غزوان قراد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2042 من الترجمة 7677 ثم المدخل 8422 أبو هارون الغنوي إبراهيم بن العلاء بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 745 من المدخل 8423 ثم جسما إسلام ويب 9720 و9721 إحالتا أبي هارون عمارة بن جوين العبدي وأبي هارون موسى بن أبي عيسى المدني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2044 من الترجمة 7678 ثم أجسام إسلام ويب 9725 و9726 و9727 و9728 و9729 و9730 و9731 إحالات أبي هاشم القاسم بن كثير الخارفي وأبي هاشم عمار بن عمارة الزعفراني وأبي هاشم إسماعيل بن كثير المكي وأبي هانئ حميد بن هانئ الخولاني وأبي هبيرة يحيى بن عباد وأبي هبيرة محمد بن الوليد بن هبيرة وأبي الهذيل غالب بن الهذيل بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2051 من الترجمة 7681 ثم أجسام إسلام ويب 9733 و9734 و9735 و9736 و9737 و9738 و9739 إحالات أبي هريرة محمد بن فراس الصيرفي وأبي هشام محمد بن يزيد الرفاعي وأبي هشام المغيرة بن سلمة المخزومي وأبي همام محمد بن الزبرقان الأهوازي وأبي همام محمد بن مجيب الدلال وأبي همام الوليد بن شجاع السكوني وأبي همام عبد الله بن يسار الكوفي بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2058 من الترجمة 7682 ثم أجسام إسلام ويب 9743 و9744 و9745 إحالات أبي هلال محمد بن سليم الراسبي وأبي هلال صوابه هلال أبو طعمة وأبي الهياج حيان بن حصين الأسدي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2061 من الترجمة 7685 ثم جسم إسلام ويب 9747 إحالة أبي الهيثم سليمان بن عمرو العتواري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2062 من الترجمة 7686 ثم جسم إسلام ويب 9750 إحالة أبي الوازع جابر بن عمرو الراسبي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2063 من الترجمة 7688 ثم أجسام إسلام ويب 9752 و9753 و9754 و9755 و9756 إحالات أبي واقد صالح بن محمد بن زائدة الصغير وأبي وائل شقيق بن سلمة وأبي وائل عبد الله بن بحير القاص وأبي وجزة يزيد بن عبيد السعدي وأبي الوداك جبر بن نوف الهمداني بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2068 من الترجمة 7689 ثم المدخل 8436 أبو الورد صحابي آخر روى عنه ولده تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 746 من المدخل 8437 ثم جسما إسلام ويب 9759 و9760 إحالتا أبي الورقاء فائد بن عبد الرحمن العطار وأبي الوضيء عباد بن نسيب القيسي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2070 من الترجمة 7691 ثم أجسام إسلام ويب 9762 و9763 و9764 و9765 و9766 و9767 و9768 إحالات أبي وكيع الجراح بن مليح الرؤاسي وأبي وكيع عنترة بن عبد الرحمن الشيباني وأبي الوليد موسى بن أبي الجارود المكي وأبي الوليد أحمد بن عبد الرحمن بن بكار وأبي الوليد هشام بن عبد الملك الطيالسي وأبي الوليد عبد الله بن الحارث نسيب ابن سيرين وأبي الوليد بركة المجاشعي بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2077 من الترجمة 7692 ثم جسما إسلام ويب 9771 و9772 إحالتا أبي الوليد المغيرة في ترجمة أبي المغيرة البجلي وأبي الوليد عبيد سنوطا بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2079 من الترجمة 7694 ثم جسم إسلام ويب 9775 إحالة أبي وهب عبيد الله بن عبيد الكلاعي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2080 من الترجمة 7696 ثم جسم إسلام ويب 9777 إحالة أبي وهب محمد بن مزاحم المروزي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2081 من الترجمة 7697 ثم ترجمة تهذيب الكمال 7697 أبو لاس الخزاعي بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 745 من المدخل 8443 ثم أجسام إسلام ويب 9779 و9780 و9781 و9782 و9783 إحالات أبي يحيى سمعان الأسلمي وأبي يحيى مصدع الأعرج وأبي يحيى محمد بن عبد الرحيم البزاز صاعقة وأبي يحيى إسماعيل بن إبراهيم التيمي الكوفي وأبي يحيى عبيد الله بن عبد الله بن موهب التيمي المدني بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2086 من الترجمة 7698 ثم جسما إسلام ويب 9785 و9786 إحالتا أبي يحيى عبد الحميد بن عبد الرحمن الحماني وأبي يحيى عمران بن زيد الطويل بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2088 من الترجمة 7699 ثم جسم إسلام ويب 9788 إحالة أبي يحيى زياد القرشي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2089 من الترجمة 7700 ثم المدخل 8448 أبو يحيى عن أبي هشام الرفاعي عبد الحي بن سويد وجسمه الوحيد وهم بلا رقم بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 746 من المدخل 8449 ثم جسما إسلام ويب 9792 و9793 إحالتا أبي يحيى عبد الحي بن سويد وأبي يزيد وقاء بن إياس الوالبي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2091 من الترجمة 7703 ثم جسما إسلام ويب 9799 و9800 إحالتا أبي يزيد يحيى بن يزيد الهنائي وأبي يزيد في ترجمة سهيل بن ذراع بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2093 من الترجمة 7708 ثم أجسام إسلام ويب 9802 و9803 و9804 و9805 إحالات أبي يسار صوابه أبو سنان سعيد بن سنان وأبي اليسر كعب بن عمرو السلمي وأبي يعفور واقد وقدان الأكبر وأبي يعفور عبد الرحمن بن عبيد بن نسطاس الأصغر بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2097 من الترجمة 7709 ثم ترجمة تهذيب الكمال 7709 أبو يعقوب البغدادي هو إسحاق بن أبي إسرائيل بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 745 من المدخل 8455 ثم جسما إسلام ويب 9807 و9808 إحالتا أبي يعقوب يوسف بن يحيى البويطي وأبي يعقوب عبد الله بن يحيى التوأم بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2099 من الترجمة 7710 ثم أجسام إسلام ويب 9810 و9811 و9812 و9813 و9814 و9815 إحالات أبي يعقوب إسحاق بن إبراهيم الثقفي وأبي يعقوب إسحاق بن إبراهيم الحنيني وأبي يعلى محمد بن الصلت التوزي وأبي يعلى منذر بن يعلى الثوري وأبي اليقظان عثمان بن عمير البجلي وأبي اليمان الحكم بن نافع البهراني بلا أرقام ترجمة فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2105 من الترجمة 7711 ثم المدخل 8457 أبو اليمان المصري وقع كذلك في الطهارة والصواب أبو لقمان محمد بن عبد الله بن خالد الخراساني بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 746 من المدخل 8458 ثم أجسام إسلام ويب 9817 و9818 و9819 و9820 و9821 و9822 إحالات أبي اليمان معلى بن راشد النبال وأبي اليمان عامر بن عبد الله بن لحي الهوزني وأبي يوسف يعقوب بن سفيان الفسوي وأبي يونس حاتم بن أبي صغيرة القشيري وأبي يونس الحسن بن يزيد القوي وأبي يونس سليم بن جبير مولى أبي هريرة بلا أرقام ترجمة فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 2111 من الترجمة 7712 ثم أجسام إسلام ويب 9824 و9825 و9826 و9827 و9828 و9829 و9830 و9831 إحالات ابن أبجر عبد الملك بن سعيد بن حيان وابن أبزى عبد الرحمن وابناه سعيد وعبد الله وابن أبي بن كعب محمد وابن الأجلح عبد الله وابن إدريس عبد الله الأودي ومحمد الشافعي وابن أردك عبد الرحمن بن حبيب وابن أرقم عبد الله وسليمان وابن إسحاق محمد بن إسحاق بن يسار بلا أرقام ترجمة فأزاحت إسلام ويب ثمانية مداخل فصارت إسلام ويب تساوي الترجمة زائد 2119 من الترجمة 7713 ثم ترجمة تهذيب الكمال 7713 ابن الأسقع قيل هو واثلة بن الأسقع بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 745 من المدخل 8459 ثم أجسام إسلام ويب 9833 و9834 و9835 و9836 و9837 و9838 و9839 و9840 و9841 و9842 و9843 إحالات ابن أبي الأسود عبد الله بن محمد وابن الأشجعي أبو عبيدة بن عبيد الله وابن أشوع سعيد بن عمرو وابن الأصبهاني عبد الرحمن ومحمد بن سليمان ومحمد بن سعيد وابن أعبد علي وابن أفلح عمرو بن كثير وابن أقرم عبد الله وابن أكيمة عمارة وحفيده عمرو بن مسلم وابن أبي أمية عامر وابن أبي أنس نافع بن مالك أبو سهيل وابن أنعم عبد الرحمن بن زياد الأفريقي بلا أرقام ترجمة فأزاحت إسلام ويب واحد وعشرة مدخلا فصارت إسلام ويب تساوي الترجمة زائد 2130 من الترجمة 7714 ثم ترجمة تهذيب الكمال 7715 ابن أبي أوس أظنه الذي قبله بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 744 ثم أجسام إسلام ويب 9846 و9847 و9848 و9849 و9850 و9851 و9852 و9853 و9854 و9855 و9856 و9857 إحالات ابن أبي أوفى عبد الله وابن أبي أويس إسماعيل وابن أبي أيوب سعيد وابن باباه عبد الله وابن بجدان عمرو وابن بجيد عبد الرحمن الأنصاري وابن بحينة عبد الله بن مالك بن القشب وابن بذيمة علي وابن البراء عبيد بن البراء بن عازب وابن براد عبد الله الأشعري وابن أبي بردة سعيد بن أبي بردة وابن بريدة عبد الله وسليمان بلا أرقام ترجمة فأزاحت إسلام ويب اثنين وعشرة مدخلا فصارت إسلام ويب تساوي الترجمة زائد 2142 من الترجمة 7716 ثم ترجمة تهذيب الكمال 7716 ابنا بسر السلميان عبد الله وعطية بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 743 ثم أجسام إسلام ويب 9859 و9860 و9861 و9862 و9863 و9864 و9865 و9866 و9867 و9868 و9869 و9870 و9871 و9872 و9873 و9874 و9875 إحالات ابن بشار محمد بندار وابن بشر محمد العبدي وابن أبي بصير عبد الله وابن بكر محمد البرساني وابن أبي بكر الصديق عبد الله بن عبد الرحمن وابن أبي بكرة عبد الرحمن الثقفي وابن بكير يحيى بن عبد الله المصري وابن أبي بكير يحيى الكرماني وابن أبي بلال عبد الله وابن البيلماني عبد الرحمن وابنه محمد وابن تعلى عبيد وابن التلب ملقام وابن أبي ثابت حبيب وعبد العزيز بن عمران وابن أبي الثلج محمد بن عبد الله بن إسماعيل وابن ثوبان محمد بن عبد الرحمن وعبد الرحمن بن ثابت وابن أبي ثور جعفر وعبيد الله وابن جابر بن عبد الله عبد الرحمن أو محمد بلا أرقام ترجمة فأزاحت إسلام ويب سبعة وعشرة مدخلا فصارت إسلام ويب تساوي الترجمة زائد 2159 من الترجمة 7717 ثم ترجمة تهذيب الكمال 7717 ابن جابر بن عتيك إن لم يكن عبد الرحمن فهو أخ له بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 742 من المدخل 8460 ثم أجسام إسلام ويب 9877 و9878 و9879 و9880 و9881 و9882 و9883 و9884 و9885 و9886 و9887 و9888 و9889 و9890 و9891 و9892 و9893 و9894 و9895 و9896 و9897 و9898 و9899 إحالات ابن جابر عبد الرحمن بن يزيد بن جابر وابن الجارود عبد الحميد بن المنذر وابن جبر عبد الله بن عبد الله بن جبر وابن جبير بن مطعم نافع وابن جدعان علي بن زيد وابن جرهد في ترجمة جرهد وابن جريج عبد الملك بن عبد العزيز وابن جرير المنذر وعبيد الله وابن جرير عبيد الله بن جرير وابن جرير الضبي غزوان بن جرير وابن جزء عبد الله بن الحارث بن جزء وابن أبي الجعد سالم وابن جعدبة يزيد بن عياض وابن أبي جعفر عبيد الله المصري وابن جودان جودان وابن أبي الجون عبد الرحمن بن سليمان وابن أبي حازم عبد العزيز وابن حبان محمد بن يحيى بن حبان وابن حبتر قيس وابن حبيب بن أبي ثابت في ترجمة يحيى بن حبيب وابن أبي حبيب يزيد المصري وابن أبي حبيبة إبراهيم بن إسماعيل وابن أبي حثمة أبو بكر ومحمد ابنا سليمان بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة وعشرين مدخلا فصارت إسلام ويب تساوي الترجمة زائد 2182 من الترجمة 7718 ثم جسم إسلام ويب 9901 إحالة ابن أبي الحجاج يحيى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 2183 من الترجمة 7719 ثم جسما إسلام ويب 9903 و9904 إحالتا ابن حجيرة عبد الرحمن وابنه عبد الله وابن أبي حدرد عبد الرحمن الأسلمي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 2185 من الترجمة 7720'
HISTORY_486 = HISTORY_485_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_486  # stored separator is a newline (drafts preserve it)
HISTORY_486_STORED = open(os.path.join(ROOT, "tmp", "486", "HISTORY_486.txt"), encoding="utf-8").read().strip()
assert HISTORY_486_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_486_STORED and "المؤجل #262" in HISTORY_486_STORED and "(TK 6947)" in HISTORY_486_STORED, "STEP 0b: stored HISTORY_486 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_486_STORED.startswith(HISTORY_485_STORED_BASE), "HISTORY_486 must start with HISTORY_485 verbatim"
assert HISTORY_486_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_486, "HISTORY_486 file (normalised) must equal HISTORY_485 (normalised) + the new sentences"
print("HISTORY_486 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_485 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
 # Canonical fracture clauses from BREAKS_486.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num486D', os.path.join(ROOT, "tmp", "486", "D", "numbering486.py"))
num486D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num486D)
dist_phrase = num486D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل(?:ان)? \d+(?: و\d+)? (?:مؤجل|مغطى|مؤجلان) بينهما)?$')  # 68 tails preserved (deferred/covered between)
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "486", "BREAKS_486.json"), encoding="utf-8"))
_BREAKS_485 = json.load(open(os.path.join(ROOT, "tmp", "486", "BREAKS_485.json"), encoding="utf-8"))
assert len(_BREAKS) == 998 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 1453
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_486['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 1281} == _BREAKS_485, \
    "BREAKS_486 must extend BREAKS_485 with exactly breaks 1282-1453"
assert "صفحة إسلام ويب 9683" in _BREAKS["1282"] and "صفحة إسلام ويب 9904" in _BREAKS["1453"]
# 68 break tails (deferred/covered entry between their two entries), exact.
_EXPECTED_TAILS = {615: 'والمدخل 7915 مؤجل بينهما', 643: 'والمدخل 7937 مؤجل بينهما', 651: 'والمدخل 7941 مؤجل بينهما', 720: 'والمدخل 8005 مؤجل بينهما', 721: 'والمدخل 8005 مؤجل بينهما', 722: 'والمدخل 8005 مؤجل بينهما', 723: 'والمدخل 8005 مؤجل بينهما', 724: 'والمدخل 8005 مؤجل بينهما', 725: 'والمدخل 8005 مؤجل بينهما', 726: 'والمدخل 8005 مؤجل بينهما', 727: 'والمدخل 8005 مؤجل بينهما', 728: 'والمدخل 8005 مؤجل بينهما', 729: 'والمدخل 8005 مؤجل بينهما', 730: 'والمدخل 8005 مؤجل بينهما', 739: 'والمدخل 8018 مؤجل بينهما', 740: 'والمدخل 8018 مؤجل بينهما', 743: 'والمدخل 8023 مؤجل بينهما', 744: 'والمدخل 8023 مؤجل بينهما', 756: 'والمدخل 8028 مؤجل بينهما', 848: 'والمدخل 8094 مؤجل بينهما', 849: 'والمدخل 8094 مؤجل بينهما', 850: 'والمدخل 8094 مؤجل بينهما', 851: 'والمدخل 8094 مؤجل بينهما', 852: 'والمدخل 8094 مؤجل بينهما', 946: 'والمدخل 8155 مغطى بينهما', 947: 'والمدخل 8155 مغطى بينهما', 948: 'والمدخل 8155 مغطى بينهما', 1014: 'والمدخل 8199 مؤجل بينهما', 1015: 'والمدخل 8199 مؤجل بينهما', 1054: 'والمدخل 8231 مغطى بينهما', 1068: 'والمدخل 8245 مغطى بينهما', 1069: 'والمدخل 8248 مغطى بينهما', 1162: 'والمدخل 8314 مؤجل بينهما', 1163: 'والمدخل 8314 مؤجل بينهما', 1164: 'والمدخل 8314 مؤجل بينهما', 1165: 'والمدخل 8314 مؤجل بينهما', 1189: 'والمدخل 8335 مؤجل بينهما', 1190: 'والمدخل 8335 مؤجل بينهما', 1191: 'والمدخل 8335 مؤجل بينهما', 1204: 'والمدخل 8346 مؤجل بينهما', 1205: 'والمدخل 8346 مؤجل بينهما', 1234: 'والمدخل 8377 مؤجل بينهما', 1235: 'والمدخل 8377 مؤجل بينهما', 1236: 'والمدخل 8377 مؤجل بينهما', 1237: 'والمدخل 8377 مؤجل بينهما', 1238: 'والمدخل 8377 مؤجل بينهما', 1255: 'والمدخلان 8388 و8389 مؤجلان بينهما', 1256: 'والمدخلان 8388 و8389 مؤجلان بينهما', 1257: 'والمدخلان 8388 و8389 مؤجلان بينهما', 1258: 'والمدخلان 8388 و8389 مؤجلان بينهما', 1268: 'والمدخل 8396 مؤجل بينهما', 1269: 'والمدخل 8396 مؤجل بينهما', 1270: 'والمدخل 8396 مؤجل بينهما', 1271: 'والمدخل 8396 مؤجل بينهما', 1282: 'والمدخل 8407 مؤجل بينهما', 1283: 'والمدخل 8407 مؤجل بينهما', 1305: 'والمدخل 8422 مؤجل بينهما', 1306: 'والمدخل 8422 مؤجل بينهما', 1331: 'والمدخل 8436 مؤجل بينهما', 1332: 'والمدخل 8436 مؤجل بينهما', 1353: 'والمدخل 8448 مؤجل بينهما', 1354: 'والمدخل 8448 مؤجل بينهما', 1370: 'والمدخل 8457 مؤجل بينهما', 1371: 'والمدخل 8457 مؤجل بينهما', 1372: 'والمدخل 8457 مؤجل بينهما', 1373: 'والمدخل 8457 مؤجل بينهما', 1374: 'والمدخل 8457 مؤجل بينهما', 1375: 'والمدخل 8457 مؤجل بينهما'}
_actual_tails = {}
for _k, _v in _BREAKS.items():
    _m = re.search(r"بين المدخلين \d+ و\d+(.*)$", _v)
    if _m.group(1).strip():
        _actual_tails[int(_k)] = _m.group(1).strip()
assert _actual_tails == _EXPECTED_TAILS, ("break tails differ", sorted(set(_actual_tails.items()) ^ set(_EXPECTED_TAILS.items()))[:5])
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_486.json left untouched)")
# unwritten clauses survive ONLY in breaks 476, 480 and 520 (as in 485).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 998 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 1453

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

# Covered clause (1 covered, 2 deferred in range) + deferred clause (277 active, next 281) — exact per part.
PART_CLAUSE = {'A': 'والمدخل المغطى في الدفعة 7940 أبو الأسود الديلي ظالم بن عمرو مغطى بالراوي 541 والمؤجلتان في المدى 7937 أبو إسحاق عن أبي الحويرث مؤجلة بالاسم 279 و7941 أبو الأسود السلمي مؤجلة بالاسم 280', 'B': 'والمغطاة في الدفعة مدخل واحد من 7924 إلى 7942 وهو 7940 أبو الأسود الديلي ظالم بن عمرو مغطى بالراوي 541', 'C': 'والمغطاة في مدى الدفعة من المدخل 7924 إلى المدخل 7942 واحدة المدخل 7940 أبو الأسود الديلي ظالم بن عمرو مغطى بالراوي 541 والمؤجلان بالاسم في المدى المدخل 7937 أبو إسحاق عن أبي الحويرث المؤجل 279 والمدخل 7941 أبو الأسود السلمي المؤجل 280', 'D': 'والمغطاة في مدى الدفعة واحدة المدخل 7940 أبو الأسود الديلي مغطى بالراوي 541'}
TAIL_BY_N = {7846: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 542', 7847: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 542', 7848: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 542', 7849: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 542', 7850: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 542', 7851: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7852: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7853: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7854: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7855: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7856: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7857: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7858: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7859: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 543', 7860: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 544', 7861: 'والأجسام حية من مسحي 485 و486 ونص التقريب حي من الشاملة 544'}
ORDINAL = {7846: 'الأول', 7847: 'الثاني', 7848: 'الثالث', 7849: 'الرابع', 7850: 'الخامس', 7851: 'السادس', 7852: 'السابع', 7853: 'الثامن', 7854: 'التاسع', 7855: 'العاشر', 7856: 'الحادي عشر', 7857: 'الثاني عشر', 7858: 'الثالث عشر', 7859: 'الرابع عشر', 7860: 'الخامس عشر', 7861: 'السادس عشر'}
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
    assert "277" in _seg and "281" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (1 covered, 2 deferred in range) + deferred clause (277 active, next 281) in all 16 notes")

# Prophet in shaykh box only for the two Companions 7846 and 7853.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert ("النبي محمد" in _names) == (rec["n"] in (7846, 7853)), (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7846: (7924, 7193, 8570, 542, 731, 1377), 7847: (7925, 7194, 8571, 542, 731, 1377), 7848: (7926, 7196, 8579, 542, 730, 1383), 7849: (7927, 7197, 8582, 542, 730, 1385), 7850: (7928, 7198, 8583, 542, 730, 1385), 7851: (7929, 7199, 8584, 543, 730, 1385), 7852: (7930, 7200, 8585, 543, 730, 1385), 7853: (7931, 7201, 8586, 543, 730, 1385), 7854: (7932, 7202, 8590, 543, 730, 1388), 7855: (7933, 7203, 8595, 543, 730, 1392), 7856: (7934, 7204, 8597, 543, 730, 1393), 7857: (7935, 7205, 8603, 543, 730, 1398), 7858: (7936, 7206, 8604, 543, 730, 1398), 7859: (7938, 7207, 8607, 543, 731, 1400), 7860: (7939, 7208, 8610, 544, 731, 1402), 7861: (7942, 7210, 8618, 544, 732, 1408)}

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
    assert note[s:e].rstrip() == HISTORY_486 + " و" or note[s:e].rstrip() == HISTORY_486, (n, "draft history is not canonical HISTORY_486")
    # Rebuild the break span from BREAKS_486.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_486.json canonical text")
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
    assert sorted(_nums) == list(range(456, 1454)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 1454)) + (list(range(620, 652)) if part_of[n] == "B" else []), (n, "breaks not sorted (part B cites 620-651 again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_486 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 998 + (32 if part_of[n] == "B" else 0), (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "277" in _seg and "281" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_486 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_486 + " و" or list(spans)[0].rstrip() == HISTORY_486, "history span is not canonical"
print("HISTORY_486 identical in all 16 (HISTORY_485 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7847, 7848, 7850, 7856, 7860}
JARH_FORMULATED = {7859}
JARH_UNKNOWN = {7846, 7849, 7851, 7852, 7853, 7854, 7855, 7857, 7858, 7861}
HADITH_TEXT = {7847, 7848, 7849, 7852, 7853, 7854, 7855, 7857, 7860}
HADITH_TOPIC = {7851, 7856}
HADITH_NONE = {7846, 7850, 7858, 7859, 7861}
DEATH_NUMERIC = set()
DEATH_TEXTUAL = {7846}
DEATH_UNKNOWN = set(range(7846, 7862)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
        # 7851 topic-only wording; 7856 no-text formula + topic (فضل اثنتي عشرة ركعة)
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 5/1/10)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 9/2/5)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 0/1/15)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 24/26, boxes 24/26, dropped 0/0)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (5, 1, 10), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (9, 2, 5), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (0, 1, 15), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (24, 26, 24, 26), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch486.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch486_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE486 OK")

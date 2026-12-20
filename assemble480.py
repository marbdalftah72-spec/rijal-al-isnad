#!/usr/bin/env python3
"""assemble480.py — assembles data/batch480.json + data/full_lists_archive/batch480_full.json
from the four part drafts (A: 7750-7753, B: 7754-7757, C: 7758-7761, D: 7762-7765).
Composition (tmp/480/survey480.md; audit_batch479 boundary confirmed verbatim):
entries 7795-7810 (16) = 16 new (7750-7765) + 0 covered + 0 deferred by name;
deferred 271/272/273/274/275 remaining, 262/270 closed in 474; 272 active, next 276.
Offsets: TK entry-729 (all 16); IW TK+1353 (7750), +1356 (7751), +1358 (7752-7755),
+1359 (7756-7765); Shamela 532 (7750-7754), 533 (7755-7765).
Breaks 704-777 recorded in 480, positions in the 488-491 range
(322 total 456-777); no new break inside the range (8420-8422, 8424, 8425, 8430
are earlier-recorded breaks).
GATE: batch 479 assembled (data/batch479.json present; no render/merge here).
STEP 0: BREAKS_480.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_480 = BREAKS_479 + breaks 704-777 exactly. Breaks 615, 643, 651, 720-730,
739, 740, 743, 744 and 756 carry a tail after their two entries (deferred entry
between them) — preserved.
STEP 0b: HISTORY_480.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7750-7761)
unified to the D canonical form, so HISTORY_480 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_480.json with distances recomputed
per narrator using part D dist_phrase (genitive tens);
drafts with nominative tens are unified (documented in audit).
Chain: 7758 has no shaykh in the live body (0/4, chain starts with himself,
hi=0); al-Nabi Muhammad is shaykh of 7756 (thabit, sahabi), 7760 (mursal)
and 7763 (mukhtalaf), all displayed; non-thabit 7 (mursal 7760 x5;
mukhtalaf 7763, 7764), all displayed.
Expected tallies: jarh 5 literal / 5 formulated / 6 unmentioned;
hadith 7 text / 0 topic / 9 none;
deaths 4 numeric / 0 textual / 12 none;
relations full 65 shuyukh / 74 talamid, boxes 38 / 48, dropped 27 / 26;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 480 is built only after 479 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch479.json")), \
    "GATE: data/batch479.json missing — 479 must be assembled before 480 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "480", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "480", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7750, 7766)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7750, 7766)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7750-7761)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 2-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7669", "271", "7689", "272", "7502", "262", "7627", "270", "272", "276"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 0 covered + 0 deferred in range / 271/272 remaining / 262 closed covered / 270 closed new, in all 16 notes")

# HISTORY_480 = HISTORY_479 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 704-777 + deferrals 7986/8005/8018/8023/8028 in the fetched range), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_479_STORED_BASE = open(os.path.join(ROOT, "tmp", "479", "HISTORY_479.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_480 = 'ثم جسم إسلام ويب 8704 إحالة أبي بكر بن حويطب بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1461 من الترجمة 7244 ثم جسم إسلام ويب 8710 إحالة أبي بكر بن علي بن سعيد المروزي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1462 من الترجمة 7249 ثم المدخل 7986 أبو بكر بن عياش السلمي تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 734 من المدخل 7987 ثم جسما إسلام ويب 8717 و8718 إحالتا أبي بكر بن أبي مريم وأبي بكر بن أبي مليكة بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1464 من الترجمة 7255 ثم جسم إسلام ويب 8720 إحالة أبي بكر بن موسى بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1465 من الترجمة 7256 ثم جسم إسلام ويب 8724 إحالة أبي بكر بن نافع العبدي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1466 من الترجمة 7259 ثم جسما إسلام ويب 8729 و8730 إحالتا أبي بكر الأبلي العطار وأبي بكر الأنصاري المدني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1468 من الترجمة 7263 ثم أجسام إسلام ويب 8732 و8733 و8734 و8735 إحالات أبي بكر الحنفي الكبير وأبي بكر الحنفي الصغير وأبي بكر الصاغاني وأبي بكر الصديق بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1472 من الترجمة 7264 ثم جسم إسلام ويب 8738 إحالة أبي بكر الغفاري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1473 من الترجمة 7266 ثم أجسام إسلام ويب 8742 و8743 و8744 إحالات أبي بكرة الثقفي وأبي بكير التيمي وأبي بكير النخعي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1476 من الترجمة 7269 ثم المدخل 8005 أبو بهيسة الفزاري بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8006 ثم أجسام إسلام ويب 8747 و8748 و8749 و8750 و8751 و8752 و8753 و8754 و8755 و8756 و8757 إحالات أبي التجيب المصري وأبي تحيى الحنفي وأبي تقي الحمصي وأبي تقي الحمصي الأصغر وأبي تميلة المروزي وأبي تميم الجيشاني وأبي تميمة الهجيمي وأبي توبة الحلبي وأبي التياح الضبعي وأبي ثابت الثعلبي وأبي ثابت المديني بلا أرقام ترجمة فأزاحت إسلام ويب أحد عشر مداخل فصارت إسلام ويب تساوي الترجمة زائد 1487 من الترجمة 7271 ثم جسم إسلام ويب 8759 إحالة أبي ثفال المري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1488 من الترجمة 7272 ثم أجسام إسلام ويب 8762 و8763 و8764 إحالات أبي ثور الكلبي وأبي الثورين الجمحي وأبي الجارود الأعمى بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1491 من الترجمة 7274 ثم جسما إسلام ويب 8768 و8769 إحالتا أبي الجحاف التميمي وأبي جحيفة السوائي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1493 من الترجمة 7277 ثم ترجمة تهذيب الكمال 7280 أبو جري الهجيمي جابر بن سليم بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 734 من المدخل 8015 ثم جسم إسلام ويب 8775 إحالة أبي الجعد الغطفاني بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1494 من الترجمة 7282 ثم المدخل 8018 أبو جعفر الأنصاري آخر تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8019 ثم جسما إسلام ويب 8778 و8779 إحالتا أبي جعفر الباقر وأبي جعفر الخطمي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1496 من الترجمة 7284 ثم جسم إسلام ويب 8781 إحالة أبي جعفر السمناني بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1497 من الترجمة 7285 ثم جسم إسلام ويب 8784 إحالة أبي جعفر مؤذن مسجد العريان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1498 من الترجمة 7287 ثم المدخل 8023 أبو جعفر عن أبي سلمان بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8024 ثم جسما إسلام ويب 8786 و8787 إحالتا أبي جعفر الوهم وأبي جمرة الضبعي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1500 من الترجمة 7288 ثم أجسام إسلام ويب 8789 و8790 و8791 و8792 و8793 و8794 و8795 و8796 إحالات أبي جميع الهجيمي وأبي جميلة الطهوي وأبي جناب الكلبي وأبي الجنوب اليشكري وأبي جهضم وأبي الجهم الجوزجاني وأبي الجهم الحنفي وأبي جهمة الحنظلي بلا أرقام ترجمة فأزاحت إسلام ويب ثمانية مداخل فصارت إسلام ويب تساوي الترجمة زائد 1508 من الترجمة 7289 ثم جسم إسلام ويب 8798 إحالة أبي الجواب الضبي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1509 من الترجمة 7290 ثم جسما إسلام ويب 8800 و8801 إحالتا أبي الجوزاء الربعي وأبي الجويرية الجرمي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1511 من الترجمة 7291 ثم المدخل 8028 أبو الجويرية العبدي آخر تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 737 من المدخل 8029 ثم جسم إسلام ويب 8803 إحالة أبي الجلاس الشامي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1512 من الترجمة 7292 ثم جسم إسلام ويب 8805 إحالة أبي حاتم الرازي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1513 من الترجمة 7293 ثم جسم إسلام ويب 8807 إحالة أبي حاجب العنزي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1514 من الترجمة 7294 ثم جسما إسلام ويب 8810 و8811 إحالتا أبي حازم الأشجعي وأبي حازم الأعرج بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1516 من الترجمة 7296 ثم جسما إسلام ويب 8815 و8816 إحالتا أبي حاضر الأزدي وأبي الحباب المدني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1518 من الترجمة 7299 ثم جسما إسلام ويب 8822 و8823 إحالتا أبي حذيفة الأرحبي وأبي حذيفة النهدي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1520 من الترجمة 7304 ثم جسما إسلام ويب 8827 و8828 إحالتا أبي حرمل العامري وأبي حرملة الأسلمي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1522 من الترجمة 7307 ثم أجسام إسلام ويب 8830 و8831 و8832 إحالات أبي حرة البصري وأبي حرة الرقاشي وأبي حريز الأزدي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1525 من الترجمة 7308 ثم أجسام إسلام ويب 8834 و8835 و8836 إحالات أبي حريز أو حريز وأبي حريز مولى معاوية وأبي حزرة المدني القاص بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1528 من الترجمة 7309 ثم أجسام إسلام ويب 8839 و8840 و8841 إحالات أبي حسان العامري وأبي حسان القيسي وأبي الحسن التيمي الصائغ بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1531 من الترجمة 7311 ثم جسما إسلام ويب 8844 و8845 إحالتا أبي الحسن المزني وأبي الحسن الميموني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1533 من الترجمة 7313'
HISTORY_480 = HISTORY_479_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_480  # stored separator is a newline (drafts preserve it)
HISTORY_480_STORED = open(os.path.join(ROOT, "tmp", "480", "HISTORY_480.txt"), encoding="utf-8").read().strip()
assert HISTORY_480_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_480_STORED and "المؤجل #262" in HISTORY_480_STORED and "(TK 6947)" in HISTORY_480_STORED, "STEP 0b: stored HISTORY_480 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_480_STORED.startswith(HISTORY_479_STORED_BASE), "HISTORY_480 must start with HISTORY_479 verbatim"
assert HISTORY_480_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_480, "HISTORY_480 file (normalised) must equal HISTORY_479 (normalised) + the new sentences"
print("HISTORY_480 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_479 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
 # Canonical fracture clauses from BREAKS_480.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num480D', os.path.join(ROOT, "tmp", "480", "D", "numbering480.py"))
num480D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num480D)
dist_phrase = num480D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ مؤجل بينهما)?$')  # 615 tail preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "480", "BREAKS_480.json"), encoding="utf-8"))
_BREAKS_479 = json.load(open(os.path.join(ROOT, "tmp", "479", "BREAKS_479.json"), encoding="utf-8"))
assert len(_BREAKS) == 322 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 777
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_480['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 703} == _BREAKS_479, \
    "BREAKS_480 must extend BREAKS_479 with exactly breaks 704-777"
assert "صفحة إسلام ويب 8704" in _BREAKS["704"] and "صفحة إسلام ويب 8710" in _BREAKS["705"] and "صفحة إسلام ويب 8717" in _BREAKS["706"] and "صفحة إسلام ويب 8718" in _BREAKS["707"] and "صفحة إسلام ويب 8720" in _BREAKS["708"] and "صفحة إسلام ويب 8724" in _BREAKS["709"] and "صفحة إسلام ويب 8729" in _BREAKS["710"] and "صفحة إسلام ويب 8730" in _BREAKS["711"] and "صفحة إسلام ويب 8732" in _BREAKS["712"] and "صفحة إسلام ويب 8733" in _BREAKS["713"] and "صفحة إسلام ويب 8734" in _BREAKS["714"] and "صفحة إسلام ويب 8735" in _BREAKS["715"] and "صفحة إسلام ويب 8738" in _BREAKS["716"] and "صفحة إسلام ويب 8742" in _BREAKS["717"] and "صفحة إسلام ويب 8743" in _BREAKS["718"] and "صفحة إسلام ويب 8744" in _BREAKS["719"] and "صفحة إسلام ويب 8747" in _BREAKS["720"] and "صفحة إسلام ويب 8748" in _BREAKS["721"] and "صفحة إسلام ويب 8749" in _BREAKS["722"] and "صفحة إسلام ويب 8750" in _BREAKS["723"] and "صفحة إسلام ويب 8751" in _BREAKS["724"] and "صفحة إسلام ويب 8752" in _BREAKS["725"] and "صفحة إسلام ويب 8753" in _BREAKS["726"] and "صفحة إسلام ويب 8754" in _BREAKS["727"] and "صفحة إسلام ويب 8755" in _BREAKS["728"] and "صفحة إسلام ويب 8756" in _BREAKS["729"] and "صفحة إسلام ويب 8757" in _BREAKS["730"] and "صفحة إسلام ويب 8759" in _BREAKS["731"] and "صفحة إسلام ويب 8762" in _BREAKS["732"] and "صفحة إسلام ويب 8763" in _BREAKS["733"] and "صفحة إسلام ويب 8764" in _BREAKS["734"] and "صفحة إسلام ويب 8768" in _BREAKS["735"] and "صفحة إسلام ويب 8769" in _BREAKS["736"] and "صفحة إسلام ويب 8773" in _BREAKS["737"] and "صفحة إسلام ويب 8775" in _BREAKS["738"] and "صفحة إسلام ويب 8778" in _BREAKS["739"] and "صفحة إسلام ويب 8779" in _BREAKS["740"] and "صفحة إسلام ويب 8781" in _BREAKS["741"] and "صفحة إسلام ويب 8784" in _BREAKS["742"] and "صفحة إسلام ويب 8786" in _BREAKS["743"] and "صفحة إسلام ويب 8787" in _BREAKS["744"] and "صفحة إسلام ويب 8789" in _BREAKS["745"] and "صفحة إسلام ويب 8790" in _BREAKS["746"] and "صفحة إسلام ويب 8791" in _BREAKS["747"] and "صفحة إسلام ويب 8792" in _BREAKS["748"] and "صفحة إسلام ويب 8793" in _BREAKS["749"] and "صفحة إسلام ويب 8794" in _BREAKS["750"] and "صفحة إسلام ويب 8795" in _BREAKS["751"] and "صفحة إسلام ويب 8796" in _BREAKS["752"] and "صفحة إسلام ويب 8798" in _BREAKS["753"] and "صفحة إسلام ويب 8800" in _BREAKS["754"] and "صفحة إسلام ويب 8801" in _BREAKS["755"] and "صفحة إسلام ويب 8803" in _BREAKS["756"] and "صفحة إسلام ويب 8805" in _BREAKS["757"] and "صفحة إسلام ويب 8807" in _BREAKS["758"] and "صفحة إسلام ويب 8810" in _BREAKS["759"] and "صفحة إسلام ويب 8811" in _BREAKS["760"] and "صفحة إسلام ويب 8815" in _BREAKS["761"] and "صفحة إسلام ويب 8816" in _BREAKS["762"] and "صفحة إسلام ويب 8822" in _BREAKS["763"] and "صفحة إسلام ويب 8823" in _BREAKS["764"] and "صفحة إسلام ويب 8827" in _BREAKS["765"] and "صفحة إسلام ويب 8828" in _BREAKS["766"] and "صفحة إسلام ويب 8830" in _BREAKS["767"] and "صفحة إسلام ويب 8831" in _BREAKS["768"] and "صفحة إسلام ويب 8832" in _BREAKS["769"] and "صفحة إسلام ويب 8834" in _BREAKS["770"] and "صفحة إسلام ويب 8835" in _BREAKS["771"] and "صفحة إسلام ويب 8836" in _BREAKS["772"] and "صفحة إسلام ويب 8839" in _BREAKS["773"] and "صفحة إسلام ويب 8840" in _BREAKS["774"] and "صفحة إسلام ويب 8841" in _BREAKS["775"] and "صفحة إسلام ويب 8844" in _BREAKS["776"] and "صفحة إسلام ويب 8845" in _BREAKS["777"]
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
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_480.json left untouched)")
# unwritten clauses survive ONLY in breaks 476, 480 and 520 (as in 479).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 322 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 777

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

# Covered clause (0 covered, 0 deferred in range) + deferred clause (271/272
# remaining, 262 closed covered, 270 closed new; 272 active, next 276) — exact per part.
PART_CLAUSE = {'A': 'ولا مدخل مغطى في الدفعة ولا مؤجل جديد في المدى والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 272 والتالي 276', 'B': 'ولا مدخل مغطى في الدفعة فمداخلها من 7795 إلى 7810 كلها جديدة والجديد السادس عشر المدخل 7810 يسيع بن معدان الحضرمي مكتوب بالراوي 7765 في الجزء د ولا مؤجل بالاسم في مدى الدفعة من 7795 إلى 7810 والمؤجلون النشطون 272 والمؤجل التالي 276', 'C': 'ولا مغطى ولا مؤجل بالاسم في مدى الدفعة من المدخل 7795 إلى المدخل 7810 والمؤجلون الفعّالون 272 والتالي 276', 'D': 'ولا مدخل مغطى في مدى الدفعة فالمداخل 7795 إلى 7810 كلها جديدة ستة عشر جديدا بلا مغطى ولا مؤجل بالاسم ولا مؤجل بالاسم في مدى الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 272 والتالي 276'}
TAIL_BY_N = {7750: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 532', 7751: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 532', 7752: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 532', 7753: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 532', 7754: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 532', 7755: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7756: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7757: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7758: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7759: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7760: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7761: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7762: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7763: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7764: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533', 7765: 'والأجسام حية من مسح 479 ونص التقريب حي من الشاملة 533'}
ORDINAL = {7750: 'الأول', 7751: 'الثاني', 7752: 'الثالث', 7753: 'الرابع', 7754: 'الخامس', 7755: 'السادس', 7756: 'السابع', 7757: 'الثامن', 7758: 'التاسع', 7759: 'العاشر', 7760: 'الحادي عشر', 7761: 'الثاني عشر', 7762: 'الثالث عشر', 7763: 'الرابع عشر', 7764: 'الخامس عشر', 7765: 'السادس عشر'}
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
print("COVERED/DEFERRED: covered clause (0 covered, 0 deferred in range) + deferred clause (271/272 remaining, 262 closed covered, 270 closed new; 272 active, next 276) in all 16 notes")

# Prophet is shaykh of 7756 (thabit), 7760 (mursal), 7763 (mukhtalaf); 7758 has no shaykh.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert ("النبي محمد" in _names) == (rec["n"] in (7756, 7760, 7763)), (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7750: (7795, 7066, 8419, 532, 729, 1353), 7751: (7796, 7067, 8423, 532, 729, 1356), 7752: (7797, 7068, 8426, 532, 729, 1358), 7753: (7798, 7069, 8427, 532, 729, 1358), 7754: (7799, 7070, 8428, 532, 729, 1358), 7755: (7800, 7071, 8429, 533, 729, 1358), 7756: (7801, 7072, 8431, 533, 729, 1359), 7757: (7802, 7073, 8432, 533, 729, 1359), 7758: (7803, 7074, 8433, 533, 729, 1359), 7759: (7804, 7075, 8434, 533, 729, 1359), 7760: (7805, 7076, 8435, 533, 729, 1359), 7761: (7806, 7077, 8436, 533, 729, 1359), 7762: (7807, 7078, 8437, 533, 729, 1359), 7763: (7808, 7079, 8438, 533, 729, 1359), 7764: (7809, 7080, 8439, 533, 729, 1359), 7765: (7810, 7081, 8440, 533, 729, 1359)}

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
    assert note[s:e].rstrip() == HISTORY_480 + " و" or note[s:e].rstrip() == HISTORY_480, (n, "draft history is not canonical HISTORY_480")
    # Rebuild the break span from BREAKS_480.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_480.json canonical text")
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
    assert sorted(_nums) == list(range(456, 778)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 778)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_480 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 322, (n, note.count("الكسر"))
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
assert len(spans) == 1, f"HISTORY_480 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_480 + " و" or list(spans)[0].rstrip() == HISTORY_480, "history span is not canonical"
print("HISTORY_480 identical in all 16 (HISTORY_479 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7757, 7760, 7761, 7762, 7765}
JARH_FORMULATED = {7753, 7754, 7755, 7763, 7764}
JARH_UNKNOWN = {7750, 7751, 7752, 7756, 7758, 7759}
HADITH_TEXT = {7750, 7751, 7754, 7756, 7762, 7763, 7765}
HADITH_TOPIC = set()
HADITH_NONE = set(range(7750, 7766)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7750, 7760, 7761, 7763}
DEATH_TEXTUAL = set()
DEATH_UNKNOWN = set(range(7750, 7766)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 5/5/6)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 7/0/9)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 4/0/12)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 65/74, boxes 38/48, dropped 27/26)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (5, 5, 6), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (7, 0, 9), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (4, 0, 12), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (65, 74, 38, 48), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch480.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch480_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE480 OK")

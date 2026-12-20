#!/usr/bin/env python3
"""assemble479.py — assembles data/batch479.json + data/full_lists_archive/batch479_full.json
from the four part drafts (A: 7734-7737, B: 7738-7741, C: 7742-7745, D: 7746-7749).
Composition (tmp/479/survey479.md; audit_batch478 boundary confirmed verbatim):
entries 7774-7794 (21) = 16 new (7734-7749) + 2 covered (7789<-79, 7791<-875)
+ 3 deferred by name (7777 #273, 7779 #274, 7792 #275); deferred 271/272
remaining, 262/270 closed in 474; 272 active, next 276.
Offsets: TK entry-726 (7734-7736), -727 (7737), -728 (7738-7747), -729
(7748-7749); IW TK+1350 (7734-7735), +1351 (7736-7740), +1352 (7741-7746),
+1353 (7747-7749); Shamela 531 (7734-7746), 532 (7747-7749).
Breaks 640-703 recorded in 479, positions in the 486-488 range
(248 total 456-703); breaks 592-594 inside the range recorded earlier.
GATE: batch 478 assembled (data/batch478.json present; no render/merge here).
STEP 0: BREAKS_479.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_479 = BREAKS_478 + breaks 640-703 exactly. Breaks 615, 643 and 651
carry a tail after their two entries (deferred entry between them) — preserved.
Break 598 carries no replacement character in the live file (checked).
STEP 0b: HISTORY_479.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7734-7745)
unified to the D canonical form, so HISTORY_479 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_479.json with distances recomputed
per narrator using part D dist_phrase (genitive tens);
drafts with nominative tens are unified (documented in audit).
Chain: 7736 has neither shaykh nor talmid in the live body (0/0, chain
himself alone, hi=0); al-Nabi Muhammad is shaykh of 7744 alone (mursal,
displayed, not dropped); non-thabit 5 (mursal 7735, 7744 x2, 7745;
mukhtalaf 7745), all displayed.
Expected tallies: jarh 10 literal / 4 formulated / 2 unmentioned;
hadith 5 text / 3 topic / 8 none;
deaths 4 numeric / 2 textual / 10 none;
relations full 79 shuyukh / 104 talamid, boxes 57 / 69, dropped 22 / 35;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 479 is built only after 478 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch478.json")), \
    "GATE: data/batch478.json missing — 478 must be assembled before 479 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "479", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "479", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7734, 7750)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7734, 7750)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7734-7745)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 2-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7789", "79", "7791", "875", "7777", "273", "7779", "274", "7792", "275", "7669", "271", "7689", "272", "7502", "262", "7627", "270", "272", "276"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 2 covered (7789<-79, 7791<-875) + deferred 273/274/275 new in range / 271/272 remaining / 262 closed covered / 270 closed new, in all 16 notes")

# HISTORY_479 = HISTORY_478 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 640-703 + deferrals 7937/7941/7957 in the fetched range), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_478_STORED_BASE = open(os.path.join(ROOT, "tmp", "478", "HISTORY_478.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_479 = 'ثم جسما إسلام ويب 8601 و8602 إحالتا أبي إسحاق الطالقاني وأبي إسحاق الفزاري بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1398 من الترجمة 7205 ثم جسم إسلام ويب 8605 إحالة أبي إسحاق الهروي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1400 من الترجمة 7207 ثم المدخل 7937 أبو إسحاق عن أبي الحويرث بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 731 من المدخل 7938 ثم جسم إسلام ويب 8606 إحالة أبي إسحاق عن أبي الحويرث بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1400 من الترجمة 7207 ثم جسما إسلام ويب 8608 و8609 إحالتا أبي إسرائيل الملائي وأبي أسماء الرحبي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1402 من الترجمة 7208 ثم أجسام إسلام ويب 8611 و8612 و8613 و8614 و8615 إحالات أبي أسماء مولى أم سلمة وأبي إسماعيل الأسلمي وأبي إسماعيل الترمذي وأبي إسماعيل القناد وأبي إسماعيل المؤدب بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1407 من الترجمة 7209 ثم المدخل 7941 أبو الأسود السلمي بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 732 من المدخل 7942 ثم جسم إسلام ويب 8617 وهم أبي الأسود السلمي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1408 من الترجمة 7210 ثم أجسام إسلام ويب 8619 و8620 و8621 إحالات أبي الأسود المرادي وأبي الأسود والد سوادة وأبي الأسود يتيم عروة بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1411 من الترجمة 7211 ثم أجسام إسلام ويب 8623 و8624 و8625 و8626 و8627 و8628 و8629 إحالات أبي أسيد البراد وأبي أسيد الساعدي وأبي الأشعث الجرمي وأبي الأشعث الصنعاني وأبي الأشعث العجلي وأبي الأشهب العطاردي وأبي الأعيس الخولاني بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1418 من الترجمة 7212 ثم جسما إسلام ويب 8631 و8632 إحالتا أبي أمامة بن سهل بن حنيف وأبي أمامة الباهلي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1420 من الترجمة 7213 ثم أجسام إسلام ويب 8636 و8637 و8638 إحالات أبي أمية الضمري وأبي أمية الطرسوسي وأبي أمية القشيري بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1423 من الترجمة 7216 ثم أجسام إسلام ويب 8640 و8641 و8642 و8643 و8644 و8645 و8646 و8647 إحالات أبي أنس الأصبحي وأبي أويس الأصبحي وأبي إياس البجلي وأبي إياس المزني وأبي أيوب الإفريقي وأبي أيوب الأنصاري وأبي أيوب الحطاب الرقي وأبي أيوب الغيلاني بلا أرقام ترجمة فأزاحت إسلام ويب ثمانية مداخل فصارت إسلام ويب تساوي الترجمة زائد 1431 من الترجمة 7217 ثم جسما إسلام ويب 8649 و8650 إحالتا أبي أيوب الهاشمي وأبي أيوب مولى عثمان بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1433 من الترجمة 7218 ثم أجسام إسلام ويب 8652 و8653 و8654 إحالات أبي بحر البكراوي وأبي بحرية وأبي البختري الطائي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1436 من الترجمة 7219 ثم جسما إسلام ويب 8656 و8657 إحالتا أبي بدر السكوني وأبي بدر الغبري بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1438 من الترجمة 7220 ثم أجسام إسلام ويب 8660 و8661 و8662 إحالات أبي بردة الأشعري الصغير وأبي بردة التميمي وأبي برزة الأسلمي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1441 من الترجمة 7222 ثم أجسام إسلام ويب 8665 و8666 و8667 و8668 إحالات أبي بشر البصري وأبي بشر العنبري وأبي بشر الكوفي وأبي بشر اليشكري بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1445 من الترجمة 7224 ثم المدخل 7957 أبو بشر صاحب أبي الزاهرية بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 733 من المدخل 7958 ثم جسم إسلام ويب 8673 إحالة أبي بصرة الغفاري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1446 من الترجمة 7228 ثم جسما إسلام ويب 8675 و8676 إحالتا أبي بكار الغزال وأبي بكر بن أحمر بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1448 من الترجمة 7229 ثم أجسام إسلام ويب 8678 و8679 و8680 إحالات أبي بكر بن إسحاق الصاغاني وأبي بكر بن أبي الأسود وأبي بكر بن أصرم بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1451 من الترجمة 7230 ثم أجسام إسلام ويب 8682 و8683 و8684 و8685 و8686 و8687 إحالات أبي بكر بن أبي أويس وأبي بكر بن أبي الجهم وأبي بكر بن حزم وأبي بكر بن حفص بن عمر وأبي بكر بن حفص الأبلي وأبي بكر بن حويطب بلا أرقام ترجمة فأزاحت إسلام ويب ستة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1457 من الترجمة 7231 ثم جسم إسلام ويب 8691 إحالة أبي بكر بن أبي سبرة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1458 من الترجمة 7234 ثم جسما إسلام ويب 8694 و8695 إحالتا أبي بكر بن شيبة الحزامي وأبي بكر بن أبي شيبة بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1460 من الترجمة 7236'
HISTORY_479 = HISTORY_478_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_479  # stored separator is a newline (drafts preserve it)
HISTORY_479_STORED = open(os.path.join(ROOT, "tmp", "479", "HISTORY_479.txt"), encoding="utf-8").read().strip()
assert HISTORY_479_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_479_STORED and "المؤجل #262" in HISTORY_479_STORED and "(TK 6947)" in HISTORY_479_STORED, "STEP 0b: stored HISTORY_479 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_479_STORED.startswith(HISTORY_478_STORED_BASE), "HISTORY_479 must start with HISTORY_478 verbatim"
assert HISTORY_479_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_479, "HISTORY_479 file (normalised) must equal HISTORY_478 (normalised) + the new sentences"
print("HISTORY_479 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_478 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_479.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num479D', os.path.join(ROOT, "tmp", "479", "D", "numbering479.py"))
num479D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num479D)
dist_phrase = num479D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ مؤجل بينهما)?$')  # 615 tail preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "479", "BREAKS_479.json"), encoding="utf-8"))
_BREAKS_478 = json.load(open(os.path.join(ROOT, "tmp", "478", "BREAKS_478.json"), encoding="utf-8"))
assert len(_BREAKS) == 248 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 703
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_479['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 639} == _BREAKS_478, \
    "BREAKS_479 must extend BREAKS_478 with exactly breaks 640-703"
assert "صفحة إسلام ويب 8601" in _BREAKS["640"] and "صفحة إسلام ويب 8602" in _BREAKS["641"] and "صفحة إسلام ويب 8605" in _BREAKS["642"] and "صفحة إسلام ويب 8606" in _BREAKS["643"] and "صفحة إسلام ويب 8608" in _BREAKS["644"] and "صفحة إسلام ويب 8609" in _BREAKS["645"] and "صفحة إسلام ويب 8611" in _BREAKS["646"] and "صفحة إسلام ويب 8612" in _BREAKS["647"] and "صفحة إسلام ويب 8613" in _BREAKS["648"] and "صفحة إسلام ويب 8614" in _BREAKS["649"] and "صفحة إسلام ويب 8615" in _BREAKS["650"] and "صفحة إسلام ويب 8617" in _BREAKS["651"] and "صفحة إسلام ويب 8619" in _BREAKS["652"] and "صفحة إسلام ويب 8620" in _BREAKS["653"] and "صفحة إسلام ويب 8621" in _BREAKS["654"] and "صفحة إسلام ويب 8623" in _BREAKS["655"] and "صفحة إسلام ويب 8624" in _BREAKS["656"] and "صفحة إسلام ويب 8625" in _BREAKS["657"] and "صفحة إسلام ويب 8626" in _BREAKS["658"] and "صفحة إسلام ويب 8627" in _BREAKS["659"] and "صفحة إسلام ويب 8628" in _BREAKS["660"] and "صفحة إسلام ويب 8629" in _BREAKS["661"] and "صفحة إسلام ويب 8631" in _BREAKS["662"] and "صفحة إسلام ويب 8632" in _BREAKS["663"] and "صفحة إسلام ويب 8636" in _BREAKS["664"] and "صفحة إسلام ويب 8637" in _BREAKS["665"] and "صفحة إسلام ويب 8638" in _BREAKS["666"] and "صفحة إسلام ويب 8640" in _BREAKS["667"] and "صفحة إسلام ويب 8641" in _BREAKS["668"] and "صفحة إسلام ويب 8642" in _BREAKS["669"] and "صفحة إسلام ويب 8643" in _BREAKS["670"] and "صفحة إسلام ويب 8644" in _BREAKS["671"] and "صفحة إسلام ويب 8645" in _BREAKS["672"] and "صفحة إسلام ويب 8646" in _BREAKS["673"] and "صفحة إسلام ويب 8647" in _BREAKS["674"] and "صفحة إسلام ويب 8649" in _BREAKS["675"] and "صفحة إسلام ويب 8650" in _BREAKS["676"] and "صفحة إسلام ويب 8652" in _BREAKS["677"] and "صفحة إسلام ويب 8653" in _BREAKS["678"] and "صفحة إسلام ويب 8654" in _BREAKS["679"] and "صفحة إسلام ويب 8656" in _BREAKS["680"] and "صفحة إسلام ويب 8657" in _BREAKS["681"] and "صفحة إسلام ويب 8660" in _BREAKS["682"] and "صفحة إسلام ويب 8661" in _BREAKS["683"] and "صفحة إسلام ويب 8662" in _BREAKS["684"] and "صفحة إسلام ويب 8665" in _BREAKS["685"] and "صفحة إسلام ويب 8666" in _BREAKS["686"] and "صفحة إسلام ويب 8667" in _BREAKS["687"] and "صفحة إسلام ويب 8668" in _BREAKS["688"] and "صفحة إسلام ويب 8673" in _BREAKS["689"] and "صفحة إسلام ويب 8675" in _BREAKS["690"] and "صفحة إسلام ويب 8676" in _BREAKS["691"] and "صفحة إسلام ويب 8678" in _BREAKS["692"] and "صفحة إسلام ويب 8679" in _BREAKS["693"] and "صفحة إسلام ويب 8680" in _BREAKS["694"] and "صفحة إسلام ويب 8682" in _BREAKS["695"] and "صفحة إسلام ويب 8683" in _BREAKS["696"] and "صفحة إسلام ويب 8684" in _BREAKS["697"] and "صفحة إسلام ويب 8685" in _BREAKS["698"] and "صفحة إسلام ويب 8686" in _BREAKS["699"] and "صفحة إسلام ويب 8687" in _BREAKS["700"] and "صفحة إسلام ويب 8691" in _BREAKS["701"] and "صفحة إسلام ويب 8694" in _BREAKS["702"] and "صفحة إسلام ويب 8695" in _BREAKS["703"]
assert _BREAKS["615"].endswith("والمدخل 7915 مؤجل بينهما"), "615 tail"
assert _BREAKS["643"].endswith("والمدخل 7937 مؤجل بينهما"), "643 tail"
assert _BREAKS["651"].endswith("والمدخل 7941 مؤجل بينهما"), "651 tail"
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_479.json left untouched)")
# unwritten clauses survive ONLY in breaks 476, 480 and 520 (as in 478).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 248 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 703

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

# Covered clause (2 covered) + deferred clause (273/274/275 new in range,
# 271/272 remaining, 262 closed covered, 270 closed new; 272 active, next 276) — exact per part.
PART_CLAUSE = {
    'A': 'والمدخلان المغطيان في الدفعة 7789 يزيد بن هارون السلمي الواسطي مغطى بالراوي 79 و7791 يزيد بن يزيد بن جابر الأزدي الدمشقي مغطى بالراوي 875 والمؤجلون الجدد في المدى ثلاثة المؤجل 273 يزيد بن معاوية بن أبي سفيان الأموي مدخله 7777 والمؤجل 274 يزيد بن معاوية البكائي مدخله 7779 والمؤجل 275 يزيد بن يزيد بن جابر الرقي مدخله 7792 والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 272 والتالي 276',
    'B': 'والمدخلان المغطيان في الدفعة المدخل 7789 يزيد بن هارون السلمي الواسطي مغطى بالراوي 79 والمدخل 7791 يزيد بن يزيد بن جابر الأزدي الدمشقي مغطى بالراوي 875 والجديد السادس عشر المدخل 7794 يزيد بن يوسف الرحبي مكتوب بالراوي 7749 في الجزء د والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي جديد في هذه الدفعة باق والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي جديد في هذه الدفعة باق والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي جديد في هذه الدفعة باق والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في الجزء ج في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعالون 272 والمؤجل التالي 276',
    'C': 'والمغطاة في مدى الدفعة اثنتان المدخل 7789 يزيد بن هارون السلمي الواسطي مغطى بالراوي 79 والمدخل 7791 يزيد بن يزيد بن جابر الأزدي الدمشقي مغطى بالراوي 875 والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي جديدا بالاسم في الدفعة والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي جديدا بالاسم في الدفعة والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي جديدا بالاسم في الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باقيا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باقيا والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 يحيى بن يزيد الهنائي والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعّالون 272 والتالي 276',
    'D': 'والمدخلان المغطيان في الدفعة المدخل 7789 يزيد بن هارون السلمي الواسطي مغطى بالراوي 79 والمدخل 7791 يزيد بن يزيد بن جابر الأزدي الدمشقي مغطى بالراوي 875 والمؤجلون الجدد بالاسم في هذا المدى ثلاثة المؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 272 والتالي 276',
}
TAIL_BY_N = {
    7734: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7735: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7736: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7737: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7738: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7739: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7740: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7741: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7742: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7743: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7744: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7745: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7746: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 531',
    7747: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 532',
    7748: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 532',
    7749: 'والأجسام حية من مسح 478 ونص التقريب حي من الشاملة 532',
}
ORDINAL = {
    7734: 'الأول',
    7735: 'الثاني',
    7736: 'الثالث',
    7737: 'الرابع',
    7738: 'الخامس',
    7739: 'السادس',
    7740: 'السابع',
    7741: 'الثامن',
    7742: 'التاسع',
    7743: 'العاشر',
    7744: 'الحادي عشر',
    7745: 'الثاني عشر',
    7746: 'الثالث عشر',
    7747: 'الرابع عشر',
    7748: 'الخامس عشر',
    7749: 'السادس عشر',
}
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
print("COVERED/DEFERRED: covered clause (2 covered) + deferred clause (273/274/275 new, 271/272 remaining, 262 closed covered, 270 closed new; 272 active, next 276) in all 16 notes")

# Prophet is shaykh of 7744 (mursal) alone; 7736 has no shaykh/talmid at all.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert ("النبي محمد" in _names) == (rec["n"] in (7744,)), (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7734: (7774, 7048, 8398, 531, 726, 1350),
    7735: (7775, 7049, 8399, 531, 726, 1350),
    7736: (7776, 7050, 8401, 531, 726, 1351),
    7737: (7778, 7051, 8402, 531, 727, 1351),
    7738: (7780, 7052, 8403, 531, 728, 1351),
    7739: (7781, 7053, 8404, 531, 728, 1351),
    7740: (7782, 7054, 8405, 531, 728, 1351),
    7741: (7783, 7055, 8407, 531, 728, 1352),
    7742: (7784, 7056, 8408, 531, 728, 1352),
    7743: (7785, 7057, 8409, 531, 728, 1352),
    7744: (7786, 7058, 8410, 531, 728, 1352),
    7745: (7787, 7059, 8411, 531, 728, 1352),
    7746: (7788, 7060, 8412, 531, 728, 1352),
    7747: (7790, 7062, 8415, 532, 728, 1353),
    7748: (7793, 7064, 8417, 532, 729, 1353),
    7749: (7794, 7065, 8418, 532, 729, 1353),
}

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
    assert note[s:e].rstrip() == HISTORY_479 + " و" or note[s:e].rstrip() == HISTORY_479, (n, "draft history is not canonical HISTORY_479")
    # Rebuild the break span from BREAKS_479.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_479.json canonical text")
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
    assert sorted(_nums) == list(range(456, 704)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 704)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_479 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 248, (n, note.count("الكسر"))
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
assert len(spans) == 1, f"HISTORY_479 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_479 + " و" or list(spans)[0].rstrip() == HISTORY_479, "history span is not canonical"
print("HISTORY_479 identical in all 16 (HISTORY_478 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7734, 7735, 7738, 7739, 7741, 7742, 7744, 7747, 7748, 7749}
JARH_FORMULATED = {7736, 7740, 7745, 7746}
JARH_UNKNOWN = {7737, 7743}
HADITH_TEXT = {7734, 7743, 7745, 7746, 7749}
HADITH_TOPIC = {7736, 7740, 7744}
HADITH_NONE = set(range(7734, 7750)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7735, 7742, 7747, 7748}
DEATH_TEXTUAL = {7736, 7741}
DEATH_UNKNOWN = set(range(7734, 7750)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
        assert re.search(r"\d", r["death"]) or r["n"] == 7747, (r["n"], r["death"])  # 7747 على رأس المائة numeric per survey
        _deaths["numeric"] += 1
    else:
        _deaths["textual"] += 1
_full_sh = sum(len(r["shuyukh"]) for r in full)
_full_ta = sum(len(r["talamid"]) for r in full)
_box_sh = sum(len(r["shuyukh"]) for r in trimmed)
_box_ta = sum(len(r["talamid"]) for r in trimmed)
_alerts = sum(len(r["alerts"]) for r in trimmed)
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 10/4/2)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 5/3/8)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 4/2/10)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 79/104, boxes 57/69, dropped 22/35)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (10, 4, 2), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (5, 3, 8), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (4, 2, 10), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (79, 104, 57, 69), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch479.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch479_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE479 OK")

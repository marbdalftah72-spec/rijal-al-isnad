#!/usr/bin/env python3
"""assemble481.py — assembles data/batch481.json + data/full_lists_archive/batch481_full.json
from the four part drafts (A: 7766-7769, B: 7770-7773, C: 7774-7777, D: 7778-7781).
Composition (tmp/481/survey481.md; audit_batch480 boundary confirmed verbatim):
entries 7811-7836 (26) = 16 new (7766-7781) + 10 covered (7811<-1244, 7812<-128,
7813<-1282, 7815<-1445, 7817<-1652, 7819<-799, 7821<-879, 7822<-1101, 7825<-843,
7829<-1487) + 0 deferred by name; deferred 271/272/273/274/275 remaining,
262/270 closed in 474; 272 active, next 276.
Offsets: TK entry-729 and IW TK+1361 (all 16, after recorded breaks 601/602
inside the range); Shamela 533 (7766), 534 (7767-7779), 535 (7780-7781).
Breaks 778-878 recorded in 481, positions in the 492-495 range
(423 total 456-878); no new break inside the range (8443, 8445 are the
earlier-recorded breaks 601/602). Break 778 (TK 7307, no Taqrib entry)
corrects the 480 survey tail offset from entry 8044.
GATE: batch 480 assembled (data/batch480.json present; no render/merge here).
STEP 0: BREAKS_481.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_481 = BREAKS_480 + breaks 778-878 exactly. Breaks 615, 643, 651,
720-730, 739, 740, 743, 744, 756 and 848-852 carry a tail after their two
entries (deferred entry between them) — preserved.
STEP 0b: HISTORY_481.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7766-7777)
unified to the D canonical form, so HISTORY_481 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_481.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite breaks 601/602 by number after the span
(inside the covered clause); the span itself is 456-878 in all 16.
Non-thabit 3 (mursal 7768 father; mukhtalaf 7772, 7776), all displayed.
Expected tallies: jarh 11 literal / 3 formulated / 2 unmentioned;
hadith 8 text / 1 topic / 7 none;
deaths 6 numeric / 1 textual / 9 none;
relations full 109 shuyukh / 153 talamid, boxes 60 / 66, dropped 49 / 87;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 481 is built only after 480 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch480.json")), \
    "GATE: data/batch480.json missing — 480 must be assembled before 481 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "481", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "481", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7766, 7782)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7766, 7782)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7766-7777)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 10-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7811", "1244", "7812", "128", "7813", "1282", "7815", "1445", "7817", "1652", "7819", "799", "7821", "879", "7822", "1101", "7825", "843", "7829", "1487", "272", "276"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 10 covered + 0 deferred in range / 272 active, next 276, in all 16 notes")

# HISTORY_481 = HISTORY_481 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 778-878 + deferral 8094 in the fetched range), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_480_STORED_BASE = open(os.path.join(ROOT, "tmp", "480", "HISTORY_480.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_481 = 'ثم ترجمة تهذيب الكمال 7307 أبو حرملة الشيباني حرملة بن إياس بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8044 ثم جسما إسلام ويب 8851 و8852 إحالتا أبي الحسين العكلي وأبي حصين بن أحمد بن يونس بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1535 من الترجمة 7318 ثم جسما إسلام ويب 8854 و8855 إحالتا أبي حصين الأسدي وأبي الحصين الحجري بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1537 من الترجمة 7319 ثم أجسام إسلام ويب 8857 و8858 و8859 إحالات أبي حفص بن عمر وأبي حفص بن العلاء وأبي حفص الأبار بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1540 من الترجمة 7320 ثم جسم إسلام ويب 8862 إحالة أبي حفص الصيرفي الفلاس بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1541 من الترجمة 7322 ثم جسما إسلام ويب 8864 و8865 إحالتا أبي حفصة الحبشي وأبي الحكم البجلي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1543 من الترجمة 7323 ثم أجسام إسلام ويب 8867 و8868 و8869 إحالات أبي الحكم السلمي وأبي الحكم العنزي البصري وأبي الحكم العنزي الواسطي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1546 من الترجمة 7324 ثم جسم إسلام ويب 8871 وهم أبي الحكم يوسف الوهم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1547 من الترجمة 7325 ثم جسم إسلام ويب 8874 إحالة أبي حمان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1548 من الترجمة 7327 ثم أجسام إسلام ويب 8876 و8877 و8878 و8879 و8880 و8881 و8882 و8883 و8884 و8885 و8886 إحالات أبي حمزة بن سليم الرستني وأبي حمزة الأعور القصاب وأبي حمزة البصري وأبي حمزة الثمالي وأبي حمزة السكري وأبي حمزة الصيرفي وأبي حمزة العطار وأبي حمزة القصاب وأبي حمزة مولى الأنصار وأبي حمزة جار شعبة وأبي حمزة سيار الكوفي بلا أرقام ترجمة فأزاحت إسلام ويب أحد عشر مداخل فصارت إسلام ويب تساوي الترجمة زائد 1559 من الترجمة 7328 ثم جسما إسلام ويب 8889 و8890 إحالتا أبي حميد العوهي وأبي حميد المصيصي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1561 من الترجمة 7330 ثم أجسام إسلام ويب 8893 و8894 و8895 إحالات أبي حنيفة الفقيه وأبي الحواري العمي وأبي الحوراء السعدي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1564 من الترجمة 7332 ثم جسم إسلام ويب 8897 إحالة أبي الحويرث الزرقي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1565 من الترجمة 7333 ثم جسما إسلام ويب 8899 و8900 إحالتا أبي حي المؤذن وأبي حيان التيمي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1567 من الترجمة 7334 ثم أجسام إسلام ويب 8902 و8903 و8904 إحالات أبي حية الكلبي وأبي حيوة الحضرمي وأبي خالد الأحمر بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1570 من الترجمة 7335 ثم جسم إسلام ويب 8907 إحالة أبي خالد الواسطي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1571 من الترجمة 7337 ثم جسما إسلام ويب 8911 و8912 إحالتا أبي خالد مهاجر بن مخلد وأبي خداش الشرعبي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1573 من الترجمة 7340 ثم جسم إسلام ويب 8914 إحالة أبي خراش السلمي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1574 من الترجمة 7341 ثم أجسام إسلام ويب 8917 و8918 و8919 و8920 إحالات أبي خزيمة المزني وأبي خشينة الثقفي وأبي الخصيب القيسي وأبي الخطاب الحساني بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1578 من الترجمة 7343 ثم جسم إسلام ويب 8924 إحالة أبي الخطاب حميد بن يزيد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1579 من الترجمة 7346 ثم جسم إسلام ويب 8926 إحالة أبي خلدة السعدي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1580 من الترجمة 7347 ثم جسم إسلام ويب 8928 إحالة أبي خلف العمي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1581 من الترجمة 7348 ثم أجسام إسلام ويب 8930 و8931 و8932 إحالات أبي الخليل الحضرمي وأبي الخليل الضبعي وأبي الخليل أو ابن الخليل بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1584 من الترجمة 7349 ثم أجسام إسلام ويب 8934 و8935 و8936 و8937 و8938 و8939 و8940 و8941 و8942 و8943 إحالات أبي خيثمة زهير بن معاوية وأبي خيثمة زهير بن حرب وأبي الخير مرثد وأبي داود الأعمى وأبي داود الحراني وأبي داود الحفري وأبي داود الطيالسي وأبي داود الوهم وأبي الدرداء وأبي الدهماء العدوي بلا أرقام ترجمة فأزاحت إسلام ويب عشرة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1594 من الترجمة 7350 ثم جسما إسلام ويب 8945 و8946 إحالتا أبي دوس اليحصبي وأبي ذبيان التميمي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1596 من الترجمة 7351 ثم جسم إسلام ويب 8950 إحالة أبي رافع الصائغ بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1597 من الترجمة 7354 ثم جسم إسلام ويب 8952 إحالة أبي رافع المدني القاص بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1598 من الترجمة 7355 ثم أجسام إسلام ويب 8954 و8955 و8956 إحالات أبي رافع الوهم وأبي الربيع الزهراني وأبي الربيع السمان بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1601 من الترجمة 7356 ثم جسم إسلام ويب 8958 إحالة أبي الربيع المهري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1602 من الترجمة 7357 ثم المدخل 8094 أبو رجاء مولى أبي بكر الصديق بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 737 من المدخل 8095 ثم أجسام إسلام ويب 8960 و8961 و8962 و8963 و8964 إحالات أبي رجاء الحداني وأبي رجاء الجزري وأبي رجاء الخراساني وأبي رجاء العطاردي وأبي رجاء مولى أبي قلابة بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1607 من الترجمة 7358 ثم ترجمة تهذيب الكمال 7359 أبو الرجال الأنصاري محمد بن عبد الرحمن بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 736 من المدخل 8096 ثم جسم إسلام ويب 8969 إحالة أبي الرداد الليثي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1608 من الترجمة 7362 ثم جسما إسلام ويب 8971 و8972 إحالتا أبي رزين الأسدي وأبي رزين العقيلي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1610 من الترجمة 7363 ثم ترجمة تهذيب الكمال 7363 أبو رزين عن علي بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 735 من المدخل 8099 ثم جسم إسلام ويب 8974 إحالة أبي رشدين كريب بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1611 من الترجمة 7364 ثم جسم إسلام ويب 8976 إحالة أبي رفاعة عن أبي سعيد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1612 من الترجمة 7365 ثم أجسام إسلام ويب 8980 و8981 و8982 و8983 و8984 و8985 و8986 و8987 و8988 إحالات أبي رملة وأبي رهم السماعي وأبي رهم الغفاري وأبي رواحة الشامي وأبي روح الشامي وأبي روح العتكي وأبي روق الهمداني وأبي ريحانة الأزدي وأبي ريحانة السعدي بلا أرقام ترجمة فأزاحت إسلام ويب تسعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1621 من الترجمة 7368 ثم ترجمة تهذيب الكمال 7368 أبو ريمة بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 734 من المدخل 8103 ثم جسم إسلام ويب 8990 إحالة أبي الزاهرية الحمصي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1622 من الترجمة 7369 ثم ترجمة تهذيب الكمال 7369 أبو زايد أو أبو زيد بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 733 من المدخل 8103 ثم أجسام إسلام ويب 8992 و8993 و8994 إحالات أبي زبيد عبثر وأبي الزبير المكي وأبي زرارة المصري بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1625 من الترجمة 7370 ثم أجسام إسلام ويب 8996 و8997 و8998 إحالات أبي زرعة الدمشقي وأبي زرعة الرازي وأبي زرعة السيباني بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1628 من الترجمة 7371 ثم جسم إسلام ويب 9000 إحالة أبي الزعراء الأزدي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1629 من الترجمة 7372'
HISTORY_481 = HISTORY_480_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_481  # stored separator is a newline (drafts preserve it)
HISTORY_481_STORED = open(os.path.join(ROOT, "tmp", "481", "HISTORY_481.txt"), encoding="utf-8").read().strip()
assert HISTORY_481_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_481_STORED and "المؤجل #262" in HISTORY_481_STORED and "(TK 6947)" in HISTORY_481_STORED, "STEP 0b: stored HISTORY_481 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_481_STORED.startswith(HISTORY_480_STORED_BASE), "HISTORY_481 must start with HISTORY_481 verbatim"
assert HISTORY_481_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_481, "HISTORY_481 file (normalised) must equal HISTORY_481 (normalised) + the new sentences"
print("HISTORY_481 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_481 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
 # Canonical fracture clauses from BREAKS_481.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num481D', os.path.join(ROOT, "tmp", "481", "D", "numbering481.py"))
num481D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num481D)
dist_phrase = num481D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ مؤجل بينهما)?$')  # 615 tail preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "481", "BREAKS_481.json"), encoding="utf-8"))
_BREAKS_480 = json.load(open(os.path.join(ROOT, "tmp", "480", "BREAKS_480.json"), encoding="utf-8"))
assert len(_BREAKS) == 423 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 878
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_481['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 777} == _BREAKS_480, \
    "BREAKS_481 must extend BREAKS_480 with exactly breaks 778-878"
assert "صفحة إسلام ويب 8829" in _BREAKS["778"] and "صفحة إسلام ويب 8851" in _BREAKS["779"] and "صفحة إسلام ويب 8852" in _BREAKS["780"] and "صفحة إسلام ويب 8854" in _BREAKS["781"] and "صفحة إسلام ويب 8855" in _BREAKS["782"] and "صفحة إسلام ويب 8857" in _BREAKS["783"] and "صفحة إسلام ويب 8858" in _BREAKS["784"] and "صفحة إسلام ويب 8859" in _BREAKS["785"] and "صفحة إسلام ويب 8862" in _BREAKS["786"] and "صفحة إسلام ويب 8864" in _BREAKS["787"] and "صفحة إسلام ويب 8865" in _BREAKS["788"] and "صفحة إسلام ويب 8867" in _BREAKS["789"] and "صفحة إسلام ويب 8868" in _BREAKS["790"] and "صفحة إسلام ويب 8869" in _BREAKS["791"] and "صفحة إسلام ويب 8871" in _BREAKS["792"] and "صفحة إسلام ويب 8874" in _BREAKS["793"] and "صفحة إسلام ويب 8876" in _BREAKS["794"] and "صفحة إسلام ويب 8877" in _BREAKS["795"] and "صفحة إسلام ويب 8878" in _BREAKS["796"] and "صفحة إسلام ويب 8879" in _BREAKS["797"] and "صفحة إسلام ويب 8880" in _BREAKS["798"] and "صفحة إسلام ويب 8881" in _BREAKS["799"] and "صفحة إسلام ويب 8882" in _BREAKS["800"] and "صفحة إسلام ويب 8883" in _BREAKS["801"] and "صفحة إسلام ويب 8884" in _BREAKS["802"] and "صفحة إسلام ويب 8885" in _BREAKS["803"] and "صفحة إسلام ويب 8886" in _BREAKS["804"] and "صفحة إسلام ويب 8889" in _BREAKS["805"] and "صفحة إسلام ويب 8890" in _BREAKS["806"] and "صفحة إسلام ويب 8893" in _BREAKS["807"] and "صفحة إسلام ويب 8894" in _BREAKS["808"] and "صفحة إسلام ويب 8895" in _BREAKS["809"] and "صفحة إسلام ويب 8897" in _BREAKS["810"] and "صفحة إسلام ويب 8899" in _BREAKS["811"] and "صفحة إسلام ويب 8900" in _BREAKS["812"] and "صفحة إسلام ويب 8902" in _BREAKS["813"] and "صفحة إسلام ويب 8903" in _BREAKS["814"] and "صفحة إسلام ويب 8904" in _BREAKS["815"] and "صفحة إسلام ويب 8907" in _BREAKS["816"] and "صفحة إسلام ويب 8911" in _BREAKS["817"] and "صفحة إسلام ويب 8912" in _BREAKS["818"] and "صفحة إسلام ويب 8914" in _BREAKS["819"] and "صفحة إسلام ويب 8917" in _BREAKS["820"] and "صفحة إسلام ويب 8918" in _BREAKS["821"] and "صفحة إسلام ويب 8919" in _BREAKS["822"] and "صفحة إسلام ويب 8920" in _BREAKS["823"] and "صفحة إسلام ويب 8924" in _BREAKS["824"] and "صفحة إسلام ويب 8926" in _BREAKS["825"] and "صفحة إسلام ويب 8928" in _BREAKS["826"] and "صفحة إسلام ويب 8930" in _BREAKS["827"] and "صفحة إسلام ويب 8931" in _BREAKS["828"] and "صفحة إسلام ويب 8932" in _BREAKS["829"] and "صفحة إسلام ويب 8934" in _BREAKS["830"] and "صفحة إسلام ويب 8935" in _BREAKS["831"] and "صفحة إسلام ويب 8936" in _BREAKS["832"] and "صفحة إسلام ويب 8937" in _BREAKS["833"] and "صفحة إسلام ويب 8938" in _BREAKS["834"] and "صفحة إسلام ويب 8939" in _BREAKS["835"] and "صفحة إسلام ويب 8940" in _BREAKS["836"] and "صفحة إسلام ويب 8941" in _BREAKS["837"] and "صفحة إسلام ويب 8942" in _BREAKS["838"] and "صفحة إسلام ويب 8943" in _BREAKS["839"] and "صفحة إسلام ويب 8945" in _BREAKS["840"] and "صفحة إسلام ويب 8946" in _BREAKS["841"] and "صفحة إسلام ويب 8950" in _BREAKS["842"] and "صفحة إسلام ويب 8952" in _BREAKS["843"] and "صفحة إسلام ويب 8954" in _BREAKS["844"] and "صفحة إسلام ويب 8955" in _BREAKS["845"] and "صفحة إسلام ويب 8956" in _BREAKS["846"] and "صفحة إسلام ويب 8958" in _BREAKS["847"] and "صفحة إسلام ويب 8960" in _BREAKS["848"] and "صفحة إسلام ويب 8961" in _BREAKS["849"] and "صفحة إسلام ويب 8962" in _BREAKS["850"] and "صفحة إسلام ويب 8963" in _BREAKS["851"] and "صفحة إسلام ويب 8964" in _BREAKS["852"] and "صفحة إسلام ويب 8966" in _BREAKS["853"] and "صفحة إسلام ويب 8969" in _BREAKS["854"] and "صفحة إسلام ويب 8971" in _BREAKS["855"] and "صفحة إسلام ويب 8972" in _BREAKS["856"] and "صفحة إسلام ويب 8973" in _BREAKS["857"] and "صفحة إسلام ويب 8974" in _BREAKS["858"] and "صفحة إسلام ويب 8976" in _BREAKS["859"] and "صفحة إسلام ويب 8980" in _BREAKS["860"] and "صفحة إسلام ويب 8981" in _BREAKS["861"] and "صفحة إسلام ويب 8982" in _BREAKS["862"] and "صفحة إسلام ويب 8983" in _BREAKS["863"] and "صفحة إسلام ويب 8984" in _BREAKS["864"] and "صفحة إسلام ويب 8985" in _BREAKS["865"] and "صفحة إسلام ويب 8986" in _BREAKS["866"] and "صفحة إسلام ويب 8987" in _BREAKS["867"] and "صفحة إسلام ويب 8988" in _BREAKS["868"] and "صفحة إسلام ويب 8989" in _BREAKS["869"] and "صفحة إسلام ويب 8990" in _BREAKS["870"] and "صفحة إسلام ويب 8991" in _BREAKS["871"] and "صفحة إسلام ويب 8992" in _BREAKS["872"] and "صفحة إسلام ويب 8993" in _BREAKS["873"] and "صفحة إسلام ويب 8994" in _BREAKS["874"] and "صفحة إسلام ويب 8996" in _BREAKS["875"] and "صفحة إسلام ويب 8997" in _BREAKS["876"] and "صفحة إسلام ويب 8998" in _BREAKS["877"] and "صفحة إسلام ويب 9000" in _BREAKS["878"]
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
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_481.json left untouched)")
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
assert len(FRACTURES) == 423 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 878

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

# Covered clause (10 covered, 0 deferred in range) + deferred clause (272 active, next 276) — exact per part.
PART_CLAUSE = {'A': 'والمداخل المغطاة في الدفعة 7811 يعقوب بن إبراهيم بن سعد مغطى بالراوي 1244 و7812 يعقوب بن إبراهيم الدورقي مغطى بالراوي 128 و7813 يعقوب بن إسحاق الحضرمي مغطى بالراوي 1282 و7815 يعقوب بن حميد بن كاسب مغطى بالراوي 1445 و7817 يعقوب بن سفيان الفسوي مغطى بالراوي 1652 و7819 يعقوب بن أبي سلمة الماجشون مغطى بالراوي 799 و7821 يعقوب بن عبد الله بن الأشج مغطى بالراوي 879 و7822 يعقوب بن عبد الله بن سعد القمي مغطى بالراوي 1101 و7825 يعقوب بن عتبة بن المغيرة مغطى بالراوي 843 و7829 يعقوب بن كعب بن حامد الحلبي مغطى بالراوي 1487 ولا مؤجل جديد في المدى والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 272 والتالي 276', 'B': 'والمغطاة في الدفعة عشرة مداخل من 7811 إلى 7836 وهي 7811 يعقوب بن إبراهيم بن سعد مغطى بالراوي 1244 و7812 يعقوب بن إبراهيم الدورقي مغطى بالراوي 128 و7813 يعقوب بن إسحاق الحضرمي مغطى بالراوي 1282 وبين 7812 و7813 الكسر 601 صفحة إسلام ويب 8443 إحالة يعقوب بن إبراهيم عن أبي هريرة وبين 7813 و7814 الكسر 602 صفحة إسلام ويب 8445 إحالة يعقوب بن أوس السدوسي و7815 يعقوب بن حميد بن كاسب مغطى بالراوي 1445 و7817 يعقوب بن سفيان الفسوي مغطى بالراوي 1652 و7819 يعقوب بن أبي سلمة الماجشون مغطى بالراوي 799 و7821 يعقوب بن عبد الله بن الأشج مغطى بالراوي 879 و7822 يعقوب بن عبد الله بن سعد القمي مغطى بالراوي 1101 و7825 يعقوب بن عتبة بن المغيرة مغطى بالراوي 843 و7829 يعقوب بن كعب بن حامد الحلبي مغطى بالراوي 1487 والجديد السادس عشر المدخل 7836 يعقوب بن يحيى بن عباد مكتوب بالراوي 7781 في الجزء د ولا مؤجل بالاسم في مدى الدفعة من 7811 إلى 7836 والمؤجلون النشطون 272 والمؤجل التالي 276', 'C': 'والمغطاة في مدى الدفعة من المدخل 7811 إلى المدخل 7836 عشرة المدخل 7811 يعقوب بن إبراهيم بن سعد مغطى بالراوي 1244 والمدخل 7812 يعقوب بن إبراهيم الدورقي مغطى بالراوي 128 والمدخل 7813 يعقوب بن إسحاق الحضرمي مغطى بالراوي 1282 والمدخل 7815 يعقوب بن حميد بن كاسب مغطى بالراوي 1445 والمدخل 7817 يعقوب بن سفيان الفسوي مغطى بالراوي 1652 والمدخل 7819 يعقوب بن أبي سلمة الماجشون مغطى بالراوي 799 والمدخل 7821 يعقوب بن عبد الله بن الأشج مغطى بالراوي 879 والمدخل 7822 يعقوب بن عبد الله بن سعد القمي مغطى بالراوي 1101 والمدخل 7825 يعقوب بن عتبة بن المغيرة مغطى بالراوي 843 والمدخل 7829 يعقوب بن كعب بن حامد الحلبي مغطى بالراوي 1487 ولا مؤجل بالاسم في المدى والمؤجلون الفعّالون 272 والتالي 276', 'D': 'والمغطاة في مدى الدفعة عشرة المدخل 7811 يعقوب بن إبراهيم بن سعد مغطى بالراوي 1244 والمدخل 7812 يعقوب بن إبراهيم الدورقي مغطى بالراوي 128 والمدخل 7813 يعقوب بن إسحاق الحضرمي مغطى بالراوي 1282 والمدخل 7815 يعقوب بن حميد بن كاسب مغطى بالراوي 1445 والمدخل 7817 يعقوب بن سفيان الفسوي مغطى بالراوي 1652 والمدخل 7819 يعقوب بن أبي سلمة الماجشون مغطى بالراوي 799 والمدخل 7821 يعقوب بن عبد الله بن الأشج مغطى بالراوي 879 والمدخل 7822 يعقوب بن عبد الله بن سعد القمي مغطى بالراوي 1101 والمدخل 7825 يعقوب بن عتبة بن المغيرة مغطى بالراوي 843 والمدخل 7829 يعقوب بن كعب بن حامد الحلبي مغطى بالراوي 1487 والكسران 601 و602 داخل المدى بين المغطاة فالمداخل 7811 إلى 7836 ستة وعشرون مدخلا ستة عشر جديدا وعشرة مغطاة ولا مؤجل بالاسم في مدى الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 272 والتالي 276'}
TAIL_BY_N = {7766: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 533', 7767: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7768: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7769: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7770: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7771: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7772: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7773: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7774: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7775: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7776: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7777: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7778: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7779: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 534', 7780: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 535', 7781: 'والأجسام حية من مسح 480 ونص التقريب حي من الشاملة 535'}
ORDINAL = {7766: 'الأول', 7767: 'الثاني', 7768: 'الثالث', 7769: 'الرابع', 7770: 'الخامس', 7771: 'السادس', 7772: 'السابع', 7773: 'الثامن', 7774: 'التاسع', 7775: 'العاشر', 7776: 'الحادي عشر', 7777: 'الثاني عشر', 7778: 'الثالث عشر', 7779: 'الرابع عشر', 7780: 'الخامس عشر', 7781: 'السادس عشر'}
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
print("COVERED/DEFERRED: covered clause (10 covered, 0 deferred in range) + deferred clause (272 active, next 276) in all 16 notes")

# No Prophet in any shaykh box in 481 (all 16 are later narrators).
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7766: (7814, 7085, 8446, 533, 729, 1361), 7767: (7816, 7087, 8448, 534, 729, 1361), 7768: (7818, 7089, 8450, 534, 729, 1361), 7769: (7820, 7091, 8452, 534, 729, 1361), 7770: (7823, 7094, 8455, 534, 729, 1361), 7771: (7824, 7095, 8456, 534, 729, 1361), 7772: (7826, 7097, 8458, 534, 729, 1361), 7773: (7827, 7098, 8459, 534, 729, 1361), 7774: (7828, 7099, 8460, 534, 729, 1361), 7775: (7830, 7101, 8462, 534, 729, 1361), 7776: (7831, 7102, 8463, 534, 729, 1361), 7777: (7832, 7103, 8464, 534, 729, 1361), 7778: (7833, 7104, 8465, 534, 729, 1361), 7779: (7834, 7105, 8466, 534, 729, 1361), 7780: (7835, 7106, 8467, 535, 729, 1361), 7781: (7836, 7107, 8468, 535, 729, 1361)}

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
    assert note[s:e].rstrip() == HISTORY_481 + " و" or note[s:e].rstrip() == HISTORY_481, (n, "draft history is not canonical HISTORY_481")
    # Rebuild the break span from BREAKS_481.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_481.json canonical text")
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
    assert sorted(_nums) == list(range(456, 879)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 879)) + ([601, 602] if part_of[n] == "B" else []), (n, "breaks not sorted (part B cites 601/602 again in its covered clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_481 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 423 + (2 if part_of[n] == "B" else 0), (n, note.count("الكسر"))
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
assert len(spans) == 1, f"HISTORY_481 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_481 + " و" or list(spans)[0].rstrip() == HISTORY_481, "history span is not canonical"
print("HISTORY_481 identical in all 16 (HISTORY_480 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7767, 7768, 7770, 7771, 7772, 7774, 7775, 7776, 7778, 7779, 7780}
JARH_FORMULATED = {7769, 7773, 7777}
JARH_UNKNOWN = {7766, 7781}
HADITH_TEXT = {7767, 7769, 7770, 7772, 7777, 7778, 7779, 7781}
HADITH_TOPIC = {7766}
HADITH_NONE = set(range(7766, 7782)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7771, 7772, 7775, 7776, 7778, 7779}
DEATH_TEXTUAL = {7767}
DEATH_UNKNOWN = set(range(7766, 7782)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 11/3/2)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 8/1/7)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 6/1/9)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 109/153, boxes 60/66, dropped 49/87)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (11, 3, 2), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (8, 1, 7), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (6, 1, 9), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (109, 153, 60, 66), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch481.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch481_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE481 OK")

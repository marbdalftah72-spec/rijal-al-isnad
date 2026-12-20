#!/usr/bin/env python3
"""assemble482.py — assembles data/batch482.json + data/full_lists_archive/batch482_full.json
from the four part drafts (A: 7782-7785, B: 7786-7789, C: 7790-7793, D: 7794-7797).
Composition (tmp/482/survey482.md; audit_batch481 boundary confirmed, IW offset corrected):
entries 7837-7857 (21) = 16 new (7782-7797) + 5 covered (7839<-372, 7841<-815,
7844<-176, 7845<-737, 7856<-952) + 0 deferred by name; 272 active, next 276.
Offsets: TK entry-729 (all 16); IW TK+1361 rising to +1368 by the earlier-recorded
breaks 603-609 inside the range; Shamela 535 (7782-7790), 536 (7791-7797).
Breaks 879-966 recorded in 482, positions in the 495-499 range
(511 total 456-966); no new break inside the range (8471, 8472, 8476, 8479,
8487, 8489, 8493 are the earlier-recorded breaks 603-609).
GATE: the four part drafts of 482 are complete (draft+full_lists+notes in
tmp/482/{A,B,C,D}); no prior-batch closing is required here (483/484 assemble
in parallel; render/merge are not touched).
STEP 0: BREAKS_482.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_482 = BREAKS_481 + breaks 879-966 exactly. Breaks 615, 643, 651,
720-730, 739, 740, 743, 744, 756, 848-852 (deferred entry between them) and
946-948 (covered entry 8155 between them) carry a tail after their two
entries — preserved.
STEP 0b: HISTORY_482.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7782-7793)
unified to the D canonical form, so HISTORY_482 is identical in all 16.
SPAN: break spans rebuilt from BREAKS_482.json with distances recomputed
per narrator using part D dist_phrase (genitive exact tens);
drafts with nominative exact tens are unified (documented in audit).
Part B notes additionally cite breaks 603-609 by number after the span
(inside the covered clause; 7786 also cites 606 in its neighbour clause);
the span itself is 456-966 in all 16.
Non-thabit 5 (mukhtalaf 7786 Rashid, 7788 father + Abu Hafs; mursal 7788
Ata, al-Minhal, Yunus), all displayed; the Prophet is a shaykh box only
for the Companion 7788.
Expected tallies: jarh 8 literal / 5 formulated / 3 unmentioned;
hadith 6 text / 1 topic / 9 none;
deaths 1 numeric / 2 textual / 13 none;
relations full 64 shuyukh / 102 talamid, boxes 50 / 62, dropped 14 / 40;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: the four part drafts of 482 are complete (no prior-batch closing gate).
for _p in PARTS:
    for _f in ("draft.json", "full_lists.json", "notes.md"):
        assert os.path.exists(os.path.join(ROOT, "tmp", "482", _p, _f)), \
            f"GATE: tmp/482/{_p}/{_f} missing — part {_p} of 482 is not complete"
def load(p):
    with open(os.path.join(ROOT, "tmp", "482", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "482", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7782, 7798)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7782, 7798)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7782-7793)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 5-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7839", "372", "7841", "815", "7844", "176", "7845", "737", "7856", "952", "272", "276"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 5 covered + 0 deferred in range / 272 active, next 276, in all 16 notes")

# HISTORY_482 = HISTORY_481 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 879-966 + deferral 8127 + coverage 8155 + TK 7387 in the fetched range), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_481_STORED_BASE = open(os.path.join(ROOT, "tmp", "482", "HISTORY_481.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_482 = 'ثم أجسام إسلام ويب 9001 و9002 و9003 و9004 و9005 إحالات أبي الزعراء الجشمي وأبي الزعراء الطائي وأبي زكير المدني وأبي زميل سماك وأبي الزناد عبد الله بن ذكوان بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1634 من الترجمة 7372 ثم أجسام إسلام ويب 9007 و9008 و9009 و9010 إحالات أبي زهير عبد الرحمن بن مغراء وأبي زهير العلاء بن زهير وأبي زهير النميري وأبي زياد الشامي بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1638 من الترجمة 7373 ثم أجسام إسلام ويب 9013 و9014 و9015 إحالات أبي زياد عبيد الله بن زيادة وأبي زيد الأنصاري عمرو بن أخطب وأبي زيد الأنصاري النحوي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1641 من الترجمة 7375 ثم جسم إسلام ويب 9017 إحالة أبي زيد الهروي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1642 من الترجمة 7376 ثم جسما إسلام ويب 9022 و9023 إحالتا أبي ساسان الرقاشي وأبي سالم الجيشاني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1644 من الترجمة 7380 ثم جسما إسلام ويب 9025 و9026 إحالتا أبي السائب سلم بن جنادة وأبي سبأ التنوخي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1646 من الترجمة 7381 ثم جسما إسلام ويب 9029 و9030 إحالتا أبي سروعة عقبة بن الحارث وأبي سريحة الغفاري بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1648 من الترجمة 7383 ثم أجسام إسلام ويب 9033 و9034 و9035 إحالات أبي سعد شرحبيل بن سعد وأبي سعد الأنصاري وأبي سعد البقال بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1651 من الترجمة 7385 ثم جسم إسلام ويب 9038 إحالة أبي سعد الصاغاني بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1652 من الترجمة 7387 ثم ترجمة تهذيب الكمال 7387 أبو سعد المدني يقال إنه شرحبيل بن سعد بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 732 من المدخل 8120 ثم جسم إسلام ويب 9041 إحالة أبي سعد الخير بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1653 من الترجمة 7389 ثم جسم إسلام ويب 9045 إحالة أبي سعيد الأزدي قارئ الأزد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1654 من الترجمة 7392 ثم جسم إسلام ويب 9047 إحالة أبي سعيد الأشج بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1655 من الترجمة 7393 ثم جسم إسلام ويب 9049 إحالة أبي سعيد البراد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1656 من الترجمة 7394 ثم المدخل 8127 أبو سعيد الخير الأنماري تمييز بلا ترجمة مستقلة مرقمة في تهذيب الكمال أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 733 من المدخل 8128 ثم جسما إسلام ويب 9052 و9053 إحالتا أبي سعيد الخدري وأبي سعيد الرعيني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1658 من الترجمة 7396 ثم جسما إسلام ويب 9057 و9058 إحالتا أبي سعيد المقبري وأبي سعيد مولى بني هاشم بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1660 من الترجمة 7399 ثم جسما إسلام ويب 9062 و9063 إحالتا أبي السفر الهمداني وأبي سفيان بن حرب بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1662 من الترجمة 7402 ثم أجسام إسلام ويب 9065 و9066 و9067 و9068 و9069 و9070 و9071 إحالات أبي سفيان بن عبد ربه وأبي سفيان الأصبهاني وأبي سفيان محمد بن زياد الألهاني وأبي سفيان الحميري وأبي سفيان طريف بن شهاب وأبي سفيان المعمري وأبي سفيان طلحة بن نافع بلا أرقام ترجمة فأزاحت إسلام ويب سبعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1669 من الترجمة 7403 ثم جسم إسلام ويب 9074 إحالة أبي السكين الطائي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1670 من الترجمة 7405 ثم جسما إسلام ويب 9079 و9080 إحالتا أبي سلمة بن سفيان المخزومي وأبي سلمة بن عبد الأسد بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1672 من الترجمة 7409 ثم أجسام إسلام ويب 9083 و9084 و9085 إحالات أبي سلمة البصري عثمان الشحام وأبي سلمة موسى بن إسماعيل التبوذكي وأبي سلمة سليمان بن سليم بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1675 من الترجمة 7411 ثم أجسام إسلام ويب 9087 و9088 و9089 إحالات أبي سلمة الربيع بن حبيب وأبي سلمة الخراساني وأبي سلمة منصور بن سلمة الخزاعي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1678 من الترجمة 7412 ثم أجسام إسلام ويب 9092 و9093 و9094 و9095 و9096 إحالات أبي سلمة يحيى بن المغيرة المخزومي وأبي السليل القيسي وأبي سليمان الجهني وأبي سليمان العصري وأبي السمح دراج بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1683 من الترجمة 7414 ثم أجسام إسلام ويب 9100 و9101 و9102 و9103 و9104 إحالات أبي سنان الدؤلي وأبي سنان الشيباني الأكبر وأبي سنان الشيباني الأصغر وأبي سنان القسملي وأبي سهل كثير بن زياد بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1688 من الترجمة 7417 ثم جسما إسلام ويب 9106 و9107 إحالتا أبي سهل محمد بن عمرو الأنصاري وأبي سهلة السائب بن خلاد بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1690 من الترجمة 7418 ثم جسما إسلام ويب 9109 و9110 إحالتا أبي سهم وأبي سهيل نافع بن مالك بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1692 من الترجمة 7419 ثم جسما إسلام ويب 9112 و9113 إحالتا أبي السوار عبد الله بن قدامة وأبي السوداء النهدي بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1694 من الترجمة 7420 ثم جسم إسلام ويب 9115 إحالة أبي سودة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1695 من الترجمة 7421 ثم المدخل 8155 أبو سويد أو أبو سوية هو عبيد بن سوية المغطى بالراوي 5117 بلا ترجمة مستقلة مرقمة في تهذيب الكمال في الكنى فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 734 من المدخل 8156 ثم أجسام إسلام ويب 9117 و9118 و9119 إحالات أبي سوية المصري وأبي سلام الأسود ممطور وأبي سلام الحنفي بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1698 من الترجمة 7422 ثم جسم إسلام ويب 9121 إحالة أبي سلامة خداش بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1699 من الترجمة 7423 ثم جسما إسلام ويب 9123 و9124 إحالتا أبي شجاع سعيد بن يزيد وأبي شجرة كثير بن مرة بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1701 من الترجمة 7424 ثم جسم إسلام ويب 9126 إحالة أبي شريح عبد الرحمن بن شريح بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1702 من الترجمة 7425 ثم أجسام إسلام ويب 9129 و9130 و9131 و9132 إحالات أبي الشعثاء جابر بن زيد وأبي الشعثاء سليم بن أسود وأبي شعيب الصلت بن دينار وأبي شعيب صاحب الطيالسة بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1706 من الترجمة 7427 ثم جسما إسلام ويب 9136 و9137 إحالتا أبي شهاب الحناط الكبير وأبي شهاب الحناط الصغير بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1708 من الترجمة 7430 ثم أجسام إسلام ويب 9139 و9140 و9141 و9142 و9143 و9144 و9145 و9146 إحالات أبي شهم الوهم وأبي شيبة العبسي الصغير وأبي شيبة الجوهري وأبي شيبة يحيى بن يزيد الرهاوي وأبي شيبة الزبيدي وأبي شيبة العبسي الكبير وأبي شيبة يحيى بن عبد الرحمن الكندي وأبي شيبة عبد الرحمن بن إسحاق بلا أرقام ترجمة فأزاحت إسلام ويب ثمانية مداخل فصارت إسلام ويب تساوي الترجمة زائد 1716 من الترجمة 7431'
HISTORY_482 = HISTORY_481_STORED_BASE.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_482  # stored separator is a newline (drafts preserve it)
HISTORY_482_STORED = open(os.path.join(ROOT, "tmp", "482", "HISTORY_482.txt"), encoding="utf-8").read().strip()
assert HISTORY_482_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_482_STORED and "المؤجل #262" in HISTORY_482_STORED and "(TK 6947)" in HISTORY_482_STORED, "STEP 0b: stored HISTORY_482 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_482_STORED.startswith(HISTORY_481_STORED_BASE), "HISTORY_482 must start with HISTORY_481 verbatim"
assert HISTORY_482_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_482, "HISTORY_482 file (normalised) must equal HISTORY_481 (normalised) + the new sentences"
print("HISTORY_482 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_481 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
 # Canonical fracture clauses from BREAKS_481.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num482D', os.path.join(ROOT, "tmp", "482", "D", "numbering482.py"))
num482D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num482D)
dist_phrase = num482D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ (?:مؤجل|مغطى) بينهما)?$')  # 615 + 946-948 tails preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "482", "BREAKS_482.json"), encoding="utf-8"))
_BREAKS_481 = json.load(open(os.path.join(ROOT, "tmp", "482", "BREAKS_481.json"), encoding="utf-8"))
assert len(_BREAKS) == 511 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 966
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_482['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 878} == _BREAKS_481, \
    "BREAKS_482 must extend BREAKS_481 with exactly breaks 879-966"
assert "صفحة إسلام ويب 9001" in _BREAKS["879"] and "صفحة إسلام ويب 9002" in _BREAKS["880"] and "صفحة إسلام ويب 9003" in _BREAKS["881"] and "صفحة إسلام ويب 9004" in _BREAKS["882"] and "صفحة إسلام ويب 9005" in _BREAKS["883"] and "صفحة إسلام ويب 9007" in _BREAKS["884"] and "صفحة إسلام ويب 9008" in _BREAKS["885"] and "صفحة إسلام ويب 9009" in _BREAKS["886"] and "صفحة إسلام ويب 9010" in _BREAKS["887"] and "صفحة إسلام ويب 9013" in _BREAKS["888"] and "صفحة إسلام ويب 9014" in _BREAKS["889"] and "صفحة إسلام ويب 9015" in _BREAKS["890"] and "صفحة إسلام ويب 9017" in _BREAKS["891"] and "صفحة إسلام ويب 9022" in _BREAKS["892"] and "صفحة إسلام ويب 9023" in _BREAKS["893"] and "صفحة إسلام ويب 9025" in _BREAKS["894"] and "صفحة إسلام ويب 9026" in _BREAKS["895"] and "صفحة إسلام ويب 9029" in _BREAKS["896"] and "صفحة إسلام ويب 9030" in _BREAKS["897"] and "صفحة إسلام ويب 9033" in _BREAKS["898"] and "صفحة إسلام ويب 9034" in _BREAKS["899"] and "صفحة إسلام ويب 9035" in _BREAKS["900"] and "صفحة إسلام ويب 9038" in _BREAKS["901"] and "صفحة إسلام ويب 9039" in _BREAKS["902"] and "صفحة إسلام ويب 9041" in _BREAKS["903"] and "صفحة إسلام ويب 9045" in _BREAKS["904"] and "صفحة إسلام ويب 9047" in _BREAKS["905"] and "صفحة إسلام ويب 9049" in _BREAKS["906"] and "صفحة إسلام ويب 9052" in _BREAKS["907"] and "صفحة إسلام ويب 9053" in _BREAKS["908"] and "صفحة إسلام ويب 9057" in _BREAKS["909"] and "صفحة إسلام ويب 9058" in _BREAKS["910"] and "صفحة إسلام ويب 9062" in _BREAKS["911"] and "صفحة إسلام ويب 9063" in _BREAKS["912"] and "صفحة إسلام ويب 9065" in _BREAKS["913"] and "صفحة إسلام ويب 9066" in _BREAKS["914"] and "صفحة إسلام ويب 9067" in _BREAKS["915"] and "صفحة إسلام ويب 9068" in _BREAKS["916"] and "صفحة إسلام ويب 9069" in _BREAKS["917"] and "صفحة إسلام ويب 9070" in _BREAKS["918"] and "صفحة إسلام ويب 9071" in _BREAKS["919"] and "صفحة إسلام ويب 9074" in _BREAKS["920"] and "صفحة إسلام ويب 9079" in _BREAKS["921"] and "صفحة إسلام ويب 9080" in _BREAKS["922"] and "صفحة إسلام ويب 9083" in _BREAKS["923"] and "صفحة إسلام ويب 9084" in _BREAKS["924"] and "صفحة إسلام ويب 9085" in _BREAKS["925"] and "صفحة إسلام ويب 9087" in _BREAKS["926"] and "صفحة إسلام ويب 9088" in _BREAKS["927"] and "صفحة إسلام ويب 9089" in _BREAKS["928"] and "صفحة إسلام ويب 9092" in _BREAKS["929"] and "صفحة إسلام ويب 9093" in _BREAKS["930"] and "صفحة إسلام ويب 9094" in _BREAKS["931"] and "صفحة إسلام ويب 9095" in _BREAKS["932"] and "صفحة إسلام ويب 9096" in _BREAKS["933"] and "صفحة إسلام ويب 9100" in _BREAKS["934"] and "صفحة إسلام ويب 9101" in _BREAKS["935"] and "صفحة إسلام ويب 9102" in _BREAKS["936"] and "صفحة إسلام ويب 9103" in _BREAKS["937"] and "صفحة إسلام ويب 9104" in _BREAKS["938"] and "صفحة إسلام ويب 9106" in _BREAKS["939"] and "صفحة إسلام ويب 9107" in _BREAKS["940"] and "صفحة إسلام ويب 9109" in _BREAKS["941"] and "صفحة إسلام ويب 9110" in _BREAKS["942"] and "صفحة إسلام ويب 9112" in _BREAKS["943"] and "صفحة إسلام ويب 9113" in _BREAKS["944"] and "صفحة إسلام ويب 9115" in _BREAKS["945"] and "صفحة إسلام ويب 9117" in _BREAKS["946"] and "صفحة إسلام ويب 9118" in _BREAKS["947"] and "صفحة إسلام ويب 9119" in _BREAKS["948"] and "صفحة إسلام ويب 9121" in _BREAKS["949"] and "صفحة إسلام ويب 9123" in _BREAKS["950"] and "صفحة إسلام ويب 9124" in _BREAKS["951"] and "صفحة إسلام ويب 9126" in _BREAKS["952"] and "صفحة إسلام ويب 9129" in _BREAKS["953"] and "صفحة إسلام ويب 9130" in _BREAKS["954"] and "صفحة إسلام ويب 9131" in _BREAKS["955"] and "صفحة إسلام ويب 9132" in _BREAKS["956"] and "صفحة إسلام ويب 9136" in _BREAKS["957"] and "صفحة إسلام ويب 9137" in _BREAKS["958"] and "صفحة إسلام ويب 9139" in _BREAKS["959"] and "صفحة إسلام ويب 9140" in _BREAKS["960"] and "صفحة إسلام ويب 9141" in _BREAKS["961"] and "صفحة إسلام ويب 9142" in _BREAKS["962"] and "صفحة إسلام ويب 9143" in _BREAKS["963"] and "صفحة إسلام ويب 9144" in _BREAKS["964"] and "صفحة إسلام ويب 9145" in _BREAKS["965"] and "صفحة إسلام ويب 9146" in _BREAKS["966"]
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
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_482.json left untouched)")
# unwritten clauses survive ONLY in breaks 476, 480 and 520 (as in 481).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 511 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 966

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

# Covered clause (5 covered, 0 deferred in range) + deferred clause (272 active, next 276) — exact per part.
PART_CLAUSE = {'A': 'والمداخل المغطاة في الدفعة 7839 يعلى بن أمية مغطى بالراوي 372 و7841 يعلى بن حكيم مغطى بالراوي 815 و7844 يعلى بن عبيد الطنافسي مغطى بالراوي 176 و7845 يعلى بن عطاء مغطى بالراوي 737 و7856 يوسف بن إسحاق السبيعي مغطى بالراوي 952 ولا مؤجل جديد في المدى والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 272 والتالي 276', 'B': 'والمغطاة في الدفعة خمسة مداخل من 7837 إلى 7857 وهي وبين 7838 و7839 الكسر 603 صفحة إسلام ويب 8471 إحالة يعقوب السدوسي وبين 7838 و7839 الكسر 604 صفحة إسلام ويب 8472 إحالة يعقوب غير منسوب عن إبراهيم بن سعد و7839 يعلى بن أمية مغطى بالراوي 372 و7841 يعلى بن حكيم مغطى بالراوي 815 وبين 7841 و7842 الكسر 605 صفحة إسلام ويب 8476 إحالة يعلى بن سيابة هو يعلى بن مرة وبين 7843 و7844 الكسر 606 صفحة إسلام ويب 8479 وهم يعلى بن عبد الرحمن عن عمرو بن الشريد و7844 يعلى بن عبيد الطنافسي مغطى بالراوي 176 و7845 يعلى بن عطاء مغطى بالراوي 737 وبين 7850 و7851 الكسر 607 صفحة إسلام ويب 8487 إحالة يعلى بن منية هو يعلى بن أمية وبين 7851 و7852 الكسر 608 صفحة إسلام ويب 8489 إحالة يعيش بن طخفة وبين 7854 و7855 الكسر 609 صفحة إسلام ويب 8493 وهم يمان عن قيس بن أبي حازم و7856 يوسف بن إسحاق السبيعي مغطى بالراوي 952 والجديد السادس عشر المدخل 7857 يوسف بن أبي بردة مكتوب بالراوي 7797 في الجزء د ولا مؤجل بالاسم في مدى الدفعة من 7837 إلى 7857 والمؤجلون النشطون 272 والمؤجل التالي 276', 'C': 'والمغطاة في مدى الدفعة من المدخل 7837 إلى المدخل 7857 خمسة المدخل 7839 يعلى بن أمية مغطى بالراوي 372 والمدخل 7841 يعلى بن حكيم مغطى بالراوي 815 والمدخل 7844 يعلى بن عبيد الطنافسي مغطى بالراوي 176 والمدخل 7845 يعلى بن عطاء مغطى بالراوي 737 والمدخل 7856 يوسف بن إسحاق السبيعي مغطى بالراوي 952 ولا مؤجل بالاسم في المدى والمؤجلون الفعّالون 272 والتالي 276', 'D': 'والمغطاة في مدى الدفعة خمسة المدخل 7839 يعلى بن أمية مغطى بالراوي 372 والمدخل 7841 يعلى بن حكيم مغطى بالراوي 815 والمدخل 7844 يعلى بن عبيد الطنافسي مغطى بالراوي 176 والمدخل 7845 يعلى بن عطاء مغطى بالراوي 737 والمدخل 7856 يوسف بن إسحاق السبيعي مغطى بالراوي 952 والكسور 603 إلى 609 داخل المدى بين المغطاة والجدد والكسر 609 بين المدخلين 7854 و7855 قبل الراوي 7796 فالمداخل 7837 إلى 7857 واحد وعشرون مدخلا ستة عشر جديدا وخمسة مغطاة ولا مؤجل بالاسم في مدى الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 273 المدخل 7777 يزيد بن معاوية بن أبي سفيان الأموي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 274 المدخل 7779 يزيد بن معاوية البكائي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال والمؤجل 275 المدخل 7792 يزيد بن يزيد بن جابر الرقي باق مؤجلا بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 272 والتالي 276'}
TAIL_BY_N = {7782: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7783: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7784: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7785: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7786: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7787: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7788: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7789: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7790: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 535', 7791: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536', 7792: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536', 7793: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536', 7794: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536', 7795: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536', 7796: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536', 7797: 'والأجسام حية من مسح 481 ونص التقريب حي من الشاملة 536'}
ORDINAL = {7782: 'الأول', 7783: 'الثاني', 7784: 'الثالث', 7785: 'الرابع', 7786: 'الخامس', 7787: 'السادس', 7788: 'السابع', 7789: 'الثامن', 7790: 'التاسع', 7791: 'العاشر', 7792: 'الحادي عشر', 7793: 'الثاني عشر', 7794: 'الثالث عشر', 7795: 'الرابع عشر', 7796: 'الخامس عشر', 7797: 'السادس عشر'}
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
print("COVERED/DEFERRED: covered clause (5 covered, 0 deferred in range) + deferred clause (272 active, next 276) in all 16 notes")

# The Prophet is a shaykh box only for the Companion 7788 in 482.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    if rec["n"] == 7788:
        assert _names[0] == "النبي محمد", (rec["n"], _names)
    else:
        assert "النبي محمد" not in _names, (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {7782: (7837, 7108, 8469, 535, 729, 1361), 7783: (7838, 7109, 8470, 535, 729, 1361), 7784: (7840, 7111, 8474, 535, 729, 1363), 7785: (7842, 7113, 8477, 535, 729, 1364), 7786: (7843, 7114, 8478, 535, 729, 1364), 7787: (7846, 7117, 8482, 535, 729, 1365), 7788: (7847, 7118, 8483, 535, 729, 1365), 7789: (7848, 7119, 8484, 535, 729, 1365), 7790: (7849, 7120, 8485, 535, 729, 1365), 7791: (7850, 7121, 8486, 536, 729, 1365), 7792: (7851, 7122, 8488, 536, 729, 1366), 7793: (7852, 7123, 8490, 536, 729, 1367), 7794: (7853, 7124, 8491, 536, 729, 1367), 7795: (7854, 7125, 8492, 536, 729, 1367), 7796: (7855, 7126, 8494, 536, 729, 1368), 7797: (7857, 7128, 8496, 536, 729, 1368)}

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
    assert note[s:e].rstrip() == HISTORY_482 + " و" or note[s:e].rstrip() == HISTORY_482, (n, "draft history is not canonical HISTORY_482")
    # Rebuild the break span from BREAKS_482.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_482.json canonical text")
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
    assert sorted(_nums) == list(range(456, 967)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 967)) + ([606, 603, 604, 605, 606, 607, 608, 609] if n == 7786 else [603, 604, 605, 606, 607, 608, 609] if part_of[n] == "B" else []), (n, "breaks not sorted (part B cites 603-609 again in its covered clause; 7786 also 606 in its neighbour clause)")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_482 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 511 + (8 if n == 7786 else 7 if part_of[n] == "B" else 0), (n, note.count("الكسر"))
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
assert len(spans) == 1, f"HISTORY_482 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_482 + " و" or list(spans)[0].rstrip() == HISTORY_482, "history span is not canonical"
print("HISTORY_482 identical in all 16 (HISTORY_481 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7782, 7784, 7790, 7792, 7793, 7794, 7795, 7796}
JARH_FORMULATED = {7785, 7786, 7789, 7791, 7797}
JARH_UNKNOWN = {7783, 7787, 7788}
HADITH_TEXT = {7783, 7785, 7787, 7789, 7792, 7797}
HADITH_TOPIC = {7788}
HADITH_NONE = set(range(7782, 7798)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7784}
DEATH_TEXTUAL = {7793, 7795}
DEATH_UNKNOWN = set(range(7782, 7798)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 8/5/3)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 6/1/9)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 1/2/13)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 64/102, boxes 50/62, dropped 14/40)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (8, 5, 3), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (6, 1, 9), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (1, 2, 13), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (64, 102, 50, 62), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch482.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch482_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE482 OK")

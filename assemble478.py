#!/usr/bin/env python3
"""assemble478.py — assembles data/batch478.json + data/full_lists_archive/batch478_full.json
from the four part drafts (A: 7718-7721, B: 7722-7725, C: 7726-7729, D: 7730-7733).
Composition (tmp/478/survey478.md; audit_batch477 boundary confirmed verbatim):
entries 7754-7773 (20) = 16 new (7718-7733) + 4 covered (7754<-895, 7755<-913,
7765<-635, 7770<-1647) + 0 deferred by name; deferred 271/272 remaining,
262/270 closed in 474; 269 active, next 273.
Offsets: TK entry-726 for all 16; IW TK+1345 (7718-7719), +1347 (7720-7726),
+1348 (7727-7729), +1349 (7730-7732), +1350 (7733); Shamela 529 (7718),
530 (7719-7732), 531 (7733).
Breaks 612-639 recorded in 478, positions in the 483-486 range
(184 total 456-639); breaks 587-591 inside/near the range recorded earlier.
GATE: batch 477 assembled (data/batch477.json present; no render/merge here).
STEP 0: BREAKS_478.json still carries break 525 stale in part B wording
(correct part C); drafts already carry the C form. Normalised IN MEMORY.
BREAKS_478 = BREAKS_477 + breaks 612-639 exactly. Break 615 alone carries
a tail after its two entries (entry 7915 deferred between them) — preserved.
Break 598 carries no replacement character in the live file (checked).
STEP 0b: HISTORY_478.txt carries two hash signs (#270, #262, inherited)
and (TK 6947) with parens/Latin, all tofu in visible fields (343 lesson);
drafts carry them normalised. Parts A/B/C normalised it as one wording,
part D as another — FIX 1 unifies parts A/B/C to the D form in memory;
stored file untouched.
FIX 1 (coordinator): history-span variant in parts A/B/C (7718-7729)
unified to the D canonical form, so HISTORY_478 is identical in all 16.
FIX 2 (coordinator): 7733 special-alert title precision — 4 mursal +
1 mukhtalaf in the box, as its own note body states; no other field touched.
SPAN: break spans rebuilt from BREAKS_478.json with distances recomputed
per narrator using part D dist_phrase (genitive tens);
drafts with nominative tens are unified (documented in audit).
Chain ends: al-Nabi Muhammad is shaykh of 7733 alone (mursal, displayed,
not dropped); non-thabit 7 (mukhtalaf x3, mursal x4), all displayed.
Expected tallies: jarh 8 literal / 4 formulated / 4 unmentioned;
hadith 2 text / 4 topic / 10 none;
deaths 1 numeric / 1 textual / 14 none;
relations full 100 shuyukh / 101 talamid, boxes 54 / 58, dropped 46 / 43;
alerts 80 (5 each).
"""

import copy
import importlib.util
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

# GATE: 478 is built only after 477 is assembled (merge order).
assert os.path.exists(os.path.join(ROOT, "data", "batch477.json")), \
    "GATE: data/batch477.json missing — 477 must be assembled before 478 is assembled"
def load(p):
    with open(os.path.join(ROOT, "tmp", "478", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "478", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7718, 7734)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7718, 7734)}, set(full_lists)

# FIX 1 (coordinator): parts A/B/C history variant «ترجمته 6947» unified to
# the D canonical «برقم الترجمة 6947» (see docstring STEP 0b).
for _r in records:
    if part_of[_r["n"]] in ("A", "B", "C"):
        _note = _r["alerts"][0]["note"]
        assert _note.count("ترجمة المدخل 7673 ترجمته 6947") == 1, _r["n"]
        _r["alerts"][0]["note"] = _note.replace(
            "ترجمة المدخل 7673 ترجمته 6947", "ترجمة المدخل 7673 برقم الترجمة 6947")
print("FIX 1: parts A/B/C history variant unified to D form (7718-7729)")
# FIX 2 (coordinator): 7733 title precision (see docstring).
_r7733 = next(r for r in records if r["n"] == 7733)
assert _r7733["alerts"][2]["name"].endswith("ومراسيله خمسة لا تقطع")
_r7733["alerts"][2]["name"] = _r7733["alerts"][2]["name"].replace("ومراسيله خمسة لا تقطع", "ومراسيله أربعة ومختلف فيه واحد لا تقطع")
print("FIX 2: 7733 special-alert title precision (4 mursal + 1 mukhtalaf)")

def rec_by_n(n):
    return next(r for r in records if r["n"] == n)

# All four parts carry the 4-covered + deferred clause (asserted via PART_CLAUSE below).
for rec in records:
    _note = rec["alerts"][0]["note"]
    for _cov in ("7754", "895", "7755", "913", "7765", "635", "7770", "1647", "7669", "271", "7689", "272", "7502", "262", "7627", "270", "269", "273"):
        assert _cov in _note, (rec["n"], "covered token missing", _cov)
print("COVERED: 4 covered (7754<-895, 7755<-913, 7765<-635, 7770<-1647) + deferred 271/272 remaining / 262 closed covered / 270 closed new / no new deferral, in all 16 notes")

# HISTORY_478 = HISTORY_477 (stored, hashes/TK normalised) + the new survey
# sentences (breaks 612-639 in the fetched range), with the stored file's two
# hash signs and «(TK 6947)» normalised away in memory (STEP 0b; drafts
# already carry the normalised form, parts A/B/C unified by FIX 1 above).
HISTORY_477_STORED = open(os.path.join(ROOT, "tmp", "477", "HISTORY_477.txt"), encoding="utf-8").read().strip()
NEW_SENTENCES_478 = 'ثم جسم إسلام ويب 8512 إحالة يوسف بن عبد الله بن نجيد بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1370 من الترجمة 7143 ثم جسم إسلام ويب 8520 إحالة يوسف بن مازن بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1371 من الترجمة 7150 ثم جسم إسلام ويب 8541 وهم يوسف أبو الحكم بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1372 من الترجمة 7170 ثم جسم إسلام ويب 8557 وهم يونس بن مسلم بن أبي صغيرة بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1373 من الترجمة 7185 ثم جسم إسلام ويب 8561 وهم يونس بن يزيد بن سنان بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1374 من الترجمة 7188 ثم جسم إسلام ويب 8565 إحالة يونس الإسكاف بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1375 من الترجمة 7191 ثم جسما إسلام ويب 8567 و8568 إحالتا أبي إبراهيم الترجماني وأبي الأبرد بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1377 من الترجمة 7192 ثم جسم إسلام ويب 8572 إحالة أبو أحمد الزبيري بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1378 من الترجمة 7195 ثم الترجمة 7195 أبو أحمد بلا مدخل تقريب أصلا فأزاحت الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 730 من المدخل 7926 ثم أجسام إسلام ويب 8574 و8575 و8576 و8577 و8578 إحالات أبي الأحوص الخمس بلا أرقام ترجمة فأزاحت إسلام ويب خمسة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1383 من الترجمة 7196 ثم جسما إسلام ويب 8580 و8581 إحالتا أبي إدام وأبي إدريس الخولاني بلا رقمي ترجمة فأزاحا إسلام ويب مدخلين فصارت إسلام ويب تساوي الترجمة زائد 1385 من الترجمة 7197 ثم أجسام إسلام ويب 8587 و8588 و8589 إحالات أبي الأزهر الثلاث بلا أرقام ترجمة فأزاحت إسلام ويب ثلاثة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1388 من الترجمة 7202 ثم أجسام إسلام ويب 8591 و8592 و8593 و8594 إحالات أبي أسامة الثلاث وأبي الأسباط بلا أرقام ترجمة فأزاحت إسلام ويب أربعة مداخل فصارت إسلام ويب تساوي الترجمة زائد 1392 من الترجمة 7203 ثم جسم إسلام ويب 8596 إحالة أبو إسحاق الكوفي بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1393 من الترجمة 7204 ثم أجسام إسلام ويب 8598 و8599 و8600 إحالات أبي إسحاق الحميسي والسبيعي والشيباني بلا أرقام ترجمة في آخر المجلوب فتزيد إزاحة إسلام ويب ثلاثة مداخل بعد الترجمة 7204'
HISTORY_478 = HISTORY_477_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") + "\n" + NEW_SENTENCES_478  # stored separator is a newline (drafts preserve it)
HISTORY_478_STORED = open(os.path.join(ROOT, "tmp", "478", "HISTORY_478.txt"), encoding="utf-8").read().strip()
assert HISTORY_478_STORED.count("#") == 2 and "المؤجل #270" in HISTORY_478_STORED and "المؤجل #262" in HISTORY_478_STORED and "(TK 6947)" in HISTORY_478_STORED, "STEP 0b: stored HISTORY_478 expected to carry two hashes + (TK 6947) (normalised in memory)"
assert HISTORY_478_STORED.startswith(HISTORY_477_STORED), "HISTORY_478 must start with HISTORY_477 verbatim"
assert HISTORY_478_STORED.replace("المؤجل #270", "المؤجل 270").replace("المؤجل #262", "المؤجل 262").replace("(TK 6947)", "برقم الترجمة 6947") == HISTORY_478, "HISTORY_478 file (normalised) must equal HISTORY_477 (normalised) + the new sentences"
print("HISTORY_478 stored (hashes + TK parens normalised in memory) == canonical (HISTORY_477 + the new sentences)")

# ---------------------------------------------------------------- STEP 0 (in-memory)
# Canonical fracture clauses from BREAKS_478.json, with break 525 normalised
# ب->ج in memory (see docstring; the file itself is left untouched
# because the part numbering477.py scripts assert its stale form).
_spec = importlib.util.spec_from_file_location(
    'num478D', os.path.join(ROOT, "tmp", "478", "D", "numbering478.py"))
num478D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num478D)
dist_phrase = num478D.dist_phrase
_BRX = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*?) يقع (?:قبل|بعد) .* بين المدخلين (\d+) و(\d+)( والمدخل \d+ مؤجل بينهما)?$')  # 615 tail preserved
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "478", "BREAKS_478.json"), encoding="utf-8"))
_BREAKS_477 = json.load(open(os.path.join(ROOT, "tmp", "477", "BREAKS_477.json"), encoding="utf-8"))
assert len(_BREAKS) == 184 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 639
assert "مكتوب بالراوي 7311 في الجزء ب" in _BREAKS["525"], \
    "STEP 0: BREAKS_478['525'] expected to carry the stale الجزء ب (normalised in memory)"
assert {k: v for k, v in _BREAKS.items() if int(k) <= 611} == _BREAKS_477, \
    "BREAKS_478 must extend BREAKS_477 with exactly breaks 612-639"
assert "صفحة إسلام ويب 8512" in _BREAKS["612"] and "صفحة إسلام ويب 8520" in _BREAKS["613"] and "صفحة إسلام ويب 8541" in _BREAKS["614"] and "صفحة إسلام ويب 8557" in _BREAKS["615"] and "صفحة إسلام ويب 8561" in _BREAKS["616"] and "صفحة إسلام ويب 8565" in _BREAKS["617"] and "صفحة إسلام ويب 8567" in _BREAKS["618"] and "صفحة إسلام ويب 8568" in _BREAKS["619"] and "صفحة إسلام ويب 8572" in _BREAKS["620"] and "صفحة إسلام ويب 8573" in _BREAKS["621"] and "صفحة إسلام ويب 8574" in _BREAKS["622"] and "صفحة إسلام ويب 8575" in _BREAKS["623"] and "صفحة إسلام ويب 8576" in _BREAKS["624"] and "صفحة إسلام ويب 8577" in _BREAKS["625"] and "صفحة إسلام ويب 8578" in _BREAKS["626"] and "صفحة إسلام ويب 8580" in _BREAKS["627"] and "صفحة إسلام ويب 8581" in _BREAKS["628"] and "صفحة إسلام ويب 8587" in _BREAKS["629"] and "صفحة إسلام ويب 8588" in _BREAKS["630"] and "صفحة إسلام ويب 8589" in _BREAKS["631"] and "صفحة إسلام ويب 8591" in _BREAKS["632"] and "صفحة إسلام ويب 8592" in _BREAKS["633"] and "صفحة إسلام ويب 8593" in _BREAKS["634"] and "صفحة إسلام ويب 8594" in _BREAKS["635"] and "صفحة إسلام ويب 8596" in _BREAKS["636"] and "صفحة إسلام ويب 8598" in _BREAKS["637"] and "صفحة إسلام ويب 8599" in _BREAKS["638"] and "صفحة إسلام ويب 8600" in _BREAKS["639"]
assert _BREAKS["615"].endswith("والمدخل 7915 مؤجل بينهما"), "615 tail"
_BREAKS["525"] = _BREAKS["525"].replace("في الجزء ب", "في الجزء ج")
print("STEP0: break 525 normalised in memory (BREAKS_478.json left untouched)")
# unwritten clauses survive ONLY in breaks 476, 480 and 520 (as in 477).
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    m = _BRX.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6) or ""))
assert len(FRACTURES) == 184 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 639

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

# Covered clause (4 covered) + deferred clause (271/272 remaining,
# 262 closed covered, 270 closed new; 269 active, next 273) — exact per part.
PART_CLAUSE = {
    'A': 'والمداخل الأربعة المغطاة في الدفعة 7754 يزيد بن أبي عبيد الأسلمي مغطى بالراوي 895 و7755 يزيد بن عبيدة بن أبي المهاجر السكوني مغطى بالراوي 913 و7765 يزيد بن أبي كبشة السكسكي مغطى بالراوي 635 و7770 يزيد بن محمد بن عبد الصمد الدمشقي مغطى بالراوي 1647 ولا مؤجل جديد في المدى والمؤجل 271 يحيى بن يحيى بن كثير الليثي القرطبي مدخله 7669 باق والمؤجل 272 يزيد بن أمية آخر مدخله 7689 باق وأغلق المؤجل 262 يحيى بن أبي إسحاق الهنائي مدخله 7502 مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 يحيى بن قيس الكندي مدخله 7627 جديدا بالراوي 7663 والمؤجلون الفعالون 269 والتالي 273',
    'B': 'والمداخل الأربعة المغطاة في الدفعة المدخل 7754 يزيد بن أبي عبيد الأسلمي مغطى بالراوي 895 والمدخل 7755 يزيد بن عبيدة بن أبي المهاجر السكوني مغطى بالراوي 913 والمدخل 7765 يزيد بن أبي كبشة السكسكي مغطى بالراوي 635 والمدخل 7770 يزيد بن محمد بن عبد الصمد الدمشقي مغطى بالراوي 1647 والجديد السادس عشر المدخل 7773 يزيد بن مرثد مكتوب بالراوي 7733 في الجزء د ولا مؤجل جديد في هذه الدفعة والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في الجزء ج في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعالون 269 والمؤجل التالي 273',
    'C': 'والمغطاة في مدى الدفعة أربع المدخل 7754 يزيد بن أبي عبيد الأسلمي مغطى بالراوي 895 والمدخل 7755 يزيد بن عبيدة بن أبي المهاجر السكوني مغطى بالراوي 913 والمدخل 7765 يزيد بن أبي كبشة السكسكي مغطى بالراوي 635 والمدخل 7770 يزيد بن محمد بن عبد الصمد الدمشقي مغطى بالراوي 1647 ولا مؤجل جديد بالاسم في الدفعة 478 والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باقيا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باقيا والمؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي أغلق مغطى بالراوي 7657 يحيى بن يزيد الهنائي والمؤجل 270 المدخل 7627 يحيى بن قيس الكندي أغلق جديدا بالراوي 7663 في موضعه بين المدخلين 7681 و7682 والمؤجلون الفعّالون 269 والتالي 273',
    'D': 'والمداخل المغطاة في الدفعة أربعة المدخل 7754 يزيد بن أبي عبيد الأسلمي مغطى بالراوي 895 والمدخل 7755 يزيد بن عبيدة بن أبي المهاجر السكوني مغطى بالراوي 913 والمدخل 7765 يزيد بن أبي كبشة السكسكي مغطى بالراوي 635 والمدخل 7770 يزيد بن محمد بن عبد الصمد الدمشقي مغطى بالراوي 1647 ولا مؤجل جديد بالاسم في هذا المدى إذ رؤوس التراجم متسلسلة بلا فجوة وبلا جسم بلا رقم بينها والمؤجل 271 المدخل 7669 يحيى بن يحيى بن كثير الليثي القرطبي باق مؤجلا والمؤجل 272 المدخل 7689 يزيد بن أمية آخر باق مؤجلا بالاسم بلا ترجمة مستقلة مرقمة في تهذيب الكمال وأغلق المؤجل 262 المدخل 7502 يحيى بن أبي إسحاق الهنائي مغطى بالراوي 7657 يحيى بن يزيد الهنائي وأغلق المؤجل 270 المدخل 7627 يحيى بن قيس الكندي جديدا بالراوي 7663 في الجزء ج فالمؤجلون الفعالون 269 والتالي 273',
}
TAIL_BY_N = {
    7718: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 529',
    7719: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7720: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7721: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7722: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7723: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7724: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7725: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7726: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7727: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7728: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7729: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7730: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7731: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7732: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 530',
    7733: 'والأجسام حية من مسح 477 ونص التقريب حي من الشاملة 531',
}
ORDINAL = {
    7718: 'الأول',
    7719: 'الثاني',
    7720: 'الثالث',
    7721: 'الرابع',
    7722: 'الخامس',
    7723: 'السادس',
    7724: 'السابع',
    7725: 'الثامن',
    7726: 'التاسع',
    7727: 'العاشر',
    7728: 'الحادي عشر',
    7729: 'الثاني عشر',
    7730: 'الثالث عشر',
    7731: 'الرابع عشر',
    7732: 'الخامس عشر',
    7733: 'السادس عشر',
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
    assert "269" in _seg and "273" in _seg, \
        (rec["n"], "deferred clause missing/incomplete", _seg)
print("COVERED/DEFERRED: covered clause (4 covered) + deferred clause (271/272 remaining, 262 closed covered, 270 closed new; 269 active, next 273) in all 16 notes")

# Prophet is shaykh of 7733 (mursal) alone.
for rec in records:
    _names = [x["name"] for x in rec["shuyukh"]]
    assert ("النبي محمد" in _names) == (rec["n"] in (7733,)), (rec["n"], _names)
    assert "رسول الله" not in _names, (rec["n"], _names)

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset); all TK entry-726,
# IW offsets by segment (see docstring)
MAP = {  # n: (entry, TK, IW, Shamela, TK-offset, IW-offset); all entry-726
    7718: (7756, 7030, 8375, 529, 726, 1345),
    7719: (7757, 7031, 8376, 530, 726, 1345),
    7720: (7758, 7032, 8379, 530, 726, 1347),
    7721: (7759, 7033, 8380, 530, 726, 1347),
    7722: (7760, 7034, 8381, 530, 726, 1347),
    7723: (7761, 7035, 8382, 530, 726, 1347),
    7724: (7762, 7036, 8383, 530, 726, 1347),
    7725: (7763, 7037, 8384, 530, 726, 1347),
    7726: (7764, 7038, 8385, 530, 726, 1347),
    7727: (7766, 7040, 8388, 530, 726, 1348),
    7728: (7767, 7041, 8389, 530, 726, 1348),
    7729: (7768, 7042, 8390, 530, 726, 1348),
    7730: (7769, 7043, 8392, 530, 726, 1349),
    7731: (7771, 7045, 8394, 530, 726, 1349),
    7732: (7772, 7046, 8395, 530, 726, 1349),
    7733: (7773, 7047, 8397, 531, 726, 1350),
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
    assert note[s:e].rstrip() == HISTORY_478 + " و" or note[s:e].rstrip() == HISTORY_478, (n, "draft history is not canonical HISTORY_478")
    # Rebuild the break span from BREAKS_478.json (canonical cores +
    # distances recomputed for this narrator's entry; carries STEP 0).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"SPAN {n}: break span unified to BREAKS_478.json canonical text")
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
    assert sorted(_nums) == list(range(456, 640)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 640)), (n, "breaks not sorted")
    num["note"] = note
    for tok in (str(tk), str(entry), str(iw), str(sh), str(iwoff)) + (() if off is None else (str(off),)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "equals or hash in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert NEW_SENTENCES_478 in note, (n, "no new history sentences")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 184, (n, note.count("الكسر"))
    p = part_of[n]
    cov = PART_CLAUSE[p]
    assert cov in note, (n, "covered/deferred clause missing")
    _ci = note.find(cov) + len(cov)
    _ni = note.find("هذا هو الجديد", _ci)
    assert _ni > _ci, (n, "new-number marker missing after covered clause")
    _seg = note[note.find(cov):_ni]
    assert "269" in _seg and "273" in _seg, (n, "deferred clause missing", _seg)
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
assert len(spans) == 1, f"HISTORY_478 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_478 + " و" or list(spans)[0].rstrip() == HISTORY_478, "history span is not canonical"
print("HISTORY_478 identical in all 16 (HISTORY_477 + the new sentences, hashes normalised)")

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
JARH_LITERAL = {7718, 7720, 7721, 7723, 7724, 7725, 7728, 7730}
JARH_FORMULATED = {7726, 7727, 7732, 7733}
JARH_UNKNOWN = {7719, 7722, 7729, 7731}
HADITH_TEXT = {7720, 7721}
HADITH_TOPIC = {7722, 7724, 7727, 7730}
HADITH_NONE = set(range(7718, 7734)) - HADITH_TEXT - HADITH_TOPIC
DEATH_NUMERIC = {7718}
DEATH_TEXTUAL = {7723}
DEATH_UNKNOWN = set(range(7718, 7734)) - DEATH_NUMERIC - DEATH_TEXTUAL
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
print("TALLY jarh literal/formulated/unmentioned:", _jarh["literal"], _jarh["formulated"], _jarh["unmentioned"], "(expected 8/4/4)")
print("TALLY hadith text/topic/none:", _hadith["text"], _hadith["topic"], _hadith["none"], "(expected 2/4/10)")
print("TALLY deaths numeric/textual/none:", _deaths["numeric"], _deaths["textual"], _deaths["none"], "(expected 1/1/14)")
print("TALLY relations full sh/ta:", _full_sh, _full_ta, "boxes:", _box_sh, _box_ta,
      "dropped:", _full_sh - _box_sh, _full_ta - _box_ta, "(expected full 100/101, boxes 54/58, dropped 46/43)")
print("TALLY alerts:", _alerts, "(expected 80)")
assert (_jarh["literal"], _jarh["formulated"], _jarh["unmentioned"]) == (8, 4, 4), _jarh
assert (_hadith["text"], _hadith["topic"], _hadith["none"]) == (2, 4, 10), _hadith
assert (_deaths["numeric"], _deaths["textual"], _deaths["none"]) == (1, 1, 14), _deaths
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (100, 101, 54, 58), (_full_sh, _full_ta, _box_sh, _box_ta)
assert _alerts == 80, _alerts

out = os.path.join(ROOT, "data", "batch478.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch478_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE478 OK")

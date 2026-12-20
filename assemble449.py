#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble449.py — assembles data/batch449.json + data/full_lists_archive/batch449_full.json
from the four part drafts (A: 7254-7257, B: 7258-7261, C: 7262-7265, D: 7266-7269).

Composition (tmp/449/survey449.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7155-7175 (21 named entries)
= 16 new (7254-7269) + 4 covered (7158 النعمان بن عبد السلام <-1126, batch70
record 1126 + audit70 line 64, read directly by the surveyor; 7162 النعمان بن
مقرن <-437, batch27 record 437 + audit27 lines 102-104; 7166 نعيم بن حماد
<-211, batch14 record 211 + audit14 lines 31-33; 7172 نعيم بن عبد الله المجمر
<-752, batch47 record 752 + audit47 line 25) + 1 deferred by name (7163
النعمان بن عمرو بن مقرن -> #254: no independent TK tarjama, name occurs only
as «ويقال» inside head TK 6448 / IW 7731; Taqrib itself says «فذاك آخر»).
Offsets from live heads: TK = entry-714 for entries 7155-7162, then
TK = entry-715 from entry 7164 (the 7163 shift); IW = TK+1283 throughout;
Shamela 490 (7155-7166), 491 (7167-7175). No new break in 449 (all live IW
heads 7724-7743 consecutive TK 6441-6460, no NONE/BLOCKED).
Boundary 450 settled in survey449.md: 16 entries 7176-7193 = 16 new 7270-7285
+ 2 covered (7180 <-301, 7182 <-629) + 0 deferred (coverage 7176-7177 checked
in survey450.md); no new break in IW 7744-7761.
Deferrals after 449: 252 active, next #255 (251 after 448 + #254 here).
CORRECTION carried here: survey448's boundary expectation for 449 (16 entries
7155-7170 = 16 new + 0 covered) was preliminary and WRONG — coverage449.py
(proved 4 covered + 1 deferred) was run after PROGRESS.md was written, so its
results were never adjudicated until survey449.md; the batch extends to 7175.

Numbering: HISTORY_449 = HISTORY_448 + one new sentence documenting the 7163
shift (stored file tmp/449/HISTORY_449.txt asserted equal; numbering449.py in
each part asserts the same). Break clauses rebuilt from tmp/449/BREAKS_449.json
directly (FIX 2b, 441 precedent); the file is byte-identical to BREAKS_448.json
(68 items, keys 456-523). NO target-text updates this batch: #476/#480/#520
still carry «لم يكتب بعد» (correct, carried verbatim).
dist_phrase is imported from tmp/449/D/numbering449.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 753
entries before entry 7175).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/449/boxdeath_check449.py, mains-only universe): 19 apparent
mismatches — 18 pure «ت»-prefix formatting with identical values (7262 عمار
بن ياسر 37, 7263 علي 40, 7263/7264 عمر بن الخطاب 23, 7265 عبد الله بن عمرو 65,
النعمان بن بشير 64, أبو أمامة 86, أبو هريرة 57, مكحول 112, 7267 أبو ذر 32,
7269 إسماعيل بن أبي خالد 146, حماد بن أبي سليمان 120, عكرمة 104, أبو إسحاق 129,
جرير بن عبد الحميد 188, ابن المبارك 181, يحيى بن يحيى 226, أبو الوليد 227)
and 1 textual-vs-numeric same year (7266 عمر بن عبد العزيز «ت 101 هـ» vs
governing 718 «مات في رجب سنة 101 هـ وله أربعون سنة»); 0 ambiguous; and 27
no-governing-record hits, ALL verified correct by the coordinator's direct
reads / delivered precedents: fuller-name governing records (356 عثمان بن أبي
العاص 51, 903 حاتم بن أبي صغيرة, 153 داود بن أبي هند 139, 831 سلمة بن دينار
133, 287 جرير بن عبد الله 51, 5534 عمر بن عبد الواحد 200, 1115 يحيى بن حمزة
183, 1257 شبابة بن سوار 206, 121 عبيد الله بن موسى 213, 240 أبو عوانة 176,
727 المنهال بن عمرو «بضع عشرة ومائة», 806 أبو حصين «127 وقيل 128», 981 معاوية
بن صالح 158, 3199 رجاء بن أبي سلمة 161, 649 يزيد بن عبد الله بن الشخير 111,
10 الأعمش 148, 1150/1156 الفضل بن موسى 192, 1483 محمد بن حميد بن حيان 248,
9 ابن شهاب الزهري 124, 5571 عمرو بن أوس «بعد 90», 294 بلال بن رباح 20, 461 أبو
مسعود البدري «قبل الأربعين»); vacant-number box (69 طاوس بن كيسان 106 — Taqrib
entry 3009 is a listed vacancy, audit text confirms 106); delivered-box
precedents with no governing record (1835 عبد الله بن طاووس «ت 132 هـ»; الركين
بن الربيع «ت 131 هـ» in several delivered boxes). 448/446/447 precedent, no
value difference. NOTE for the audit: part B's dropped shaykh سليمان بن موسى
(7260) is identified as الأشدق 811 «119 هـ» though delivered boxes mostly say
«ت 115 هـ» — the governing record wins per the 448/B rule; the value lives
only in the full archive (dropped name), not in a rendered box.
FIX 10 (assembler): NOT needed this batch — HISTORY_449.txt is HISTORY_448 +
the single new 7163 sentence; the assembler asserts the stored file equals
HISTORY_448 + that sentence.

Coordinator notes (for the audit, NOT assembly blockers — verify449 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
  SETTLED AT ASSEMBLY, to be confirmed at audit by reading the fields:
  bare «ذكره ابن حبان في كتاب الثقات» with no other critic is FORMULATED
  (447/448/450 precedents: 7222/7225/7230/7234, 7239/7241/7242/7246, 7275/7282/
  7284) — so part B's 7259 (counted LITERAL on a «7242 precedent» that does
  not exist: 7242 was FORMULATED in the 448 audit) and part D's 7267 (counted
  LITERAL) are both FORMULATED. Expected audit tallies (from full field reads,
  parts corrected): jarh 9 literal / 5 formulated / 2 not mentioned; hadith 6
  with text / 4 by topic / 6 without; deaths 3 numeric / 1 textual / 12 not
  mentioned.
- Numbering notes carry 68 breaks (#456-#523); history is the canonical
  HISTORY_449 in all 16. Covered clause is the survey's literal four-entry
  form; deferred clause «والمدخل 7163 النعمان بن عمرو بن مقرن مؤجل بالاسم
  254» (WITHOUT '#', 343 rule) in all 16 notes and in 7260's neighbour clause.
- 7254's `full` carries the Arabic-Indic digit «٤» (renders fine, 257
  precedent; step 7 maps it to 4). No brackets in any `full` this batch.
- 7256's shaykh سفيان الثوري carries the body remark «وهو من أقرانه» —
  stays a shaykh per the brief (448 part-A precedent); flagged for verify.
- 7257 trim judgment call (part A): the 6th talmid place falls between سمي
  مولى أبي بكر (dropped) and محمد بن عجلان (kept); the part's choice stands
  (محمد بن عجلان the more famous); chain end يحيى بن سعيد الأنصاري stays.
- 7260's peer محمد بن الوليد الزبيدي is status `aqran` in the full list, in
  the record's `aqran` field, and out of the talmid box (309 precedent).
- 7263's second with-text hadith (دخول أبي مسعود على علي) is documented in
  part-C notes only; the hadith field holds the first matn. Noted for the
  audit, no assembly change.
- 7267's rank is the Taqrib descriptive phrase verbatim («مخضرم ويقال له
  صحبة وذكره ابن حبان في ثقات التابعين» — no single rank word in the entry);
  tabaqa «غير مذكورة» (7192 precedent: no separate alert for a missing
  tabaqa). 7266's body is 218 chars, the shortest in the batch.
- 7269's box deaths follow the governing record over split delivered boxes
  (أبو إسحاق 129 over 127, عكرمة 104 over 105, مطرف 141 over 143, عثمان بن
  عبد الرحمن الطرائفي 202 over غير مذكورة, عاصم بن بهدلة 128, فضيل بن مرزوق
  «في حدود 160») — 448/B rule, documented in part-D notes.
- Adjudication items (decided at assembly, documented in the audit):
  1. Part A: 7254's unnamed «جدته» is the dropped 7th shaykh (named in
     «القائمتان»); 7255's talmid «أبو شيبة عبد الرحمن بن إسحاق» is the Kufi,
     not 4658/4659; 7257's city «المدينة»; 7256's city «صنعاء».
  2. Part B: 7259's Taqrib «المدني» governs `full` (TK head «حجازي» in a
     dedicated alert); 7260's death «ت 132 هـ» («في أول خلافة بني هاشم»);
     7261's death «ت 148 هـ»; طارق بن عبد الرحمن and أبو الحسن علي بن محمد
     المدائني stay «غير مذكورة» (no guess between two records / no record).
  3. Part C: 7262's «يقال» variants and the two bracketed referrals point
     to 7262 himself; 7263's talmid «يحيى بن هانئ» with hamza (body isnad
     form); 7264's hadith by topic (مالك route without نعيم in a separate
     alert); 7265's shaykh «بلال مؤذن النبي» (4464 box precedent).
  4. Part D: 7266 distinguished from 7172 المجمر (752) in a separate alert;
     7267's talamid taken from the «روى حديثه» paragraph (سعيد الجريري is
     indirect, not a talmid — 7218 precedent); 7268's death textual («مات
     في أول خلافة علي»); 7269's kunya «أبو عمر» (Taqrib) vs «أبو عمرو»
     (body head) in a dedicated alert.
  5. Tail form: the survey-literal tail («والأجسام حية من مسح 449 ونص
     التقريب حي من الشاملة 490 و491») in all 16 notes.
"""


import copy
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = ["A", "B", "C", "D"]

def load(p):
    with open(os.path.join(ROOT, "tmp", "449", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "449", p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
    # FIX 9 — none this batch: all four parts wrote full_lists.json as DICTS
    # (verified by the coordinator before assembly — batch 445 FIX 9). A bare
    # string item here is a hard failure, not something to normalize.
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
assert [r["n"] for r in records] == list(range(7254, 7270)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7254, 7270)}, set(full_lists)

# Canonical HISTORY_449 = HISTORY_447 verbatim (no new break, no new
# sentence). Reconstructed as HISTORY_445 + corrected 7675 sentence (1281) +
# the 7688 sentence + the 7694 sentence — identical to HISTORY_447 by
# construction; the stored file (a copy of HISTORY_447) is asserted equal.
HISTORY_445 = open(os.path.join(ROOT, "tmp", "445", "HISTORY_445.txt"), encoding="utf-8").read().strip()
HISTORY_448_STORED = open(os.path.join(ROOT, "tmp", "448", "HISTORY_448.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7087 = ("ثم المدخل 7087 نافع مولى عامر بن سعد بلا ترجمة مرقمة في تهذيب الكمال "
                     "فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 714 من المدخل 7088")
NEW_SENTENCE_7654 = ("ثم جسم إسلام ويب 7654 إحالة نافع ويقال رافع أبو غالب بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6375")
NEW_SENTENCE_7675 = ("ثم جسم إسلام ويب 7675 إحالة نصر بن حزن ويقال عبدة بن حزن بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1281 من الترجمة 6395")
NEW_SENTENCE_7688 = ("ثم جسم إسلام ويب 7688 وهم نصر بن علي الكوفي بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1282 من الترجمة 6407")
NEW_SENTENCE_7694 = ("ثم جسم إسلام ويب 7694 إحالة نصر المجدر هو ابن زيد بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1283 من الترجمة 6412")
NEW_SENTENCE_7675_STORED_WRONG = ("ثم جسم إسلام ويب 7675 إحالة نصر بن حزن ويقال عبدة بن حزن بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6395")
HISTORY_448 = HISTORY_445 + " " + NEW_SENTENCE_7675 + " " + NEW_SENTENCE_7688 + " " + NEW_SENTENCE_7694
assert HISTORY_448_STORED == HISTORY_448, "HISTORY_448 file must equal HISTORY_445 + corrected 7675 + 7688 + 7694 sentences"
assert NEW_SENTENCE_7675_STORED_WRONG not in HISTORY_448_STORED, "uncorrected 1280 sentence in HISTORY_448 file"
print("HISTORY_448 stored == canonical (HISTORY_445 + corrected 7675 + 7688 + 7694)")
NEW_SENTENCE_7163 = ("ثم في الدفعة 449 المدخل 7163 النعمان بن عمرو بن مقرن بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 715 من المدخل 7164")
HISTORY_449 = HISTORY_448 + " " + NEW_SENTENCE_7163
HISTORY_449_STORED = open(os.path.join(ROOT, "tmp", "449", "HISTORY_449.txt"), encoding="utf-8").read().strip()
assert HISTORY_449_STORED == HISTORY_449, "HISTORY_449 file must equal HISTORY_448 + the 7163 sentence"
print("HISTORY_449 stored == canonical (HISTORY_448 + the 7163 sentence)")

# FIX 2b — canonical fracture clauses from BREAKS_449.json directly
# (no target-text updates this batch: #522 target is new in 447
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num449D', os.path.join(ROOT, "tmp", "449", "D", "numbering449.py"))
num449D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num449D)
dist_phrase = num449D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "449", "BREAKS_449.json"), encoding="utf-8"))
assert len(_BREAKS) == 68 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 523
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #522's target
# is new in this batch (7223) and #523's target is covered <-7219, so
# neither carries «لم يكتب بعد».
_unwritten = [k for k, v in _BREAKS.items() if 'لم يكتب بعد' in v]
assert _unwritten == ['476', '480', '520'], ('unexpected unwritten clauses:', _unwritten)
_CLAUSE_RE_520 = re.compile(
    r'^والكسر 520 صفحة إسلام ويب 7654 (.*) يقع بعد مئة وسبعة مداخل '
    r'بين المدخلين 7088 و7089$')
FRACTURES = []
for key in sorted(_BREAKS, key=int):
    num = int(key)
    if num == 520:
        m = _CLAUSE_RE_520.match(_BREAKS[key])
        assert m, 'unparsable fracture 520'
        FRACTURES.append((520, 7654, m.group(1), 7088, 7089))
        continue
    m = _CLAUSE_RE.match(_BREAKS[key])
    assert m, 'unparsable fracture %s' % key
    assert int(m.group(1)) == num
    FRACTURES.append((num, int(m.group(2)), m.group(3), int(m.group(4)), int(m.group(5))))
assert len(FRACTURES) == 68 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 523

def fracture_span(entry):
    parts = []
    for num, iw, text, ba, bb in FRACTURES:
        if entry <= ba:
            ph = dist_phrase('بعد', ba - entry)
        else:
            ph = dist_phrase('قبل', entry - bb)
        parts.append('والكسر %d صفحة إسلام ويب %d %s %s بين المدخلين %d و%d'
                     % (num, iw, text, ph, ba, bb))
    return ' '.join(parts)

# FIX 4 — NONE this batch (see header docstring: 19 mismatches all pure
# «ت»-prefix formatting; 0 ambiguous; 36 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 19 mismatches all formatting (18 ت-prefix + 1 textual 101); 0 ambiguous; 27 no-record hits all verified)")

# FIX 5 — none this batch: no record has 7 alerts (max 6; the per-record
# loop below asserts <= 6 and that a 6th alert is the generic
# «وفيات الصناديق»). No merge is performed.

# FIX 6 — reorder boxes to al-Mizzi (full-list) order where a part
# ordered them by fame; patch the kept-names enumerations in the
# «القائمتان» note to match (dropped enumerations already in order).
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
            print(f"FIX6 {n} {kind}: box reordered to al-Mizzi order")
            q = [a for a in rec["alerts"] if a["name"] == "القائمتان"]
            assert q, (n, "no القائمتان alert for FIX6")
            qnote = q[0]["note"]
            old_join, new_join = " و".join(old_names), " و".join(new_names)
            assert qnote.count(old_join) == 1, (n, kind, "kept enumeration not found once")
            q[0]["note"] = qnote.replace(old_join, new_join)
            print(f"FIX6 {n} {kind}: القائمتان kept-names enumeration reordered to match")

# FIX 7 — the numbering-note tail must carry NO slash; '/' is in the
# visible-field scan's BAD set (443 FIX 7 precedent). All 16 notes already
# use the no-slash tail («الشاملة 486 و487»); the deslash pass is a guard.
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
        print(f"FIX7 {rec['n']}: numbering-note tail deslashed")

# FIX 8 — the covered clause is already unified on the survey's literal
# four-entry form in all 16 notes; assert all four citations in every
# note. The deferred clause (7163 -> #254) is present — asserted
# present in the per-record loop below.
for rec in records:
    _num = rec["alerts"][0]
    for _cn in (1126, 437, 211, 752):
        assert f"مغطى بالراوي {_cn}" in _num["note"], (rec["n"], "covered citation missing", _cn)
print("FIX8: covered clause (7158 <- 1126, 7162 <- 437, 7166 <- 211, 7172 <- 752) present in all 16 notes")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7254: (7155, 6441, 7724, 490, 714, 1283), 7255: (7156, 6442, 7725, 490, 714, 1283),
    7256: (7157, 6443, 7726, 490, 714, 1283), 7257: (7159, 6445, 7728, 490, 714, 1283),
    7258: (7160, 6446, 7729, 490, 714, 1283), 7259: (7161, 6447, 7730, 490, 714, 1283),
    7260: (7164, 6449, 7732, 490, 715, 1283), 7261: (7165, 6450, 7733, 490, 715, 1283),
    7262: (7167, 6452, 7735, 491, 715, 1283), 7263: (7168, 6453, 7736, 491, 715, 1283),
    7264: (7169, 6454, 7737, 491, 715, 1283), 7265: (7170, 6455, 7738, 491, 715, 1283),
    7266: (7171, 6456, 7739, 491, 715, 1283), 7267: (7173, 6458, 7741, 491, 715, 1283),
    7268: (7174, 6459, 7742, 491, 715, 1283), 7269: (7175, 6460, 7743, 491, 715, 1283),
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
    # FIX 12 — none this batch: every narrator has shuyukh (all hi=1,
    # chain centre is the narrator); no no-shaykh 2-node chain.
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_449.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_449 + " و" or note[s:e].rstrip() == HISTORY_449, (n, "draft history is not canonical HISTORY_449")
    # FIX 2b — rebuild the break span from BREAKS_449.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_449.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 524)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 524)), (n, "breaks not sorted after FIX 2c")
    num["note"] = note
    # numbering alert: first, contains all five numbers + تساوي, no '=' or '#'
    for tok in (str(tk), str(entry), str(iw), str(sh), str(off)):
        assert tok in note, (n, "numbering alert missing", tok)
    assert "يساوي" in note or "تساوي" in note, (n, "no يساوي/تساوي")
    assert "=" not in note and "#" not in note, (n, "= or # in numbering note")
    assert "وكان في أول الدفعة 417" in note, (n, "no offset history")
    assert "ثم جسم إسلام ويب 7624 وهم ميمون أبو سهل صاحب السقط بلا رقم ترجمة فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1277 من الترجمة 6348" in note, (n, "no #517 history sentence")
    assert NEW_SENTENCE_7087 in note, (n, "no 7087 history sentence")
    assert NEW_SENTENCE_7654 in note, (n, "no #520 history sentence")
    assert NEW_SENTENCE_7675 in note, (n, "no #521 history sentence (corrected 1281)")
    assert NEW_SENTENCE_7688 in note, (n, "no #522 history sentence")
    assert NEW_SENTENCE_7694 in note, (n, "no #523 history sentence")
    assert NEW_SENTENCE_7163 in note, (n, "no 7163 history sentence")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 68, (n, note.count("الكسر"))
    # covered citations: the four covered entries named for every narrator
    # (survey449 literal clause); deferred clause (7163 -> #254) present.
    for _ce, _cn in ((7158, 1126), (7162, 437), (7166, 211), (7172, 752)):
        assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
    assert "والمدخل 7163 النعمان بن عمرو بن مقرن مؤجل بالاسم 254" in note, (n, "deferred clause missing")
    # chain head in shuyukh; chain next in talamid; chain ends in boxes.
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
            assert "=" not in v and "#" not in v and "/" not in v, (n, a["name"], field)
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

# HISTORY_449 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_449 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_449 + " و" or list(spans)[0].rstrip() == HISTORY_449, "history span is not canonical"
print("HISTORY_449 identical in all 16 (HISTORY_448 + the 7163 sentence)")

out = os.path.join(ROOT, "data", "batch449.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch449_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE449 OK")

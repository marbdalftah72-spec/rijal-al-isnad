#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble448.py — assembles data/batch448.json + data/full_lists_archive/batch448_full.json
from the four part drafts (A: 7238-7241, B: 7242-7245, C: 7246-7249, D: 7250-7253).

Composition (tmp/448/survey448.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7133-7154 (22 named entries)
= 16 new (7238-7253) + 6 covered (7135 النضر بن شميل <-1196, batch74 record
1196 + audit74 line 101, read directly by the surveyor; 7143 النضر بن عبد
الجبار <-1362, batch85 record 1362 + audit85 lines 84/88; 7145 النضر بن عربي
<-1050, batch65 record 1050 + audit65 line 74; 7151 نضلة بن عبيد أبو برزة
الأسلمي <-303, batch19 record 303 + audit19 lines 83/85; 7152 النعمان بن بشير
<-299, batch19 record 299 + audit19 line 63; 7153 النعمان بن ثابت أبو حنيفة
<-44, batch3 record 44 + audit3 line 48) + 0 deferred by name + 0 new breaks
(all live IW heads 7702-7723 consecutive TK 6419-6440, no NONE/BLOCKED).
Offsets from live heads: TK = entry-714 throughout; IW = TK+1283 throughout;
Shamela 487 (7133-7134), 488 (7135-7150), 489 (7151-7153), 490 (7154).
Boundary 449 settled in survey448.md: 16 entries 7155-7170 = 16 new 7254-7269
+ 0 covered + 0 deferred (coverage 7155-7157 checked here: 7155 0 hits, 7156
hits are different men, 7157 0 hits); no new break in IW 7724-7726.
Deferrals after 448: 251 active, next #254 (251 after 447 + 0 in 448).
CORRECTION carried here: survey447's boundary expectation for 448 (16 entries
7133-7148 = 16 new + 0 covered) was preliminary and WRONG — coverage448.py
(proved 6 covered) was run after PROGRESS.md was written, so its results were
never adjudicated until survey448.md.

Numbering: HISTORY_448 = HISTORY_448 verbatim (stored file tmp/448/HISTORY_448.txt
is a copy of tmp/448/HISTORY_448.txt; no new break in 448, so no new sentence)
— the assembler asserts the stored file equals the HISTORY_448 file.
Break clauses rebuilt from tmp/448/BREAKS_448.json directly (FIX 2b, 441
precedent); the file is a copy of BREAKS_448.json (68 items, keys 456-523).
NO target-text updates this batch: #522's target is new in 447 (7223);
#523's target is covered <-7219; #476/#480/#520 still carry «لم يكتب بعد»
(correct, carried verbatim).
dist_phrase is imported from tmp/448/D/numbering448.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 719
entries before entry 7154).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/448/boxdeath_check448.py, mains-only universe): 10 apparent
mismatches — ALL pure «ت»-prefix formatting with identical values (7246
محمد بن عبد الله الأنصاري «ت 215 هـ» vs governing 200 «215 هـ»; 7247 عكرمة
مولى ابن عباس «ت 104 هـ» vs 68 «104 هـ»; 7247 إسرائيل بن يونس «ت 160 هـ»
vs 160 «160 هـ»; 7247 وكيع بن الجراح «ت 197 هـ» vs 52 «197 هـ»; 7249 سعيد
بن أبي عروبة «ت 156 هـ» vs 115 «156 هـ»; 7249 عبد الله بن عون «ت 151 هـ»
vs 116 «151 هـ»; 7249 يحيى بن سعيد الأنصاري «ت 143 هـ» vs 149 «143 هـ»;
7249 أحمد بن حنبل «ت 241 هـ» vs 13 «241 هـ»; 7249 قتيبة بن سعيد «ت 240 هـ»
vs 59 «240 هـ»; 7249 نصر بن علي الجهضمي «ت 250 هـ» vs 181 «250 هـ» — the
grandson الصغير, distinct from 7240's talmid 1528 الكبير «قبل 150 هـ»)
— 440/446/447 precedent, no value difference; 0 ambiguous; and 33
no-governing-record hits, ALL verified correct by the coordinator's direct
reads in the main batch files (fuller-name governing records: 44 أبو حنيفة
النعمان 150 هـ; 6836 مسلم بن جندب «مات سنة 106 هـ»; 28 أبو سلمة بن عبد
الرحمن 94 هـ; 1005 القاسم بن الفضل 167 هـ; 1528 نصر بن علي بن صهبان
الجهضمي الكبير «قبل 150 هـ»; 6481 محمد بن علي بن الحسن بن شقيق المروزي
250 هـ; 788 أبو بكر بن محمد بن عمرو بن حزم 120 هـ; 118 زائدة بن قدامة
الثقفي 160 هـ; 3086 داود بن شبيب الباهلي «221 أو 222 هـ»; 1239 الضحاك بن
مخلد 212 هـ; 1281 عبد الله بن يزيد 213 هـ; 1359 عبد الحميد بن عبد الرحمن
الحماني 202 هـ; 1159 عبد الرحمن بن محمد بن زياد المحاربي 195 هـ; 153 داود
بن أبي هند القشيري 139 هـ; 1527 أحمد بن إبراهيم بن كثير الدورقي 246 هـ;
127 عمرو بن علي الفلاس 249 هـ; 103 أبو موسى 252 هـ; 980 عكرمة بن عمار
159 هـ; 4341 عبد الله بن عبد الله بن أويس أبو أويس المدني 167 هـ; 1605
أحمد بن يوسف بن خالد «المعروف بحمدان السلمي» 264 هـ; 10 الأعمش 148 هـ;
887 سليمان بن أبي سليمان الشيباني «في حدود الأربعين ومائة»; 1311 علي بن
الحسن بن شقيق 215 هـ; 1470 سهل بن عثمان بن فارس الكندي 235 هـ; 101 أبو
كريب 248 هـ; 9 ابن شهاب الزهري 124 هـ; 3356 زيد بن حبان الرقي «مات سنة
158 هـ» — name + الرقي + tabaqa, part-D reservation noted; 1533 محمد بن
يزيد بن محمد بن كثير الرفاعي «أبو هشام» 248 هـ; 3734 سليمان بن معبد بن
كوسجان المروزي السنجي «أبو داود» «سنة 257 هـ»; and agreeing delivered-box
majorities with no governing record: أبو سعيد عبد الله بن سعيد الأشج
«ت 257 هـ» 16×, عبد الله بن عمر بن أبان الجعفي «ت 239 هـ» 3×). No box-death
edits.
FIX 5 (assembler): none — no record has 7 alerts (max 6; the loop asserts
the 6th is the generic «وفيات الصناديق»); no merge is performed.
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).
FIX 7 (assembler): the numbering-note tail must carry NO slash — '/' is in
the visible-field scan's BAD set (443 FIX 7 precedent). The deslash pass is
retained as a guard and the per-record loop asserts no '/' remains in any
alert.
FIX 8 (assembler): the covered clause is UNIFIED already — all 16 notes
carry the survey's literal six-entry clause («والمداخل المغطاة في الدفعة
7135 النضر بن شميل مغطى بالراوي 1196 و7143 النضر بن عبد الجبار مغطى
بالراوي 1362 و7145 النضر بن عربي مغطى بالراوي 1050 و7151 نضلة بن عبيد
مغطى بالراوي 303 و7152 النعمان بن بشير مغطى بالراوي 299 و7153 النعمان بن
ثابت مغطى بالراوي 44»); the loop asserts all six citations in every note.
There is NO deferred clause in this batch (0 deferred) — the loop asserts
no «والمؤجل بالاسم في هذه الدفعة» appears.
FIX 9 (assembler): none — all four parts wrote full_lists.json as DICTS
(verified by the coordinator before assembly); the loader asserts no bare
string items.
FIX 10 (assembler): NOT needed this batch — HISTORY_448.txt is a verbatim
copy of HISTORY_448 (no new break, no new sentence); the assembler asserts
the stored file equals the HISTORY_448 file.
FIX 11 (assembler): none — the coordinator's pre-assembly neighbour check
found all 16 neighbour clauses correct (immediate Taqrib entries, covered
entries named where immediate: 7239 بعده 7135, 7240 قبله 7135, 7246 بعده
7143, 7247 قبله 7143 وبعده 7145, 7248 قبله 7145, 7252 بعده 7151, 7253 قبله
7153 وبعده 7155 — 445 convention).
FIX 12 (assembler): none — every narrator in this batch has shuyukh
(all hi=1, chain centre is the narrator); no no-shaykh 2-node chain.

Coordinator notes (for the audit, NOT assembly blockers — verify448 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
  OPEN: parts A/C count bare «ذكره ابن حبان في كتاب الثقات» as FORMULATED
  (7239, 7241, 7246) while part B counts the identical phrase at 7242 as
  LITERAL (437 precedent, citing 2180/2300/2706/2710) — settle uniformly at
  audit by reading the fields and the cited precedents.
- Numbering notes carry 68 breaks (#456-#523); history is the canonical
  HISTORY_448 in all 16.
- 7252's full carries Taqrib-verbatim brackets («الذهلي [الفزاري]») — add
  BRACKET_OK = {(7252, 'full')} to verify448.py (447 precedent 7225);
  7253's full ends with the Arabic-Indic digit «٤» (renders fine, 257
  precedent; step 7 maps it to 4).
- 7246 has NO «روى له» line, head symbol or Taqrib symbol — its hadith
  formula is the no-symbol variant (2 precedents in the data, part-C note).
- 7248's symbol is «بخ» alone (in scope, 2026-11-24 decision).
- Adjudication items (decided at assembly, documented in the audit):
  1. Part A: 7240's talmid «نصر بن علي الجهضمي الكبير» is 1528
     («قبل 150 هـ») not 181 (the grandson الصغير, ت 250 هـ); 7238's city
     «بلخ» (نزيل بلخ, precedent 1196 «نزيل مرو» -> «مرو»); 7239's city
     «الحجاز» (precedents 1703/1753/1837); 7241's father عبد الله بن مطر
     vs record 4516 (السعدي أبو ريحانة) is NOT certain — different nisba
     — but the death is «غير مذكورة» either way, so no box value is at
     risk (part-A reservation).
  2. Part B: 7242's «كان في حدود المائتين» is an era, not a death year
     (precedent 1789), with a custom death alert; 7244's jarh «غير مذكور»
     — Abu Nuaym's «ولم يحدث عنه غيره» judges his narrators, not his
     rank, carried verbatim in a dedicated alert; 7245's chain ends أبو
     عاصم الضحاك بن مخلد / عبد الرحمن بن أبي حاتم الرازي stay in boxes.
  3. Part C: 7246 numbered not covered (independent TK tarjama TK 6428;
     «يحتمل أن يكون هو الذي قبله» in its own alert); 7248 «بخ» in scope;
     عمر بن حفص (7249, dropped) left «غير مذكورة» — four governing records
     share the bare name (5481/5482/5483/5484) with no nisba to choose;
     عبد الرحمن بن مالك بن مغول left «غير مذكورة» (983 مالك بن مغول is his
     father, not him).
  4. Part D: 7250 vs 7251 distinguished in separate alerts each; 7251's
     «المروزي» = TK «القرشي العامري مولاهم», kunya أبو عبد الله (وقيل أبو
     محمد) — no invented lineage; 7252's «الذهلي [الفزاري]» = TK «الباهلي،
     ويقال: العنزي، ويقال: الغنوي، ويقال: الفزاري» — all four wordings
     carried, no preference; 7253's brotherhood dispute (al-Bukhari et al.
     affirm / Ahmad et al. deny / Abu Hatim: لم يصح عندي) documented
     without decision; شجاع بن الوليد البخاري (أبو الليث, 3835, غير مذكورة)
     ≠ شجاع بن الوليد أبو بدر (1200, ت 204 هـ) — the single delivered box
     «أبو الليث ... ت 204 هـ» conflates them and is rejected; the three
     bracketed referrals after 7150 are notes only (النضر القيسي = 7241;
     النضر غير المنسوب = 7145 <-1050; نضرة/نضلة ابن أكثم has no prior
     record — no number, no break).
  5. Tail form: the survey-literal tail («والأجسام حية من مسوح 446 و447
     و448 ونص التقريب حي من الشاملة 487 و488 و489 و490») in all 16 notes.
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
    with open(os.path.join(ROOT, "tmp", "448", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "448", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7238, 7254)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7238, 7254)}, set(full_lists)

# Canonical HISTORY_448 = HISTORY_447 verbatim (no new break, no new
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
print("HISTORY_448 stored == canonical (HISTORY_447 verbatim: HISTORY_445 + corrected 7675 + 7688 + 7694)")

# FIX 2b — canonical fracture clauses from BREAKS_448.json directly
# (no target-text updates this batch: #522 target is new in 447
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num448D', os.path.join(ROOT, "tmp", "448", "D", "numbering448.py"))
num448D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num448D)
dist_phrase = num448D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "448", "BREAKS_448.json"), encoding="utf-8"))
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
print("FIX4: none (box-death scan: 10 mismatches all formatting; 0 ambiguous; 33 no-record hits all verified by direct reads)")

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
# three-entry form in all 16 notes; assert all three citations in every
# note. There is NO deferred clause in this batch (0 deferred) — asserted
# absent in the per-record loop below.
for rec in records:
    _num = rec["alerts"][0]
    for _cn in (1196, 1362, 1050, 303, 299, 44):
        assert f"مغطى بالراوي {_cn}" in _num["note"], (rec["n"], "covered citation missing", _cn)
print("FIX8: covered clause (7135 <- 1196, 7143 <- 1362, 7145 <- 1050, 7151 <- 303, 7152 <- 299, 7153 <- 44) present in all 16 notes")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7238: (7133, 6419, 7702, 487, 714, 1283), 7239: (7134, 6420, 7703, 487, 714, 1283),
    7240: (7136, 6422, 7705, 488, 714, 1283), 7241: (7137, 6423, 7706, 488, 714, 1283),
    7242: (7138, 6424, 7707, 488, 714, 1283), 7243: (7139, 6425, 7708, 488, 714, 1283),
    7244: (7140, 6426, 7709, 488, 714, 1283), 7245: (7141, 6427, 7710, 488, 714, 1283),
    7246: (7142, 6428, 7711, 488, 714, 1283), 7247: (7144, 6430, 7713, 488, 714, 1283),
    7248: (7146, 6432, 7715, 488, 714, 1283), 7249: (7147, 6433, 7716, 488, 714, 1283),
    7250: (7148, 6434, 7717, 488, 714, 1283), 7251: (7149, 6435, 7718, 488, 714, 1283),
    7252: (7150, 6436, 7719, 488, 714, 1283), 7253: (7154, 6440, 7723, 490, 714, 1283),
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
    # History: the draft history span must be the canonical HISTORY_448.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_448 + " و" or note[s:e].rstrip() == HISTORY_448, (n, "draft history is not canonical HISTORY_448")
    # FIX 2b — rebuild the break span from BREAKS_448.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_448.json canonical text")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 68, (n, note.count("الكسر"))
    # covered citations: the three covered entries named for every narrator
    # (survey448 literal clause); NO deferred clause in this batch (0 deferred).
    for _ce, _cn in ((7135, 1196), (7143, 1362), (7145, 1050), (7151, 303), (7152, 299), (7153, 44)):
        assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
    assert "والمؤجل بالاسم في هذه الدفعة" not in note, (n, "deferred clause present but 0 deferred")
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

# HISTORY_448 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_448 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_448 + " و" or list(spans)[0].rstrip() == HISTORY_448, "history span is not canonical"
print("HISTORY_448 identical in all 16 (HISTORY_445 + corrected 7675 + 7688 + 7694)")

out = os.path.join(ROOT, "data", "batch448.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch448_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE448 OK")

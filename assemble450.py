#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble450.py — assembles data/batch450.json + data/full_lists_archive/batch450_full.json
from the four part drafts (A: 7270-7273, B: 7274-7277, C: 7278-7281, D: 7282-7285).

Composition (tmp/450/survey450.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7176-7193 (18 named entries)
= 16 new (7270-7285) + 2 covered (7180 نفيع بن الحارث بن كلدة أبو بكرة
<-301, batch19 record 301 + audit19 line 75, read directly by the surveyor;
7182 نفيع أبو رافع الصائغ <-629, batch39 record 629 + audit39 line 94) +
0 deferred by name.
Offsets from live heads: TK = entry-715 throughout; IW = TK+1283 throughout;
Shamela 491 (7176-7183), 492 (7184-7193). No new break in 450 (all live IW
heads 7744-7761 consecutive TK 6461-6478, no NONE/BLOCKED).
Boundary 451 settled in survey450.md: 16 entries 7194-7209 = 16 new 7286-7301
+ 0 covered + 0 deferred.
Deferrals after 450: 252 active, next #255 (252 after 449, no change).
CORRECTION carried here: survey449's boundary expectation for 450 (16 entries
7176-7191 = 16 new + 0 covered) was preliminary and WRONG — coverage450.py
(proved 2 covered) was run after PROGRESS.md was written, so its results were
never adjudicated until survey450.md; the batch extends to 7193.

Numbering: HISTORY_450 = HISTORY_449 verbatim (no new break, no new sentence;
stored file tmp/450/HISTORY_450.txt asserted byte-identical to
tmp/449/HISTORY_449.txt). Break clauses rebuilt from tmp/450/BREAKS_450.json
directly (FIX 2b, 441 precedent); the file is byte-identical to BREAKS_449.json
(68 items, keys 456-523). NO target-text updates this batch: #476/#480/#520
still carry «لم يكتب بعد» (correct, carried verbatim).
dist_phrase is imported from tmp/450/D/numbering450.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 753
entries before entry 7193).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/450/boxdeath_check450.py, mains-only universe): 9 apparent
mismatches — ALL pure «ت»-prefix formatting with identical values (7272 ربعي
بن حراش 100 vs governing 613 «مات سنة 100 هـ وقيل 101 وقيل 104»; 7281 عاصم بن
عمر بن قتادة «بعد 120 هـ» vs governing 251 «بعد 120 هـ»; 7282 حذيفة بن اليمان
36 vs governing 267 «36 هـ»; معاذ بن جبل 18 vs 271 «18 هـ»; أبو الدرداء 32 vs
270 «32 هـ»; أبو موسى الأشعري 50 vs 21 «50 هـ»; محمد بن الوليد الزبيدي 149 vs
governing 909 «ست أو سبع أو تسع وأربعين ومائة» — 149 is one of the three
stated years, documented judgment in part-D notes; يحيى بن الحارث الذماري 145
vs governing 886 «خمس وأربعين ومائة»; 7284 بقية بن الوليد 197 vs governing
141 «197 هـ»); 0 ambiguous; and 12 no-governing-record hits, ALL verified
correct by the coordinator's direct reads of the governing records in their
main batch files: fuller-name records (587 عائذ الله بن عبد الله أبو إدريس
الخولاني «مات سنة 80 هـ»; 155 سليمان بن طرخان التيمي 143; 882 سعد بن طارق
«في حدود الأربعين ومائة»; 3 عبد الله بن عمر 73; 138 شريك بن عبد الله النخعي
177 — not 876 ابن أبي نمر «ت حدود 140 هـ»; 589 هجيمة بنت حيي أم الدرداء
الصغرى «ماتت سنة 81 هـ»; 9 ابن شهاب الزهري 124; 48 عبد الرحمن الأوزاعي 157)
and laqab-only records (10 الأعمش 148; 75 أبو إسحاق السبيعي 129; 683 أبو حازم
الأشجعي «مات قريبا من سنة 100 هـ» — the box's fuller «سلمان أبو حازم
الأشجعي» is the same man). 449 precedent, no value difference.

FIX 12 (assembler): TWO data corrections, both decided by the coordinator
before assembly and verified by direct reads:
  (a) 7277's shaykh is «أبو سعيد» BY KUNYA ALONE, not al-Khudri. Delivered
      record 4995 (عبد الملك الزبيري, batch307, read directly by the
      coordinator) already adjudicated this exact man: its talmid is
      «أبو سعيد» by kunya alone («لم يسم المزي أبا سعيد الراوي عنه بأكثر من
      كنيته فأثبت بها وحدها بلا نسبة ولا وفاة»), its alert «تلميذه من إسناد
      حديثه» documents the link «عن نقيب بن حاجب عن أبي سعيد عنه على سابقة
      4922», and the same isnad (نقيب ← أبو سعيد ← عبد الملك الزبيري ← طلحة،
      حديث السفرجلة) is 7277's only hadith. Part B's «أبو سعيد الخدري»
      («المشهور في الإسناد») is WRONG. FIX: box + full list + chain + the
      «القائمتان» note rename «أبو سعيد الخدري» → «أبو سعيد», death «74 هـ»
      → «غير مذكورة» (4995: «لم تذكر وفاة أبي سعيد»), and a new alert
      «شيخه أبو سعيد بكنيته وحدها» citing 4995 is inserted before the generic
      last alert (7277 then has 6 alerts, the 6th generic — 381 convention).
  (b) 7278's chain is built [النبي محمد، النمر بن تولب، يزيد بن عبد الله بن
      الشخير] with hi=1 and the Prophet added as a thabit shaykh («ت 11 هـ»)
      to the box and the full list; the «القائمتان» note is rewritten from
      «بلا شيخ» to «1 من الشيوخ». He is a Companion who narrated from the
      Prophet (part C wrote a 2-node chain hi=0 with no shaykh); per the
      delivered precedent (1876 records start the chain at «النبي محمد», and
      part D's 7285 does this in this very batch with the Prophet thabit),
      the chain/shuyukh include النبي محمد. Status thabit like 7276/7285
      (7270's Prophet is mukhtalaf — his companionship is disputed).
FIX 10 (assembler): NOT needed this batch — HISTORY_450.txt is HISTORY_449
verbatim; the assembler asserts the stored file equals HISTORY_449.

Coordinator notes (for the audit, NOT assembly blockers — verify450 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
  SETTLED AT ASSEMBLY, to be confirmed at audit by reading the fields:
  bare «ذكره ابن حبان في كتاب الثقات» with no other critic is FORMULATED
  (447/448/449 precedents) — so part B's 7275 and part D's 7282/7284 (counted
  LITERAL) are FORMULATED. 7283 stays LITERAL (Abu Hatim «لا أعرفه» — 437
  precedent). Expected audit tallies (from full field reads, parts corrected):
  jarh 3 literal / 6 formulated / 7 not mentioned; hadith 3 with text / 3 by
  topic / 10 without; deaths 2 numeric / 0 textual / 14 not mentioned.
- Numbering notes carry 68 breaks (#456-#523); history is the canonical
  HISTORY_450 in all 16. Covered clause is the survey's literal two-entry
  form; NO deferred clause this batch (0 deferred by name).
- 7276's tabaqa «الطبقة الأولى ـ الصحابة» STANDS — 268 delivered Companion
  records carry this exact value (vs 520 «الأولى»); it is a delivered
  convention, not an error. 7272's death «110 هـ» (bare numeric) STANDS —
  delivered precedent 447's «245 هـ».
- 7272's talamid count 13 (not the survey's 14) and 7274's shuyukh count 14
  (not the survey's 15) are VERIFIED by the coordinator against the live
  bodies (bodies_7744_7761.json): IW 7746's «روى عنه» list is exactly 13
  names ending at «ابن عمه أبو مالك الأشجعي»; IW 7749's «روى عن» list is
  exactly 14 names (the survey's 15th was the split salutation after
  «أبو الحمراء»). The parts' counts stand; the survey's counts were wrong.
- 7274's 14th shaykh is «أبو سعيد الخدري» in the live body — a DIFFERENT
  أبو سعيد from 7277's bare «أبو سعيد» (who narrates from عبد الملك الزبيري);
  no confusion: 7274 keeps «أبو سعيد الخدري», 7277 is bare «أبو سعيد».
- 7270's Prophet box is mukhtalaf (disputed companionship — «مختلف في
  صحبته»); 7276/7278/7285's Prophet is thabit.
- Adjudication items (decided at assembly, documented in the audit):
  1. Part A: 7271's body fragment «وروي عن مكحول عن نعيم بن همار عن بلال»
     — no matn, hadith stays «بلا نص»; fragment in notes.md only. 7272's
     «ابن سمرة بن جندب» is an unnamed shaykh, not guessed as سليمان بن سمرة
     (3700); dropped by trim.
  2. Part B: 7274's distinction alert (نفيع الأعمى المتروك ≠ 7180 الصحابي
     أبي بكرة، same name, two men); 7275's «ولعله نافع المتقدم» carried
     verbatim, not merged (independent numbered TK tarjama TK 6468).
  3. Part C: 7281's «وله صحبة» refers to the father (part-C flag, confirmed
     in the body: «روى عن أبيه وله صحبة»); أبو نملة as shaykh by kunya alone,
     no governing record; دهثم بن قران / رباح بن الوليد / مروان بن أبي سعيد
     «غير مذكورة» — no governing record; عاصم بن عمر بن قتادة «ت بعد 120 هـ»
     per governing record 251 (precedents split 5/5, governing record wins).
  4. Part D: 7282's neighbour-before sentence verified (before 7189 نملة
     7281, after 7191 نمير بن عريب 7283, «الجديد الثالث عشر» — correct:
     7282 is the 13th new); box deaths أبو موسى الأشعري «ت 50 هـ» (الحاكم
     21) and الزبيدي «ت 149 هـ» (governing 909's range, most frequent).
  5. Tail form: the survey-literal tail («والأجسام حية من مسح 450 ونص
     التقريب حي من الشاملة 491 و492») in all 16 notes.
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
    with open(os.path.join(ROOT, "tmp", "450", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "450", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7270, 7286)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7270, 7286)}, set(full_lists)

# Canonical HISTORY_450 = HISTORY_449 verbatim (no new break, no new
# sentence). Reconstructed as HISTORY_445 + corrected 7675 sentence (1281) +
# the 7688 sentence + the 7694 sentence + the 7163 sentence — identical to
# HISTORY_449 by construction; the stored file (a copy of HISTORY_449) is
# asserted equal.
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
HISTORY_450 = HISTORY_449
HISTORY_450_STORED = open(os.path.join(ROOT, "tmp", "450", "HISTORY_450.txt"), encoding="utf-8").read().strip()
assert HISTORY_450_STORED == HISTORY_450, "HISTORY_450 file must equal HISTORY_449 verbatim (no new break, no new sentence)"
print("HISTORY_450 stored == HISTORY_449 verbatim")

# FIX 12 — (a) 7277's shaykh is «أبو سعيد» by kunya alone (4995 precedent);
# (b) 7278 gains the Prophet as a thabit shaykh. Applied to `records` AND
# `full_lists` before the per-record loop.
for rec in records:
    if rec["n"] == 7277:
        assert [x["name"] for x in rec["shuyukh"]] == ["أبو سعيد الخدري"], rec["shuyukh"]
        assert [x["name"] for x in full_lists["7277"]["shuyukh"]] == ["أبو سعيد الخدري"]
        assert rec["chain"][0] == "أبو سعيد الخدري" and rec["hi"] == 1
        for lst in (rec["shuyukh"], full_lists["7277"]["shuyukh"]):
            lst[0]["name"] = "أبو سعيد"
            lst[0]["death"] = "غير مذكورة"
        rec["chain"][0] = "أبو سعيد"
        q = [a for a in rec["alerts"] if a["name"] == "القائمتان"][0]
        assert "أبو سعيد الخدري" in q["note"]
        q["note"] = q["note"].replace("أبو سعيد الخدري", "أبو سعيد")
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق"
        rec["alerts"].insert(len(rec["alerts"]) - 1, {
            "name": "شيخه أبو سعيد بكنيته وحدها",
            "note": ("لم يسم المزي أبا سعيد شيخ نقيب بأكثر من كنيته فأثبت بها وحدها بلا نسبة "
                     "ولا وفاة على سابقة الراوي 4995 عبد الملك الزبيري الذي روى عنه أبو سعيد "
                     "هذا حديث السفرجلة نفسه عن نقيب بن حاجب عن أبي سعيد عنه فلا يخلط بالخدري"),
        })
        print("FIX12 7277: shaykh «أبو سعيد الخدري» -> «أبو سعيد» (box + full + chain + القائمتان); death -> غير مذكورة; new alert citing 4995")
    if rec["n"] == 7278:
        assert rec["shuyukh"] == [] and full_lists["7278"]["shuyukh"] == []
        assert rec["chain"] == ["النمر بن تولب", "يزيد بن عبد الله بن الشخير"] and rec["hi"] == 0
        prophet = {"name": "النبي محمد", "death": "ت 11 هـ", "status": "thabit"}
        rec["shuyukh"] = [dict(prophet)]
        full_lists["7278"]["shuyukh"] = [dict(prophet)]
        rec["chain"] = ["النبي محمد", "النمر بن تولب", "يزيد بن عبد الله بن الشخير"]
        rec["hi"] = 1
        q = [a for a in rec["alerts"] if a["name"] == "القائمتان"][0]
        old_q = ("القائمتان عند المزي ـ بلا شيخ و1 من التلاميذ ـ فأدرجنا التلميذ الواحد "
                 "يزيد بن عبد الله بن الشخير بلا قطع والكامل في الأرشيف قبل القطع")
        new_q = ("القائمتان عند المزي ـ 1 من الشيوخ و1 من التلاميذ ـ فأدرجنا الشيخ الواحد "
                 "النبي محمد والتلميذ الواحد يزيد بن عبد الله بن الشخير كلهم بلا قطع "
                 "والكامل في الأرشيف قبل القطع")
        assert q["note"] == old_q, q["note"]
        q["note"] = new_q
        print("FIX12 7278: Prophet added as thabit shaykh (box + full + chain hi=1); القائمتان rewritten")

# FIX 2b — canonical fracture clauses from BREAKS_450.json directly
# (no target-text updates this batch: #522 target is new in 447
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num450D', os.path.join(ROOT, "tmp", "450", "D", "numbering450.py"))
num450D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num450D)
dist_phrase = num450D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "450", "BREAKS_450.json"), encoding="utf-8"))
_BREAKS_449 = json.load(open(os.path.join(ROOT, "tmp", "449", "BREAKS_449.json"), encoding="utf-8"))
assert _BREAKS == _BREAKS_449, "BREAKS_450 must be byte-identical to BREAKS_449 (no new break)"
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

# FIX 4 — NONE this batch (see header docstring: 9 mismatches all pure
# «ت»-prefix formatting; 0 ambiguous; 12 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 9 mismatches all formatting (ت-prefix, same values); 0 ambiguous; 12 no-record hits all verified by direct reads)")

# FIX 5 — none this batch: no record has 7 alerts (max 6: 7277 after FIX 12,
# 7278/7280/7281; the per-record loop below asserts <= 6 and that a 6th alert
# is the generic «وفيات الصناديق»). No merge is performed.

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
# use the no-slash tail («الشاملة 491 و492»); the deslash pass is a guard.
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
# two-entry form in all 16 notes; assert both citations in every note.
# NO deferred clause this batch (0 deferred by name).
for rec in records:
    _num = rec["alerts"][0]
    for _cn in (301, 629):
        assert f"مغطى بالراوي {_cn}" in _num["note"], (rec["n"], "covered citation missing", _cn)
print("FIX8: covered clause (7180 <- 301, 7182 <- 629) present in all 16 notes; no deferred clause")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7270: (7176, 6461, 7744, 491, 715, 1283), 7271: (7177, 6462, 7745, 491, 715, 1283),
    7272: (7178, 6463, 7746, 491, 715, 1283), 7273: (7179, 6464, 7747, 491, 715, 1283),
    7274: (7181, 6466, 7749, 491, 715, 1283), 7275: (7183, 6468, 7751, 491, 715, 1283),
    7276: (7184, 6469, 7752, 492, 715, 1283), 7277: (7185, 6470, 7753, 492, 715, 1283),
    7278: (7186, 6471, 7754, 492, 715, 1283), 7279: (7187, 6472, 7755, 492, 715, 1283),
    7280: (7188, 6473, 7756, 492, 715, 1283), 7281: (7189, 6474, 7757, 492, 715, 1283),
    7282: (7190, 6475, 7758, 492, 715, 1283), 7283: (7191, 6476, 7759, 492, 715, 1283),
    7284: (7192, 6477, 7760, 492, 715, 1283), 7285: (7193, 6478, 7761, 492, 715, 1283),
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
    # FIX 12 — applied above: 7278's chain is now 3-node hi=1 with the
    # Prophet as shaykh; every narrator has shuyukh, so no no-shaykh
    # 2-node chain remains in this batch.
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_450.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_450 + " و" or note[s:e].rstrip() == HISTORY_450, (n, "draft history is not canonical HISTORY_450")
    # FIX 2b — rebuild the break span from BREAKS_450.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_450.json canonical text")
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
    # covered citations: the two covered entries named for every narrator
    # (survey450 literal clause); no deferred clause this batch.
    for _ce, _cn in ((7180, 301), (7182, 629)):
        assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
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

# HISTORY_450 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_450 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_450 + " و" or list(spans)[0].rstrip() == HISTORY_450, "history span is not canonical"
print("HISTORY_450 identical in all 16 (HISTORY_449 verbatim)")

out = os.path.join(ROOT, "data", "batch450.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch450_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE450 OK")

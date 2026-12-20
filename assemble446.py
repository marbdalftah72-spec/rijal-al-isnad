#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble446.py — assembles data/batch446.json + data/full_lists_archive/batch446_full.json
from the four part drafts (A: 7206-7209, B: 7210-7213, C: 7214-7217, D: 7218-7221).

Composition (tmp/446/survey446.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7097-7113 (17 named entries)
= 16 new (7206-7221) + 1 covered (7100 نجيح بن عبد الرحمن السندي أبو معشر
<-1064, batch66 record 1064 + audit66 line 66, read directly by the surveyor)
+ 0 deferred by name + 1 new break (#521, IW 7675 إحالة نصر بن حزن -> عبدة بن
حزن <-5029, between TK 6394 and 6395; enters 446's notes first on the #520/445
precedent). Offsets from live heads: TK = entry-714 throughout; IW = TK+1280
to TK 6394, +1281 from TK 6395 (#521); Shamela 485 (7097-7104), 486
(7105-7113). Boundary 447 settled in survey446.md §حدودية 447: 16 entries
7114-7129 = 16 new 7222-7237 + 0 covered + 0 deferred (coverage 7119-7129 to
be checked in survey 447); 2 new breaks #522 (IW 7688, وهم نصر بن علي الكوفي
-> 7115 الوشاء <-7215) and #523 (IW 7694, نصر المجدر هو ابن زيد -> 7111
<-7219) enter 447's notes first; entry 7117 bracketed in Shamela 486 is REAL
(live IW 7684 head TK 6403 «نصر بن عبد الرحمن القرشي حجازي» (س) — matches
«المكي/مقبول/الرابعة س»), new in 447 (expected 7225); three «نصر بن عبد
الرحمن» (7115 الوشاء, 7116 الكناني, 7117 المكي) must be distinguished in 447.
Deferrals after 446: 251 active, next #254 (251 after 445 + 0 in 446).

Numbering: HISTORY_446 = HISTORY_445 + exactly one new sentence (the
7675/#521 sentence) — BUT the stored sentence in tmp/446/HISTORY_446.txt
carries a SURVEY ERROR: it says «زائد 1280 من الترجمة 6395» while the live
heads prove +1281 (IW 7676 head is TK 6395; 7676-6395 = 1281; the survey's
own offset tables say +1281 from TK 6395). Parts B and C used the CORRECTED
1281 sentence in their notes; parts A and D embedded the file verbatim
(1280). FIX 10 (assembler): normalize the sentence to 1281 in all 16 notes
at assembly (part files untouched); the canonical history is HISTORY_445 +
the corrected sentence. The survey file itself is NOT edited.
Break clauses rebuilt from tmp/446/BREAKS_446.json directly (FIX 2b, 441
precedent); #521's stored clause uses «مدخلا» (127 = «مئة وسبعة وعشرين
مدخلا») so it matches the general clause regex — unlike #520, which needed
its own regex for the plural «مداخل». NO target-text updates this batch:
#521's target عبدة بن حزن is covered <-5029 (correct, no «لم يكتب بعد»);
#476/#480/#520 still carry «لم يكتب بعد» (correct, carried verbatim).
dist_phrase is imported from tmp/446/D/numbering446.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 687
entries before entry 7113).

FIX 11 (assembler): part A wrote the WRONG immediate neighbour in two
numbering notes, naming the covered entry 7100 where the immediate Taqrib
neighbour belongs (445 convention, confirmed from batch445.json: 7190/7191/
7193/7197 all name the immediate entry, covered/deferred included): 7206's
«المدخل بعده» must be 7098 نجدة بن المبارك (7207), not 7100; 7207's «المدخل
قبله» must be 7097 نبيه بن وهب (7206), not 7100. Corrected at assembly
(part files untouched); audit_checks446 caught both (2 numbering errors).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/446/boxdeath_check446.py, mains-only universe): 8 apparent
mismatches — 6 pure «ت»-prefix formatting with identical values (7214 ابن
عباس «ت 68 هـ» vs governing 17 «68 هـ»; 7219 مالك «ت 179 هـ» vs 11 «179 هـ»;
7219 الدولابي «ت 227 هـ» vs 217 «227 هـ»; 7221 عمر «ت 23 هـ» vs 258 «23 هـ»;
7221 أبو بكرة «ت 51 هـ» vs 301 «51 هـ»; 7221 قتادة «ت 117 هـ» vs 8 «117 هـ»)
— 440 precedent, no value difference; and 2 governing-primary/word-form
equivalents (7212 ابن أبي ليلى «ت 148 هـ» vs governing 916 word form «ثمان
وأربعين ومائة» = 148, numeric per 30+ boxes; 7213 الضحاك «ت 102 هـ» vs
governing 675 «مات سنة 102 هـ وقيل 105 هـ وقيل 106 هـ», primary 102,
governing wins over the book majority 105 — old inconsistency, not created
here); and 17 no-governing-record hits, ALL verified correct by the
coordinator's direct reads in the main batch files (7206 أيوب بن موسى
القرشي «132 هـ» — governing 254 «أيوب بن موسى» (full carries القرشي),
«132 هـ»; 7207 أحمد بن إبراهيم الدورقي «ت 246 هـ» — governing 1527 «أحمد بن
إبراهيم بن كثير الدورقي», «ت 246 هـ»; 7215 الربيع بن خثيم الثوري «ت 61 هـ
وقيل 63» — governing 586, «ت 61 هـ وقيل 63»; 7215 عبد الله بن عمر بن الخطاب
«73 هـ» — governing 3 «عبد الله بن عمر» (full «بن الخطاب»), «73 هـ»; 7215
مبارك بن سعيد الثوري «ت 180 هـ» — governing 1131, «ت 180 هـ»; 7217 عثمان بن
صالح الخياط البغدادي «ت 256 هـ» — governing 5203 «عثمان بن صالح بن سعيد
الخياط الخلقاني» (full carries البغدادي), «ت 256 هـ»; 7217 علي بن سلمة
اللبقي «ت 252 هـ» — governing 5382, «ت 252 هـ»; 7217 محمد بن إسحاق
الصاغاني «ت 270 هـ» — governing 1622 «محمد بن إسحاق بن جعفر» (full carries
الصاغاني), «ت 270 هـ»; 7217 محمد بن رافع النيسابوري «245 هـ» — governing
183 «محمد بن رافع القشيري» (full carries النيسابوري), «245 هـ»; 7217 أبو
يحيى محمد بن سعيد بن غالب العطار الضرير «ت 261 هـ» — governing 1590 «محمد
بن سعيد بن غالب العطار» (full carries الضرير أبو يحيى), «ت 261 هـ»; 7219
شريك بن عبد الله «ت 177 هـ» — governing 138 «شريك بن عبد الله النخعي»,
«177 هـ» (876 is بن أبي نمر, a different man); 7219 محمد بن عيسى ابن
الطباع «ت 224 هـ» — governing 1322 «محمد بن عيسى بن نجيح» (full «أبو جعفر
ابن الطباع»), «ت 224 هـ»; 7220 أبو جعفر حمدون بن عمارة البغدادي البزاز
«ت 262 هـ» — governing 2874 «حمدون بن عمارة البزاز», «262 هـ»; 7221 فروة بن
نوفل «قتل قبل المائة في خلافة معاوية» — governing 5880, verbatim; 7221
مالك بن الحويرث الليثي «ت 74 هـ» — governing 6684, «ت 74 هـ»; 7221 أبو
الشعثاء جابر بن زيد «مات سنة 93 هـ وقيل 103 هـ» — governing 641, verbatim;
7221 حميد بن هلال العدوي «مات في ولاية خالد بن عبد الله على العراق» —
governing 786, verbatim). No box-death edits.
FIX 5 (assembler): none — 7221 has 6 alerts (the loop asserts the 6th is
the generic «وفيات الصناديق»); no merge is performed.
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).
FIX 7 (assembler): the numbering-note tail must carry NO slash — '/' is in
the visible-field scan's BAD set (443 FIX 7 precedent). The deslash pass is
retained as a guard and the per-record loop asserts no '/' remains in any
alert.
FIX 8 (assembler): the covered clause is UNIFIED already — all 16 notes
carry the survey's literal single-entry clause («والمداخل المغطاة في الدفعة
7100 نجيح بن عبد الرحمن السندي مغطى بالراوي 1064»); the loop asserts it in
every note. There is NO deferred clause in this batch (0 deferred) — the
loop asserts no «والمؤجل بالاسم في هذه الدفعة» appears.
FIX 9 (assembler): none — all four parts wrote full_lists.json as DICTS
(verified by the coordinator before assembly); the loader asserts no bare
string items.
FIX 10 (assembler): HISTORY_446 7675 sentence normalized 1280 -> 1281 in
all 16 numbering notes (parts A/D embedded the survey file's typo; parts
B/C already carry 1281). Canonical history = HISTORY_445 + the corrected
sentence. Part files untouched.

Coordinator notes (for the audit, NOT assembly blockers — verify446 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
- Numbering notes carry 66 breaks (#456-#521); history is the canonical
  corrected HISTORY_446 in all 16.
- 7218's full carries Taqrib-verbatim «[أبو]» — add BRACKET_OK = {(7218,
  'full')} to verify446.py (part-D reservation 6).
- 7210's jarh — adjudicate at audit (Ibn Hibban «لا يعجبني الاحتجاج بخبره
  إذا انفرد» — substantive weakening judgment vs mere mention).
- Adjudication items (decided at assembly, documented in the audit):
  1. Part A: 7206 trim keeps أيوب بن موسى القرشي over بكير بن الأشج
     (al-Mizzi order; both Six-Books thiqat) — keep; 7207 أحمد بن إبراهيم
     الدورقي = 1527 verified (governing «أحمد بن إبراهيم بن كثير
     الدورقي», «ت 246 هـ»); 7206 jarh drops two biographical fragments
     of Ibn Sa'd's quote («روى عنه نافع» — in the Taqrib line + dedicated
     alert; «توفي نبيه في فتنة الوليد بن يزيد» — quoted in the death
     note); the jarh field carries the four judgment statements in full.
  2. Part B: 7213 trim (7 shuyukh -> 6; dropped أبو مسعود الأنصاري
     البدري, least famous; chain ends علي/عبد الملك بن ميسرة kept);
     7213 rank «ثقة» needs no RANK_DIFF_COMPANIONSHIP (companionship
     lives in the dedicated alert + the Prophet's mukhtalaf status).
  3. Part C: 7215 الربيع بن خثيم = 586 (earlier number) — 3173 is the
     SAME man (same father ابن عائذ بن عبد الله, same kunya أبو يزيد,
     same death 61/63; 3173's talamid list includes نسير بن ذعلوق,
     confirming the identification) — standing duplicate, delivered
     batches never modified; 7217 6th shaykh قيس بن الربيع kept over
     مقاتل بن سليمان (tafsir fame) and مسلم بن خالد الزنجي (Meccan fiqh
     fame) — fame as an isnad man decides; 7217 identifications verified
     (1098/5203/5382/1622/183/1590/4761); 7214 Ibn Abbas mursal in the
     box with a dedicated alert (precedent 7095/439); IslamWeb's meta
     «أحد الثقات» is NOT a critic's statement — correctly excluded.
  4. Part D: 7221 «خالد بن خالد ويقال سبيع بن خالد» = ONE shaykh (9
     total, not 10) — «ويقال» is an alternative name; verify in the body
     at audit; 7221 mursal — all 9 shuyukh thabit per the «مرسلا»-only
     rule (precedents 1930/3005/7095); verify the body carries no «مرسل»
     marker at audit; 7218 TK head adds «بن مالك» which Taqrib omits —
     notes only; 7219 chain end الدولابي over ابن الطباع (al-Mizzi order).
  5. Tail form: the survey-literal tail («والأجسام حية من مسح 445 و446
     ونص التقريب حي من الشاملة 485 و486») in all 16 notes.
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
    with open(os.path.join(ROOT, "tmp", "446", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "446", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7206, 7222)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7206, 7222)}, set(full_lists)

# Canonical HISTORY_446: HISTORY_445 + exactly one new sentence (7675/#521).
# FIX 10 — the stored sentence in tmp/446/HISTORY_446.txt carries a SURVEY
# ERROR («زائد 1280 من الترجمة 6395»); the live heads prove +1281 (IW 7676
# head is TK 6395; 7676-6395 = 1281). Canonical history uses the CORRECTED
# sentence; the survey file itself is NOT edited.
HISTORY_445 = open(os.path.join(ROOT, "tmp", "445", "HISTORY_445.txt"), encoding="utf-8").read().strip()
HISTORY_446_STORED = open(os.path.join(ROOT, "tmp", "446", "HISTORY_446.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7087 = ("ثم المدخل 7087 نافع مولى عامر بن سعد بلا ترجمة مرقمة في تهذيب الكمال "
                     "فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 714 من المدخل 7088")
NEW_SENTENCE_7654 = ("ثم جسم إسلام ويب 7654 إحالة نافع ويقال رافع أبو غالب بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6375")
NEW_SENTENCE_7675_STORED = ("ثم جسم إسلام ويب 7675 إحالة نصر بن حزن ويقال عبدة بن حزن بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6395")
NEW_SENTENCE_7675 = ("ثم جسم إسلام ويب 7675 إحالة نصر بن حزن ويقال عبدة بن حزن بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1281 من الترجمة 6395")
assert HISTORY_446_STORED == HISTORY_445 + " " + NEW_SENTENCE_7675_STORED, "HISTORY_446 file must be HISTORY_445 + the stored 7675 sentence"
HISTORY_446 = HISTORY_445 + " " + NEW_SENTENCE_7675
print("HISTORY_446 stored == HISTORY_445 + 7675 sentence (1280 typo confirmed); canonical uses 1281")

# FIX 2b — canonical fracture clauses from BREAKS_446.json directly
# (no target-text updates this batch: #521 target عبدة بن حزن is covered
# <-5029, so no «لم يكتب بعد»; #476/#480/#520 still «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num446D', os.path.join(ROOT, "tmp", "446", "D", "numbering446.py"))
num446D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num446D)
dist_phrase = num446D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "446", "BREAKS_446.json"), encoding="utf-8"))
assert len(_BREAKS) == 66 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 521
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #521's target
# عبدة بن حزن is covered <-5029, so it carries no «لم يكتب بعد».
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
assert len(FRACTURES) == 66 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 521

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

# FIX 4 — NONE this batch (see header docstring: 6 apparent mismatches all
# pure «ت»-prefix formatting; 20 no-record hits all verified correct by
# direct reads). No box-death edits.
print("FIX4: none (box-death scan: 8 mismatches all formatting/primary-equivalents; 17 no-record hits all verified by direct reads)")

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
# use the no-slash tail («الشاملة 485 و486»); the deslash pass is a guard.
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
# single-entry form in all 16 notes («والمداخل المغطاة في الدفعة 7100 نجيح
# بن عبد الرحمن السندي مغطى بالراوي 1064»); assert it in every note.
# There is NO deferred clause in this batch (0 deferred) — asserted absent
# in the per-record loop below.
for rec in records:
    _num = rec["alerts"][0]
    assert "7100" in _num["note"] and "مغطى بالراوي 1064" in _num["note"], (rec["n"], "covered citation missing", 7100, 1064)
print("FIX8: covered clause (7100 <- 1064) present in all 16 notes")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7206: (7097, 6383, 7663, 485, 714, 1280), 7207: (7098, 6384, 7664, 485, 714, 1280),
    7208: (7099, 6385, 7665, 485, 714, 1280), 7209: (7101, 6387, 7667, 485, 714, 1280),
    7210: (7102, 6388, 7668, 485, 714, 1280), 7211: (7103, 6389, 7669, 485, 714, 1280),
    7212: (7104, 6390, 7670, 485, 714, 1280), 7213: (7105, 6391, 7671, 486, 714, 1280),
    7214: (7106, 6392, 7672, 486, 714, 1280), 7215: (7107, 6393, 7673, 486, 714, 1280),
    7216: (7108, 6394, 7674, 486, 714, 1280), 7217: (7109, 6395, 7676, 486, 714, 1281),
    7218: (7110, 6396, 7677, 486, 714, 1281), 7219: (7111, 6397, 7678, 486, 714, 1281),
    7220: (7112, 6398, 7679, 486, 714, 1281), 7221: (7113, 6399, 7680, 486, 714, 1281),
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
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_446.
    # FIX 10 — normalize the 7675 sentence 1280 -> 1281 first (parts A/D
    # embedded the survey file's typo; parts B/C already carry 1281).
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    if NEW_SENTENCE_7675_STORED in note:
        note = note.replace(NEW_SENTENCE_7675_STORED, NEW_SENTENCE_7675)
        print(f"FIX10 {n}: 7675 history sentence normalized 1280 -> 1281")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_446 + " و" or note[s:e].rstrip() == HISTORY_446, (n, "draft history is not canonical HISTORY_446")
    # FIX 2b — rebuild the break span from BREAKS_446.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_446.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 522)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 522)), (n, "breaks not sorted after FIX 2c")
    # FIX 11 — part A neighbour errors (audit_checks446): the immediate Taqrib
    # neighbour, not the covered entry 7100 (445 convention: 7190/7191/7193/
    # 7197 all name the immediate entry, covered/deferred included).
    if n == 7206 and "والمدخل بعده 7100 نجيح بن عبد الرحمن السندي مغطى بالراوي 1064" in note:
        note = note.replace("والمدخل بعده 7100 نجيح بن عبد الرحمن السندي مغطى بالراوي 1064",
                            "والمدخل بعده 7098 نجدة بن المبارك جديد مكتوب بالراوي 7207 في الجزء أ")
        print("FIX11 7206: neighbour بعده corrected 7100 -> 7098")
    if n == 7207 and "والمدخل قبله 7100 نجيح بن عبد الرحمن السندي مغطى بالراوي 1064" in note:
        note = note.replace("والمدخل قبله 7100 نجيح بن عبد الرحمن السندي مغطى بالراوي 1064",
                            "والمدخل قبله 7097 نبيه بن وهب جديد مكتوب بالراوي 7206 في الجزء أ")
        print("FIX11 7207: neighbour قبله corrected 7100 -> 7097")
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
    assert NEW_SENTENCE_7675_STORED not in note, (n, "uncorrected 1280 sentence survives")
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 66, (n, note.count("الكسر"))
    # covered citation: the single covered entry named for every narrator
    # (survey446 literal clause); NO deferred clause in this batch (0 deferred).
    assert "مغطى بالراوي 1064" in note, (n, "covered citation missing", 7100, 1064)
    assert "والمؤجل بالاسم في هذه الدفعة" not in note, (n, "deferred clause present but 0 deferred")
    # chain head in shuyukh; chain next in talamid; chain ends in boxes.
    _sh = [x["name"] for x in rec["shuyukh"]]
    _ta = [x["name"] for x in rec["talamid"]]
    if rec["hi"] > 0:
        prev = rec["chain"][rec["hi"] - 1]
        assert prev in _sh or prev == "رسول الله", (n, "chain head not in shuyukh")
    if rec["hi"] < len(rec["chain"]) - 1:
        assert rec["chain"][rec["hi"] + 1] in _ta, (n, "chain next not in talamid")
    _first, _last = rec["chain"][0], rec["chain"][-1]
    assert _first in _sh or _first == "رسول الله", (n, "chain first not in shuyukh")
    assert _last in _ta or _last == rec["name"] or _last == "رسول الله", (n, "chain last not in talamid")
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

# HISTORY_446 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_446 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_446 + " و" or list(spans)[0].rstrip() == HISTORY_446, "history span is not canonical"
print("HISTORY_446 identical in all 16 (HISTORY_445 + corrected 7675 sentence)")

out = os.path.join(ROOT, "data", "batch446.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch446_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE446 OK")

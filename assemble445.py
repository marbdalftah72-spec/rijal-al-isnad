#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble445.py — assembles data/batch445.json + data/full_lists_archive/batch445_full.json
from the four part drafts (A: 7190-7193, B: 7194-7197, C: 7198-7201, D: 7202-7205).

Composition (tmp/445/survey445.md, coordinator-verified by direct reads +
live heads): entries 7076-7096 (21 named entries) = 16 new (7190-7205)
+ 4 covered (7077 نافع بن عبد الرحمن بن أبي نعيم القارئ <-1032, batch64 record
1032 + audit64; 7080 نافع بن عمر بن عبد الله بن جميل الجمحي <-1063, batch66
record 1063; 7081 نافع بن مالك بن أبي عامر الأصبحي <-777, batch48 record 777;
7086 نافع مولى ابن عمر <-7, batch1 record 7 — all read directly by the
surveyor and re-verified by the coordinator in the main batch files)
+ 1 deferred by name (#253: 7087 نافع مولى عامر بن سعد — NO numbered TK
tarjama: live IW 7652 head is TK 6373 نافع مولى ابن عمر and live IW 7653 head
is TK 6374 نافع عن عائشة, consecutive with nothing between; coverage question
«نافع مولى عامر بن سعد» 0 hits — read directly by the coordinator from
tmp/445/bodies_7651_7665.json) + 1 new break (#520, IW 7654 إحالة نافع ويقال
رافع أبو غالب الباهلي الخياط يأتي في الكنى -> أبو غالب في الكنى لم يكتب بعد،
between entries 7088 and 7089; enters 445's notes first on the #518/444 and
#517/443 precedents). RESOLVES the open conflict in PROGRESS (444 section's
boundary estimate said 0 deferred for 445): the 445 survey's direct live-head
check proves 1 deferred #253, so the survey stands and the 444 boundary
estimate is superseded. Offsets from live heads: TK = entry-713 for 7076-7086,
then -714 from 7088 (deferred 7087 has no numbered tarjama); IW = TK+1279 to
TK 6374, +1280 from TK 6375 (#520); Shamela 484 (7076-7083), 485 (7084-7096).
Boundary 446 settled in survey445.md §حدودية 446: 17 entries 7097-7113 = 16 new
7206-7221 + 1 covered (7100 نجيح بن عبد الرحمن السندي أبو معشر <-1064) + 0
deferred by name; 1 new break #521 (IW 7675 إحالة نصر بن حزن -> عبدة بن حزن
<-5029); TK = entry-714; IW = TK+1280 to TK 6394, +1281 from TK 6395 (#521);
Shamela 485 (7097-7104), 486 (7105-7113); flag: entry 7117 bracketed in
Shamela 486 — check in survey 446 whether it is a genuine Taqrib entry.
Deferrals after 445: 251 active, next #254 (250 after 444 + #253 in 445).

Numbering: HISTORY_445 = HISTORY_444 + exactly two new sentences (the
7087-deferral and 7654/#520 sentences — asserted by prefix comparison).
Break clauses rebuilt from tmp/445/BREAKS_445.json directly (FIX 2b, 441
precedent); NO target-text updates this batch: #520's target is أبو غالب في
الكنى «لم يكتب بعد» per survey445's direct reads (coverage «رافع أبو غالب»
0 hits; «أبو غالب» 5 hits all other men). #476/#480 still carry «لم يكتب
بعد» (correct: their target عبيد الله بن مسلم is a later ع-section entry not
yet written — carried verbatim as in delivered 444).
dist_phrase is imported from tmp/445/D/numbering445.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 674
entries before entry 7096; tmp/438/A/numbering.py caps at 599 and MUST NOT
be used).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/445/boxdeath_check445.py, mains-only universe): 6 apparent
mismatches, ALL pure «ت»-prefix formatting with identical values (7195 سعيد
بن الحكم «224 هـ» vs governing 3481 «مات سنة 224 هـ»; 7202 جابر «ت 78 هـ» vs
20 «78 هـ»; 7202 ابن عباس «ت 68 هـ» vs 17 «68 هـ»; 7202 أبو سعيد الخدري
«ت 74 هـ» vs 19 «74 هـ»; 7204 أنس «ت 93 هـ» vs 4 «93 هـ»; 7205 سالم بن أبي
الجعد «ت 97 هـ» vs 246 «97 هـ») — 440 precedent, no value difference, no
fix; and 20 no-governing-record hits, ALL verified correct by the
coordinator's direct reads in the main batch files (7192 ركانة 3227 «مات في
أول خلافة معاوية»; 7194 معقل 358 «60 هـ», ابن أبي ذئب 110 «159 هـ»; 7195
عقيل 109 «144 هـ», يونس 108 «159 هـ», عبد الله بن صالح كاتب الليث 142
«222 هـ», يحيى بن أيوب الغافقي 1065 «ت 168 هـ» — part-B reservation 2,
identification by elimination, documented; 7196 أم سلمة 318 «61 هـ»; 7197
عائشة 2 «58 هـ»; 7198 عقبة بن عبد الله الأصم 5324 «ت 166 هـ», حفص بن عمرو
الربالي 2805 «258 هـ», رجاء بن محمد العذري 3202 «بعد سنة 240 هـ», عمر بن شبة
1600 «ت 262 هـ»; 7199 عاصم بن كليب 4087 «ت 137 هـ»; 7200 أبو قتادة 274
«54 هـ», سالم أبو النضر 823 «ت 129 هـ»; 7201 ابن شهاب الزهري 9 «124 هـ»;
7202 عبد الله بن عمر 3 «73 هـ»; 7204 سعد بن طارق أبو مالك الأشجعي 882 «في
حدود الأربعين ومائة» -> box «ت في حدود 140 هـ» on the delivered precedent).
FIX 5 (assembler): none — no record has 7 alerts (max 6; the loop asserts
<= 6 and that a 6th alert is the generic «وفيات الصناديق»).
FIX 6 (assembler): boxes reordered to al-Mizzi (full-list) order where a
part ordered them by fame (440/441 precedent).
FIX 7 (assembler): the numbering-note tail must carry NO slash — '/' is in
the visible-field scan's BAD set (443 FIX 7 precedent). All 16 notes already
use the no-slash tail («الشاملة 484 و485»); the deslash pass is retained as
a guard and the per-record loop asserts no '/' remains in any alert.
FIX 8 (assembler): the covered clause is UNIFIED already — all 16 notes
carry the survey's literal full-list clause («والمداخل المغطاة في الدفعة
7077 ... مغطى بالراوي 1032 و7080 ... مغطى بالراوي 1063 و7081 ... مغطى
بالراوي 777 و7086 ... مغطى بالراوي 7»); the loop asserts all four citations
in every note. The deferred clause («والمؤجل بالاسم في هذه الدفعة 7087 نافع
مولى عامر بن سعد المؤجل 253») is likewise asserted in every note.
FIX 9 (assembler): part B wrote its full_lists.json as BARE NAME STRINGS
(its template deviation — parts A/C/D write dicts with name/death/status,
which verify step 5 and scan_batch.py require). Normalized at assembly
(part files untouched): kept names take death+status from the draft's own
box dicts; 7195's 26 dropped names take death from their governing records
(864/6022/885/1367/4061 read directly by the coordinator; the rest have no
governing record -> «غير مذكورة») and status 'thabit' (live body IW 7650
carries no doubt marker on any of the 26).

Coordinator notes (for the audit, NOT assembly blockers — verify445 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
- Numbering notes carry 65 breaks (#456-#520); history is HISTORY_445
  verbatim in all 16.
- 7192's rank «مختلف في صحبته» — add RANK_DIFF_COMPANIONSHIP = {7192:
  'مختلف في صحبته'} to verify445.py (part-A reservation 1: precedents 4741,
  4790, 4827 + the 11-narrator list; variants 4116/4675 recorded in the audit).
- 7197's jarh — adjudicated LITERAL at audit (437 precedent: «لا أعرفه»
  from a named critic is a literal judgment of unknown status; Ibn Hibban
  «نافع شيخ يروي عن عائشة جهدت جهدي فلم أقف على نافع هذا من هو»).
- Adjudication items (decided at assembly, documented in the audit):
  1. Part B: 7197's jarh (above); يحيى بن أيوب المصري = الغافقي 1065
     (identification by elimination, documented); سعيد بن الحكم بن أبي مريم
     delivered twice (210 and 3481, both «224 هـ» — same value, used 210).
  2. Part C: 7198's trim (9 shuyukh -> 6, 14 talamid -> 6) with chain ends
     kept; the six governing-record identifications by «only man of that
     name» / kunya-nisba match (documented in part-C notes, box deaths are
     the governing records' values).
  3. Part D: 7203's «أم عاصم» is NOT a third talmid (appositive); 7204's
     «رجل من الحي» is NOT a talmid (وقيل variant isnad); 7204's jarh keeps
     the corrupt phrase «وببنتي جده حديث الرعاث» verbatim from the live body.
  4. Tail form: the survey-literal tail («والأجسام حية من مسح 444 و445 ونص
     التقريب حي من الشاملة 484 و485») in all 16 notes, no per-narrator
     Shamela split (part-A reservation 11).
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
    with open(os.path.join(ROOT, "tmp", "445", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "445", p, "full_lists.json"), encoding="utf-8") as f:
        fl = json.load(f)
    # FIX 9 — part B wrote its full lists as BARE NAME STRINGS (its template
    # deviation; parts A/C/D write dicts with name/death/status). Normalize
    # strings to dicts at assembly (part files untouched): kept names take
    # death+status from the draft's own box dicts; dropped names (only 7195
    # has drops: 18 shuyukh + 8 talamid) take death from the governing
    # record in the delivered mains universe (read directly by the
    # coordinator) and status 'thabit' — the live body IW 7650 carries NO
    # doubt marker («يقال»/«على خلاف»/«لم يسمع»/«مرسل») on any of the 26,
    # and all 12 kept names are thabit.
    boxmap = {}
    for r in draft:
        for s in r["shuyukh"] + r["talamid"]:
            boxmap[s["name"]] = {"name": s["name"], "death": s["death"], "status": s["status"]}
    out = {}
    for k, v in fl.items():
        n = int(k)
        nd = {}
        for kind in ("shuyukh", "talamid"):
            items = []
            for x in v[kind]:
                if isinstance(x, dict):
                    items.append(x)
                elif x in boxmap:
                    items.append(dict(boxmap[x]))
                else:
                    assert n == 7195, (p, k, x, "string full-list item outside 7195")
                    items.append({"name": x, "death": DROPPED_DEATH_7195.get(x, "غير مذكورة"), "status": "thabit"})
            nd[kind] = items
        out[k] = nd
    return out

# Governing-record deaths for 7195's dropped names (coordinator, direct reads
# in the main batch files; every other dropped name has no governing record
# -> «غير مذكورة», incl. خالد بن يزيد 3015 whose own governing death is
# «غير مذكورة»).
DROPPED_DEATH_7195 = {
    "جعفر بن ربيعة": "ت 136 هـ",                    # governing 864, الكندي المصري
    "قيس بن الحجاج": "ت 129 هـ",                    # governing 6022, الكلاعي المصري
    "يزيد بن عبد الله بن الهاد": "تسع وثلاثين ومائة",  # governing 885, الليثي
    "سعيد بن كثير بن عفير": "ت 226 هـ",             # governing 1367, المصري
    "طلق بن السمح": "ت 211 هـ",                     # governing 4061, المصري الإسكندراني
}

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
assert [r["n"] for r in records] == list(range(7190, 7206)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7190, 7206)}, set(full_lists)

# Canonical HISTORY_445: HISTORY_444 + exactly two new sentences (7087 + 7654/#520).
HISTORY_444 = open(os.path.join(ROOT, "tmp", "444", "HISTORY_444.txt"), encoding="utf-8").read().strip()
HISTORY_445 = open(os.path.join(ROOT, "tmp", "445", "HISTORY_445.txt"), encoding="utf-8").read().strip()
NEW_SENTENCE_7087 = ("ثم المدخل 7087 نافع مولى عامر بن سعد بلا ترجمة مرقمة في تهذيب الكمال "
                     "فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 714 من المدخل 7088")
NEW_SENTENCE_7654 = ("ثم جسم إسلام ويب 7654 إحالة نافع ويقال رافع أبو غالب بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1280 من الترجمة 6375")
assert HISTORY_445 == HISTORY_444 + " " + NEW_SENTENCE_7087 + " " + NEW_SENTENCE_7654, "HISTORY_445 must be HISTORY_444 + the 7087 and 7654 sentences"
print("HISTORY_445 == HISTORY_444 + 7087 + 7654 sentences verified")

# FIX 2b — canonical fracture clauses from BREAKS_445.json directly
# (no target-text updates this batch: #520 target أبو غالب في الكنى «لم يكتب
# بعد» per survey445's direct reads; #476/#480 still «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num445D', os.path.join(ROOT, "tmp", "445", "D", "numbering445.py"))
num445D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num445D)
dist_phrase = num445D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "445", "BREAKS_445.json"), encoding="utf-8"))
assert len(_BREAKS) == 65 and min(map(int, _BREAKS)) == 456 and max(map(int, _BREAKS)) == 520
# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written).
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
assert len(FRACTURES) == 65 and FRACTURES[0][0] == 456 and FRACTURES[-1][0] == 520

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
print("FIX4: none (box-death scan clean — 6 formatting-only, 20 verified)")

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
# use the no-slash tail («الشاملة 484 و485»); the deslash pass is a guard.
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
# full-list form in all 16 notes («والمداخل المغطاة في الدفعة 7077 ...
# مغطى بالراوي 1032 و7080 ... مغطى بالراوي 1063 و7081 ... مغطى بالراوي 777
# و7086 ... مغطى بالراوي 7»); assert all four citations in every note.
# The deferred clause is likewise asserted in the per-record loop below.
for rec in records:
    _num = rec["alerts"][0]
    for _ce, _cn in ((7077, 1032), (7080, 1063), (7081, 777), (7086, 7)):
        assert f"{_ce}" in _num["note"] and f"مغطى بالراوي {_cn}" in _num["note"], (rec["n"], "covered citation missing", _ce, _cn)
print("FIX8: covered clause (4 citations) present in all 16 notes")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7190: (7076, 6363, 7642, 484, 713, 1279), 7191: (7078, 6365, 7644, 484, 713, 1279),
    7192: (7079, 6366, 7645, 484, 713, 1279), 7193: (7082, 6369, 7648, 484, 713, 1279),
    7194: (7083, 6370, 7649, 484, 713, 1279), 7195: (7084, 6371, 7650, 485, 713, 1279),
    7196: (7085, 6372, 7651, 485, 713, 1279), 7197: (7088, 6374, 7653, 485, 714, 1279),
    7198: (7089, 6375, 7655, 485, 714, 1280), 7199: (7090, 6376, 7656, 485, 714, 1280),
    7200: (7091, 6377, 7657, 485, 714, 1280), 7201: (7092, 6378, 7658, 485, 714, 1280),
    7202: (7093, 6379, 7659, 485, 714, 1280), 7203: (7094, 6380, 7660, 485, 714, 1280),
    7204: (7095, 6381, 7661, 485, 714, 1280), 7205: (7096, 6382, 7662, 485, 714, 1280),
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
    # History: the draft history span must be HISTORY_445 verbatim.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_445 + " و" or note[s:e].rstrip() == HISTORY_445, (n, "draft history is not HISTORY_445 verbatim")
    # FIX 2b — rebuild the break span from BREAKS_445.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_445.json canonical text")
    note = _head + _new_span + _tail
    # FIX 2c — break clauses in numeric order.
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    _head, _rest, _tail = note[:_s], note[_s:_t], note[_t:]
    _parts = re.split(r"(?=والكسر \d+ صفحة إسلام ويب)", _rest)
    assert _parts[0] == "", (n, "break span head")
    _clauses = _parts[1:]
    _nums = [int(re.match(r"والكسر (\d+)", c).group(1)) for c in _clauses]
    assert sorted(_nums) == list(range(456, 521)), (n, "break set", _nums)
    _sorted = [c for _, c in sorted(zip(_nums, _clauses))]
    note = _head + "".join(_sorted) + _tail
    assert [int(x) for x in re.findall(r"الكسر (\d+) صفحة إسلام ويب", note)] == list(range(456, 521)), (n, "breaks not sorted after FIX 2c")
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
    assert len(re.findall(r"الكسر (\d+) صفحة إسلام ويب (\d+)", note)) == 65, (n, note.count("الكسر"))
    # covered citations: all four covered entries named for every narrator
    # (survey445 literal full-list clause); deferred clause in every note.
    for _ce, _cn in ((7077, 1032), (7080, 1063), (7081, 777), (7086, 7)):
        assert f"مغطى بالراوي {_cn}" in note, (n, "covered citation missing", _ce, _cn)
    assert "والمؤجل بالاسم في هذه الدفعة 7087 نافع مولى عامر بن سعد المؤجل 253" in note, (n, "deferred clause missing")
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

# HISTORY_445 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_445 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_445 + " و" or list(spans)[0].rstrip() == HISTORY_445, "history span is not canonical"
print("HISTORY_445 identical in all 16 (HISTORY_444 + 7087 + 7654 sentences)")

out = os.path.join(ROOT, "data", "batch445.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch445_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE445 OK")

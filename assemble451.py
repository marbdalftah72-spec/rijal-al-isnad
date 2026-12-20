#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
assemble451.py — assembles data/batch451.json + data/full_lists_archive/batch451_full.json
from the four part drafts (A: 7286-7289, B: 7290-7293, C: 7294-7297, D: 7298-7301).

Composition (tmp/451/survey451.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7194-7209 (16 named entries)
= 16 new (7286-7301) + 0 covered + 0 deferred by name.
Offsets from live heads: TK = entry-715 throughout; IW = TK+1283 throughout;
Shamela 492 (7194-7204), 493 (7205-7209). No new break in 451 (all live IW
heads 7762-7777 consecutive TK 6479-6494, no NONE/BLOCKED).
Boundary 452 settled in survey451.md (corrected in survey452.md): 18 entries
7210-7227 = 16 new 7302-7317 + 2 covered (7221 هارون بن إسحاق بن محمد الهمداني
<-1525; 7225 هارون بن رئاب <-773) + 0 deferred by name.
Deferrals after 451: 252 active, next #255 (252 after 450, no change).

Numbering: HISTORY_451 = HISTORY_450 verbatim (no new break, no new sentence;
stored file tmp/451/HISTORY_451.txt asserted byte-identical to
tmp/450/HISTORY_450.txt). Break clauses rebuilt from tmp/451/BREAKS_451.json
directly (FIX 2b, 441 precedent); the file is byte-identical to BREAKS_450.json
(68 items, keys 456-523). NO target-text updates this batch: #476/#480/#520
still carry «لم يكتب بعد» (correct, carried verbatim).
dist_phrase is imported from tmp/451/D/numbering451.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 787
entries before entry 7209).

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/451/boxdeath_check451.py, mains-only universe): 0 mismatches;
0 ambiguous; 38 no-governing-record hits, ALL verified correct by direct
reads of fuller-name/laqab-only governing records (7287 أبو طوالة = 768
«عبد الله بن عبد الرحمن بن معمر بن حزم» 134؛ 7288/7290 ثور بن يزيد = 927
«ثور بن يزيد الكلاعي» 153؛ 7289 أنس بن سيرين = 682 «118 وقيل 120»؛ عبد الله
بن عبيد بن عمير = 559 «113»؛ قتادة = 8 «117»؛ أبو أسامة = 111 «201»؛ الضحاك
بن مخلد = 1239 «212»؛ معاذ بن معاذ = 1149 «196»؛ 7290 داود بن أبي هند = 153
«139»؛ عامر بن إبراهيم = 4096 «201 أو 202»؛ 7291 جرير = 96 «188»؛ محمد بن
فضيل = 1163 «195»؛ 7292 الأوزاعي = 48 «157»؛ 7293 جبير بن نفير = 536 «80»؛
أبو إدريس الخولاني = 587 «80»؛ 7294 عبد الله بن عمر = 3 «73»؛ علي بن الحسين
= 627 «94»؛ أبو سعيد المقبري = 6117 «100»؛ أبو سلمة = 28 «94»؛ زيد بن الحباب
= 1206 «203»؛ 7295 أبو داود = 16 السجستاني «275»؛ عبد الله بن أحمد بن حنبل =
1668 «290»؛ 7297 الأعمش = 10 «148»؛ أبو حنيفة = 44 «150»؛ إسماعيل بن موسى =
1449 «245»؛ ضرار بن صرد = 4011 «229»؛ علي بن حجر = 180 «244»؛ 7299 الحكم بن
أبان = 2812 «154»؛ خالد بن الحارث = 1158 «186»؛ أبو داود الطيالسي = 97
«204»؛ 7300 سعيد بن السائب = 3506 «171»؛ 7301 ثمامة بن عبد الله = 739
(verbatim)؛ أحمد بن إبراهيم الموصلي = 1405 «236»؛ أحمد بن المقدام = 1545
«253»؛ بشر بن الحكم = 1589 «238»؛ حامد بن عمر = 2477 «233»). 450 precedent,
no value difference.

FIX 12 (assembler): ONE data correction, decided by the coordinator before
assembly and verified by direct read:
  7288's `full` and `rank`: «ذكره بن حبان» → «ذكره ابن حبان». Live Shamela
  492 says «[ذكره ابن حبان في ثقات التابعين]» (survey451.md quotes it so
  too), and a direct count over delivered main batch files finds «ذكره ابن
  حبان» 38 times and «ذكره بن حبان» ZERO times. The part-A agent introduced
  «بن». Fix both fields at assembly. The brackets in 7288's `full` are
  Taqrib-verbatim (documented tofu exception, data stays verbatim).
FIX 10 (assembler): NOT needed this batch — HISTORY_451.txt is HISTORY_450
verbatim; the assembler asserts the stored file equals HISTORY_450.

Coordinator notes (for the audit, NOT assembly blockers — verify451 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson: part counts were wrong on the settled rule).
  SETTLED AT ASSEMBLY, to be confirmed at audit by reading the fields:
  bare «ذكره ابن حبان في كتاب الثقات» with no other critic is FORMULATED
  (447/448/449/450 precedents) — so 7288/7296/7300 (counted LITERAL by the
  parts) are FORMULATED. 7288's rank stays Taqrib's literal phrase after the
  بن→ابن fix (no explicit rank word in entry 7196 — coordinator decision,
  recorded in the audit). Expected audit tallies (from full field reads,
  parts corrected): jarh 11 literal / 3 formulated / 2 not mentioned; hadith
  4 with text / 2 by topic / 10 without; deaths 3 numeric / 0 textual / 13
  not mentioned.
- Numbering notes carry 68 breaks (#456-#523); history is the canonical
  HISTORY_451 in all 16. NO covered clause and NO deferred clause this batch
  (0 covered, 0 deferred by name); «مغطى» occurs only inside break #523's
  clause (target مغطى بالراوي 7219).
- 7295's city «بسطام» vs «قومس» and 7296's city «الطائف» (inferred from the
  nisba alone) are OPEN QUESTIONS for the audit (part notes).
- 7293: body IW 7769 «فقبلهما رسول الله» looks like an extraction
  duplication (part B note §4) — verify at audit.
- 7297: Ibn Maja's «التفسير» narration unattributed — already in its own
  alert. 7301: محمد بن وزير = 6639 is a reasoned guess to re-check at audit;
  عبد الغفار بن داود الحراني ≠ 4925 (already distinguished). 7290: محمد بن
  الحسن الشيباني الفقيه has no governing record (death «غير مذكورة»); ثور بن
  يزيد الحمصي = record 927 (death as in 927).
- 7299: «هو فوق عمر بن الوليد الشني» in jarh is comparative, not a rank
  basis. 7291: «لا أعرف أبا غالب» is about Abu Ghalib, not Nahshal; jarh
  stays ملفوظ via يحيى «ثقة».
- Survey corrections (coordinator-verified from live bodies): 7289 shuyukh
  8 not 9; 7290 talamid 16 not «نحو 18»; 7291 shuyukh 3 not 4; 7292 talamid
  1 not 2; 7296 talamid 1 not «~23» (the ~23 were isnad narrators).
- Tail form: the survey-literal tail («والأجسام حية من مسح 451 ونص التقريب
  حي من الشاملة 492 و493») in all 16 notes.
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
    with open(os.path.join(ROOT, "tmp", "451", p, "draft.json"), encoding="utf-8") as f:
        return json.load(f)

def load_full(p, draft):
    with open(os.path.join(ROOT, "tmp", "451", p, "full_lists.json"), encoding="utf-8") as f:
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
assert [r["n"] for r in records] == list(range(7286, 7302)), [r["n"] for r in records]
assert set(full_lists) == {str(n) for n in range(7286, 7302)}, set(full_lists)

# Canonical HISTORY_451 = HISTORY_450 verbatim (no new break, no new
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
HISTORY_451 = HISTORY_450
HISTORY_451_STORED = open(os.path.join(ROOT, "tmp", "451", "HISTORY_451.txt"), encoding="utf-8").read().strip()
assert HISTORY_451_STORED == HISTORY_451, "HISTORY_451 file must equal HISTORY_450 verbatim (no new break, no new sentence)"
print("HISTORY_451 stored == HISTORY_450 verbatim")

# FIX 12 — 7288's `full` and `rank`: «ذكره بن حبان» -> «ذكره ابن حبان»
# (coordinator decision, verified by direct read of live Shamela 492;
# «ذكره ابن حبان» occurs 38x in delivered mains, «ذكره بن حبان» 0x).
# Applied to `records` before the per-record loop. The brackets in 7288's
# `full` are Taqrib-verbatim and stay (documented tofu exception).
for rec in records:
    if rec["n"] == 7288:
        assert "ذكره بن حبان" in rec["full"], rec["full"]
        assert "ذكره بن حبان" in rec["rank"], rec["rank"]
        rec["full"] = rec["full"].replace("ذكره بن حبان", "ذكره ابن حبان")
        rec["rank"] = rec["rank"].replace("ذكره بن حبان", "ذكره ابن حبان")
        assert "ذكره بن حبان" not in rec["full"] and "ذكره بن حبان" not in rec["rank"]
        print("FIX12 7288: «ذكره بن حبان» -> «ذكره ابن حبان» in full + rank (live Shamela 492)")
# No other record carries «ذكره بن حبان» anywhere in the drafts.
for rec in records:
    for _f in ("full", "rank"):
        assert "ذكره بن حبان" not in rec[_f], (rec["n"], _f, rec[_f])

# FIX 2b — canonical fracture clauses from BREAKS_451.json directly
# (no target-text updates this batch: #522 target is new in 447
# (7223); #523 target is covered <-7219; #476/#480/#520 still
# «لم يكتب بعد»).
_spec = importlib.util.spec_from_file_location(
    'num451D', os.path.join(ROOT, "tmp", "451", "D", "numbering451.py"))
num451D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(num451D)
dist_phrase = num451D.dist_phrase
_CLAUSE_RE = re.compile(
    r'^والكسر (\d+) صفحة إسلام ويب (\d+) (.*) يقع (?:قبل|بعد) .+ مدخلا '
    r'بين المدخلين (\d+) و(\d+)$')
# NB: #520's stored clause carries the 6981-relative distance «بعد مئة
# وسبعة مداخل» (107: units digit 7 takes the plural «مداخل», unlike the
# 11+ «مدخلا» form) — it does NOT match the general _CLAUSE_RE.
_BREAKS = json.load(open(os.path.join(ROOT, "tmp", "451", "BREAKS_451.json"), encoding="utf-8"))
_BREAKS_450 = json.load(open(os.path.join(ROOT, "tmp", "450", "BREAKS_450.json"), encoding="utf-8"))
assert _BREAKS == _BREAKS_450, "BREAKS_451 must be byte-identical to BREAKS_450 (no new break)"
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
print("FIX4: none (box-death scan: 0 mismatches; 0 ambiguous; 38 no-record hits all verified correct by direct reads of fuller-name/laqab-only governing records)")

# FIX 5 — none this batch: no record has 7 alerts (max 6: 7286/7288/7296/7297;
# the per-record loop below asserts <= 6 and that a 6th alert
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

# FIX 8 — NO covered clause and NO deferred clause this batch (0 covered,
# 0 deferred by name in 451). Assert their absence in every numbering note;
# «مغطى» occurs only inside break #523's clause (target مغطى بالراوي 7219).
for rec in records:
    _num = rec["alerts"][0]
    assert "المداخل المغطاة في الدفعة" not in _num["note"], (rec["n"], "covered clause present")
    assert "مؤجل" not in _num["note"], (rec["n"], "deferred clause present")
print("FIX8: no covered clause (0 covered) and no deferred clause (0 deferred by name) in any note")

# keyed by n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
MAP = {
    7286: (7194, 6479, 7762, 492, 715, 1283), 7287: (7195, 6480, 7763, 492, 715, 1283),
    7288: (7196, 6481, 7764, 492, 715, 1283), 7289: (7197, 6482, 7765, 492, 715, 1283),
    7290: (7198, 6483, 7766, 492, 715, 1283), 7291: (7199, 6484, 7767, 492, 715, 1283),
    7292: (7200, 6485, 7768, 492, 715, 1283), 7293: (7201, 6486, 7769, 492, 715, 1283),
    7294: (7202, 6487, 7770, 492, 715, 1283), 7295: (7203, 6488, 7771, 492, 715, 1283),
    7296: (7204, 6489, 7772, 492, 715, 1283), 7297: (7205, 6490, 7773, 493, 715, 1283),
    7298: (7206, 6491, 7774, 493, 715, 1283), 7299: (7207, 6492, 7775, 493, 715, 1283),
    7300: (7208, 6493, 7776, 493, 715, 1283), 7301: (7209, 6494, 7777, 493, 715, 1283),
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
    # FIX 12 — applied above: 7288's full/rank «ذكره بن حبان» -> «ذكره ابن حبان»;
    # no chain fix this batch (all 16 chains are 3-node hi=1 already).
    assert rec["chain"][rec["hi"]] == rec["name"], (n, "chain centre")
    # History: the draft history span must be the canonical HISTORY_451.
    num = rec["alerts"][0]
    assert num["name"] == "ترقيم تراجم المزي والتقريب", (n, num["name"])
    note = num["note"]
    assert NEW_SENTENCE_7675_STORED_WRONG not in note, (n, "uncorrected 1280 sentence survives")
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    assert s >= 0 and e > s, (n, "history span not found")
    assert note[s:e].rstrip() == HISTORY_451 + " و" or note[s:e].rstrip() == HISTORY_451, (n, "draft history is not canonical HISTORY_451")
    # FIX 2b — rebuild the break span from BREAKS_451.json (canonical
    # cores + distances recomputed for this narrator's entry).
    _s = note.find("والكسر 456")
    _t = note.find("والمدخل قبله", _s)
    assert _s >= 0 and _t > _s, (n, "break span not found")
    _head, _old_span, _tail = note[:_s], note[_s:_t], note[_t:]
    _new_span = fracture_span(entry) + " "
    if _old_span != _new_span:
        print(f"FIX2b {n}: break span unified to BREAKS_451.json canonical text")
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
    # no covered clause and no deferred clause this batch (0 covered,
    # 0 deferred by name); «مغطى» occurs only inside break #523's clause.
    assert "المداخل المغطاة في الدفعة" not in note, (n, "covered clause present")
    assert "مؤجل" not in note, (n, "deferred clause present")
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

# HISTORY_451 identical in all 16 after assembly (span: history start -> first break).
def hist_span(note):
    s = note.find("وكان في أول الدفعة 417")
    e = note.find("الكسر 456")
    return note[s:e]
spans = {hist_span(r["alerts"][0]["note"]) for r in trimmed}
assert len(spans) == 1, f"HISTORY_451 differs across records: {len(spans)} variants"
assert list(spans)[0].rstrip() == HISTORY_451 + " و" or list(spans)[0].rstrip() == HISTORY_451, "history span is not canonical"
print("HISTORY_451 identical in all 16 (HISTORY_450 verbatim)")

out = os.path.join(ROOT, "data", "batch451.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(trimmed, f, ensure_ascii=False, indent=2)
full_out = os.path.join(ROOT, "data", "full_lists_archive", "batch451_full.json")
with open(full_out, "w", encoding="utf-8") as f:
    json.dump(full, f, ensure_ascii=False, indent=2)
print("WROTE", out)
print("WROTE", full_out)
print("ASSEMBLE451 OK")

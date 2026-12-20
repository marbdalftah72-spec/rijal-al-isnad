#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Transform assemble452.py -> assemble453.py with explicit, asserted
replacements. NO chained sed: every replacement is a distinct string with
an asserted occurrence count, and the result is diffed before running.
Run: python3 transform_assemble453.py  (writes assemble453.py)

ORDER: token replacements run FIRST on the original text (whole-file
counts, docstring included); the docstring swap runs LAST, so the new
docstring's own 452-references (previous-breaks file etc.) are not
clobbered by the replacements."""
import sys

SRC = 'assemble452.py'
DST = 'assemble453.py'
src = open(SRC, encoding='utf-8').read()

def rep(old, new, expect=None, label=''):
    global src
    n = src.count(old)
    if expect is not None:
        assert n == expect, f'{label}: expected {expect} occurrences of {old[:70]!r}, found {n}'
    else:
        assert n >= 1, f'{label}: not found: {old[:70]!r}'
    src = src.replace(old, new)
    print(f'OK {label}: {n} x {old[:60]!r}')

# ---- 1. path tokens (whole-file counts; docstring included) ----
rep('"tmp", "452"', '"tmp", "453"', 5, 'tmp452->453')
rep('"tmp", "451"', '"tmp", "452"', 1, 'tmp451->452')
rep('numbering452', 'numbering453', 3, 'numbering452->453')
rep('num452D', 'num453D', 4, 'num452D->453D')
rep('BREAKS_451.json', 'BREAKS_452.json', 2, 'BREAKS_451.json->452')  # docstring 1 + load line 1
rep('BREAKS_452.json', 'BREAKS_453.json', 7, 'BREAKS_452.json->453')  # 5 orig + 2 converted from BREAKS_451.json
# TRAP (batch 453, chained-replacement): the two steps above chain — the
# _BREAKS_451 load line's filename was converted to BREAKS_453.json, but
# the previous batch's file is BREAKS_452.json. Restore it explicitly.
rep('os.path.join(ROOT, "tmp", "452", "BREAKS_453.json")',
    'os.path.join(ROOT, "tmp", "452", "BREAKS_452.json")', 1, 'restore _BREAKS_452 filename')
# TRAP 2 (same class): the "tmp","452"->"tmp","453" step above moved the
# HISTORY_452_STORED load into tmp/453, but HISTORY_452.txt lives in
# tmp/452 (its own batch folder). Restore it explicitly.
rep('HISTORY_452_STORED = open(os.path.join(ROOT, "tmp", "453", "HISTORY_452.txt"), encoding="utf-8").read().strip()',
    'HISTORY_452_STORED = open(os.path.join(ROOT, "tmp", "452", "HISTORY_452.txt"), encoding="utf-8").read().strip()', 1, 'restore HISTORY_452 path')
rep('_BREAKS_451', '_BREAKS_452', 2, '_BREAKS_451->_452')
rep('batch452', 'batch453', 4, 'batch452->453')
rep('ASSEMBLE452 OK', 'ASSEMBLE453 OK', 1, 'ASSEMBLE452->453')
rep('range(7302, 7318)', 'range(7318, 7334)', 2, 'range7302->7318')
rep('range(456, 527)', 'range(456, 528)', 2, 'range456-527->528')
rep('== 71', '== 72', 3, '==71->72')
rep('== 526', '== 527', 2, '==526->527')

# ---- 2. _BREAKS extension assert line (whole line) ----
old_assert = ('assert {k: v for k, v in _BREAKS.items() if int(k) <= 523} == _BREAKS_452, '
              '"BREAKS_452 must extend BREAKS_451 with exactly #524-#526"')
assert old_assert in src, 'extension assert line not found'
src = src.replace(old_assert,
    'assert {k: v for k, v in _BREAKS.items() if int(k) <= 526} == _BREAKS_452, '
    '"BREAKS_453 must extend BREAKS_452 with exactly #527"')
print('OK extension assert line')

# ---- 3. unwritten-clauses comment block ----
old_c = '''# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #524's target
# is new in 451 (7297) and #525's target is new in this batch (7311), so
# neither carries «لم يكتب بعد»; #526's target is a future entry whose
# clause says «يأتي», not «لم يكتب بعد».'''
assert old_c in src, 'unwritten comment not found'
src = src.replace(old_c, '''# «لم يكتب بعد» survives ONLY in #476/#480 (target عبيد الله بن مسلم,
# a later ع-section entry not yet written — correct, carried verbatim)
# and in #520 (target أبو غالب في الكنى, not yet written). #524's target
# is new in 451 (7297) and #525's target is new in 452 (7311); #526's
# target is new in this batch (7331) and #527's target is covered (1525),
# so none of the four carries «لم يكتب بعد».''')
print('OK unwritten comment')

# ---- 4. FIX 4 comment + print ----
old_f4 = '''# FIX 4 — NONE this batch (see header docstring: 9 mismatches all pure
# «ت»-prefix formatting; 0 ambiguous; 12 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 0 mismatches; 0 ambiguous; 35 no-record hits all verified correct by direct reads)")'''
assert old_f4 in src, 'FIX4 block not found'
src = src.replace(old_f4, '''# FIX 4 — NONE this batch (see header docstring: 2 mismatches, both pure
# «ت»-prefix formatting; 0 ambiguous; 34 no-record hits all verified correct
# by direct reads). No box-death edits.
print("FIX4: none (box-death scan: 2 mismatches, pure «ت»-prefix; 0 ambiguous; 34 no-record hits all verified correct by direct reads)")''')
print('OK FIX4 block')

# ---- 5. FIX 5 comment (6-alert list) ----
old_f5 = '''# FIX 5 — none this batch: no record has 7 alerts (max 6: 7304/7305/7307/7308/
# 7309/7310/7311/7314/7315/7316/7317; the per-record loop below asserts <= 6
# and that a 6th alert is the generic «وفيات الصناديق»). No merge is performed.'''
assert old_f5 in src, 'FIX5 block not found'
src = src.replace(old_f5, '''# FIX 5 — none this batch: no record has 7 alerts (max 6: 7318/7321/7325/
# 7328 (after FIX 13)/7330/7331/7333; the per-record loop below asserts <= 6
# and that a 6th alert is the generic «وفيات الصناديق»). No merge is performed.''')
print('OK FIX5 block')

# ---- 6. FIX 12 block + Prophet loop -> FIX 13 block ----
lines = src.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('# FIX 12 — 7311'))
end = next(i for i, l in enumerate(lines) if '(bodies verified by the coordinator).' in l)
assert start < end, (start, end)
FIX13 = '''# FIX 13 — 7328's kunya alert (coordinator decision, assembly_notes_coord.md
# §2.4): the isnad of his hadith in al-Mizzi says «هارون أبو مسلم», but
# neither the Taqrib entry nor the TK head gives him a kunya (field
# «غير مذكورة»). Insert a new alert «كنيته» before the generic last alert
# with the plain-style sentence (no em dash, no guillemets — U+2014 is tofu
# in visible fields). 7328 goes from 5 alerts to 6; the 6th stays generic.
for rec in records:
    if rec["n"] == 7328:
        assert rec["kunya"] == "غير مذكورة", rec["kunya"]
        assert len(rec["alerts"]) == 5, [a["name"] for a in rec["alerts"]]
        assert rec["alerts"][-1]["name"] == "وفيات الصناديق"
        rec["alerts"].insert(-1, {"name": "كنيته",
            "note": "وفي إسناد حديثه عند المزي هارون أبو مسلم ولم تذكر له كنية في مدخل التقريب ولا في رأس الترجمة"})
        print("FIX13 7328: kunya alert inserted (5 -> 6 alerts, generic still last)")
# No record in 453 has النبي محمد / رسول الله as a shaykh (verified by the
# coordinator before assembly) — the 452 FIX 12 precedent does not apply.
for rec in records:
    assert "النبي محمد" not in [x["name"] for x in rec["shuyukh"]], (rec["n"], rec["shuyukh"])
    assert "رسول الله" not in [x["name"] for x in rec["shuyukh"]], (rec["n"], rec["shuyukh"])'''
lines[start:end + 1] = FIX13.split('\n')
src = '\n'.join(lines)
print(f'OK FIX12 block ({end - start + 1} lines) -> FIX13')

# ---- 7. FIX 8 block ----
lines = src.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('# FIX 8 — covered clause present'))
end = next(i for i, l in enumerate(lines) if l.startswith('print("FIX8:'))
assert start < end, (start, end)
FIX8 = '''# FIX 8 — covered clause present for BOTH covered entries (7235 <-1522,
# 7242 <-1433) in every numbering note; deferred clause present for the
# ONE deferred entry (7240 #255) in every numbering note.
COVERED_CLAUSE = ("المداخل المغطاة في الدفعة 7235 هارون بن عبد الله بن مروان الحمال "
                  "مغطى بالراوي 1522 و7242 هارون بن معروف مغطى بالراوي 1433")
DEFERRED_CLAUSE = ("والمؤجل بالاسم في الدفعة 7240 هارون بن مسلم بن هرمز العجلي "
                   "صاحب الحناء المؤجل 255")
for rec in records:
    _num = rec["alerts"][0]
    assert COVERED_CLAUSE in _num["note"], (rec["n"], "covered clause missing")
    if DEFERRED_CLAUSE not in _num["note"]:
        # FIX 8 — parts B/C/D omitted the deferred clause (only part A
        # wrote it); insert it after the covered clause, in part A's
        # position (covered + " و" + deferred + " و" + new-narrator sentence).
        _old = COVERED_CLAUSE + " و"
        assert _num["note"].count(_old) == 1, (rec["n"], "covered clause + separator not found once")
        _num["note"] = _num["note"].replace(_old, _old + DEFERRED_CLAUSE + " و", 1)
        print(f"FIX8 {rec['n']}: deferred clause inserted after covered clause")
    assert DEFERRED_CLAUSE in _num["note"], (rec["n"], "deferred clause missing")
print("FIX8: covered clause present (7235 <-1522, 7242 <-1433) and deferred clause present (7240 #255) in every note")'''
lines[start:end + 1] = FIX8.split('\n')
src = '\n'.join(lines)
print(f'OK FIX8 block ({end - start + 1} lines)')

# ---- 8. MAP dict ----
lines = src.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('MAP = {'))
end = next(i for i in range(start, len(lines)) if lines[i] == '}')
assert start < end, (start, end)
MAP453 = '''MAP = {
    7318: (7228, 6513, 7799, 494, 715, 1286), 7319: (7229, 6514, 7800, 494, 715, 1286),
    7320: (7230, 6515, 7801, 494, 715, 1286), 7321: (7231, 6516, 7802, 494, 715, 1286),
    7322: (7232, 6517, 7804, 494, 715, 1287), 7323: (7233, 6518, 7805, 494, 715, 1287),
    7324: (7234, 6519, 7806, 494, 715, 1287), 7325: (7236, 6521, 7808, 495, 715, 1287),
    7326: (7237, 6522, 7809, 495, 715, 1287), 7327: (7238, 6523, 7810, 495, 715, 1287),
    7328: (7239, 6524, 7811, 495, 715, 1287), 7329: (7241, 6525, 7812, 495, 716, 1287),
    7330: (7243, 6527, 7814, 495, 716, 1287), 7331: (7244, 6528, 7815, 495, 716, 1287),
    7332: (7245, 6529, 7816, 495, 716, 1287), 7333: (7246, 6530, 7817, 495, 716, 1287),
}'''
lines[start:end + 1] = MAP453.split('\n')
src = '\n'.join(lines)
print(f'OK MAP dict ({end - start + 1} lines)')

# ---- 9. HISTORY_453 construction (insert after HISTORY_452 print) ----
anchor = 'print("HISTORY_452 stored == HISTORY_451 + 3 new break sentences")'
assert anchor in src
hist453 = anchor + '''
NEW_SENTENCE_7803 = ("ثم جسم إسلام ويب 7803 وهم هارون بن سليمان بلا رقم ترجمة "
                     "فأزاح إسلام ويب مدخلا واحدا فصارت إسلام ويب تساوي الترجمة زائد 1287 من الترجمة 6517")
NEW_SENTENCE_7240 = ("ثم في الدفعة 453 المدخل 7240 هارون بن مسلم بن هرمز العجلي صاحب الحناء تمييز بلا ترجمة مستقلة في تهذيب الكمال "
                     "أصلا فأزاح الترجمة مدخلا واحدا فصارت الترجمة تساوي المدخل ناقص 716 من المدخل 7241")
HISTORY_453 = HISTORY_452 + " " + NEW_SENTENCE_7803 + " " + NEW_SENTENCE_7240
HISTORY_453_STORED = open(os.path.join(ROOT, "tmp", "453", "HISTORY_453.txt"), encoding="utf-8").read().strip()
assert HISTORY_453_STORED == HISTORY_453, "HISTORY_453 file must equal HISTORY_452 + the 7803 + 7240 sentences"
print("HISTORY_453 stored == HISTORY_452 + 2 new sentences")'''
src = src.replace(anchor, hist453)
print('OK HISTORY_453 construction')

# ---- 10. loop: history-span canonical + sentence asserts ----
rep('    # History: the draft history span must be the canonical HISTORY_452.',
    '    # History: the draft history span must be the canonical HISTORY_453.', 1, 'loop history comment')
rep('assert note[s:e].rstrip() == HISTORY_452 + " و" or note[s:e].rstrip() == HISTORY_452, (n, "draft history is not canonical HISTORY_452")',
    'assert note[s:e].rstrip() == HISTORY_453 + " و" or note[s:e].rstrip() == HISTORY_453, (n, "draft history is not canonical HISTORY_453")', 1, 'loop history assert')
rep('    assert NEW_SENTENCE_7795 in note, (n, "no #526 history sentence")',
    '    assert NEW_SENTENCE_7795 in note, (n, "no #526 history sentence")\n'
    '    assert NEW_SENTENCE_7803 in note, (n, "no #527 history sentence")\n'
    '    assert NEW_SENTENCE_7240 in note, (n, "no 7240 deferred history sentence")', 1, 'new sentence asserts')
old_cd = '''    # covered clause present for BOTH covered entries (7221 <-1525,
    # 7225 <-773); no deferred clause this batch (0 deferred by name).
    assert COVERED_CLAUSE in note, (n, "covered clause missing")
    assert "مؤجل" not in note, (n, "deferred clause present")'''
assert old_cd in src, 'loop covered/deferred block not found'
src = src.replace(old_cd, '''    # covered clause present for BOTH covered entries (7235 <-1522,
    # 7242 <-1433); deferred clause present for the ONE deferred entry
    # (7240 #255).
    assert COVERED_CLAUSE in note, (n, "covered clause missing")
    assert DEFERRED_CLAUSE in note, (n, "deferred clause missing")''')
print('OK loop covered/deferred asserts')

# ---- 11. final history-span section ----
rep('# HISTORY_452 identical in all 16 after assembly (span: history start -> first break).',
    '# HISTORY_453 identical in all 16 after assembly (span: history start -> first break).', 1, 'final history comment')
rep('assert len(spans) == 1, f"HISTORY_452 differs across records: {len(spans)} variants"',
    'assert len(spans) == 1, f"HISTORY_453 differs across records: {len(spans)} variants"', 1, 'final spans assert')
rep('assert list(spans)[0].rstrip() == HISTORY_452 + " و" or list(spans)[0].rstrip() == HISTORY_452, "history span is not canonical"',
    'assert list(spans)[0].rstrip() == HISTORY_453 + " و" or list(spans)[0].rstrip() == HISTORY_453, "history span is not canonical"', 1, 'final span assert')
rep('print("HISTORY_452 identical in all 16 (HISTORY_451 + 3 sentences)")',
    'print("HISTORY_453 identical in all 16 (HISTORY_452 + 2 sentences)")', 1, 'final history print')

# ---- 12. docstring swap (LAST) ----
parts = src.split('"""', 2)
assert len(parts) == 3
NEW_DOC = '''assemble453.py — assembles data/batch453.json + data/full_lists_archive/batch453_full.json
from the four part drafts (A: 7318-7321, B: 7322-7325, C: 7326-7329, D: 7330-7333).

Composition (tmp/453/survey453.md, surveyor-verified by direct reads + live
heads; coordinator re-verifies at audit): entries 7228-7246 (19 named entries)
= 16 new (7318-7333) + 2 covered (7235 هارون بن عبد الله بن مروان الحمال
<-1522; 7242 هارون بن معروف <-1433) + 1 deferred by name #255 (7240 هارون
بن مسلم بن هرمز العجلي صاحب الحناء).
Offsets from live heads: TK = entry-715 for entries 7228-7240, then -716
from entry 7241 (deferred 7240); IW = TK+1286 to TK 6516, then +1287 from
TK 6517 (break #527); Shamela 494 (7228-7234), 495 (7235-7246).
One new break in 453: #527 (IW 7803, وهم هارون بن سليمان — target هارون
بن إسحاق الهمداني 1525, covered in 452). Live IW heads 7799-7817
consecutive TK 6513-6530 apart from that break page, no NONE/BLOCKED.
Boundary 454 settled in survey453.md (survey454.md already written): 16
entries 7247-7262 = 16 new 7334-7349 + 0 covered + 0 deferred by name
(first estimate; coverage of 7248-7262 checked in survey 454).
Deferrals after 453: 253 active, next #256 (252 after 452 + #255 here).

Numbering: HISTORY_453 = HISTORY_452 + 2 sentences (break #527; deferred
7240; stored file tmp/453/HISTORY_453.txt asserted byte-identical to the
constructed text). Break clauses rebuilt from tmp/453/BREAKS_453.json
directly (FIX 2b, 441 precedent); the file extends BREAKS_452.json with
exactly #527 (72 items, keys 456-527). «لم يكتب بعد» survives only in
#476/#480/#520 (correct, carried verbatim); #526's target is new in this
batch (7331), #527's target is covered (1525), so neither carries
«لم يكتب بعد».
dist_phrase is imported from tmp/453/D/numbering453.py (arwords to 999 with
the «ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches — break 456 lies up to 824
entries before entry 7246). D's numbering453.py asserts the CORRECTED #525
clause («في الجزء ج»); the assembler rebuilds break clauses from the JSON
directly, so the corrected text reaches all 16 notes.

FIX 4 (assembler): NONE this batch — the coordinator's systematic box-death
scan (tmp/453/boxdeath_check453.py, mains-only universe): 2 mismatches, both
pure «ت»-prefix formatting (7327 النسائي «ت 303 هـ» vs governing 61 «303 هـ»;
7329 أبو حاتم الرازي «ت 277 هـ» vs governing 63 «277 هـ»); 0 ambiguous;
34 no-record hits, ALL verified correct by direct reads (18 by subsequence
match to a governing record with the same death; 16 famous non-Taqrib
figures — critics/authors — confirmed by direct record reads and by the
overwhelming-majority box forms documented in the part notes, incl. عمرو
بن مرة «116 هـ» 70 vs «118 هـ» 34). 452 precedent, no value difference.

FIX 13 (assembler): ONE data addition, decided by the coordinator before
assembly (assembly_notes_coord.md §2.4): 7328's kunya question — the isnad
of his hadith in al-Mizzi says «هارون أبو مسلم», but neither the Taqrib
entry nor the TK head gives him a kunya (field «غير مذكورة»). A new alert
«كنيته» is inserted before the generic last alert with the sentence
«وفي إسناد حديثه عند المزي هارون أبو مسلم ولم تذكر له كنية في مدخل
التقريب ولا في رأس الترجمة» — written in the book's plain alert style
(no em dash, no guillemets: U+2014 is tofu in visible fields, and the
part drafts carry no «» anywhere). 7328 now has 6 alerts, the 6th still
the generic «وفيات الصناديق».
FIX 10 (assembler): NOT needed this batch — HISTORY_453.txt is HISTORY_452
+ 2 sentences; the assembler asserts the stored file equals the
constructed text.

Coordinator notes (for the audit, NOT assembly blockers — verify453 will check):
- Part agents' jarh counts are NOT copied — recount at audit from full
  field reads (438 lesson). SETTLED AT ASSEMBLY, to be confirmed at audit:
  bare «ذكره ابن حبان في كتاب الثقات» with no other critic is FORMULATED —
  so 7319, 7323, 7326 are FORMULATED. 7324's jarh stays «غير مذكور».
  Expected audit tallies (from full field reads): jarh 12 literal / 3
  formulated / 1 not mentioned; hadith 3 with text (7321, 7322, 7328) /
  2 by topic (7323, 7329) / 11 without; deaths 5 numeric (7320: 253,
  7322: قبل 220, 7325: 142, 7331: 248, 7332: 253) / 0 textual / 11 not
  mentioned.
- Numbering notes carry 72 breaks (#456-#527); history is the canonical
  HISTORY_453 in all 16. Covered clause present in every note (7235
  <-1522, 7242 <-1433); deferred clause present in every note (7240
  #255); «مغطى» occurs in the covered clause and inside break #527's
  clause (target 1525).
- 7320's city «مصر» kept (Taqrib «نزيل مصر»); 7328's kunya «غير مذكورة»
  kept + FIX 13 alert; «الحسن بن قيس الرازيون» already singular
  «الحسن بن قيس الرازي» in part D's draft (verified: 0 occurrences of
  «الرازيون» in all four drafts); 7330 المروزي/الرازي documented; 7324
  kunya follows the body (أبو موسى) with the Taqrib split (أبو محمد) in
  its own alert; 7329 «وزير المهدي» is the father's, in its own alert.
- Survey corrections (coordinator-verified from live bodies): 7320
  talamid 30 not «نحو 29»; 7325 talamid 23 not 24; 7322 talamid 3 not 4;
  7332 talamid 39 not «نحو 40»; 7333 shuyukh 28 / talamid 29 (not 29/31).
- Tail form: the survey-literal tail («والأجسام حية من مسح 453 ونص التقريب
  حي من الشاملة 494 و495») in all 16 notes (Shamela page varies 494 /
  494 و495 / 495 by narrator).
'''
src = parts[0] + '"""' + NEW_DOC + '"""' + parts[2]
print('OK docstring replaced (last)')

# ---- 13. residual checks ----
# Old tokens that must be GONE from CODE (comments/docstring may carry
# legitimate historical references to 452's data — those are listed below).
open(DST, 'w', encoding='utf-8').write(src)
print('WROTE', DST, len(src), 'chars (pre-check)')
import subprocess
for bad in ('numbering452', 'num452D', 'BREAKS_451', '"tmp", "451"',
            'batch452', 'ASSEMBLE452', 'range(7302', '== 71', '== 526',
            '7221', '7225'):
    assert bad not in src, f'residual old token: {bad}'
# '7311'/'7302'/'7317': allowed ONLY as historical comment references.
# Print every occurrence with its line for review.
for tok in ('7311', '7302', '7317'):
    for i, line in enumerate(src.split('\n'), 1):
        if tok in line:
            print(f'  residual {tok} line {i}: {line.strip()[:110]}')
print('OK no residual old tokens in code (checked list)')
for good in ('assemble453', 'HISTORY_453', 'BREAKS_453', '7318', '7333', '7240',
             'DEFERRED_CLAUSE', 'FIX13', '7328'):
    assert good in src, f'missing expected token: {good}'
print('OK expected new tokens present')

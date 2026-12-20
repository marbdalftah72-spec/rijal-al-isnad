#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Transform verify452.py -> verify453.py (discovery mode: exception sets
start EMPTY; the verify run adjudicates each flag by direct read and the
sets are filled in verify453.py afterwards, per the batch workflow).
Run: python3 transform_verify453.py  (writes verify453.py)"""
import sys

SRC = 'verify452.py'
DST = 'verify453.py'
src = open(SRC, encoding='utf-8').read()

def rep(old, new, expect=None, label=''):
    global src
    n = src.count(old)
    if expect is not None:
        assert n == expect, f'{label}: expected {expect}, found {n}: {old[:70]!r}'
    else:
        assert n >= 1, f'{label}: not found: {old[:70]!r}'
    src = src.replace(old, new)
    print(f'OK {label}: {n}')

def rep_line(prefix, new_line, label=''):
    """Replace the single line starting with `prefix` (whole line)."""
    global src
    lines = src.split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, f'{label}: expected 1 line starting {prefix!r}, found {len(idx)}'
    lines[idx[0]] = new_line
    src = '\n'.join(lines)
    print(f'OK {label}')

rep('"""Independent coordinator verification for batch 452 (adapted from verify451.py)."""',
    '"""Independent coordinator verification for batch 453 (adapted from verify452.py)."""', 1, 'docstring')
rep("data/batch452.json", "data/batch453.json", 1, 'trimmed path')
rep("batch452_full.json", "batch453_full.json", 1, 'full path')
rep("EXPECTED_452 = [7302, 7303, 7304, 7305, 7306, 7307, 7308, 7309, 7310, 7311, 7312, 7313, 7314, 7315, 7316, 7317]  # batch 452 as assembled: 16 new 7302-7317 sequential, no vacancy",
    "EXPECTED_453 = [7318, 7319, 7320, 7321, 7322, 7323, 7324, 7325, 7326, 7327, 7328, 7329, 7330, 7331, 7332, 7333]  # batch 453 as assembled: 16 new 7318-7333 sequential, no vacancy", 1, 'EXPECTED list')
rep("EXPECTED_452", "EXPECTED_453", 2, 'EXPECTED refs')
rep_line('BRACKET_OK = ',
    "BRACKET_OK = set()  # (coordinator, batch 453): DISCOVERY RUN — filled after the first verify run; any bracket hit in a `full` field must be verified verbatim Taqrib from the live Shamela text before excepting (452 precedent: 5 bracketed full fields, all verbatim).",
    'BRACKET_OK reset')
rep('(coordinator, batch 452): DISCOVERY RUN — filled after the first verify run; any colon hit',
    '(coordinator, batch 453): DISCOVERY RUN — filled after the first verify run; any colon hit', 1, 'COLON_OK comment')
rep('(coordinator, batch 452): DISCOVERY RUN — filled after the first verify run.',
    '(coordinator, batch 453): DISCOVERY RUN — filled after the first verify run.', 1, 'PAREN_OK comment')
rep('(coordinator, batch 452): DISCOVERY RUN — widest title measured below; WIDTH_OK filled after.',
    '(coordinator, batch 453): DISCOVERY RUN — widest title measured below; WIDTH_OK filled after.', 1, 'WIDTH_OK comment')
rep('(coordinator, batch 452): DISCOVERY RUN — filled after measuring chain-title widths',
    '(coordinator, batch 453): DISCOVERY RUN — filled after measuring chain-title widths', 1, 'WIDTH_OK set comment')
rep('(coordinator, batch 452): DISCOVERY RUN — filled only if a dropped non-thabit needs an exception after reading the part reports and the live bodies (assemble: no dropped-non-thabit NOTE printed — none expected).',
    '(coordinator, batch 453): DISCOVERY RUN — filled only if a dropped non-thabit needs an exception after reading the part reports and the live bodies (assemble: no dropped-non-thabit NOTE printed — none expected).', 1, 'DROPPED_NONTHABIT_OK comment')
rep('(coordinator, batch 452): DISCOVERY RUN — filled only if a chain head outside the boxes needs an exception after reading the part reports.',
    '(coordinator, batch 453): DISCOVERY RUN — filled only if a chain head outside the boxes needs an exception after reading the part reports.', 1, 'exempt_chain comment')
rep_line('ALLOWED_DUPES = ',
    "ALLOWED_DUPES = {frozenset({'هارون ابن سعد'})}  # (coordinator, batch 453): BY DESIGN tamyiz pair — 7318 هارون بن سعد صاحب راية علي (entry 7228, TK 6513, كوفي مجهول الثالثة) vs 7319 هارون بن سعد المدني مولى قريش (entry 7229, TK 6514, مقبول السابعة); distinct Taqrib entries, differing full fields, independent numbered TK tarjamas, both marked تمييز in Taqrib itself; mutual tamyiz alerts in both records (survey453.md §82-83; batch-256 precedent عباد بن يوسف 4149/4150). The other same-first-name narrators differ in normalized name (صالح التيمي vs الهمداني; موسى بن حيان vs بن أبي علقمة vs الأزدي).",
    'ALLOWED_DUPES 453 pair')
rep('# Exclude this batch itself (batch452.json and any batch452_part*.json).',
    '# Exclude this batch itself (batch453.json and any batch453_part*.json).', 1, 'self-exclusion comment')
rep("int(m.group(1)) == 452", "int(m.group(1)) == 453", 1, 'self-exclusion code')
rep_line('SUBSEQ_ALLOW = ',
    "SUBSEQ_ALLOW = set()  # (coordinator, batch 453): DISCOVERY RUN — filled after the first verify run; every flagged pair adjudicated by DIRECT READ of the prior record in its MAIN batch file + its audit line (384/395 rules) before excepting.",
    'SUBSEQ_ALLOW reset')
rep_line('# 7) Rank/tabaqa/full vs Taqrib norm text ',
    "# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7228-7246; 2 covered 7235 <-1522, 7242 <-1433; 1 deferred by name #255; 1 new break #527)",
    'step 7 header')
rep_line('entry_of = ',
    "entry_of = {7318: 7228, 7319: 7229, 7320: 7230, 7321: 7231, 7322: 7232, 7323: 7233, 7324: 7234, 7325: 7236, 7326: 7237, 7327: 7238, 7328: 7239, 7329: 7241, 7330: 7243, 7331: 7244, 7332: 7245, 7333: 7246}  # batch 453 composition (survey453.md, coordinator-verified by direct reads): sweep entries 7228-7246 (19 named entries): 16 new 7318-7333 sequential, no vacancy + 2 covered (7235 <-1525, 7242 <-1433) + 1 deferred by name #255 + 1 new break (#527); TK = entry -715 for entries 7228-7240, then -716 from 7241; IW = TK +1286 to TK 6516, +1287 from TK 6517; Shamela 494 (7228-7234), 495 (7235-7246); active deferrals 253 after 453 (next #256). HISTORY_453 = HISTORY_452 + 2 sentences.",
    'entry_of')
rep_line('LIVE_ENTRIES = ',
    "LIVE_ENTRIES = {}  # (coordinator, batch 453): DISCOVERY RUN — filled only if the norm dump cuts an entry at a '][' referral marker (452 precedent: 3 referral-carrying full fields, verbatim from live Shamela).",
    'LIVE_ENTRIES reset')
rep_line('LIVE_SYMBOLS = ',
    "LIVE_SYMBOLS = {}  # (coordinator, batch 453): DISCOVERY RUN — one entry per LIVE_ENTRIES key; trailing symbol sequence of the live text.",
    'LIVE_SYMBOLS reset')
rep('(coordinator, batch 452): no occurrence expected (all ranks worded in their Taqrib entries).',
    '(coordinator, batch 453): no occurrence expected (all ranks worded in their Taqrib entries).', 1, 'RANK_HEAD_ONLY comment')
rep('(coordinator, batch 452): no occurrence expected.', '(coordinator, batch 453): no occurrence expected.', 2, 'RANK_WORD_OK/TK_BODY comments')
rep('(coordinator, batch 452): no occurrence — no narrator\'s rank is «مختلف في صحبته».',
    '(coordinator, batch 453): no occurrence — no narrator\'s rank is «مختلف في صحبته».', 1, 'RANK_DIFF_COMPANIONSHIP comment')
rep("print('VERIFY452 OK')", "print('VERIFY453 OK')", 1, 'final print')

# residual checks: no '452' may remain except in retained-history comments
# about earlier batches (batch 445/447/448 precedents etc. are fine) and the
# docstring-adaptation note. The dangerous ones are code references.
for bad in ('batch452', 'EXPECTED_452', 'VERIFY452', '== 452', '7302', '7317'):
    assert bad not in src, f'residual old token: {bad}'
print('OK no residual old code tokens')
for good in ('batch453', 'EXPECTED_453', 'VERIFY453', '== 453', '7318', '7333'):
    assert good in src, f'missing expected token: {good}'
print('OK expected new tokens present')

open(DST, 'w', encoding='utf-8').write(src)
print('WROTE', DST, len(src), 'chars')

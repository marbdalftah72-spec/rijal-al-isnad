#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Transform tmp/452/audit_checks452.py -> tmp/453/audit_checks453.py.
Run from ~/workspace/rijal_isnad: python3 transform_audit_checks453.py"""
import sys

SRC = 'tmp/452/audit_checks452.py'
DST = 'tmp/453/audit_checks453.py'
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

# 1. docstring (first """...""" block)
parts = src.split('"""', 2)
assert len(parts) == 3
NEW_DOC = '''Coordinator audit checks for batch 453 (independent of the parts):
1) numbering-alert arithmetic for all 16 records (numbers, offsets,
   neighbours, covered citations, break IW pages/positions/distances);
2) jarh/hadith phrase presence against the live IW bodies;
3) tofu code-point count in visible fields;
4) centre-node name wrap measurement with render.py's own wrap().
Fresh script for 453 (modelled on audit_checks452.py). 1 new break in 453
(#527); 2 covered entries in range (7235 <-1522, 7242 <-1433); 1 deferred
by name in range (#255, 7240); active deferrals 253 after 453 (next #256).
arnum() covers to 999 («ستمئة»/«سبعمئة»/«ثمانمئة»/«تسعمئة» branches) —
break 456 is now up to 824 entries before the 453 narrators; all 16 records
have TK numbers in 453 (no wahm-body branch). MAP verified against
survey453.md + the numbering notes in batch453.json + the live Shamela texts
(494 covers 7228-7234, 495 covers 7235-7246). Assembler FIX 2b (coordinator):
break clauses rebuilt from BREAKS_453.json; FIX 4 none (2 mismatches, both
pure «ت»-prefix; 0 ambiguous; 34 no-record hits all verified correct by
direct reads); FIX 6 none (no box reorder — all boxes already in al-Mizzi
order); FIX 7 guard only; FIX 8 deferred clause inserted after the covered
clause in 12 notes (parts B/C/D had omitted it; only part A wrote it);
FIX 9 none (all four parts wrote dicts); FIX 10 NOT needed (HISTORY_453.txt
is HISTORY_452 + 2 sentences); FIX 13 (coordinator): 7328's kunya alert
«كنيته» inserted before the generic last alert (isnad «هارون أبو مسلم»,
no kunya in Taqrib entry or TK head; plain-style sentence, no em dash);
the survey file itself was NOT edited; audit_checks verifies the ASSEMBLED
notes. Numbering phrases expected: 72 breaks x 16 records = 1152 (the
coordinator's earlier "1088" note was a slip — verify empirically).'''
src = parts[0] + '"""' + NEW_DOC + '"""' + parts[2]
print('OK docstring replaced')

# 2. batch paths
rep("data/batch452.json", "data/batch453.json", 1, 'trimmed path')
rep("batch452_full.json", "batch453_full.json", 1, 'full path')

# 3. bodies loads (2 lines -> 3 lines)
old_bodies = """bodies.update(json.load(open(f'{root}/tmp/452/bodies_7778_7779.json', encoding='utf-8')))  # IW 7778-7779: 452 narrators 7302-7303 (live fetch in survey 452)
bodies.update(json.load(open(f'{root}/tmp/452/bodies_7780_7798.json', encoding='utf-8')))  # IW 7780-7798: 452 narrators 7304-7317 + break pages 7781/7789/7795 + covered heads 7791/7796 (live fetch in survey 452)"""
assert old_bodies in src, 'bodies block not found'
src = src.replace(old_bodies, """bodies.update(json.load(open(f'{root}/tmp/453/bodies_7799_7800.json', encoding='utf-8')))  # IW 7799-7800: 453 narrators 7318-7319 (live fetch in survey 453)
bodies.update(json.load(open(f'{root}/tmp/453/bodies_7801_7816.json', encoding='utf-8')))  # IW 7801-7816: 453 narrators 7320-7332 + break page 7803 + covered heads 7808/7812 (live fetch in survey 453)
bodies.update(json.load(open(f'{root}/tmp/453/bodies_7801_7818.json', encoding='utf-8')))  # IW 7801-7818: same range + 7333 (7817) + boundary 7818 (live fetch in survey 453)""")
print('OK bodies loads')

# 4. MAP dict (line-span replacement; the MAP closing brace shares its line
# with the BREAKS comment in the 452 file, so consume that line too and
# re-emit the comment on its own line)
lines = src.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('MAP = {'))
end = next(i for i in range(start, len(lines)) if lines[i].startswith('}# break:'))
assert start < end, (start, end)
MAP453 = '''MAP = {  # n: (entry, TK, IW, Shamela, IW-offset) — coordinator-verified vs survey453.md MAP + batch453.json numbering notes + live heads
    7318: (7228, 6513, 7799, 494, 1286), 7319: (7229, 6514, 7800, 494, 1286),
    7320: (7230, 6515, 7801, 494, 1286), 7321: (7231, 6516, 7802, 494, 1286),
    7322: (7232, 6517, 7804, 494, 1287), 7323: (7233, 6518, 7805, 494, 1287),
    7324: (7234, 6519, 7806, 494, 1287), 7325: (7236, 6521, 7808, 495, 1287),
    7326: (7237, 6522, 7809, 495, 1287), 7327: (7238, 6523, 7810, 495, 1287),
    7328: (7239, 6524, 7811, 495, 1287), 7329: (7241, 6525, 7812, 495, 1287),
    7330: (7243, 6527, 7814, 495, 1287), 7331: (7244, 6528, 7815, 495, 1287),
    7332: (7245, 6529, 7816, 495, 1287), 7333: (7246, 6530, 7817, 495, 1287),
}
# break: (IW page, last entry before, first entry after)'''
lines[start:end + 1] = MAP453.split('\n')
src = '\n'.join(lines)
print(f'OK MAP dict ({end - start + 1} lines)')

# 5. BREAKS: add #527
rep("          526: (7795, 7224, 7225),}",
    "          526: (7795, 7224, 7225),\n          527: (7803, 7231, 7232),}", 1, 'BREAKS +527')

# 6. COVERED
rep("COVERED = {7221: 1525, 7225: 773}", "COVERED = {7235: 1522, 7242: 1433}", 1, 'COVERED')

# 7. arnum max-distance comment
rep("    # (coordinator, batch 452): 700-999 — numbering452.py's dist_phrase covers\n    # to 999 («سبعمئة»/«ثمانمئة»/«تسعمئة»); max distance in this batch is 805\n    # (break 456 before entry 7227), so the 700 branch is LIVE.",
    "    # (coordinator, batch 453): 700-999 — numbering453.py's dist_phrase covers\n    # to 999 («سبعمئة»/«ثمانمئة»/«تسعمئة»); max distance in this batch is 824\n    # (break 456 before entry 7246), so the 700 and 800 branches are LIVE.",
    1, 'arnum comment')

# residual checks
for bad in ('batch452', '452 narrators', 'tmp/452', '7302', '7317', '7221'):
    assert bad not in src, f'residual old token: {bad}'
# NOTE: '7225' legitimately remains — it is break #526's first-after entry
# in the BREAKS table (7795, 7224, 7225), not the 452 covered entry.
print('OK no residual old tokens')
for good in ('batch453', 'tmp/453', '7318', '7333', '527: (7803, 7231, 7232)', '7235: 1522'):
    assert good in src, f'missing expected token: {good}'
print('OK expected new tokens present')

open(DST, 'w', encoding='utf-8').write(src)
print('WROTE', DST, len(src), 'chars')

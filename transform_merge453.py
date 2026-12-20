#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Transform build_new32_452.py -> build_new32_453.py and
merge_452_pdfunite.py -> merge_453_pdfunite.py with explicit, asserted
replacements. ORDER MATTERS (chained-rename trap, batch 445): replace the
DESTINATION number first (_7317 -> _7333), then the BASE number
(_7301 -> _7317) — never the reverse.
Run: python3 transform_merge453.py  (writes both files)"""
import sys

# ---------- build_new32 ----------
src = open('build_new32_452.py', encoding='utf-8').read()

def rep(s, old, new, expect=None, label=''):
    n = s.count(old)
    if expect is not None:
        assert n == expect, f'{label}: expected {expect}, found {n}: {old[:70]!r}'
    else:
        assert n >= 1, f'{label}: not found: {old[:70]!r}'
    return s.replace(old, new)

src = rep(src, 'Batch 452 appendix build (quota-safe): build the 32 new pages\n(narrators 7302-7317)',
          'Batch 453 appendix build (quota-safe): build the 32 new pages\n(narrators 7318-7333)', 1, 'b32 docstring head')
src = rep(src, 'LIST CHECKED against batch composition 2026-12-09: [7302-7317] = the 16 new\nnarrators of batch 452 (entries 7210-7227; 2 covered 7221/7225; 0 deferred by name;\n3 new breaks #524/#525/#526; NO vacant number; composition confirmed from\ndata/audit_batch452.md before running, and the list is asserted against\ndata/batch452.json itself below).',
          'LIST CHECKED against batch composition 2026-12-09: [7318-7333] = the 16 new\nnarrators of batch 453 (entries 7228-7246; 2 covered 7235/7242; 1 deferred by name\n#255; 1 new break #527; NO vacant number; composition confirmed from\ndata/audit_batch453.md before running, and the list is asserted against\ndata/batch453.json itself below).', 1, 'b32 docstring list')
src = rep(src, 'new32_cum_7317.pdf / new32_phone_7317.pdf',
          'new32_cum_7333.pdf / new32_phone_7333.pdf', 1, 'b32 appendix names doc')
src = rep(src, 'python3 build_new32_452.py', 'python3 build_new32_453.py', 1, 'b32 usage')
src = rep(src, "data/batch452.json", "data/batch453.json", 1, 'b32 data path')
src = rep(src, 'assert nums == [7302,7303,7304,7305,7306,7307,7308,7309,7310,7311,7312,7313,7314,7315,7316,7317], nums',
          'assert nums == [7318,7319,7320,7321,7322,7323,7324,7325,7326,7327,7328,7329,7330,7331,7332,7333], nums', 1, 'b32 nums assert')
src = rep(src, "'/var/tmp/new32_cum_7317.pdf'", "'/var/tmp/new32_cum_7333.pdf'", 1, 'b32 cum app')
src = rep(src, "'/var/tmp/new32_phone_7317.pdf'", "'/var/tmp/new32_phone_7333.pdf'", 1, 'b32 phone app')
src = rep(src, "print('BUILD_NEW32_452 OK')", "print('BUILD_NEW32_453 OK')", 1, 'b32 final print')
for bad in ('452', '7302', '7317'):
    assert bad not in src, f'b32 residual: {bad}'
open('build_new32_453.py', 'w', encoding='utf-8').write(src)
print('WROTE build_new32_453.py', len(src), 'chars')

# ---------- merge ----------
src = open('merge_452_pdfunite.py', encoding='utf-8').read()
# 1. DESTINATION number first (_7317 -> _7333), then BASE (_7301 -> _7317).
src = rep(src, '_7317', '_7333', None, 'm destination 7317->7333')
src = rep(src, '_7301', '_7317', None, 'm base 7301->7317')
src = rep(src, 'merge_452_pdfunite.py', 'merge_453_pdfunite.py', 1, 'm usage name')
src = rep(src, 'Merge batch-452 appendix into _7333 (batch 452 on the DELIVERED _7317 base).',
          'Merge batch-453 appendix into _7333 (batch 453 on the DELIVERED _7317 base).', 1, 'm docstring head')
src = rep(src, 'python3 merge_452_pdfunite.py cum|phone',
          'python3 merge_453_pdfunite.py cum|phone', 1, 'm usage')
src = rep(src, "Builds _7333 from the DELIVERED _7317 pair in\ngoal files (14,422 pages) — batch 451 delivered 2026-12-09 by the serial\nverification run (16 new 7286-7301; 0 covered; 0 deferred by name;\n0 new breaks; audit_batch451.md; md5s measured by that run from the\nfiles on disk via pdfinfo + md5sum, and RE-MEASURED by this run before merging).",
          "Builds _7333 from the DELIVERED _7317 pair in\ngoal files (14,454 pages) — batch 452 delivered 2026-12-09 by the serial\nverification run (16 new 7302-7317; 2 covered; 0 deferred by name;\n3 new breaks #524/#525/#526; audit_batch452.md; md5s measured by that run\nfrom the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run\nbefore merging).", 1, 'm docstring base')
src = rep(src, 'BASE IS THE _7317 PAIR **AS DELIVERED**:',
          'BASE IS THE _7317 PAIR **AS DELIVERED**:', 1, 'm base header')
src = rep(src, 'expected md5s below — measured by the 451 run from the files on disk\n(2026-12-09, before merging), to be RE-MEASURED by this run before merging;',
          'expected md5s below — measured by the 452 run from the files on disk\n(2026-12-09, before merging), to be RE-MEASURED by this run before merging;', 1, 'm md5 provenance')
src = rep(src, "  cum   5382e60a2adecbbd1c1d6e00537588b5 (4,497,325,418 bytes, 14,422 pp)\n  phone 95472a6de7c16684fe580fac7c004a03 (2,427,626,857 bytes, 14,422 pp)",
          "  cum   62c98105ff122544003a9dbe15a95ec2 (4,507,344,846 bytes, 14,454 pp)\n  phone d439f075a646d7b8e2954f1c0401c5d3 (2,433,036,037 bytes, 14,454 pp)", 1, 'm base md5s')
src = rep(src, "Batch 452: 16 new narrators (7302-7317, sequential, NO vacant number);\n2 covered in range (7221 <-1525, 7225 <-773); 0 deferred by name in range;\nactive deferrals 252 after 452 (next #255);\n3 new breaks #524/#525/#526 (BREAKS_452 = 71 items #456-#526);\njarh/hadith/deaths counted by the coordinator at audit and re-counted by\nthis run from the full fields (11/1/4, 3/5/8, 5/3/8);\nverified independently by this run (validate + scan + verify452 green,\naudit_checks452 0 numbering violations; assembly fix FIX 12 documented in\naudit_batch452.md — 7311's chain drops the Prophet, shuyukh=[] hi=0).",
          "Batch 453: 16 new narrators (7318-7333, sequential, NO vacant number);\n2 covered in range (7235 <-1522, 7242 <-1433); 1 deferred by name in range\n(#255, 7240 هارون بن مسلم بن هرمز العجلي صاحب الحناء);\nactive deferrals 253 after 453 (next #256);\n1 new break #527 (BREAKS_453 = 72 items #456-#527);\njarh/hadith/deaths counted by the coordinator at audit and re-counted by\nthis run from the full fields (12/3/1, 3/2/11, 5/0/11);\nverified independently by this run (validate: 2 errors only, the adjudicated\nهارون بن سعد tamyiz triple; scan + verify453 green, audit_checks453 0\nnumbering violations; assembly fixes FIX 8 + FIX 13 documented in\naudit_batch453.md — deferred clause inserted in 12 notes; 7328 kunya alert).", 1, 'm composition')
src = rep(src, 'total = 14454  # 14422 + 32 (16 narrators x 2)',
          'total = 14486  # 14454 + 32 (16 narrators x 2)', 1, 'm total')
src = rep(src, "    'cum': '5382e60a2adecbbd1c1d6e00537588b5',\n    'phone': '95472a6de7c16684fe580fac7c004a03',",
          "    'cum': '62c98105ff122544003a9dbe15a95ec2',\n    'phone': 'd439f075a646d7b8e2954f1c0401c5d3',", 1, 'm BASE_MD5 dict')
src = rep(src, "# NOTE: _7317 md5s measured by the 451 run from the delivered pair on disk",
          "# NOTE: _7317 md5s measured by the 452 run from the delivered pair on disk", 1, 'm md5 note')
src = rep(src, '  the goal files hold the _7285 AND _7317 pairs; the _7317 base pair MUST\n  NEVER be deleted before both merges complete (batch-402 lesson). If the\n  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair\n  WITH actual content EXCEPT the base _7317 (check du, not the list — many\n  old trash entries are empty shells; per AGENTS.md batch 393: when headroom\n  is ~0, TWO oldest pairs may be needed). NEVER delete the _7317 base pair;\n  the _7285 pair may be deleted FIRST (it is the oldest pair with content,\n  fully inside _7317 by construction). Delete only one pair at a time, with a\n  re-test between.',
          '  the goal files hold the _7301 AND _7317 pairs; the _7317 base pair MUST\n  NEVER be deleted before both merges complete (batch-402 lesson). If the\n  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair\n  WITH actual content EXCEPT the base _7317 (check du, not the list — many\n  old trash entries are empty shells; per AGENTS.md batch 393: when headroom\n  is ~0, TWO oldest pairs may be needed). NEVER delete the _7317 base pair;\n  the _7301 pair may be deleted FIRST (it is the oldest pair with content,\n  fully inside _7317 by construction). Delete only one pair at a time, with a\n  re-test between.', 1, 'm quota note')
src = rep(src, 're-verify\n  their presence before each merge; if missing, re-run build_new32_452.py.',
          're-verify\n  their presence before each merge; if missing, re-run build_new32_453.py.', 1, 'm appendix note')
for bad in ('merge_452', 'build_new32_452', 'batch 452', 'audit_batch452', 'verify452',
            'audit_checks452', '5382e60a2adecbbd1c1d6e00537588b5',
            '95472a6de7c16684fe580fac7c004a03', '14454', '_7301', 'FIX 12'):
    assert bad not in src, f'm residual: {bad}'
for good in ('merge_453', '_7333', '_7317', '62c98105ff122544003a9dbe15a95ec2',
             'd439f075a646d7b8e2954f1c0401c5d3', '14486', 'FIX 13'):
    assert good in src, f'm missing: {good}'
open('merge_453_pdfunite.py', 'w', encoding='utf-8').write(src)
print('WROTE merge_453_pdfunite.py', len(src), 'chars')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-428 appendix into _6933 (batch 428 on the DELIVERED _6917 base).
Usage: python3 merge_428_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6933 from the DELIVERED _6917 pair in
goal files (13,654 pages) — batch 427 delivered 2026-12-08
(16 new 6902-6917; 8 covered; 0 deferred by name; 1 break #487;
audit_batch427.md; md5s measured by the verifier from the files on disk).
BASE IS THE _6917 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   af86cb3dfe97b7217bfc5d4bf7760cad (4,262,391,075 bytes, 13,654 pp)
  phone e19fc3dadf110f6bfa82a9977f762b1b (2,301,617,718 bytes, 13,654 pp)
Batch 428: 16 new narrators (6918-6933, sequential, NO vacant number);
6 covered (6740<-1149, 6742<-206, 6744<-1430, 6745<-1151, 6746<-1152, 6750<-405);
3 deferred by name (#244-#246); 3 breaks (#488 IW 7279 -> 452, #489 IW 7280/TK 6033 no entry, #490 IW 7286 -> 452);
jarh 11/3/2 and hadith 5/11 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify428 green,
numbering 16/16 exact (560 distance phrases), coverage checked in main
files + audit lines, audit_batch428.md; 6 clause mismatches adjudicated
against saved live bodies).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13654 pages with pdfinfo, then rename to _6917.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6901 pair (oldest in goal
  files, content fully inside _6917 by construction) may be deleted for
  quota ONLY after verifying its md5s from disk against the delivered
  record (cum 6cec037316947ed354d1478e1651a7a0, phone 9ea7da7a414c294b7ef21cb9248b4f54).
  The _6917 base pair MUST NEVER be
  deleted before both merges complete (batch-402 lesson). Delete stale
  .quota_test_* files first (they eat quota themselves). If the test
  fails before the PHONE merge after _6901 is already gone, merge the
  phone on the available margin instead (phone alone needs ~2.3 GB,
  not 6.0 GB). /var/tmp appendices vanish between merges (batch-395
  lesson) — re-verify their presence before each merge; if missing,
  re-run build_new32_428.py.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'af86cb3dfe97b7217bfc5d4bf7760cad',
    'phone': 'e19fc3dadf110f6bfa82a9977f762b1b',
}
# NOTE: _6917 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6917.pdf')
    app = '/var/tmp/new32_cum_6933.pdf'
    final_name = 'rijal_isnad_cumulative_6933.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6933.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6917.pdf')
    app = '/var/tmp/new32_phone_6933.pdf'
    final_name = 'rijal_isnad_phone_6933.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13686  # 13654 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6917 PAIR - ABORT'
cmd = ['pdfunite', old, app, tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
info = subprocess.run(['pdfinfo', tmp_out], capture_output=True, text=True)
got = int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))
print('merged pages (pdfinfo):', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
h = hashlib.md5()
with open(tmp_out, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes md5', h.hexdigest(), flush=True)

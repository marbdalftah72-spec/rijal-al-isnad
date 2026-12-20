#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-406 appendix into _6580 (batch 406 on the DELIVERED _6564 base).
Usage: python3 merge_406_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6580 from the DELIVERED _6564 pair in
goal files (12,950 pages) — batch 405 delivered 2026-12-07 (16 new 6549-6564,
sequential, NO vacant number; 3 covered; 5 deferred by name #214-#218; 0
breaks in range; jarh 7/1/8 and hadith 5/1/10 by the coordinator's own
full-field reads; verified independently in the same run).
BASE IS THE _6564 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-405 section),
and re-verified by this run before merging.
  cum   10082ba931e31bd3a6d95650183cc54e (4,048,369,973 bytes, 12,950 pp)
  phone c104cb580b4f95d9ed625a6865eb510d (2,187,100,717 bytes, 12,950 pp)
Batch 406: 16 new narrators (6565-6580 sequential, NO vacant number);
4 covered (6262<-1324, 6263<-1446, 6264<-103, 6265<-1346); 3 deferred by name
(6259 <- #219, 6275 <- #220, 6277 <- #221); 2 breaks in range (#432, #433)
+ #434/#435 between entries; 0 skipped; jarh/hadith TBD by the coordinator's
own full-field reads after assembly.
- phone: merge on the HOME disk (phone output is ~2.19 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12982 pages with pdfinfo, then rename to _6580.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6564 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6532 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 406 base is _6564) and ONLY after the
  _6564 base md5s above are re-verified; _6548 is LEFT ALONE (coordinator
  order for 406).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '10082ba931e31bd3a6d95650183cc54e',
    'phone': 'c104cb580b4f95d9ed625a6865eb510d',
}
# NOTE: _6564 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-405 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6564.pdf')
    app = '/var/tmp/new32_cum_6580.pdf'
    final_name = 'rijal_isnad_cumulative_6580.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6564.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6564.pdf')
    app = '/var/tmp/new32_phone_6580.pdf'
    final_name = 'rijal_isnad_phone_6580.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12982  # 12950 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6564 PAIR - ABORT'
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

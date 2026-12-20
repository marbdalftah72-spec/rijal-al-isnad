#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-403 appendix into _6532 (batch 403 on the DELIVERED _6515 base).
Usage: python3 merge_403_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6532 from the DELIVERED _6515 pair in
goal files (12,854 pages) — batch 402 delivered 2026-12-07 (16 new 6500-6515;
3 covered; 1 deferred by name #209; 2 breaks #428/#429; jarh 12/0/4 and
hadith 1/2/13 by the coordinator's own full-field reads; verified a third
time independently in the same run).
BASE IS THE _6515 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-402 sections),
and re-verified by this run before merging.
  cum   e291d409e0c683f60fde06a4072cf859 (4,018,764,404 bytes, 12,854 pp)
  phone 9f8fc3e65807836d88f11b67caaa8bd8 (2,171,248,850 bytes, 12,854 pp)
Batch 403: 16 new narrators (6516-6528, 6530, 6531, 6532; 6529 VACANT —
6210 covered <- 1322, caught by verify403); 4 covered (6202<-1628,
6204<-101, 6206<-60, 6210<-1322); 2 deferred by name (6208 <- #210,
6213 <- #211); 0 breaks in range; 0 skipped; jarh 7/3/6 and hadith 6/1/9
by the coordinator's own full-field reads.
- phone: merge on the HOME disk (phone output is ~2.18 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12886 pages with pdfinfo, then rename to _6532.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6515 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). There is NO older goal pair
  to delete: _6515 is the only pair on disk.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'e291d409e0c683f60fde06a4072cf859',
    'phone': '9f8fc3e65807836d88f11b67caaa8bd8',
}
# NOTE: _6515 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-402 sections); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6515.pdf')
    app = '/var/tmp/new32_cum_6532.pdf'
    final_name = 'rijal_isnad_cumulative_6532.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6532.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6515.pdf')
    app = '/var/tmp/new32_phone_6532.pdf'
    final_name = 'rijal_isnad_phone_6532.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12886  # 12854 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6515 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-404 appendix into _6548 (batch 404 on the DELIVERED _6532 base).
Usage: python3 merge_404_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6548 from the DELIVERED _6532 pair in
goal files (12,886 pages) — batch 403 delivered 2026-12-07 (16 new 6516-6528,
6530, 6531, 6532; 6529 VACANT; 4 covered; 2 deferred by name #210/#211; 0
breaks in range; jarh 7/3/6 and hadith 6/1/9 by the coordinator's own
full-field reads; verified independently in the same run).
BASE IS THE _6532 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-403 section),
and re-verified by this run before merging.
  cum   f2144430ba9dab54ac62a87ff6e16b7a (4,028,695,989 bytes, 12,886 pp)
  phone 54e53bdfc9d7b07fd8b88ff7fcc56b93 (2,176,561,117 bytes, 12,886 pp)
Batch 404: 16 new narrators (6533-6548 sequential, NO vacant number);
2 covered (6226<-1303, 6227<-1163); 2 deferred by name (6220 <- #212,
6222 <- #213); 1 break in range (#431 IW 6741 referral, target covered
<- 1649); 0 skipped; jarh/hadith TBD by the coordinator's own full-field
reads after assembly.
- phone: merge on the HOME disk (phone output is ~2.18 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12918 pages with pdfinfo, then rename to _6548.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6532 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  is _6515 — it may be deleted ONLY if it is not a pending merge base
  (it is not: the 404 base is _6532) and ONLY after the _6532 base md5s
  above are re-verified.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'f2144430ba9dab54ac62a87ff6e16b7a',
    'phone': '54e53bdfc9d7b07fd8b88ff7fcc56b93',
}
# NOTE: _6532 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-403 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6532.pdf')
    app = '/var/tmp/new32_cum_6548.pdf'
    final_name = 'rijal_isnad_cumulative_6548.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6548.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6532.pdf')
    app = '/var/tmp/new32_phone_6548.pdf'
    final_name = 'rijal_isnad_phone_6548.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12918  # 12886 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6532 PAIR - ABORT'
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

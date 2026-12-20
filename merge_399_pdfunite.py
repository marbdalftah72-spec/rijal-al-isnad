#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-399 appendix into _6467 (batch 399 on the DELIVERED _6451 base).
Usage: python3 merge_399_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6467 from the DELIVERED _6451 pair in
goal files (12,726 pages) — batch 398 delivered 2026-12-07 ~11:27 EET after the
coordinator's own independent verification (16 new 6436-6451; 4 covered;
0 deferred by name; 0 breaks; jarh 10/4/2 and hadith 5/0/11 by the
coordinator's own full-field reads).
BASE IS THE _6451 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-398 section),
and re-verified by this run before merging.
  cum   62a209f29a1fabc97a5de5fb476564a9 (3,978,308,957 bytes, 12,726 pp)
  phone e595903ba647ab08d16499fb9ac49008 (2,149,467,919 bytes, 12,726 pp)
Batch 399: 16 new narrators (6452-6467); 5 covered (6113<-1619, 6114<-175,
6117<-1496, 6126<-1523, 6128<-1464); 0 deferred by name;
1 break in range (#422 IW 6633 referral ibn Abi Atiq -> covered <-6401);
0 skipped; no vacant number (6400 stays vacant from 395).
- phone: merge on the HOME disk (phone output is ~2.10 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12758 pages with pdfinfo, then rename to _6467.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6435.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '62a209f29a1fabc97a5de5fb476564a9',
    'phone': 'e595903ba647ab08d16499fb9ac49008',
}
# NOTE: _6451 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-398 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6451.pdf')
    app = '/var/tmp/new32_cum_6467.pdf'
    final_name = 'rijal_isnad_cumulative_6467.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6467.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6451.pdf')
    app = '/var/tmp/new32_phone_6467.pdf'
    final_name = 'rijal_isnad_phone_6467.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12758  # 12726 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6451 PAIR - ABORT'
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

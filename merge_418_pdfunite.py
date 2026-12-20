#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-418 appendix into _6773 (batch 418 on the DELIVERED _6756 base).
Usage: python3 merge_418_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6773 from the DELIVERED _6756 pair in
goal files (13,334 pages) — batch 417 delivered 2026-12-08 (16 new 6741-6756,
sequential, NO vacant number; 4 covered; 0 deferred by name; 2 breaks;
verified independently in the same run; merge resumed by coordinator after
the parallel run died mid-merge at 65%).
BASE IS THE _6756 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   619f2b7239b3ea53b6ceea27c2063ddd (4,167,308,573 bytes, 13,334 pp)
  phone 6778fa21c48144f577daeafb2c361589 (2,250,844,572 bytes, 13,334 pp)
Batch 418: 16 new narrators (6757-6773 except vacant 6764);
3 covered (6524<-840, 6527<-807, 6530<-1170); 1 deferred by
name (6529 -> #236, coordinator ruling on the 5243/#192 precedent); 1 break in range (#468 IW 7055 ->6745); 0 skipped; jarh 11/2/3 and
hadith 1/1/14 by the coordinator's own full-field reads; verified
independently in this run (validate + scan + verify418 green, numbering
16/16 exact (208 distance phrases), coverage checked in main files + audit lines; coordinator
corrections before delivery: 6764 deferred, 6539 pulled in as 16th new).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13366 pages with pdfinfo, then rename to _6773.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6756 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The _6724 pair (oldest in goal
  files; the _6708 pair does not exist on disk at all) may be deleted
  for quota before the cum merge ONLY if the test still fails after deleting
  nothing else (md5s verified before deletion; content fully inside _6756 by construction).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '619f2b7239b3ea53b6ceea27c2063ddd',
    'phone': '6778fa21c48144f577daeafb2c361589',
}
# NOTE: _6756 md5s measured by the coordinator from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6756.pdf')
    app = '/var/tmp/new32_cum_6773.pdf'
    final_name = 'rijal_isnad_cumulative_6773.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6756.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6756.pdf')
    app = '/var/tmp/new32_phone_6773.pdf'
    final_name = 'rijal_isnad_phone_6773.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13366  # 13334 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6756 PAIR - ABORT'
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

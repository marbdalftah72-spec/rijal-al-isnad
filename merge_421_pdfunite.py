#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-421 appendix into _6821 (batch 421 on the DELIVERED _6805 base).
Usage: python3 merge_421_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6821 from the DELIVERED _6805 pair in
goal files (13,430 pages) — batch 420 delivered 2026-12-08 (16 new 6790-6805;
6 covered; 1 deferred by name #237; 4 breaks #469-#472; verified independently
in the same run, audit_batch420.md).
BASE IS THE _6805 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   7ad823d05c56c5e89a501fd7d8101afc (4,195,660,300 bytes, 13,430 pp)
  phone 07337315b33c41e947f1318491a1d8f0 (2,265,954,104 bytes, 13,430 pp)
Batch 421: 16 new narrators (6806-6821, sequential, NO vacant number);
1 covered (6598<-83); 1 deferred by name #238 (6584 مزيدة بن جابر آخر);
1 break #473; 0 skipped; jarh 8/0/8 and hadith 11/1/4 by the
verifier's own full-field reads; verified independently in this run
(validate + scan + verify421 green, numbering 16/16 exact (288 distance
phrases), coverage checked in main files + audit lines).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13462 pages with pdfinfo, then rename to _6821.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6756 pair (oldest in goal
  files) may be deleted for quota ONLY after verifying its md5s
  (cum 619f2b7239b3ea53b6ceea27c2063ddd, phone
  6778fa21c48144f577daeafb2c361589 — content fully inside _6773 by
  construction); the _6789 base pair MUST NEVER be deleted before both
  merges complete (batch-402 lesson). Delete stale .quota_test_* files
  first (they eat quota themselves). If the test fails before the PHONE
  merge after _6756 is already gone, merge the phone on the available
  margin instead (phone alone needs ~2.2 GB, not 6.0 GB).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '7ad823d05c56c5e89a501fd7d8101afc',
    'phone': '07337315b33c41e947f1318491a1d8f0',
}
# NOTE: _6805 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6805.pdf')
    app = '/var/tmp/new32_cum_6821.pdf'
    final_name = 'rijal_isnad_cumulative_6821.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6805.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6805.pdf')
    app = '/var/tmp/new32_phone_6821.pdf'
    final_name = 'rijal_isnad_phone_6821.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13462  # 13430 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6805 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-420 appendix into _6805 (batch 420 on the DELIVERED _6789 base).
Usage: python3 merge_420_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6805 from the DELIVERED _6789 pair in
goal files (13,398 pages) — batch 419 delivered 2026-12-08 (16 new 6774-6789;
4 covered; 0 deferred by name; 0 breaks; verified independently in the
same run, audit_batch419.md).
BASE IS THE _6789 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   5079a06f55841594c806ad2bb266b7b8 (4,186,280,580 bytes, 13,398 pp)
  phone 37a96c9844ed2f7868d8cd7e7fd5455d (2,260,952,712 bytes, 13,398 pp)
Batch 420: 16 new narrators (6790-6805, sequential, NO vacant number);
6 covered (6562<-534, 6567<-507, 6570<-1144, 6571<-1143, 6573<-1256,
6575<-169); 1 deferred by name #237 (6574 مروان بن محمد السنجاري);
4 breaks #469-#472; 0 skipped; jarh 6/7/3 and hadith 9/1/6 by the
verifier's own full-field reads; verified independently in this run
(validate + scan + verify420 green, numbering 16/16 exact (272 distance
phrases), coverage checked in main files + audit lines).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13430 pages with pdfinfo, then rename to _6805.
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
    'cum': '5079a06f55841594c806ad2bb266b7b8',
    'phone': '37a96c9844ed2f7868d8cd7e7fd5455d',
}
# NOTE: _6789 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6789.pdf')
    app = '/var/tmp/new32_cum_6805.pdf'
    final_name = 'rijal_isnad_cumulative_6805.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6789.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6789.pdf')
    app = '/var/tmp/new32_phone_6805.pdf'
    final_name = 'rijal_isnad_phone_6805.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13430  # 13398 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6789 PAIR - ABORT'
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

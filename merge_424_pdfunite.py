#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-424 appendix into _6869 (batch 424 on the DELIVERED _6853 base).
Usage: python3 merge_424_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6869 from the DELIVERED _6853 pair in
goal files (13,526 pages) — batch 423 delivered 2026-12-08
(16 new 6838-6853; 3 covered; 2 deferred by name #240/#241; 5 breaks;
audit_batch423.md; md5s measured by the verifier from the files on disk).
BASE IS THE _6853 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   8809e744cf38fe677bbe6f54c3e342f7 (4,223,988,977 bytes, 13,526 pp)
  phone e93e4088d7521baa9a8e83eb9b6f8852 (2,281,072,118 bytes, 13,526 pp)
Batch 424: 16 new narrators (6854-6869, sequential, NO vacant number);
3 covered (6652<-654, 6653<-655, 6654<-656);
1 deferred by name #242 (6658 مسلم أبو عبد الله الخزاعي); 6 breaks #479-#484;
jarh 7/5/4 and hadith 6/1/9 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify424 green,
numbering 16/16 exact (464 distance phrases), coverage checked in main
files + audit lines, audit_batch424.md).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13558 pages with pdfinfo, then rename to _6869.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6821 pair (oldest in goal
  files, content fully inside _6853 by construction) may be deleted for
  quota ONLY after verifying its md5s (cum
  bd3fe1502ec232b7591f530a41ccff16, phone
  44ea8d3d075e9d5290cf2e90bafa18ff — measured by the verifier from disk
  2026-12-08). The _6853 base pair MUST NEVER be
  deleted before both merges complete (batch-402 lesson). Delete stale
  .quota_test_* files first (they eat quota themselves). If the test
  fails before the PHONE merge after _6821 is already gone, merge the
  phone on the available margin instead (phone alone needs ~2.3 GB,
  not 6.0 GB). /var/tmp appendices vanish between merges (batch-395
  lesson) — re-verify their presence before each merge; if missing,
  re-run build_new32_424.py.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '8809e744cf38fe677bbe6f54c3e342f7',
    'phone': 'e93e4088d7521baa9a8e83eb9b6f8852',
}
# NOTE: _6853 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6853.pdf')
    app = '/var/tmp/new32_cum_6869.pdf'
    final_name = 'rijal_isnad_cumulative_6869.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6869.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6853.pdf')
    app = '/var/tmp/new32_phone_6869.pdf'
    final_name = 'rijal_isnad_phone_6869.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13558  # 13526 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6853 PAIR - ABORT'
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

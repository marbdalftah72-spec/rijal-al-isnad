#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-419 appendix into _6789 (batch 419 on the DELIVERED _6773 base).
Usage: python3 merge_419_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6789 from the DELIVERED _6773 pair in
goal files (13,366 pages) — batch 418 delivered 2026-12-08 (16 new 6757-6773
except vacant 6764; 3 covered; 1 deferred by name #236; 1 break #468;
verified independently in the same run).
BASE IS THE _6773 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   afc4ead68d17991a2ada5e35e517bd21 (4,176,973,259 bytes, 13,366 pp)
  phone 5666764f53aa956e7c4aa069762c8a38 (2,256,000,242 bytes, 13,366 pp)
Batch 419: 16 new narrators (6774-6789, sequential, NO vacant number);
4 covered (6540<-1171, 6545<-1578, 6547<-594, 6552<-1105); 0 deferred by
name; 0 breaks in range (#469 not yet seen); 0 skipped; jarh 7/2/7 and
hadith 6/2/8 by the coordinator's own full-field reads; verified
independently in this run (validate419 + scan419 + verify419 green, numbering
16/16 exact (208 distance phrases), coverage checked in main files + audit lines).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13398 pages with pdfinfo, then rename to _6789.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6740 pair (oldest in goal
  files) may be deleted for quota ONLY after verifying its md5s
  (cum 7698d8cd84ed486075236f53d117421d, phone
  e241dce2e33217aece76efbbfe95c527 — content fully inside _6773 by
  construction); the _6773 base pair MUST NEVER be deleted before both
  merges complete (batch-402 lesson). Delete stale .quota_test_* files
  first (they eat quota themselves). If the test fails before the PHONE
  merge after _6740 is already gone, merge the phone on the available
  margin instead (phone alone needs ~2.2 GB, not 6.0 GB).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'afc4ead68d17991a2ada5e35e517bd21',
    'phone': '5666764f53aa956e7c4aa069762c8a38',
}
# NOTE: _6773 md5s measured by the coordinator from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6773.pdf')
    app = '/var/tmp/new32_cum_6789.pdf'
    final_name = 'rijal_isnad_cumulative_6789.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6773.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6773.pdf')
    app = '/var/tmp/new32_phone_6789.pdf'
    final_name = 'rijal_isnad_phone_6789.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13398  # 13366 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6773 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-392 appendix into _6355 (batch 392 on the DELIVERED _6339 base).
Usage: python3 merge_392_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6355 from the DELIVERED _6339 pair in
goal files (12,504 pages) — batch 391 delivered 2026-12-07 ~07:1x EET after my
own independent verification (16 new 6324-6339; 5 covered 5942<-849, 5945<-1371,
5947<-30, 5958<-1203, 5962<-1616; 1 deferred by name #200 (5950); 3 breaks
#393-#395; jarh 9/4/3 and hadith 4/1/11 by the coordinator's rulings).
BASE IS THE _6339 PAIR **AS DELIVERED**:
expected md5s below — measured by me from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   86991cf0c5d29a47f92f49720866c886 (3,909,058,688 bytes, 12,504 pp)
  phone c6d2361f58c247349c43bfec6476b711 (2,112,311,568 bytes, 12,504 pp)
Batch 392: 16 new narrators (6340-6355); 3 covered (5965<-1394, 5966<-217,
5982<-1033); 1 deferred by name #201 (5981); 2 breaks #396-#397; 0 skipped;
no vacant number.
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12536 pages with pdfinfo, then rename to _6355.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  the 4.0 GB gate is INSUFFICIENT now (cum 3.9 GB + phone 2.1 GB = ~6.0 GB);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6291.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '86991cf0c5d29a47f92f49720866c886',
    'phone': 'c6d2361f58c247349c43bfec6476b711',
}
# NOTE: _6339 md5s measured by me from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6339.pdf')
    app = '/var/tmp/new32_cum_6355.pdf'
    final_name = 'rijal_isnad_cumulative_6355.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6355.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6339.pdf')
    app = '/var/tmp/new32_phone_6355.pdf'
    final_name = 'rijal_isnad_phone_6355.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.10 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12536
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6339 PAIR - ABORT'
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

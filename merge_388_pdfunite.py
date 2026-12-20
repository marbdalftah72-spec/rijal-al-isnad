#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-388 appendix into _6291 (batch 388 on the DELIVERED _6275 base).
Usage: python3 merge_388_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6291 from the DELIVERED _6275 pair in
goal files (12,376 pages) — batch 387 delivered 2026-12-07 ~04:40 EET,
independently verified by the coordinator (16 new 6260-6275; 2 covered; 2 breaks #382-#383).
BASE IS THE _6275 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   5ccfe0f63027c4b77ea48e0546adfa05 (3,868,544,399 bytes, 12,376 pp)
  phone ecad6e7cfd164c21b9b7a1eae4bf028f (2,090,485,084 bytes, 12,376 pp)
Batch 388: 16 new narrators (6276-6291); 5 covered (5881<-1481, 5887<-1441,
5888<-772, 5889<-884, 5892<-713); 0 deferred; 2 breaks #384-#385; no vacant number.
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.09 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12408 pages with pdfinfo, then rename to _6291.
  Space test 4,294,967,296 bytes must pass before merging (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST trash pair WITH content.
  Oldest pair with content as of 2026-12-07: _6211 (after _6195 was deleted in batch 387).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '5ccfe0f63027c4b77ea48e0546adfa05',
    'phone': 'ecad6e7cfd164c21b9b7a1eae4bf028f',
}
# NOTE: _6275 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07 ~04:40 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6275.pdf')
    app = '/var/tmp/new32_cum_6291.pdf'
    final_name = 'rijal_isnad_cumulative_6291.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6291.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6275.pdf')
    app = '/var/tmp/new32_phone_6291.pdf'
    final_name = 'rijal_isnad_phone_6291.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.09 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12408
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6275 PAIR - ABORT'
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

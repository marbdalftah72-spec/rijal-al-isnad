#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-390 appendix into _6323 (batch 390 on the DELIVERED _6307 base).
Usage: python3 merge_390_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6323 from the DELIVERED _6307 pair in
goal files (12,440 pages) — batch 389 delivered 2026-12-07 05:52 EET,
independently verified by the coordinator (16 new 6292-6307; 5 covered; 5 breaks #386-#390; 1 skipped).
BASE IS THE _6307 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   417c76d421b4055fbb14d2286b60da7d (3,888,740,415 bytes, 12,440 pp)
  phone 3e6337cc15fc4ce96fc1452eff7deef7 (2,101,356,600 bytes, 12,440 pp)
Batch 390: 16 new narrators (6308-6323); 2 covered (5925<-1482, 5935<-1321);
1 deferred by name #199 (5924); 2 breaks #391-#392; 0 skipped; no vacant number.
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12472 pages with pdfinfo, then rename to _6323.
  Space test 4,294,967,296 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST trash pair WITH content.
  Quota 2026-12-07: the 4.0 GB test passed before 388's merge, then FAILED at
  136 MB before 389's merge (quota cap, though df showed 45 GB free) — the
  _6211 pair (oldest with content) was permanently deleted first, then the
  test passed. Oldest pair with content now: _6227.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '417c76d421b4055fbb14d2286b60da7d',
    'phone': '3e6337cc15fc4ce96fc1452eff7deef7',
}
# NOTE: _6307 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6307.pdf')
    app = '/var/tmp/new32_cum_6323.pdf'
    final_name = 'rijal_isnad_cumulative_6323.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6323.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6307.pdf')
    app = '/var/tmp/new32_phone_6323.pdf'
    final_name = 'rijal_isnad_phone_6323.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.09 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12472
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6307 PAIR - ABORT'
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

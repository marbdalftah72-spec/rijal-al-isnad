#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-397 appendix into _6435 (batch 397 on the DELIVERED _6419 base).
Usage: python3 merge_397_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6435 from the DELIVERED _6419 pair in
goal files (12,662 pages) — batch 396 delivered 2026-12-07 ~10:16 EET after my
own independent verification (16 new 6404-6419; 3 covered;
1 deferred by name #207 (6058 العمي); 10 breaks #406-#415;
jarh 13/1/2 and hadith 4/1/11 by my own full-field reads).
BASE IS THE _6419 PAIR **AS DELIVERED**:
expected md5s below — measured by me from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   b3bb14c05e6d0b022808cfa7e6e29e5b (3,958,184,648 bytes, 12,662 pp)
  phone 9a6fff3775e38ecef0db15c5998a42d5 (2,138,663,605 bytes, 12,662 pp)
Batch 397: 16 new narrators (6420-6435); 6 covered (6074<-802, 6081<-916,
6082<-110, 6085<-865, 6086<-538, 6091<-1569); 0 deferred by name;
6 breaks #416-#421; 0 skipped; no vacant number (6400 stays vacant from 395).
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12694 pages with pdfinfo, then rename to _6435.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  the 4.0 GB gate is INSUFFICIENT now (cum 3.9 GB + phone 2.1 GB = ~6.0 GB);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6387.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'b3bb14c05e6d0b022808cfa7e6e29e5b',
    'phone': '9a6fff3775e38ecef0db15c5998a42d5',
}
# NOTE: _6419 md5s measured by me from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6419.pdf')
    app = '/var/tmp/new32_cum_6435.pdf'
    final_name = 'rijal_isnad_cumulative_6435.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6435.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6419.pdf')
    app = '/var/tmp/new32_phone_6435.pdf'
    final_name = 'rijal_isnad_phone_6435.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.10 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12694  # 12662 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6419 PAIR - ABORT'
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

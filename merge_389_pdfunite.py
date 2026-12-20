#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-389 appendix into _6307 (batch 389 on the DELIVERED _6291 base).
Usage: python3 merge_389_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6307 from the DELIVERED _6291 pair in
goal files (12,408 pages) — batch 388 delivered 2026-12-07 05:14 EET,
independently verified by the coordinator (16 new 6276-6291; 5 covered; 2 breaks #384-#385).
BASE IS THE _6291 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   5035b43f459473c679b04aa7fccb9085 (3,878,649,221 bytes, 12,408 pp)
  phone dfca81f3362c0e92d35cb5e5d81d4810 (2,095,923,124 bytes, 12,408 pp)
Batch 389: 16 new narrators (6292-6307); 5 covered (5901<-899, 5903<-1390,
5904<-603, 5912<-1590, 5922<-1147); 1 skipped no-number (5908); 0 deferred; 4 breaks #386-#389; no vacant number.
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.09 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12440 pages with pdfinfo, then rename to _6307.
  Space test 4,294,967,296 bytes must pass before merging (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST trash pair WITH content.
  Quota 2026-12-07: the 4.0 GB test FAILED at 136 MB before this merge
  (quota cap, though df showed 45 GB free) — the _6211 pair (oldest with
  content, 12,250 pp, fully inside _6291 by construction) was permanently
  deleted first (cum ca3eae6aefebb88769a81f96be1e20d9 / phone
  e6e3d23de03b58bf2b82593af4f6f022), then the 4.0 GB test passed.
  Oldest pair with content after that deletion: _6227.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '5035b43f459473c679b04aa7fccb9085',
    'phone': 'dfca81f3362c0e92d35cb5e5d81d4810',
}
# NOTE: _6291 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6291.pdf')
    app = '/var/tmp/new32_cum_6307.pdf'
    final_name = 'rijal_isnad_cumulative_6307.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6307.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6291.pdf')
    app = '/var/tmp/new32_phone_6307.pdf'
    final_name = 'rijal_isnad_phone_6307.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.09 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12440
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6291 PAIR - ABORT'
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

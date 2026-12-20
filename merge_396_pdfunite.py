#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-396 appendix into _6419 (batch 396 on the DELIVERED _6403 base).
Usage: python3 merge_396_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6419 from the DELIVERED _6403 pair in
goal files (12,630 pages) — batch 395 delivered 2026-12-07 ~09:45 EET after my
own independent verification (15 new 6388-6399 + 6401-6403; 10 covered;
0 deferred by name; 3 breaks #403-#405; 6400 VACANT;
jarh 7/3/5 and hadith 4/0/11 by my own full-field reads).
BASE IS THE _6403 PAIR **AS DELIVERED**:
expected md5s below — measured by me from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   e60f48f556d5870d45b2768e072a6948 (3,948,143,661 bytes, 12,630 pp)
  phone 554307b79ad63ceae8fd214aabed4b59 (2,133,268,580 bytes, 12,630 pp)
Batch 396: 16 new narrators (6404-6419); 3 covered (6052<-1610, 6053<-126,
6062<-1444); 1 deferred by name #207 (6058 العمي); 10 breaks #406-#415;
0 skipped; no vacant number (6400 stays vacant from 395).
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12662 pages with pdfinfo, then rename to _6419.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  the 4.0 GB gate is INSUFFICIENT now (cum 3.9 GB + phone 2.1 GB = ~6.0 GB);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6371.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'e60f48f556d5870d45b2768e072a6948',
    'phone': '554307b79ad63ceae8fd214aabed4b59',
}
# NOTE: _6403 md5s measured by me from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6403.pdf')
    app = '/var/tmp/new32_cum_6419.pdf'
    final_name = 'rijal_isnad_cumulative_6419.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6419.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6403.pdf')
    app = '/var/tmp/new32_phone_6419.pdf'
    final_name = 'rijal_isnad_phone_6419.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.10 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12662  # 12630 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6403 PAIR - ABORT'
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

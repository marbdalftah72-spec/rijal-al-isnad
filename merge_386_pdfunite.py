#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-386 appendix into _6259 (batch 386 on the DELIVERED _6243 base).
Usage: python3 merge_386_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6259 from the DELIVERED _6243 pair in
goal files (12,312 pages) — batch 385 delivered 2026-12-07 ~02:21 EET,
independently re-verified 02:35 EET (16 new 6228-6243; 9 covered; 5 breaks #373-#377).
BASE IS THE _6243 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07 ~02:26 EET, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   6580bae0ffb279e94f40b7fc88ca6701 (3,848,429,594 bytes, 12,312 pp)
  phone 5fdf1e0343844e69ec7963631f7f2bc2 (2,079,676,037 bytes, 12,312 pp)
Batch 386: 16 new narrators (6244-6259); 2 covered (5844<-1378, 5848<-1264);
0 deferred; 4 breaks #378-#381; no vacant number.
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12344 pages with pdfinfo, then rename to _6259.
  Space test 4,294,967,296 bytes must pass before merging (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST trash pair WITH content.
  Oldest pair with content as of 2026-12-07: _6163.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '6580bae0ffb279e94f40b7fc88ca6701',
    'phone': '5fdf1e0343844e69ec7963631f7f2bc2',
}
# NOTE: _6243 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07 ~02:26 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6243.pdf')
    app = '/var/tmp/new32_cum_6259.pdf'
    final_name = 'rijal_isnad_cumulative_6259.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6243.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6243.pdf')
    app = '/var/tmp/new32_phone_6259.pdf'
    final_name = 'rijal_isnad_phone_6259.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12344
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6243 PAIR - ABORT'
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

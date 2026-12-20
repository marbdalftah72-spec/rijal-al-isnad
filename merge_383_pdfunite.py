#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-383 appendix into _6211 (batch 383 on the DELIVERED _6195 base).
Usage: python3 merge_383_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6211 from the DELIVERED _6195 pair in
goal files (12,218 pages) — batch 382 rebuilt+delivered 2026-12-07 00:28 EET
(6181/6183 removed as duplicates of 102/1425, left vacant).
BASE IS THE _6195 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07 00:36 EET, independent pdfinfo + md5sum check),
and re-verified by this run before merging.
  cum   4d5df9cff68d9e4a4c8ba09ba1dbde72 (3,818,614,785 bytes, 12,218 pp)
  phone a0d1510853182519d3a72359375104dc (2,063,590,227 bytes, 12,218 pp)
Batch 383: 16 new narrators (6196-6211); 11 covered; 0 deferred;
2 breaks #371/#372; 6211 alert corrected 4818->4820 by the coordinator
after independent verification (son is 4820, not 4818); 6211 re-rendered.
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12250 pages with pdfinfo, then rename to _6211.
  Space test 4,294,967,296 bytes passed before merging (dd rc 0, 2026-12-07
  00:37 EET); no deletion needed. Oldest pair with content is _6131.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '4d5df9cff68d9e4a4c8ba09ba1dbde72',
    'phone': 'a0d1510853182519d3a72359375104dc',
}
# NOTE: _6195 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07 00:36 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6195.pdf')
    app = '/var/tmp/new32_cum_6211.pdf'
    final_name = 'rijal_isnad_cumulative_6211.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6211.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6195.pdf')
    app = '/var/tmp/new32_phone_6211.pdf'
    final_name = 'rijal_isnad_phone_6211.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12250
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6195 PAIR - ABORT'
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

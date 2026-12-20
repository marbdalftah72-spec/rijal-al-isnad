#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-385 appendix into _6243 (batch 385 on the DELIVERED _6227 base).
Usage: python3 merge_385_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6243 from the DELIVERED _6227 pair in
goal files (12,280 pages) — batch 384 delivered 2026-12-07 ~01:45 EET
(15 new 6212-6214, 6216-6227; 6215 vacant; 0 breaks).
BASE IS THE _6227 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07 ~01:49 EET, independent pdfinfo + md5sum check),
and re-verified by this run before merging.
  cum   0ded3df514eeed4578720e7794b50c1b (3,838,619,867 bytes, 12,280 pp)
  phone 877947c2ab7fcbb0020c614a07930e69 (2,074,418,070 bytes, 12,280 pp)
Batch 385: 16 new narrators (6228-6243); 9 covered (5820<-1184, 5821<-1592,
5826<-959, 5829<-1632, 5834<-1483, 5835<-1145, 5837<-1169, 5839<-665, 5841<-95);
0 deferred; 5 breaks #373-#377; no vacant number.
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12312 pages with pdfinfo, then rename to _6243.
  Space test 4,294,967,296 bytes must pass before merging (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST trash pair WITH content.
  Oldest pair with content as of 2026-12-07: _6131.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '0ded3df514eeed4578720e7794b50c1b',
    'phone': '877947c2ab7fcbb0020c614a07930e69',
}
# NOTE: _6243 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07 ~00:50 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6227.pdf')
    app = '/var/tmp/new32_cum_6243.pdf'
    final_name = 'rijal_isnad_cumulative_6243.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6243.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6227.pdf')
    app = '/var/tmp/new32_phone_6243.pdf'
    final_name = 'rijal_isnad_phone_6243.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12312
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6227 PAIR - ABORT'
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

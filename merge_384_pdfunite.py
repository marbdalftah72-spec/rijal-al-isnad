#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-384 appendix into _6227 (batch 384 on the DELIVERED _6211 base).
Usage: python3 merge_384_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6227 from the DELIVERED _6211 pair in
goal files (12,250 pages) — batch 383 delivered 2026-12-07 ~00:50 EET
(16 new 6196-6211; breaks #371/#372).
BASE IS THE _6211 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07 ~00:50 EET, independent pdfinfo + md5sum check),
and re-verified by this run before merging.
  cum   ca3eae6aefebb88769a81f96be1e20d9 (3,829,107,305 bytes, 12,250 pp)
  phone e6e3d23de03b58bf2b82593af4f6f022 (2,069,284,351 bytes, 12,250 pp)
Batch 384: 15 new narrators (6212-6214, 6216-6227); 2 covered (5805<-1150,
5818<-1183); 0 deferred; 0 breaks; 6215 vacant (no renumbering).
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12280 pages with pdfinfo, then rename to _6227.
  Space test 4,294,967,296 bytes must pass before merging (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST trash pair WITH content.
  Oldest pair with content as of 2026-12-07: _6131.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'ca3eae6aefebb88769a81f96be1e20d9',
    'phone': 'e6e3d23de03b58bf2b82593af4f6f022',
}
# NOTE: _6211 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07 ~00:50 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6211.pdf')
    app = '/var/tmp/new32_cum_6227.pdf'
    final_name = 'rijal_isnad_cumulative_6227.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6227.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6211.pdf')
    app = '/var/tmp/new32_phone_6227.pdf'
    final_name = 'rijal_isnad_phone_6227.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12280
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6211 PAIR - ABORT'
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

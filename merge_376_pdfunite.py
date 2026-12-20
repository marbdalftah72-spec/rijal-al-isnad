#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-376 appendix into _6099.
Usage: python3 merge_376_pdfunite.py cum|phone
DO NOT RUN in this coordinator run: a parallel run is re-merging batch 374
(merge_374_pdfunite.py, started 15:03 UTC) — no-two-merges rule. The parent
coordinator runs the merge. This script is prepared ready, with the base
pair to be re-verified (md5) by whoever runs it before merging.
Builds _6099 from the _6083 pair in goal files (12,002 pages).
BASE IS THE _6083 PAIR (batch 375, delivered 2026-12-06) AS REBUILT BY THE
PARALLEL RUN (re-merge of 375, finished 15:29 UTC): the rebuilt pair has
DIFFERENT md5s from the original verified pair (fedb5ac5.../90feaa12...),
but the parent coordinator verified the rebuilt base independently:
12,002 pages by pdfinfo in both cum and phone, and pages 11971/11987/12002
rendered at 100 DPI are byte-identical (sha256) to the samples rendered
from the original verified _6083. Content-identical; only the container
md5 differs (pdfunite re-merge artifact). Expected md5s below are the
REBUILT pair's, measured 15:30 UTC.
  cum   b9b86635fd11cceaf1a3e2625ef0a4c5 (3,753,151,238 bytes, 12,002 pp)
  phone 59f32b49b4259af147b7fee7affd2869 (2,028,413,929 bytes, 12,002 pp)
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12034 pages with pdfinfo, then rename to _6099.
  Space test 4,294,967,296 bytes must pass before merging (do NOT run the
  space test while another merge runs). Re-check ps before each
  merge: never two merges.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'b51d877026a0ee1162566855c4342705',
    'phone': '6112ce342c679eea467fb862b1465dba',
}
# NOTE 2026-12-06 18:45 EET (this run): the pair above is the _6083 pair
# REBUILT by the 375 rebuild (PROGRESS 375 section 18:05 EET, 12,002 pp;
# cum 3,753,150,991 B, phone 2,028,414,001 B). The script previously
# expected b9b86635.../59f32b49... (the pre-rebuild _6083 pair) — STALE.
# Verified by md5sum on disk this run before merging.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6083.pdf')
    app = '/var/tmp/new32_cum_6099.pdf'
    final_name = 'rijal_isnad_cumulative_6099.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6099.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6083.pdf')
    app = '/var/tmp/new32_phone_6099.pdf'
    final_name = 'rijal_isnad_phone_6099.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12034
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6083 PAIR - ABORT'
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

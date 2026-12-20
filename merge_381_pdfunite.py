#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-381 appendix into _6179 (RE-MERGE on the REBUILT _6163 base).
Usage: python3 merge_381_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6179 from the REBUILT _6163 pair in
goal files (12,158 pages) — batch 380 rebuilt 2026-12-06 23:09-23:17 EET
(record 6159 removed, duplicate of 1567; 15 new narrators).
BASE IS THE _6163 PAIR **AS REBUILT**:
expected md5s below — measured by this run from the files on disk
(23:18 EET, independent pdfinfo + md5sum check after the rebuild landed).
  cum   17f754f9bd269c8cdacea5e2ccf31350 (3,799,973,603 bytes, 12,158 pp)
  phone 1747ce32070764e82762c46131c0313c (2,053,539,671 bytes, 12,158 pp)
Verified by this run: cum pdfinfo 12158 pp; phone pdfinfo 12158 pp.
The stale _6179 pair (12,192 pp, built on the pre-rebuild _6163 with the
duplicate 6159) is replaced by this re-merge; expected total 12190 pp.
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12190 pages with pdfinfo, then rename to _6179.
  Space test 4,294,967,296 bytes passed before merging (dd exit 0).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '17f754f9bd269c8cdacea5e2ccf31350',
    'phone': '1747ce32070764e82762c46131c0313c',
}
# NOTE: _6163 md5s measured by this run from the rebuilt pair on disk
# (23:18 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6163.pdf')
    app = '/var/tmp/new32_cum_6179.pdf'
    final_name = 'rijal_isnad_cumulative_6179.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6179.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6163.pdf')
    app = '/var/tmp/new32_phone_6179.pdf'
    final_name = 'rijal_isnad_phone_6179.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12190
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6163 PAIR - ABORT'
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

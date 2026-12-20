#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-380 appendix into _6163.
Usage: python3 merge_380_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6163 from the _6147 pair in goal
files (12,128 pages) as merged by the 379 run (see PROGRESS 379 section).
BASE IS THE _6147 PAIR **AS REBUILT** (batch 379 rebuild 2026-12-06:
record 6144 removed — duplicate of 1678; 15 new narrators; 12,128 pp):
expected md5s below — measured by the parent from the files on disk
(21:48 EET, after the rebuild landed 21:09–21:12 EET; the 12,130-pp
figures in the 379 PROGRESS section are the pre-rebuild values).
  cum   93a3a6a4458dcc48106971f2bddc32db (3,790,225,867 bytes, 12,128 pp)
  phone 5a9d05e1ecfe42c9373f63541f190e54 (2,048,258,167 bytes, 12,128 pp)
Verified by the parent: page 12127 = map of 6147 (TK 5043/entry 5712/
IW 6175/−669/+1132), page 12123 = map of 6145 (TK 5041/entry 5710/
IW 6173) — 6144 absent, numbering shifted correctly.
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12158 pages with pdfinfo, then rename to _6163.
  Space test 4,294,967,296 bytes passed before merging (dd exit 0).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '93a3a6a4458dcc48106971f2bddc32db',
    'phone': '5a9d05e1ecfe42c9373f63541f190e54',
}
# NOTE: _6147 md5s measured by the parent from the rebuilt pair on disk
# (21:48 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6147.pdf')
    app = '/var/tmp/new32_cum_6163.pdf'
    final_name = 'rijal_isnad_cumulative_6163.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6163.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6147.pdf')
    app = '/var/tmp/new32_phone_6163.pdf'
    final_name = 'rijal_isnad_phone_6163.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12158  # REBUILT batch 380: 15 new narrators = 30 pages on the rebuilt _6147 base (12,128 pp); 6159 removed as duplicate of 1567.
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6147 PAIR - ABORT'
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

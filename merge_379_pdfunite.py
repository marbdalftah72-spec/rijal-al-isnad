#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-379 appendix into _6147.
Usage: python3 merge_379_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6147 from the _6131 pair in goal
files (12,098 pages) as merged by the 378 run (see PROGRESS 378 section).
BASE IS THE _6131 PAIR (batch 378 merged 2026-12-06): expected
md5s below — measured after the 378 merge in this run.
  cum   800ad15181b386f208e6c3944ed68671 (3,780,914,056 bytes, 12,098 pp)
  phone 445d412d8e3a5463201932162517e471 (2,043,253,037 bytes, 12,098 pp)
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12128 pages with pdfinfo, then rename to _6147.
  Space test 4,294,967,296 bytes must pass before merging (do NOT run the
  space test while another merge runs).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '800ad15181b386f208e6c3944ed68671',
    'phone': '445d412d8e3a5463201932162517e471',
}
# NOTE: _6131 md5s measured after the 378 merge (19:33-19:51 EET);
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6131.pdf')
    app = '/var/tmp/new32_cum_6147.pdf'
    final_name = 'rijal_isnad_cumulative_6147.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6147.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6131.pdf')
    app = '/var/tmp/new32_phone_6147.pdf'
    final_name = 'rijal_isnad_phone_6147.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12128
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6131 PAIR - ABORT'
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

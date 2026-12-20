#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-377 appendix into _6115.
Usage: python3 merge_377_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6115 from the _6099 pair in goal
files (12,034 pages) as re-merged by THIS run on the rebuilt _6083 base
(see PROGRESS 376 re-merge section for the new _6099 md5s).
BASE IS THE NEW _6099 PAIR (batch 376 re-merged 2026-12-06): expected
md5s below — FILL IN from the 376 re-merge output before running.
  cum   9190fc4f7c1d5d17f0b44e18c00f9c3b (3,762,042,483 bytes, 12,034 pp)
  phone bcfd2f63c7ea5fc44c59b28b11869469 (2,033,144,934 bytes, 12,034 pp)
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12066 pages with pdfinfo, then rename to _6115.
  Space test 4,294,967,296 bytes must pass before merging (do NOT run the
  space test while another merge runs).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '9190fc4f7c1d5d17f0b44e18c00f9c3b',
    'phone': 'bcfd2f63c7ea5fc44c59b28b11869469',
}
# NOTE: _6099 md5s measured after the 376 re-merge in this run (18:47–18:48 EET);
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6099.pdf')
    app = '/var/tmp/new32_cum_6115.pdf'
    final_name = 'rijal_isnad_cumulative_6115.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6115.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6099.pdf')
    app = '/var/tmp/new32_phone_6115.pdf'
    final_name = 'rijal_isnad_phone_6115.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12066
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6099 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-378 appendix into _6131.
Usage: python3 merge_378_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6131 from the _6115 pair in goal
files (12,066 pages) as merged by THIS run (see PROGRESS 377 section).
BASE IS THE _6115 PAIR (batch 377 merged 2026-12-06): expected
md5s below — measured after the 377 merge in this run.
  cum   98004d22070ae9474ca74f448ade087a (3,770,930,551 bytes, 12,066 pp)
  phone 2156a2e11f334a47b375f773a0466c01 (2,037,872,125 bytes, 12,066 pp)
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12098 pages with pdfinfo, then rename to _6131.
  Space test 4,294,967,296 bytes must pass before merging (do NOT run the
  space test while another merge runs).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '98004d22070ae9474ca74f448ade087a',
    'phone': '2156a2e11f334a47b375f773a0466c01',
}
# NOTE: _6115 md5s measured after the 377 merge in this run (18:57–19:00 EET);
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6115.pdf')
    app = '/var/tmp/new32_cum_6131.pdf'
    final_name = 'rijal_isnad_cumulative_6131.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6131.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6115.pdf')
    app = '/var/tmp/new32_phone_6131.pdf'
    final_name = 'rijal_isnad_phone_6131.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12098
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6115 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-369 appendix into _5987.
Usage: python3 merge_369_pdfunite.py cum|phone
Builds _5987 from the _5971 pair in goal files (11,778 pages).
Base md5s (independently verified by this run, PROGRESS.md batch-368 section):
  cum   e179cf040418ac0b43afc6f6dae9eae4
  phone 7f8b58e12c3b881ae20ebe8f50a18e57
- phone: streaming pdfunite in /var/tmp (fits: ~1.99 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 11810 pages with pdfinfo, then rename to _5987.
  Space test 4,294,967,296 bytes must pass before merging (trash holds
  _5907 + _5923 with content per the batch-366 section; if the test fails,
  permanently delete the oldest trash pair with content per the
  bounded user rule, then re-test). Re-check ps
  before each merge: never two merges.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'e179cf040418ac0b43afc6f6dae9eae4',
    'phone': '7f8b58e12c3b881ae20ebe8f50a18e57',
}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5971.pdf')
    app = '/var/tmp/new32_cum_5987.pdf'
    final_name = 'rijal_isnad_cumulative_5987.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5987.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5971.pdf')
    app = '/var/tmp/new32_phone_5987.pdf'
    final_name = 'rijal_isnad_phone_5987.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 11810
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _5971 - ABORT'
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

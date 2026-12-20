#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-524 appendix into _8469 (on DELIVERED _8453 base, 16724 pp).
Usage: python3 merge_524_pdfunite.py cum|phone
Base md5s (re-measured by this script, abort on mismatch):
  cum   d00cda865ec03fe88f8677973a989f50 (5202878511 bytes)
  phone bb51d35a095d2c6cca2fc9de161a3421 (2805918728 bytes)
Batch 524: 16 new 8454-8469. Both merges on HOME disk into
.tmp then rename (lessons 210/387). Quota test 6,442,450,944 bytes dd
random no pipe before EACH merge (driver); base _8453 NEVER
deleted before both complete. Appendices _8469 in /var/tmp.
NEVER run src/render.py directly."""
import os, sys, subprocess, shutil, hashlib, re
which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {'cum': 'd00cda865ec03fe88f8677973a989f50', 'phone': 'bb51d35a095d2c6cca2fc9de161a3421'}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_8453.pdf')
    app = '/var/tmp/new32_cum_8469.pdf'
    final_name = 'rijal_isnad_cumulative_8469.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_8453.pdf')
    app = '/var/tmp/new32_phone_8469.pdf'
    final_name = 'rijal_isnad_phone_8469.pdf'
tmp_out = os.path.join(gf, final_name + '.tmp.pdf')
total = 16756
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
assert not os.path.exists(os.path.join(gf, final_name)), 'destination exists'
assert not os.path.exists(tmp_out), 'tmp exists - inspect before deleting'
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''): h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE MISMATCH - ABORT'
r = subprocess.run(['pdfunite', old, app, tmp_out], capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
info = subprocess.run(['pdfinfo', tmp_out], capture_output=True, text=True)
got = int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))
print('merged pages (pdfinfo):', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
h = hashlib.md5()
with open(tmp_out, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''): h.update(chunk)
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes md5', h.hexdigest(), flush=True)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-473 appendix into _7653 (on DELIVERED _7637 base, 15094 pp).
Usage: python3 merge_473_pdfunite.py cum|phone
Base md5s (re-measured by this script, abort on mismatch):
  cum   5346b0841628fa8fe7910607c3439fe9 (4705807782 bytes)
  phone 3c6463ffc90e22f777ba453c2ffdf859 (2539860752 bytes)
Batch 473: 16 new 7638-7653. Both merges on HOME disk into
.tmp then rename (lessons 210/387). Quota test 6,442,450,944 bytes dd
random no pipe before EACH merge (driver); base _7637 NEVER
deleted before both complete. Appendices _7653 in /var/tmp.
NEVER run src/render.py directly."""
import os, sys, subprocess, shutil, hashlib, re
which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {'cum': '5346b0841628fa8fe7910607c3439fe9', 'phone': '3c6463ffc90e22f777ba453c2ffdf859'}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7637.pdf')
    app = '/var/tmp/new32_cum_7653.pdf'
    final_name = 'rijal_isnad_cumulative_7653.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7637.pdf')
    app = '/var/tmp/new32_phone_7653.pdf'
    final_name = 'rijal_isnad_phone_7653.pdf'
tmp_out = os.path.join(gf, final_name + '.tmp.pdf')
total = 15126
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
assert not os.path.exists(os.path.join(gf, final_name)), 'destination exists'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-477 appendix into _7717 (on DELIVERED _7701 base, 15222 pp).
Usage: python3 merge_477_pdfunite.py cum|phone
Base md5s (re-measured by this script, abort on mismatch):
  cum   bf85f9bf58e827c16bdeb3ef12e35ded (4746172138 bytes)
  phone 34e2afd4231d209dd6a508b7fc0a2ed9 (2561653672 bytes)
Batch 477: 16 new 7702-7717. Both merges on HOME disk into
.tmp then rename (lessons 210/387). Quota test 6,442,450,944 bytes dd
random no pipe before merging (driver); base _7701 NEVER
deleted; _7669 and _7685 not touched in this work.
Appendices _7717 in /var/tmp. NEVER run src/render.py directly."""
import os, sys, subprocess, shutil, hashlib, re
which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {'cum': 'bf85f9bf58e827c16bdeb3ef12e35ded', 'phone': '34e2afd4231d209dd6a508b7fc0a2ed9'}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7701.pdf')
    app = '/var/tmp/new32_cum_7717.pdf'
    final_name = 'rijal_isnad_cumulative_7717.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7701.pdf')
    app = '/var/tmp/new32_phone_7717.pdf'
    final_name = 'rijal_isnad_phone_7717.pdf'
tmp_out = os.path.join(gf, final_name + '.tmp.pdf')
total = 15254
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

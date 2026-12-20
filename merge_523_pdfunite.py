#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-523 appendix into _8453 (on DELIVERED _8437 base, 16692 pp).
Usage: python3 merge_523_pdfunite.py cum|phone
Base md5s (re-measured by this script, abort on mismatch):
  cum   5ed3381d83ab603945dee3c60abb6f9b (5193238800 bytes)
  phone 9a51e22f16487ae48833117bd031b001 (2800786486 bytes)
Batch 523: 16 new 8438-8453. Both merges on HOME disk into
.tmp then rename (lessons 210/387). Quota test 6,442,450,944 bytes dd
random no pipe before EACH merge (driver); base _8437 NEVER
deleted before both complete. Appendices _8453 in /var/tmp.
NEVER run src/render.py directly."""
import os, sys, subprocess, shutil, hashlib, re
which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {'cum': '5ed3381d83ab603945dee3c60abb6f9b', 'phone': '9a51e22f16487ae48833117bd031b001'}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_8437.pdf')
    app = '/var/tmp/new32_cum_8453.pdf'
    final_name = 'rijal_isnad_cumulative_8453.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_8437.pdf')
    app = '/var/tmp/new32_phone_8453.pdf'
    final_name = 'rijal_isnad_phone_8453.pdf'
tmp_out = os.path.join(gf, final_name + '.tmp.pdf')
total = 16724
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

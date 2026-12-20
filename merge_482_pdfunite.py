#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-482 appendix into _7797 (on DELIVERED _7781 base, 15382 pp).
Usage: python3 merge_482_pdfunite.py cum|phone
Base md5s (re-measured by this script, abort on mismatch):
  cum   71d98fc43a4075c0a87de8bffeb548e3 (4796700394 bytes)
  phone 314fdaa29e298861feb176425a27e767 (2588955642 bytes)
Batch 482: 16 new 7782-7797. Both merges on HOME disk into
.tmp then rename (lessons 210/387). Quota test 6,442,450,944 bytes dd
random no pipe before EACH merge (driver); base _7781 NEVER
deleted before both complete. Appendices _7797 in /var/tmp.
NEVER run src/render.py directly."""
import os, sys, subprocess, shutil, hashlib, re
which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {'cum': '71d98fc43a4075c0a87de8bffeb548e3', 'phone': '314fdaa29e298861feb176425a27e767'}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7781.pdf')
    app = '/var/tmp/new32_cum_7797.pdf'
    final_name = 'rijal_isnad_cumulative_7797.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7781.pdf')
    app = '/var/tmp/new32_phone_7797.pdf'
    final_name = 'rijal_isnad_phone_7797.pdf'
tmp_out = os.path.join(gf, final_name + '.tmp.pdf')
total = 15414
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

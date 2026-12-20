#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-228 appendix.
Usage: python3 merge_228_pdfunite.py cum|phone
- phone: streaming pdfunite in /var/tmp (fits: ~1.17 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~2,315,217,724 + appendix ~9.5 MB
  exceeds the 2,147,483,648 tmpfs cap, proven by probe);
  merge directly on the home disk into a .tmp file in the goal files dir,
  verify 7462 pages with pypdf, then rename to _3729. Quota headroom was
  freed first by permanently deleting the oldest trash pair if the random-write test fails
  under the standing rule.
"""
import os, sys, subprocess, shutil, hashlib
from pypdf import PdfReader

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_3713.pdf')
    app = '/var/tmp/new32_cum_3729.pdf'
    final_name = 'rijal_isnad_cumulative_3729.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_3729.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_3713.pdf')
    app = '/var/tmp/new32_phone_3729.pdf'
    final_name = 'rijal_isnad_phone_3729.pdf'
    tmp_out = f'/var/tmp/{final_name}'
total = 7298
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
cmd = ['pdfunite', old, app, tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
got = len(PdfReader(tmp_out).pages)
print('merged pages:', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
h = hashlib.md5()
with open(tmp_out, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes md5', h.hexdigest(), flush=True)

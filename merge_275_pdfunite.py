#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-275 appendix.
Usage: python3 merge_275_pdfunite.py cum|phone
- phone: streaming pdfunite in /var/tmp (fits: ~1.48 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~2.76 GB + appendix ~9.6 MB
  exceeds the 2,147,483,648 tmpfs cap);
  merge directly on the home disk into a .tmp file in the goal files dir,
  verify 8802 pages with pypdf, then rename to _4482. Quota headroom: run the random-write space test first; if it fails, free quota by permanently deleting the oldest trash pair under the standing rule (rolling prune: oldest pair per new version).
"""
import os, sys, subprocess, shutil, hashlib
from pypdf import PdfReader

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_4466.pdf')
    app = '/var/tmp/new32_cum_4482.pdf'
    final_name = 'rijal_isnad_cumulative_4482.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_4482.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_4466.pdf')
    app = '/var/tmp/new32_phone_4482.pdf'
    final_name = 'rijal_isnad_phone_4482.pdf'
    tmp_out = f'/var/tmp/{final_name}'
total = 8802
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

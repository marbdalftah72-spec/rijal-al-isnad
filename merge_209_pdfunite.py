#!/usr/bin/env python3
"""Merge batch-209 appendix with streaming pdfunite via /var/tmp.
Usage: python3 merge_209_pdfunite.py cum|phone
pdfunite old _3409 (goal files) + new32 appendix (/var/tmp) -> /var/tmp
(2.0 GB tmpfs; projected cum ~2.136 GB, inside the 2,147,483,648 limit),
verify 6690 pages with pypdf, then move the final into the goal files
as _3425 (same filesystem rename, no extra space needed).
"""
import os, sys, subprocess, shutil
from pypdf import PdfReader

which = sys.argv[1]
assert which in ('cum', 'phone'), which
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_3409.pdf')
    app = '/var/tmp/new32_cum_3425.pdf'
    final_name = 'rijal_isnad_cumulative_3425.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_3409.pdf')
    app = '/var/tmp/new32_phone_3425.pdf'
    final_name = 'rijal_isnad_phone_3425.pdf'
total = 6690
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
tmp_out = f'/var/tmp/{final_name}'
cmd = ['pdfunite', old, app, tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
got = len(PdfReader(tmp_out).pages)
print('merged pages:', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes', flush=True)

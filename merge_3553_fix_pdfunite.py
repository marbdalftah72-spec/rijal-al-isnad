#!/usr/bin/env python3
"""Merge batch-217 FIX chunk part-files with streaming pdfunite.
Generalized from merge_3409_fix_pdfunite.py. Verifies every chunk's page
count first, pdfunites in numeric order, verifies 6946 pages with pypdf,
then moves the final into the goal files as _3553 (overwriting the
pre-fix file by rename — same filesystem, no extra space needed).
The PHONE (1.2 GB) merges through /var/tmp (2.0 GB tmpfs, fits). The
CUMULATIVE (2.22 GB) EXCEEDS /var/tmp — it merges on the home disk
(write .tmp in the goal files dir, then rename).
Usage: python3 merge_3553_fix_pdfunite.py cum|phone
"""
import os, sys, subprocess, shutil
from pypdf import PdfReader

which = sys.argv[1]
assert which in ('cum', 'phone'), which
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    base = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf')
    final_name = 'rijal_isnad_cumulative_3553.pdf'
else:
    base = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
    final_name = 'rijal_isnad_phone_3553.pdf'
CH = 40
total = 6946
nchunks = (total + CH - 1) // CH
parts = []
for i in range(nchunks):
    part = base + f'.part{i}.pdf'
    assert os.path.exists(part), f'missing chunk {i}: {part}'
    expected = min(CH, total - i * CH)
    got = len(PdfReader(part).pages)
    assert got == expected, f'chunk {i}: {got} != {expected}'
    parts.append(part)
print('all', nchunks, 'chunks verified, total pages', total, flush=True)
if which == 'phone':
    tmp_out = f'/var/tmp/{final_name}'
else:
    tmp_out = os.path.join(gf, final_name + '.tmp')
cmd = ['pdfunite'] + parts + [tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
got = len(PdfReader(tmp_out).pages)
print('merged pages:', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, flush=True)
for part in parts:
    os.remove(part)
print('chunks cleaned for', which, flush=True)

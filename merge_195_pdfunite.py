#!/usr/bin/env python3
"""Merge batch-195 chunk part-files with streaming pdfunite via /var/tmp.
Usage: python3 merge_195_pdfunite.py cum|phone
Verifies every chunk's page count with pdfinfo first, pdfunites in numeric
order to /var/tmp (2.0 GB tmpfs, one PDF at a time), verifies 6240 pages
with pdfinfo, then moves the final into the goal files as _3200.
"""
import os, sys, subprocess, shutil, re

which = sys.argv[1]
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    base = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf')
    final_name = 'rijal_isnad_cumulative_3200.pdf'
else:
    base = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
    final_name = 'rijal_isnad_phone_3200.pdf'
CH = 40
total = 6240
nchunks = (total + CH - 1) // CH

def pdfinfo_pages(path):
    out = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    assert out.returncode == 0, f'pdfinfo failed on {path}: {out.stderr}'
    m = re.search(r'^Pages:\s+(\d+)', out.stdout, re.M)
    assert m, f'no Pages line in pdfinfo for {path}'
    return int(m.group(1))

parts = []
for i in range(nchunks):
    part = base + f'.part{i}.pdf'
    assert os.path.exists(part), f'missing chunk {i}: {part}'
    expected = min(CH, total - i * CH)
    got = pdfinfo_pages(part)
    assert got == expected, f'chunk {i}: {got} != {expected}'
    parts.append(part)
print('all', nchunks, 'chunks verified, total pages', total, flush=True)
tmp_out = f'/var/tmp/{final_name}'
cmd = ['pdfunite'] + parts + [tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
got = pdfinfo_pages(tmp_out)
print('merged pages:', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, flush=True)
# clean up chunk parts for this base only after successful move
for part in parts:
    os.remove(part)
print('chunks cleaned for', which, flush=True)

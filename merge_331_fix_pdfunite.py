#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-merge batch-331 appendix (FIXED order) into _5379, replacing the
defective delivered pair. Merges _5363 (correct prior cumulative) + the
fixed 32-page appendix — NOT the defective _5379.
Usage: python3 merge_331_fix_pdfunite.py cum|phone
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 10594 pages with pdfinfo, then rename over _5379.
- phone: streaming pdfunite in /var/tmp, then move to goal files.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5363.pdf')
    app = '/var/tmp/new32_cum_5379_fix.pdf'
    final_name = 'rijal_isnad_cumulative_5379.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5379.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5363.pdf')
    app = '/var/tmp/new32_phone_5379_fix.pdf'
    final_name = 'rijal_isnad_phone_5379.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}.fix.pdf' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 10594
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
cmd = ['pdfunite', old, app, tmp_out]
r = subprocess.run(cmd, capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
info = subprocess.run(['pdfinfo', tmp_out], capture_output=True, text=True)
got = int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))
print('merged pages (pdfinfo):', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
h = hashlib.md5()
with open(tmp_out, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes md5', h.hexdigest(), flush=True)

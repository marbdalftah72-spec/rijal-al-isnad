#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-322 appendix (REBUILD from corrected _5219).
Usage: python3 merge_322_pdfunite.py cum|phone
Rebuilds _5235 from the CORRECTED _5219 (cumulative md5
8f3ff1f71e230b6ab0cdffa297072ad8, phone md5 f85c923818525140d743042cfffee1f7)
— NOT from the stale _5235 on disk (md5 54214c943f90805203f254b4381d1b4a),
which was built from the mixed _5219 (5206/5211 in draft wording).
- phone: streaming pdfunite in /var/tmp (fits: ~1.7 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~3.25 GB + appendix ~9.6 MB
  exceeds the 2,147,483,648 tmpfs cap);
  merge directly on the home disk into a .tmp file in the goal files dir,
  verify 10306 pages with pdfinfo (batch-311 lesson: pypdf page-count on the
  ~3.1 GB cumulative was OOM-killed twice in this environment; pdfinfo is the
  documented authority for the cumulative), then rename to _5235.
  Quota headroom: run the random-write space test first (~4.0 GB); if it
  fails, free quota by permanently deleting the oldest trash pair under the
  standing rule (rolling prune: oldest pair per new version).
"""
import os, sys, subprocess, shutil, hashlib, re
from pypdf import PdfReader

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5219.pdf')
    app = '/var/tmp/new32_cum_5235.pdf'
    final_name = 'rijal_isnad_cumulative_5235.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5235.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5219.pdf')
    app = '/var/tmp/new32_phone_5235.pdf'
    final_name = 'rijal_isnad_phone_5235.pdf'
    # batch 304 lesson: /var/tmp filled with a foreign 853 MB file mid-run;
    # merge the phone there only if >= 1.8 GB free, else on the home disk.
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 10306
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-341 appendix into _5539.
Usage: python3 merge_341_pdfunite.py cum|phone
Builds _5539 from _5523 (10,882 pages).
DO NOT RUN until the _5523 pair (cumulative + phone) exists - batch 340's
phone merge was still pending when this script was written.

- phone: streaming pdfunite in /var/tmp (fits: ~1.9 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~3.4 GB exceeds the 2,147,483,648
  tmpfs cap); merge directly on the home disk into a .tmp file in the goal
  files dir, verify 10882 pages with pdfinfo (batch-311 lesson: pypdf
  page-count on the ~3.1 GB cumulative was OOM-killed twice in this
  environment; pdfinfo is the documented authority for the cumulative),
  then rename to _5523.
  Quota headroom: run the random-write space test first (~4.0 GB); if it
  fails, free quota by permanently deleting the oldest trash pair under the
  standing rule (rolling prune: oldest pair per new version). Batch 338:
  the _5379 trash pair (~5.14 GB) was permanently deleted as the remedy in batch 338.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5523.pdf')
    app = '/var/tmp/new32_cum_5539.pdf'
    final_name = 'rijal_isnad_cumulative_5539.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5539.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5523.pdf')
    app = '/var/tmp/new32_phone_5539.pdf'
    final_name = 'rijal_isnad_phone_5539.pdf'
    # batch 304 lesson: /var/tmp filled with a foreign 853 MB file mid-run;
    # merge the phone there only if >= 1.8 GB free, else on the home disk.
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 10914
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

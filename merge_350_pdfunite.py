#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-350 appendix into _5683.
Usage: python3 merge_350_pdfunite.py cum|phone
Builds _5683 from _5667 (11,170 pages).
DO NOT RUN until the _5667 pair (cumulative + phone) exists in the goal files.

- phone: streaming pdfunite in /var/tmp (fits: ~1.9 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~3.5 GB exceeds the 2,147,483,648
  tmpfs cap); merge directly on the home disk into a .tmp file in the goal
  files dir, verify 11202 pages with pdfinfo (batch-311 lesson: pypdf
  page-count on the ~3.1 GB cumulative was OOM-killed twice in this
  environment; pdfinfo is the documented authority for the cumulative),
  then rename to _5683.
  Quota headroom: run the random-write space test first (~4.0 GB); if it
  fails, free quota by permanently deleting the oldest trash pair under the
  standing rule (rolling prune: oldest pair per new version). Batch 346:
  the _5459 trash pair (~5.2 GB) was permanently deleted as the remedy
  (space test then passed 4,294,967,296 bytes, dd exit 0). Batch 346:
  the _5475 trash pair (~4.9 GB) was permanently deleted as the remedy
  (space test then passed 4,294,967,296 bytes, dd exit 0).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5667.pdf')
    app = '/var/tmp/new32_cum_5683.pdf'
    final_name = 'rijal_isnad_cumulative_5683.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5683.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5667.pdf')
    app = '/var/tmp/new32_phone_5683.pdf'
    final_name = 'rijal_isnad_phone_5683.pdf'
    # batch 304 lesson: /var/tmp filled with a foreign 853 MB file mid-run;
    # merge the phone there only if >= 1.8 GB free, else on the home disk.
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 11202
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

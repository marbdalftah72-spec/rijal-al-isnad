#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-358 appendix into _5811 (REBUILD, corrected composition).
Usage: python3 merge_358_pdfunite.py cum|phone
Builds _5811 from _5795 (11,426 pages).
BASE LIVES IN TRASH: the _5795 pair was trimmed to trash after the parallel
run built the (wrong-composition) _5811; the wrong _5811 pair is trashed
FIRST, then this script reads the _5795 base from the trash directory
(never moved, never deleted) and writes the corrected _5811 fresh to the
goal files. DO NOT RUN until the wrong _5811 pair has been trashed.

- phone: streaming pdfunite in /var/tmp (fits: ~1.95 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~3.6 GB exceeds the 2,147,483,648
  tmpfs cap); merge directly on the home disk into a .tmp file in the goal
  files dir, verify 11458 pages with pdfinfo (batch-311 lesson: pypdf
  page-count on the ~3.1 GB cumulative was OOM-killed twice in this
  environment; pdfinfo is the documented authority for the cumulative),
  then rename to _5811.
  Quota headroom: run the random-write space test first (~4.0 GB); if it
  fails, free quota by permanently deleting the oldest trash pair under the
  standing rule (rolling prune: oldest pair per new version).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
trash = os.path.expanduser('~/.local/share/Trash/files')
if which == 'cum':
    old = os.path.join(trash, 'rijal_isnad_cumulative_5795.pdf')
    app = '/var/tmp/new32_cum_5811.pdf'
    final_name = 'rijal_isnad_cumulative_5811.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5811.tmp.pdf')
else:
    old = os.path.join(trash, 'rijal_isnad_phone_5795.pdf')
    app = '/var/tmp/new32_phone_5811.pdf'
    final_name = 'rijal_isnad_phone_5811.pdf'
    # batch 304 lesson: /var/tmp filled with a foreign 853 MB file mid-run;
    # merge the phone there only if >= 1.8 GB free, else on the home disk.
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 11458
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

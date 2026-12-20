#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-359 appendix into _5827 (REBUILD, corrected composition).
Usage: python3 merge_359_pdfunite.py cum|phone
Builds _5827 from _5811 (11,458 pages).
BASE LIVES IN TRASH: the corrected _5811 pair (coordinator-verified md5s
cum 50431257956fd911612ad45e0fd36528 / phone bb2f34165ffc1d848d8ae080f8b17130)
was trimmed to trash as the .2 pair after the scheduled run built the
(wrong-composition) _5827; the wrong _5827 pair is trashed FIRST, then this
script reads the corrected _5811 base from the trash directory (never moved,
never deleted) and writes the corrected _5827 fresh to the goal files.
DO NOT RUN until the wrong _5827 pair has been trashed AND the base md5s
have been verified (the script asserts them itself before merging).

- phone: streaming pdfunite in /var/tmp (fits: ~1.95 GB), then move to goal files.
- cum: /var/tmp CANNOT hold it (merged ~3.6 GB exceeds the 2,147,483,648
  tmpfs cap); merge directly on the home disk into a .tmp file in the goal
  files dir, verify 11490 pages with pdfinfo (batch-311 lesson: pypdf
  page-count on the ~3.1 GB cumulative was OOM-killed twice in this
  environment; pdfinfo is the documented authority for the cumulative),
  then rename to _5827.
  Quota headroom: run the random-write space test first (~4.0 GB); if it
  fails, free quota by permanently deleting the oldest trash pair under the
  standing rule (rolling prune: oldest pair per new version).
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
trash = os.path.expanduser('~/.local/share/Trash/files')
# base md5s: coordinator-verified corrected _5811 (2026-12-06 ~04:30 EET)
BASE_MD5 = {
    'cum': '50431257956fd911612ad45e0fd36528',
    'phone': 'bb2f34165ffc1d848d8ae080f8b17130',
}
if which == 'cum':
    old = os.path.join(trash, 'rijal_isnad_cumulative_5811.2.pdf')
    app = '/var/tmp/new32_cum_5827.pdf'
    final_name = 'rijal_isnad_cumulative_5827.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5827.tmp.pdf')
else:
    old = os.path.join(trash, 'rijal_isnad_phone_5811.2.pdf')
    app = '/var/tmp/new32_phone_5827.pdf'
    final_name = 'rijal_isnad_phone_5827.pdf'
    # batch 304 lesson: /var/tmp filled with a foreign 853 MB file mid-run;
    # merge the phone there only if >= 1.8 GB free, else on the home disk.
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 11490
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
# verify the base is the CORRECTED _5811 before merging (never merge from a
# wrong-composition base)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE CORRECTED _5811 - ABORT'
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

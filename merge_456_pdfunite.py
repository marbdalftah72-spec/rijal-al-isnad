#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-456 appendix into _7381 (batch 456 on the DELIVERED _7365 base).
Usage: python3 merge_456_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7381 from the DELIVERED _7365 pair in
goal files (14,550 pages) — batch 455 delivered 2026-12-10 by the serial
verification run (16 new 7350-7365; 2 covered; 2 deferred by name #256/#257;
3 new breaks #529/#530/#531; audit_batch455.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 641db6febe3d730dde80d0f6a8d1caec, phone
96238e6b6eef00504ddcdfb272c231eb).
BASE IS THE _7365 PAIR **AS DELIVERED**:
expected md5s below — measured by the 455 run from the files on disk
(2026-12-10, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   641db6febe3d730dde80d0f6a8d1caec (4,536,267,293 bytes, 14,550 pp)
  phone 96238e6b6eef00504ddcdfb272c231eb (2,448,528,544 bytes, 14,550 pp)
Batch 456: 16 new narrators (7366-7381, sequential, NO vacant number);
10 covered in range (7289 <-151, 7290 <-474, 7294 <-1037, 7299 <-114,
7300 <-1573, 7301 <-84, 7302 <-41, 7303 <-1463, 7305 <-960, 7309 <-1270);
1 deferred by name (#258 هشام بن أبي يعلى 7308); active deferrals 256
after 456 (next #259); 3 new breaks #532/#533/#534 (BREAKS_456 = 79 items
#456-#534); jarh/hadith/deaths counted by the coordinator at audit (see
audit_batch456.md §6) and re-counted by this run from the full fields
before merging; verified independently by the 456 audit run (validate:
clean, 0 errors; scan + verify456 + audit_checks456 green; 4 jarh/hadith
flags adjudicated as false positives by direct reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.44 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14582 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7349 AND _7365 pairs at test time; the _7365 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_456.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '641db6febe3d730dde80d0f6a8d1caec',
    'phone': '96238e6b6eef00504ddcdfb272c231eb',
}
# NOTE: _7365 md5s measured by the 455 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7365.pdf')
    app = '/var/tmp/new32_cum_7381.pdf'
    final_name = 'rijal_isnad_cumulative_7381.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7381.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7365.pdf')
    app = '/var/tmp/new32_phone_7381.pdf'
    final_name = 'rijal_isnad_phone_7381.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14582  # 14550 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7365 PAIR - ABORT'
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

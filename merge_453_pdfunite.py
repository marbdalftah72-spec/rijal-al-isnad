#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-453 appendix into _7333 (batch 453 on the DELIVERED _7317 base).
Usage: python3 merge_453_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7333 from the DELIVERED _7317 pair in
goal files (14,454 pages) — batch 452 delivered 2026-12-09 by the serial
verification run (16 new 7302-7317; 2 covered; 0 deferred by name;
3 new breaks #524/#525/#526; audit_batch452.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 62c98105ff122544003a9dbe15a95ec2, phone
d439f075a646d7b8e2954f1c0401c5d3).
BASE IS THE _7317 PAIR **AS DELIVERED**:
expected md5s below — measured by the 452 run from the files on disk
(2026-12-09, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   62c98105ff122544003a9dbe15a95ec2 (4,507,344,846 bytes, 14,454 pp)
  phone d439f075a646d7b8e2954f1c0401c5d3 (2,433,036,037 bytes, 14,454 pp)
Batch 453: 16 new narrators (7318-7333, sequential, NO vacant number);
2 covered in range (7235 <-1522, 7242 <-1433); 1 deferred by name #255
(7240); active deferrals 253 after 453 (next #256);
1 new break #527 (BREAKS_453 = 72 items #456-#527);
jarh/hadith/deaths counted by the coordinator at audit (see
audit_batch453.md §6-7) and re-counted by this run from the full fields
before merging; verified independently by the 453 audit run (validate:
2 adjudicated errors only; scan + verify453 + audit_checks453 green).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14486 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7301 AND _7317 pairs at test time; the _7317 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  The first 6.0 GB test FAILED at 5,983,272,960 bytes (Disk quota exceeded),
  so the _7301 pair (oldest with content, fully inside _7317 by
  construction) was permanently deleted first, then the test was re-run.
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_453.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '62c98105ff122544003a9dbe15a95ec2',
    'phone': 'd439f075a646d7b8e2954f1c0401c5d3',
}
# NOTE: _7317 md5s measured by the 452 run from the delivered pair on disk
# (2026-12-09, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7317.pdf')
    app = '/var/tmp/new32_cum_7333.pdf'
    final_name = 'rijal_isnad_cumulative_7333.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7333.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7317.pdf')
    app = '/var/tmp/new32_phone_7333.pdf'
    final_name = 'rijal_isnad_phone_7333.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14486  # 14454 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7317 PAIR - ABORT'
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

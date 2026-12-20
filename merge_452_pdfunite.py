#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-452 appendix into _7317 (batch 452 on the DELIVERED _7301 base).
Usage: python3 merge_452_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7317 from the DELIVERED _7301 pair in
goal files (14,422 pages) — batch 451 delivered 2026-12-09 by the serial
verification run (16 new 7286-7301; 0 covered; 0 deferred by name;
0 new breaks; audit_batch451.md; md5s measured by that run from the
files on disk via pdfinfo + md5sum, and RE-MEASURED by this run before merging).
BASE IS THE _7301 PAIR **AS DELIVERED**:
expected md5s below — measured by the 451 run from the files on disk
(2026-12-09, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   5382e60a2adecbbd1c1d6e00537588b5 (4,497,325,418 bytes, 14,422 pp)
  phone 95472a6de7c16684fe580fac7c004a03 (2,427,626,857 bytes, 14,422 pp)
Batch 452: 16 new narrators (7302-7317, sequential, NO vacant number);
2 covered in range (7221 <-1525, 7225 <-773); 0 deferred by name in range;
active deferrals 252 after 452 (next #255);
3 new breaks #524/#525/#526 (BREAKS_452 = 71 items #456-#526);
jarh/hadith/deaths counted by the coordinator at audit and re-counted by
this run from the full fields (11/1/4, 3/5/8, 5/3/8);
verified independently by this run (validate + scan + verify452 green,
audit_checks452 0 numbering violations; assembly fix FIX 12 documented in
audit_batch452.md — 7311's chain drops the Prophet, shuyukh=[] hi=0).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14454 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7285 AND _7301 pairs; the _7301 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7301 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7301 base pair;
  the _7285 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7301 by construction). Delete only one pair at a time, with a
  re-test between.
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_452.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '5382e60a2adecbbd1c1d6e00537588b5',
    'phone': '95472a6de7c16684fe580fac7c004a03',
}
# NOTE: _7301 md5s measured by the 451 run from the delivered pair on disk
# (2026-12-09, before merging); re-measure by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7301.pdf')
    app = '/var/tmp/new32_cum_7317.pdf'
    final_name = 'rijal_isnad_cumulative_7317.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7317.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7301.pdf')
    app = '/var/tmp/new32_phone_7317.pdf'
    final_name = 'rijal_isnad_phone_7317.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14454  # 14422 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7301 PAIR - ABORT'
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

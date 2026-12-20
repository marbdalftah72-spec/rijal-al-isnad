#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-409 appendix into _6628 (batch 409 on the DELIVERED _6612 base).
Usage: python3 merge_409_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6628 from the DELIVERED _6612 pair in
goal files (13,046 pages) — batch 408 delivered 2026-12-07 (16 new 6597-6612,
sequential, NO vacant number; 3 covered; 3 deferred by name #227-#229;
1 break; verified independently in the same run).
BASE IS THE _6612 PAIR **AS DELIVERED**:
expected md5s below — measured by the 408 delivery run from the files on disk
(2026-12-07, PROGRESS.md batch-408 section),
and re-verified by this run before merging.
  cum   6cd3c564d5a220647a750d18c3cf10d6 (4,078,594,970 bytes, 13,046 pp)
  phone b6aa6ea27f9bea940a3a94b584624ee7 (2,203,301,432 bytes, 13,046 pp)
Batch 409: 16 new narrators (6613-6628 sequential, NO vacant number);
5 covered (6333<-1436, 6335<-1071, 6348<-1045, 6349<-1625, 6353<-1671);
1 deferred by name (6352 <- #230); 6 breaks in range (#439-#444);
0 skipped; jarh 8/3/5 and hadith 4/1/11 by the coordinator's own full-field
reads; verified independently in this run (validate + scan + verify409 green,
numbering 16/16 exact, coverage checked in main files + audit lines).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13078 pages with pdfinfo, then rename to _6628.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6612 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6596 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 409 base is _6612) and ONLY after the
  _6612 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '6cd3c564d5a220647a750d18c3cf10d6',
    'phone': 'b6aa6ea27f9bea940a3a94b584624ee7',
}
# NOTE: _6612 md5s measured by the 408 delivery run from the delivered pair
# on disk (2026-12-07, PROGRESS.md batch-408 section); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6612.pdf')
    app = '/var/tmp/new32_cum_6628.pdf'
    final_name = 'rijal_isnad_cumulative_6628.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6612.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6612.pdf')
    app = '/var/tmp/new32_phone_6628.pdf'
    final_name = 'rijal_isnad_phone_6628.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13078  # 13046 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6612 PAIR - ABORT'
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

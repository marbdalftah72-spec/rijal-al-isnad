#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-408 appendix into _6612 (batch 408 on the DELIVERED _6596 base).
Usage: python3 merge_408_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6612 from the DELIVERED _6596 pair in
goal files (13,014 pages) — batch 407 delivered 2026-12-07 (16 new 6581-6596,
sequential, NO vacant number; 8 covered; 5 deferred by name #222-#226;
2 breaks; jarh 11/4/1 and hadith 4/0/12; verified independently in the
same run).
BASE IS THE _6596 PAIR **AS DELIVERED**:
expected md5s below — measured by the 407 delivery run from the files on disk
(2026-12-07, PROGRESS.md batch-407 section),
and re-verified by this run before merging.
  cum   09ee7cc897a420126fd6370bd3967dbe (4,068,318,517 bytes, 13,014 pp)
  phone 2ae0905dbb6fa48510a18d10e433dd78 (2,197,780,629 bytes, 13,014 pp)
Batch 408: 16 new narrators (6597-6612 sequential, NO vacant number);
3 covered (6326<-1544, 6327<-229, 6328<-222); 3 deferred by name
(6319 <- #227, 6321 <- #228, 6322 <- #229); 1 break in range (#438);
0 skipped; jarh 12/3/1 and hadith 1/0/15 by the coordinator's own full-field
reads; verified independently in this run (validate + scan + verify408 green,
numbering 16/16, coverage checked in main files).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13046 pages with pdfinfo, then rename to _6612.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6596 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6580 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 408 base is _6596) and ONLY after the
  _6596 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '09ee7cc897a420126fd6370bd3967dbe',
    'phone': '2ae0905dbb6fa48510a18d10e433dd78',
}
# NOTE: _6596 md5s measured by the 407 delivery run from the delivered pair
# on disk (2026-12-07, PROGRESS.md batch-407 section); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6596.pdf')
    app = '/var/tmp/new32_cum_6612.pdf'
    final_name = 'rijal_isnad_cumulative_6612.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6596.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6596.pdf')
    app = '/var/tmp/new32_phone_6612.pdf'
    final_name = 'rijal_isnad_phone_6612.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13046  # 13014 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6596 PAIR - ABORT'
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

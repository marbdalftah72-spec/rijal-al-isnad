#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-407 appendix into _6596 (batch 407 on the DELIVERED _6580 base).
Usage: python3 merge_407_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6596 from the DELIVERED _6580 pair in
goal files (12,982 pages) — batch 406 delivered 2026-12-07 (16 new 6565-6580,
sequential, NO vacant number; 4 covered; 3 deferred by name #219-#221; 4
breaks; jarh 9/6/1 and hadith 1/2/13 by the coordinator's own full-field
reads; verified independently in the same run).
BASE IS THE _6580 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-07, PROGRESS.md batch-406 section),
and re-verified by this run before merging.
  cum   5577cf66e6f950b04b8e58d29dd46dc0 (4,057,994,836 bytes, 12,982 pp)
  phone 84385f7acd475f0142695e6c75eac8eb (2,192,239,557 bytes, 12,982 pp)
Batch 407: 16 new narrators (6581-6596 sequential, NO vacant number);
8 covered (6288<-1558, 6291<-71, 6293<-1075, 6296<-9, 6297<-1635, 6300<-453,
6304<-1515, 6305<-1008); 5 deferred by name (6287 <- #222, 6289 <- #223,
6294 <- #224, 6303 <- #225, 6307 <- #226); 2 breaks in range (#436, #437);
0 skipped; jarh 11/4/1 and hadith 4/0/12 by the coordinator's own full-field
reads; verified independently in the same run.
- phone: merge on the HOME disk (phone output is ~2.19 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13014 pages with pdfinfo, then rename to _6596.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6580 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6564 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 407 base is _6580) and ONLY after the
  _6580 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '5577cf66e6f950b04b8e58d29dd46dc0',
    'phone': '84385f7acd475f0142695e6c75eac8eb',
}
# NOTE: _6580 md5s measured by this run from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-406 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6580.pdf')
    app = '/var/tmp/new32_cum_6596.pdf'
    final_name = 'rijal_isnad_cumulative_6596.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6580.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6580.pdf')
    app = '/var/tmp/new32_phone_6596.pdf'
    final_name = 'rijal_isnad_phone_6596.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13014  # 12982 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6580 PAIR - ABORT'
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

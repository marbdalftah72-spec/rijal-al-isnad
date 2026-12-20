#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-410 appendix into _6644 (batch 410 on the DELIVERED _6628 base).
Usage: python3 merge_410_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6644 from the DELIVERED _6628 pair in
goal files (13,078 pages) — batch 409 delivered 2026-12-07 (16 new 6613-6628,
sequential, NO vacant number; 5 covered; 1 deferred by name #230;
6 breaks; verified independently in the same run).
BASE IS THE _6628 PAIR **AS DELIVERED**:
expected md5s below — measured by the 409 delivery run from the files on disk
(2026-12-07, PROGRESS.md batch-409 section),
and re-verified by this run before merging.
  cum   68cc09ca2d47ec426344bc74be31c53c (4,088,593,030 bytes, 13,078 pp)
  phone f3f61fd0536003a66b3e4821494beef1 (2,208,667,148 bytes, 13,078 pp)
Batch 410: 16 new narrators (6629-6644 sequential, NO vacant number);
4 covered (6359<-1584, 6367<-1649, 6368<-839, 6372<-909);
2 deferred by name (6357 <- #231, 6360 <- #232); 4 breaks in range (#445-#448);
0 skipped; jarh 13/0/3 and hadith 2/1/13 by the coordinator's own full-field
reads; verified independently in this run (validate + scan + verify410 green,
numbering 16/16 exact, coverage checked in main files + audit lines).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13110 pages with pdfinfo, then rename to _6644.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6628 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6612 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 410 base is _6628) and ONLY after the
  _6628 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '68cc09ca2d47ec426344bc74be31c53c',
    'phone': 'f3f61fd0536003a66b3e4821494beef1',
}
# NOTE: _6628 md5s measured by the 409 delivery run from the delivered pair
# on disk (2026-12-07, PROGRESS.md batch-409 section); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6628.pdf')
    app = '/var/tmp/new32_cum_6644.pdf'
    final_name = 'rijal_isnad_cumulative_6644.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6628.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6628.pdf')
    app = '/var/tmp/new32_phone_6644.pdf'
    final_name = 'rijal_isnad_phone_6644.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13110  # 13078 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6628 PAIR - ABORT'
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

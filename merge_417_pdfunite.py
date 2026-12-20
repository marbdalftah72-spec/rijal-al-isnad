#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-417 appendix into _6756 (batch 417 on the DELIVERED _6740 base).
Usage: python3 merge_417_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6756 from the DELIVERED _6740 pair in
goal files (13,302 pages) — batch 416 delivered 2026-12-08 (16 new 6725-6740,
sequential, NO vacant number; 3 covered; 1 deferred by name; 2 breaks;
verified independently in the same run).
BASE IS THE _6740 PAIR **AS DELIVERED**:
expected md5s below — measured by the 416 run from the files on disk
(2026-12-08, before merging),
and re-verified by the script before merging.
  cum   7698d8cd84ed486075236f53d117421d (4,157,497,864 bytes, 13,302 pp)
  phone e241dce2e33217aece76efbbfe95c527 (2,245,596,026 bytes, 13,302 pp)
Batch 417: 16 new narrators (6741-6756 sequential, NO vacant number);
4 covered (6511<-1537, 6512<-313, 6516<-1547, 6517<-384); 0 deferred by
name; 2 breaks in range (#466 IW 7031 ->6742, #467 IW 7042 ->6741); 0 skipped; jarh 8/4/4 and
hadith 4/4/8 by the coordinator's own full-field reads; verified
independently in this run (validate + scan + verify417 green, numbering
16/16 exact (160 distance phrases), coverage checked in main files + audit lines; no coordinator
corrections before delivery).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13334 pages with pdfinfo, then rename to _6756.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6740 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The _6708 pair may be deleted
  for quota before the cum merge ONLY if the test still fails after deleting
  nothing else (md5s verified before deletion; content fully inside _6740 by construction).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '7698d8cd84ed486075236f53d117421d',
    'phone': 'e241dce2e33217aece76efbbfe95c527',
}
# NOTE: _6740 md5s measured by the 416 run from the delivered pair
# on disk (2026-12-08, before merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6740.pdf')
    app = '/var/tmp/new32_cum_6756.pdf'
    final_name = 'rijal_isnad_cumulative_6756.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6740.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6740.pdf')
    app = '/var/tmp/new32_phone_6756.pdf'
    final_name = 'rijal_isnad_phone_6756.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13334  # 13302 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6740 PAIR - ABORT'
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

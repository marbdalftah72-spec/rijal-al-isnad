#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-412 appendix into _6676 (batch 412 on the DELIVERED _6660 base).
Usage: python3 merge_412_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6676 from the DELIVERED _6660 pair in
goal files (13,142 pages) — batch 411 delivered 2026-12-08 (16 new 6645-6660,
sequential, NO vacant number; 6 covered; 2 deferred by name #233/#234;
3 breaks; verified independently in the same run).
BASE IS THE _6660 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-08, before merging),
and re-verified by the script before merging.
  cum   2d8be1e04b84f3072d68457fb451eba4 (4,109,655,384 bytes, 13,142 pp)
  phone e4c57c500081f3c77ce5ecd7da9225ae (2,220,048,388 bytes, 13,142 pp)
Batch 412: 16 new narrators (6661-6676 sequential, NO vacant number);
5 covered (6402<-1533, 6403<-1182, 6409<-62, 6415<-1274, 6419<-1657);
0 deferred by name; 4 breaks in range (#452-#455); 0 skipped; jarh 10/2/4
and hadith 3/0/13 by the coordinator's own full-field reads; verified
independently in this run (validate + scan + verify412 green, numbering
16/16 exact, coverage checked in main files + audit lines; two
coordinator corrections before delivery: 6676 numbering-note clause,
6674 death to «ت في حدود 240 هـ»).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13174 pages with pdfinfo, then rename to _6676.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6660 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6644 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 412 base is _6660) and ONLY after the
  _6660 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '2d8be1e04b84f3072d68457fb451eba4',
    'phone': 'e4c57c500081f3c77ce5ecd7da9225ae',
}
# NOTE: _6660 md5s measured by this run from the delivered pair
# on disk (2026-12-08, before merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6660.pdf')
    app = '/var/tmp/new32_cum_6676.pdf'
    final_name = 'rijal_isnad_cumulative_6676.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6660.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6660.pdf')
    app = '/var/tmp/new32_phone_6676.pdf'
    final_name = 'rijal_isnad_phone_6676.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13174  # 13142 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6660 PAIR - ABORT'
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

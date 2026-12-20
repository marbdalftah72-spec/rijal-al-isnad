#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-405 appendix into _6564 (batch 405 on the DELIVERED _6548 base).
Usage: python3 merge_405_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6564 from the DELIVERED _6548 pair in
goal files (12,918 pages) — batch 404 delivered 2026-12-07 (16 new 6533-6548,
sequential, NO vacant number; 2 covered; 2 deferred by name #212/#213; 1
break in range #431; jarh 12/3/1 and hadith 3/3/10 by the coordinator's own
full-field reads; verified independently in the same run).
BASE IS THE _6548 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-404 section),
and re-verified by this run before merging.
  cum   76262dc3c6d1dfb41cd50193003d56c0 (4,039,009,023 bytes, 12,918 pp)
  phone 0c1510669a0bf8fa9bcc426dce8fc748 (2,182,108,572 bytes, 12,918 pp)
Batch 405: 16 new narrators (6549-6564 sequential, NO vacant number);
3 covered (6251<-1319, 6252<-1320, 6257<-700); 5 deferred by name (6246 <- #214,
6250 <- #215, 6253 <- #216, 6254 <- #217, 6255 <- #218); 0 breaks in range;
0 skipped; jarh/hadith TBD by the coordinator's own full-field
reads after assembly.
- phone: merge on the HOME disk (phone output is ~2.18 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12950 pages with pdfinfo, then rename to _6564.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6548 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  is _6532 — it may be deleted ONLY if it is not a pending merge base
  (it is not: the 405 base is _6548) and ONLY after the _6548 base md5s
  above are re-verified.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '76262dc3c6d1dfb41cd50193003d56c0',
    'phone': '0c1510669a0bf8fa9bcc426dce8fc748',
}
# NOTE: _6548 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-404 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6548.pdf')
    app = '/var/tmp/new32_cum_6564.pdf'
    final_name = 'rijal_isnad_cumulative_6564.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6564.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6548.pdf')
    app = '/var/tmp/new32_phone_6564.pdf'
    final_name = 'rijal_isnad_phone_6564.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12950  # 12918 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6548 PAIR - ABORT'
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

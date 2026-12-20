#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-414 appendix into _6708 (batch 414 on the DELIVERED _6692 base).
Usage: python3 merge_414_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6708 from the DELIVERED _6692 pair in
goal files (13,206 pages) — batch 413 delivered 2026-12-08 (16 new 6677-6692,
sequential, NO vacant number; 6 covered; 0 deferred by name; 5 breaks;
verified independently in the same run).
BASE IS THE _6692 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-08, before merging),
and re-verified by the script before merging.
  cum   ffc4d8e861d0be7f8063f12955d26040 (4,128,829,265 bytes, 13,206 pp)
  phone d5920f1de089b080a0d0f53fd845417d (2,230,287,542 bytes, 13,206 pp)
Batch 414: 16 new narrators (6693-6708 sequential, NO vacant number);
1 covered (6451<-983); 0 deferred by name; 2 breaks in range (#461 IW 6967
<-2993, #462 IW 6981 <-6690); 0 skipped; jarh 4/8/4 and hadith 4/2/10 by
the coordinator's own full-field reads; verified independently in this run
(validate + scan + verify414 green, numbering 16/16 exact, coverage checked
in main files + audit lines; two coordinator corrections before delivery,
fix414.py: 6694 Prophet status thabit -> mursal, 6708 break-463 target
wording).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13238 pages with pdfinfo, then rename to _6708.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6692 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6676 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 414 base is _6692) and ONLY after the
  _6692 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'ffc4d8e861d0be7f8063f12955d26040',
    'phone': 'd5920f1de089b080a0d0f53fd845417d',
}
# NOTE: _6692 md5s measured by this run from the delivered pair
# on disk (2026-12-08, before merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6692.pdf')
    app = '/var/tmp/new32_cum_6708.pdf'
    final_name = 'rijal_isnad_cumulative_6708.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6692.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6692.pdf')
    app = '/var/tmp/new32_phone_6708.pdf'
    final_name = 'rijal_isnad_phone_6708.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13238  # 13206 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6692 PAIR - ABORT'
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

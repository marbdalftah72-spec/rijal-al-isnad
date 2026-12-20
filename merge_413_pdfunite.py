#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-413 appendix into _6692 (batch 413 on the DELIVERED _6676 base).
Usage: python3 merge_413_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6692 from the DELIVERED _6676 pair in
goal files (13,174 pages) — batch 412 delivered 2026-12-08 (16 new 6661-6676,
sequential, NO vacant number; 5 covered; 0 deferred by name; 4 breaks;
verified independently in the same run).
BASE IS THE _6676 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-08, before merging),
and re-verified by the script before merging.
  cum   0805e7b5dd0151f8b01eb360a66439fd (4,119,543,786 bytes, 13,174 pp)
  phone ab534a5d963144853a16f68705f19a5a (2,225,339,588 bytes, 13,174 pp)
Batch 413: 16 new narrators (6677-6692 sequential, NO vacant number);
6 covered (6424<-215, 6425<-11, 6426<-563, 6429<-526, 6435<-797, 6436<-386);
0 deferred by name; 5 breaks in range (#456-#460); 0 skipped; jarh 7/4/5
and hadith 4/4/8 by the coordinator's own full-field reads; verified
independently in this run (validate + scan + verify413 green, numbering
16/16 exact, coverage checked in main files + audit lines; ten
coordinator distance-formula corrections before delivery, fix_distances413.py).
- phone: merge on the HOME disk (phone output is ~2.2 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13206 pages with pdfinfo, then rename to _6692.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the PHONE merge, the _6676 base pair MUST NOT be deleted
  (batch-402 lesson: it is the pending merge's base) — merge the phone on the
  available margin instead (phone alone needs ~2.2 GB, not 6.0 GB), and delete
  the quota-test file itself first (it eats quota). The only older goal pair
  deletable for quota is _6644 — it may be deleted ONLY if it is not a
  pending merge base (it is not: the 413 base is _6676) and ONLY after the
  _6676 base md5s above are re-verified; _6548 is LEFT ALONE (task order).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '0805e7b5dd0151f8b01eb360a66439fd',
    'phone': 'ab534a5d963144853a16f68705f19a5a',
}
# NOTE: _6676 md5s measured by this run from the delivered pair
# on disk (2026-12-08, before merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6676.pdf')
    app = '/var/tmp/new32_cum_6692.pdf'
    final_name = 'rijal_isnad_cumulative_6692.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6676.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6676.pdf')
    app = '/var/tmp/new32_phone_6692.pdf'
    final_name = 'rijal_isnad_phone_6692.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13206  # 13174 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6676 PAIR - ABORT'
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

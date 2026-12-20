#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-427 appendix into _6917 (batch 427 on the DELIVERED _6901 base).
Usage: python3 merge_427_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6917 from the DELIVERED _6901 pair in
goal files (13,622 pages) — batch 426 delivered 2026-12-08
(16 new 6886-6901; 4 covered; 0 deferred by name; 2 breaks #485/#486;
audit_batch426.md; md5s measured by the verifier from the files on disk).
BASE IS THE _6901 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   6cec037316947ed354d1478e1651a7a0 (4,252,808,095 bytes, 13,622 pp)
  phone 9ea7da7a414c294b7ef21cb9248b4f54 (2,296,488,453 bytes, 13,622 pp)
Batch 427: 16 new narrators (6902-6917, sequential, NO vacant number);
8 covered (6705<-844, 6706<-133, 6709<-1106, 6710<-790, 6712<-371, 6722<-224, 6725<-271, 6726<-452);
0 deferred by name; 1 break (#487 IW 7249 -> 477);
jarh 11/4/1 and hadith 6/1/9 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify427 green,
numbering 16/16 exact (512 distance phrases), coverage checked in main
files + audit lines, audit_batch427.md; 3 clause mismatches adjudicated
against saved live bodies).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13654 pages with pdfinfo, then rename to _6917.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6885 pair (oldest in goal
  files, content fully inside _6901 by construction) may be deleted for
  quota ONLY after verifying its md5s from disk against the delivered
  record. The _6901 base pair MUST NEVER be
  deleted before both merges complete (batch-402 lesson). Delete stale
  .quota_test_* files first (they eat quota themselves). If the test
  fails before the PHONE merge after _6853 is already gone, merge the
  phone on the available margin instead (phone alone needs ~2.3 GB,
  not 6.0 GB). /var/tmp appendices vanish between merges (batch-395
  lesson) — re-verify their presence before each merge; if missing,
  re-run build_new32_427.py.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '6cec037316947ed354d1478e1651a7a0',
    'phone': '9ea7da7a414c294b7ef21cb9248b4f54',
}
# NOTE: _6901 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6901.pdf')
    app = '/var/tmp/new32_cum_6917.pdf'
    final_name = 'rijal_isnad_cumulative_6917.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6917.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6901.pdf')
    app = '/var/tmp/new32_phone_6917.pdf'
    final_name = 'rijal_isnad_phone_6917.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13654  # 13622 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6901 PAIR - ABORT'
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

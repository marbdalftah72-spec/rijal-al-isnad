#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-429 appendix into _6949 (batch 429 on the DELIVERED _6933 base).
Usage: python3 merge_429_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6949 from the DELIVERED _6933 pair in
goal files (13,686 pages) — batch 428 delivered 2026-12-08
(16 new 6918-6933; 6 covered; 3 deferred by name; 3 breaks #488-#490;
audit_batch428.md; md5s measured by the verifier from the files on disk).
BASE IS THE _6933 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   f47553d18e16463aaf9b2be97f034c41 (4,272,448,267 bytes, 13,686 pp)
  phone 34135414574514e556198e21bdb74b05 (2,307,044,581 bytes, 13,686 pp)
Batch 429: 16 new narrators (6934-6949, sequential, NO vacant number);
5 covered (6758<-289, 6761<-1047, 6762<-981, 6768<-1292, 6769<-720);
0 deferred by name; 5 breaks (#491 IW 7313, #492 IW 7314, #493 IW 7315 -> 6945,
#494 IW 7321 -> 6938, #495 IW 7331/TK 6079 displaced body of 6777);
jarh 13/2/1 and hadith 6/10 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify429 green,
numbering 16/16 exact (640 distance phrases), coverage checked in main
files + audit lines, audit_batch429.md; 3 clause mismatches adjudicated
against saved live bodies; 0 tofu in the whole batch).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13718 pages with pdfinfo, then rename to _6949.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6917 pair (oldest in goal
  files, content fully inside _6933 by construction) may be deleted for
  quota ONLY after verifying its md5s from disk against the delivered
  record (cum af86cb3dfe97b7217bfc5d4bf7760cad, phone e19fc3dadf110f6bfa82a9977f762b1b).
  The _6933 base pair MUST NEVER be
  deleted before both merges complete (batch-402 lesson). Delete stale
  .quota_test_* files first (they eat quota themselves). If the test
  fails before the PHONE merge after _6917 is already gone, merge the
  phone on the available margin instead (phone alone needs ~2.3 GB,
  not 6.0 GB). /var/tmp appendices vanish between merges (batch-395
  lesson) — re-verify their presence before each merge; if missing,
  re-run build_new32_429.py.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'f47553d18e16463aaf9b2be97f034c41',
    'phone': '34135414574514e556198e21bdb74b05',
}
# NOTE: _6933 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6933.pdf')
    app = '/var/tmp/new32_cum_6949.pdf'
    final_name = 'rijal_isnad_cumulative_6949.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6949.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6933.pdf')
    app = '/var/tmp/new32_phone_6949.pdf'
    final_name = 'rijal_isnad_phone_6949.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13718  # 13686 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6933 PAIR - ABORT'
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

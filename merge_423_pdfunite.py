#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-423 appendix into _6853 (batch 423 on the DELIVERED _6837 base).
Usage: python3 merge_423_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6853 from the DELIVERED _6837 pair in
goal files (13,494 pages) — batch 422 delivered 2026-12-08
(16 new 6822-6837; 4 covered; 1 deferred by name #239; 0 breaks;
audit_batch422.md; md5s measured by the verifier from the files on disk).
BASE IS THE _6837 PAIR **AS DELIVERED**:
expected md5s below — measured by the verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   be79376d0c926af3fb8ad062bebab9f1 (4,214,862,452 bytes, 13,494 pp)
  phone 3bba743876f061645621cd42c0d139bd (2,276,220,790 bytes, 13,494 pp)
Batch 423: 16 new narrators (6838-6853, sequential, NO vacant number);
3 covered (6623<-15, 6625<-1076, 6632<-703);
2 deferred by name #240 (6628 مسلم بن سالم الجهني) and #241
(6636 مسلم بن عبد الله أو ابن عبيد الله); 5 breaks #474-#478;
jarh 9/4/3 and hadith 3/3/10 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify423 green,
numbering 16/16 exact (368 distance phrases), coverage checked in main
files + audit lines, audit_batch423.md).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13526 pages with pdfinfo, then rename to _6853.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails before the CUM merge, the _6805 pair (oldest in goal
  files, content fully inside _6837 by construction) may be deleted for
  quota ONLY after verifying its md5s (cum
  7ad823d05c56c5e89a501fd7d8101afc, phone
  07337315b33c41e947f1318491a1d8f0). The _6837 base pair MUST NEVER be
  deleted before both merges complete (batch-402 lesson). Delete stale
  .quota_test_* files first (they eat quota themselves). If the test
  fails before the PHONE merge after _6805 is already gone, merge the
  phone on the available margin instead (phone alone needs ~2.3 GB,
  not 6.0 GB). /var/tmp appendices vanish between merges (batch-395
  lesson) — re-verify their presence before each merge; if missing,
  re-run build_new32_423.py.
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'be79376d0c926af3fb8ad062bebab9f1',
    'phone': '3bba743876f061645621cd42c0d139bd',
}
# NOTE: _6837 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6837.pdf')
    app = '/var/tmp/new32_cum_6853.pdf'
    final_name = 'rijal_isnad_cumulative_6853.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6853.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6837.pdf')
    app = '/var/tmp/new32_phone_6853.pdf'
    final_name = 'rijal_isnad_phone_6853.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13526  # 13494 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6837 PAIR - ABORT'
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

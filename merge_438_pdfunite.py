#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-438 appendix into _7093 (batch 438 on the DELIVERED _7077 base).
Usage: python3 merge_438_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7093 from the DELIVERED _7077 pair in
goal files (13,974 pages) — batch 437 delivered 2026-12-08 by this run's
coordinator (16 new 7062-7077; 2 covered; 0 deferred by name; 2 new breaks
#504/#505; audit_batch437.md; md5s measured by the delivering run's
coordinator from the files on disk via pdfinfo + md5sum, after merging,
and re-verified by the script before merging).
BASE IS THE _7077 PAIR **AS DELIVERED**:
expected md5s below — measured by the delivering run's coordinator from the
files on disk (2026-12-08 ~23:1x EET, after merging, pdfinfo + md5sum).
  cum   d31274d979f3dbb01b32183635b69fa2 (4,361,346,847 bytes, 13,974 pp)
  phone 1a9b0084d0ba44ab6e756e3167bd4bf0 (2,354,786,858 bytes, 13,974 pp)
Batch 438: 16 new narrators (7078-7093, sequential, NO vacant number);
5 covered (6940<-610, 6943<-124, 6944<-1097, 6955<-905, 6959<-1278);
0 deferred by name; 3 new breaks #506/#507/#508;
jarh 9/6/1 and hadith 5/0/11 and deaths 4/1/11 by the audit's own full-field reads;
verified (validate + scan + verify438 green, audit_checks438 0 numbering
violations; 5 jarh/hadith mismatches all false positives verified live;
no data fix needed after assembly).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14006 pages with pdfinfo, then rename to _7093.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _7077 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_438.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'd31274d979f3dbb01b32183635b69fa2',
    'phone': '1a9b0084d0ba44ab6e756e3167bd4bf0',
}
# NOTE: _7077 md5s measured by the delivering run's coordinator from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7077.pdf')
    app = '/var/tmp/new32_cum_7093.pdf'
    final_name = 'rijal_isnad_cumulative_7093.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7093.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7077.pdf')
    app = '/var/tmp/new32_phone_7093.pdf'
    final_name = 'rijal_isnad_phone_7093.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14006  # 13974 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7077 PAIR - ABORT'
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

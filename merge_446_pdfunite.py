#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-446 appendix into _7221 (batch 446 on the DELIVERED _7205 base).
Usage: python3 merge_446_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7221 from the DELIVERED _7205 pair in
goal files (14,230 pages) — batch 445 delivered 2026-12-09 by the serial
verification run (16 new 7190-7205; 4 covered; 1 deferred by name #253;
1 new break #520; audit_batch445.md; md5s measured by that run from the files
on disk via pdfinfo + md5sum, and RE-MEASURED by this run before merging).
BASE IS THE _7205 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~10:0x EET, before merging, pdfinfo + md5sum).
  cum   fa482c9ff360893e56be97781fa46888 (4,440,341,847 bytes, 14,230 pp)
  phone 6ef45fef2222d63c69f7f3f86faa4706 (2,397,218,417 bytes, 14,230 pp)
Batch 446: 16 new narrators (7206-7221, sequential, NO vacant number);
1 covered (7100 نجيح بن عبد الرحمن السندي أبو معشر <-1064);
0 deferred by name in range; active deferrals 251 after 446 (next #254);
1 new break (#521, IW 7675 إحالة نصر بن حزن ويقال عبدة بن حزن -> عبدة بن حزن
<-5029; enters 446's notes first);
jarh/hadith/deaths counted by the coordinator at audit (7/3/6, 5/2/9, 1/1/14);
verified independently by this run (validate + scan + verify446 green,
audit_checks446 0 numbering violations; jarh/hadith mismatch adjudicated by
direct read; assembly fixes FIX 2b/4/5/6/7/8/9/10/11 documented in
audit_batch446.md).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14262 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7189 AND _7205 pairs; the _7205 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7205 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7205 base pair;
  the _7189 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7205 by construction). Delete only one pair at a time, with a
  re-test between.
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_446.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'fa482c9ff360893e56be97781fa46888',
    'phone': '6ef45fef2222d63c69f7f3f86faa4706',
}
# NOTE: _7205 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~10:0x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7205.pdf')
    app = '/var/tmp/new32_cum_7221.pdf'
    final_name = 'rijal_isnad_cumulative_7221.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7221.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7205.pdf')
    app = '/var/tmp/new32_phone_7221.pdf'
    final_name = 'rijal_isnad_phone_7221.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14262  # 14230 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7205 PAIR - ABORT'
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

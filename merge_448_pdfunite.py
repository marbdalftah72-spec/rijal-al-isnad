#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-448 appendix into _7253 (batch 448 on the DELIVERED _7237 base).
Usage: python3 merge_448_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7253 from the DELIVERED _7237 pair in
goal files (14,294 pages) — batch 447 delivered 2026-12-09 by the serial
verification run (16 new 7222-7237; 3 covered; 0 deferred by name;
2 new breaks #522/#523; audit_batch447.md; md5s measured by that run from the
files on disk via pdfinfo + md5sum, and RE-MEASURED by this run before merging).
BASE IS THE _7237 PAIR **AS DELIVERED**:
expected md5s below — measured by the 447 run from the files on disk
(2026-12-09, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   358e69d8dd80b5d96869a6969bca121c (4,459,205,971 bytes, 14,294 pp)
  phone 1853ffc4a19fc05a43b64f844d723148 (2,407,284,344 bytes, 14,294 pp)
Batch 448: 16 new narrators (7238-7253, sequential, NO vacant number);
6 covered (7135 النضر بن شميل <-1196;
7143 النضر بن عبد الجبار <-1362;
7145 النضر بن عربي <-1050;
7151 نضلة بن عبيد أبو برزة الأسلمي <-303;
7152 النعمان بن بشير <-299;
7153 النعمان بن ثابت أبو حنيفة <-44);
0 deferred by name in range; active deferrals 251 after 448 (next #254);
0 new breaks (BREAKS_448 = BREAKS_447 verbatim, 68 items #456-#523);
jarh/hadith/deaths counted by the coordinator at audit (10/4/2, 4/0/12, 1/0/15);
verified independently by this run (validate + scan + verify448 green,
audit_checks448 0 numbering violations; jarh/hadith mismatches adjudicated by
direct reads; assembly fixes FIX 2b/4/5/6/7/8/9/10/11/12 documented in
audit_batch448.md).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14326 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7221 AND _7237 pairs; the _7237 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7237 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7237 base pair;
  the _7221 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7237 by construction). Delete only one pair at a time, with a
  re-test between.
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_448.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '358e69d8dd80b5d96869a6969bca121c',
    'phone': '1853ffc4a19fc05a43b64f844d723148',
}
# NOTE: _7237 md5s measured by the 447 run from the delivered pair on disk
# (2026-12-09, before merging); re-measure by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7237.pdf')
    app = '/var/tmp/new32_cum_7253.pdf'
    final_name = 'rijal_isnad_cumulative_7253.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7253.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7237.pdf')
    app = '/var/tmp/new32_phone_7253.pdf'
    final_name = 'rijal_isnad_phone_7253.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14326  # 14294 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7237 PAIR - ABORT'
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

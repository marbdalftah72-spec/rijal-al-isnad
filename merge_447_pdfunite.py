#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-447 appendix into _7237 (batch 447 on the DELIVERED _7221 base).
Usage: python3 merge_447_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7237 from the DELIVERED _7221 pair in
goal files (14,262 pages) — batch 446 delivered 2026-12-09 by the serial
verification run (16 new 7206-7221; 1 covered; 0 deferred by name;
1 new break #521; audit_batch446.md; md5s measured by that run from the files
on disk via pdfinfo + md5sum, and RE-MEASURED by this run before merging).
BASE IS THE _7221 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~10:4x EET, before merging, pdfinfo + md5sum).
  cum   34f09dc1430c021af3b71069edb2d6b8 (4,449,596,777 bytes, 14,262 pp)
  phone a100e3ab9f235f703e18e2aca35233cf (2,402,136,928 bytes, 14,262 pp)
Batch 447: 16 new narrators (7222-7237, sequential, NO vacant number);
3 covered (7119 نصر بن علي بن صهبان الكبير <-1528;
7120 نصر بن علي بن نصر الصغير <-181;
7122 نصر بن عمران أبو جمرة <-760);
0 deferred by name in range; active deferrals 251 after 447 (next #254);
2 new breaks (#522, IW 7688 وهم نصر بن علي الكوفي -> نصر بن عبد الرحمن الوشاء
<-7223; #523, IW 7694 نصر المجدر هو ابن زيد -> نصر بن زيد المجدر <-7219;
both enter 447's notes first);
jarh/hadith/deaths counted by the coordinator at audit (9/4/3, 2/2/12, 4/1/11);
verified independently by the previous run (validate + scan + verify447 green,
audit_checks447 0 numbering violations; jarh/hadith mismatches adjudicated by
direct reads; assembly fixes FIX 2b/4/5/6/7/8/9/10/11/12 documented in
audit_batch447.md).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14294 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7205 AND _7221 pairs; the _7221 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7221 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7221 base pair;
  the _7205 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7221 by construction). Delete only one pair at a time, with a
  re-test between.
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_447.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '34f09dc1430c021af3b71069edb2d6b8',
    'phone': 'a100e3ab9f235f703e18e2aca35233cf',
}
# NOTE: _7221 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~10:4x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7221.pdf')
    app = '/var/tmp/new32_cum_7237.pdf'
    final_name = 'rijal_isnad_cumulative_7237.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7237.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7221.pdf')
    app = '/var/tmp/new32_phone_7237.pdf'
    final_name = 'rijal_isnad_phone_7237.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14294  # 14262 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7221 PAIR - ABORT'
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

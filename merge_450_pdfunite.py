#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-450 appendix into _7285 (batch 450 on the DELIVERED _7269 base).
Usage: python3 merge_450_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7285 from the DELIVERED _7269 pair in
goal files (14,358 pages) — batch 449 delivered 2026-12-09 by the serial
verification run (16 new 7254-7269; 4 covered; 1 deferred by name #254;
0 new breaks; audit_batch449.md; md5s measured by that run from the
files on disk via pdfinfo + md5sum, and RE-MEASURED by this run before merging).
BASE IS THE _7269 PAIR **AS DELIVERED**:
expected md5s below — measured by the 449 run from the files on disk
(2026-12-09, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   4624ae1ff3943596132904f9c913eecf (4,478,758,524 bytes, 14,358 pp)
  phone 66038f1ed2d8fc9cad70e2dc8c7f7457 (2,417,745,182 bytes, 14,358 pp)
Batch 450: 16 new narrators (7270-7285, sequential, NO vacant number);
2 covered (7180 نفيع بن الحارث بن كلدة أبو بكرة <-301;
7182 نفيع أبو رافع الصائغ <-629);
0 deferred by name in range;
active deferrals 252 after 450 (next #255);
0 new breaks (BREAKS_450 = BREAKS_449 verbatim, 68 items #456-#523);
jarh/hadith/deaths counted by the coordinator at audit (3/6/7, 3/1/12, 2/0/14
— the hadith tally CORRECTS the expected 3/3/10: 7274/7276 are WITHOUT on the
447/448/449 standard, proven by the 449/7259 precedent);
verified independently by this run (validate + scan + verify450 green,
audit_checks450 0 numbering violations; 3 hadith flags adjudicated by
direct reads of the live bodies; assembly fixes FIX 2b/4/5/6/7/8/9/10/11/12
documented in audit_batch450.md — FIX 12: 7277's shaykh «أبو سعيد» by kunya
alone on the 4995 precedent, 7278 gains the Prophet as a thabit shaykh).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14390 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7253 AND _7269 pairs; the _7269 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7269 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7269 base pair;
  the _7253 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7269 by construction). Delete only one pair at a time, with a
  re-test between.
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_450.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '4624ae1ff3943596132904f9c913eecf',
    'phone': '66038f1ed2d8fc9cad70e2dc8c7f7457',
}
# NOTE: _7269 md5s measured by the 449 run from the delivered pair on disk
# (2026-12-09, before merging); re-measure by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7269.pdf')
    app = '/var/tmp/new32_cum_7285.pdf'
    final_name = 'rijal_isnad_cumulative_7285.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7285.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7269.pdf')
    app = '/var/tmp/new32_phone_7285.pdf'
    final_name = 'rijal_isnad_phone_7285.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14390  # 14358 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7269 PAIR - ABORT'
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

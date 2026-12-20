#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-458 appendix into _7413 (batch 458 on the DELIVERED _7397 base).
Usage: python3 merge_458_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7413 from the DELIVERED _7397 pair in
goal files (14,614 pages) — batch 457 delivered 2026-12-10 by the serial
verification run (16 new 7382-7397; 6 covered; 0 deferred by name;
3 new breaks #535/#536/#537; audit_batch457.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 7ecc3aff6fed0b66b8759bfa3a55737e, phone
a4d59a385bee092c35201738224faad6).
BASE IS THE _7397 PAIR **AS DELIVERED**:
expected md5s below — measured by the 457 run from the files on disk
(2026-12-10, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   7ecc3aff6fed0b66b8759bfa3a55737e (4,555,782,458 bytes, 14,614 pp)
  phone a4d59a385bee092c35201738224faad6 (2,458,984,445 bytes, 14,614 pp)
Batch 458: 16 new narrators (7398-7413, sequential, NO vacant number);
2 covered in range (7344 <-775, 7346 <-1658); 1 deferred by name (#259
7350 هلال بن أبي هلال البصري); active deferrals 257 after 458 (next
#260); 6 new breaks #538/#539/#540/#541/#542/#543 (BREAKS_458 = 88 items
#456-#543); jarh 8/4/4, hadith 4/3/9, deaths 1/1/14, relations 144/88/56,
alerts 90 — counted by the coordinator at audit (see audit_batch458.md
§6) and re-counted by this run from the full fields before merging;
verified independently by the 458 audit run (validate: clean, 0 errors;
scan + verify458 + audit_checks458 green; flags adjudicated at audit by
direct reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.46 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14646 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7381 AND _7397 pairs at test time; the _7397 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_458.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '7ecc3aff6fed0b66b8759bfa3a55737e',
    'phone': 'a4d59a385bee092c35201738224faad6',
}
# NOTE: _7397 md5s measured by the 457 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7397.pdf')
    app = '/var/tmp/new32_cum_7413.pdf'
    final_name = 'rijal_isnad_cumulative_7413.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7413.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7397.pdf')
    app = '/var/tmp/new32_phone_7413.pdf'
    final_name = 'rijal_isnad_phone_7413.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14646  # 14614 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7397 PAIR - ABORT'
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

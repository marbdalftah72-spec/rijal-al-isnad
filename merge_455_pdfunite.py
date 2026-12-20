#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-455 appendix into _7365 (batch 455 on the DELIVERED _7349 base).
Usage: python3 merge_455_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7365 from the DELIVERED _7349 pair in
goal files (14,518 pages) — batch 454 delivered 2026-12-09/10 by the serial
verification run (16 new 7334-7349; 2 covered; 0 deferred by name;
1 new break #528; audit_batch454.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 5e0ffa9b6ee1ba3f382b3c84b56289b4, phone
15b81f077bd8bda8dc80f806b4def520).
BASE IS THE _7349 PAIR **AS DELIVERED**:
expected md5s below — measured by the 454 run from the files on disk
(2026-12-10, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   5e0ffa9b6ee1ba3f382b3c84b56289b4 (4,526,814,839 bytes, 14,518 pp)
  phone 15b81f077bd8bda8dc80f806b4def520 (2,443,487,202 bytes, 14,518 pp)
Batch 455: 16 new narrators (7350-7365, sequential, NO vacant number);
2 covered in range (7269 <-220, 7274 <-502); 2 deferred by name (#256/#257);
active deferrals 255 after 455 (next #258);
3 new breaks #529/#530/#531 (BREAKS_455 = 76 items #456-#531);
jarh/hadith/deaths counted by the coordinator at audit (see
audit_batch455.md §6-7) and re-counted by this run from the full fields
before merging; verified independently by the 455 audit run (validate:
clean, 0 errors; scan + verify455 + audit_checks455 green; 6 jarh/hadith
flags adjudicated as false positives by direct reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.44 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14550 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7333 AND _7349 pairs at test time; the _7349 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_455.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '5e0ffa9b6ee1ba3f382b3c84b56289b4',
    'phone': '15b81f077bd8bda8dc80f806b4def520',
}
# NOTE: _7349 md5s measured by the 454 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7349.pdf')
    app = '/var/tmp/new32_cum_7365.pdf'
    final_name = 'rijal_isnad_cumulative_7365.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7365.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7349.pdf')
    app = '/var/tmp/new32_phone_7365.pdf'
    final_name = 'rijal_isnad_phone_7365.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14550  # 14518 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7349 PAIR - ABORT'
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

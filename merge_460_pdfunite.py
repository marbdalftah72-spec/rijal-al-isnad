#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-460 appendix into _7445 (batch 460 on the DELIVERED _7429 base).
Usage: python3 merge_460_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7445 from the DELIVERED _7429 pair in
goal files (14,678 pages) — batch 459 delivered 2026-12-10 by the serial
verification run (16 new 7414-7429; 3 covered; 2 deferred by name #260/#261;
0 new breaks; audit_batch459.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum c5d09d6928e55d6ef7de1bcff7bc5732, phone
8b3e12f70217d4e19c44f6da9ba6a4a6).
BASE IS THE _7429 PAIR **AS DELIVERED**:
expected md5s below — measured by the 459 run from the files on disk
(2026-12-10, before merging), and RE-MEASURED by this run before merging
(2026-12-10, md5sum + pdfinfo: both match);
the script aborts on mismatch, so it cannot run on a stale base.
  cum   c5d09d6928e55d6ef7de1bcff7bc5732 (4,575,012,094 bytes, 14,678 pp)
  phone 8b3e12f70217d4e19c44f6da9ba6a4a6 (2,469,242,905 bytes, 14,678 pp)
Batch 460: 16 new narrators (7430-7445, sequential, NO vacant number);
1 covered in range (7379 واثلة بن الأسقع <-284); 0 deferred by name;
active deferrals 259 after 460 (next #262); 1 new break (#544 IW 7976
referral واقد/وقدان أبو يعفور, between entries 7391/7392);
jarh 12/2/2, hadith 5/1/10, deaths 5/1/10, relations 252/139/113, alerts 92
— counted by the coordinator at audit (see audit_batch460.md §6) and
re-counted by this run from the full fields before merging; verified
independently by the 460 audit run (validate: clean, 0 errors; scan +
verify460 + audit_checks460 green; flags adjudicated at audit by direct
reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.46 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14710 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7413 AND _7429 pairs at test time; the _7429 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_460.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'c5d09d6928e55d6ef7de1bcff7bc5732',
    'phone': '8b3e12f70217d4e19c44f6da9ba6a4a6',
}
# NOTE: _7429 md5s measured by the 459 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7429.pdf')
    app = '/var/tmp/new32_cum_7445.pdf'
    final_name = 'rijal_isnad_cumulative_7445.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7445.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7429.pdf')
    app = '/var/tmp/new32_phone_7445.pdf'
    final_name = 'rijal_isnad_phone_7445.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14710  # 14678 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7429 PAIR - ABORT'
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

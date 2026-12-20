#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-454 appendix into _7349 (batch 454 on the DELIVERED _7333 base).
Usage: python3 merge_454_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7349 from the DELIVERED _7333 pair in
goal files (14,486 pages) — batch 453 delivered 2026-12-09 by the serial
verification run (16 new 7318-7333; 2 covered; 1 deferred by name #255;
1 new break #527; audit_batch453.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 09b423a23289a7fd6b0203f636b16fbd, phone
701ad9e589ca293f08ecd236aafea3c9).
BASE IS THE _7333 PAIR **AS DELIVERED**:
expected md5s below — measured by the 453 run from the files on disk
(2026-12-09, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   09b423a23289a7fd6b0203f636b16fbd (4,517,383,065 bytes, 14,486 pp)
  phone 701ad9e589ca293f08ecd236aafea3c9 (2,438,458,001 bytes, 14,486 pp)
Batch 454: 16 new narrators (7334-7349, sequential, NO vacant number);
2 covered in range (7256 <-1266, 7258 <-894); 0 deferred by name;
active deferrals 253 after 454 (next #256);
1 new break #528 (BREAKS_454 = 73 items #456-#528);
jarh/hadith/deaths counted by the coordinator at audit (see
audit_batch454.md §6-7) and re-counted by this run from the full fields
before merging; verified independently by the 454 audit run (validate:
clean, 0 errors; scan + verify454 + audit_checks454 green; 5 jarh/hadith
flags adjudicated as false positives by direct reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.44 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14518 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7317 AND _7333 pairs at test time; the _7333 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_454.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '09b423a23289a7fd6b0203f636b16fbd',
    'phone': '701ad9e589ca293f08ecd236aafea3c9',
}
# NOTE: _7333 md5s measured by the 453 run from the delivered pair on disk
# (2026-12-09, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7333.pdf')
    app = '/var/tmp/new32_cum_7349.pdf'
    final_name = 'rijal_isnad_cumulative_7349.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7349.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7333.pdf')
    app = '/var/tmp/new32_phone_7349.pdf'
    final_name = 'rijal_isnad_phone_7349.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14518  # 14486 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7333 PAIR - ABORT'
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

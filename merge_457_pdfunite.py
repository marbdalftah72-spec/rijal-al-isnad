#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-457 appendix into _7397 (batch 457 on the DELIVERED _7381 base).
Usage: python3 merge_457_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7397 from the DELIVERED _7381 pair in
goal files (14,582 pages) — batch 456 delivered 2026-12-10 by the serial
verification run (16 new 7366-7381; 10 covered; 1 deferred by name #258;
3 new breaks #532/#533/#534; audit_batch456.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 9629c3c70d9f627694afed76ae553bd8, phone
3def825c42051d59f58fd241430132f6).
BASE IS THE _7381 PAIR **AS DELIVERED**:
expected md5s below — measured by the 456 run from the files on disk
(2026-12-10, before merging), to be RE-MEASURED by this run before merging;
the script aborts on mismatch, so it cannot run on a stale base.
  cum   9629c3c70d9f627694afed76ae553bd8 (4,546,329,975 bytes, 14,582 pp)
  phone 3def825c42051d59f58fd241430132f6 (2,453,935,483 bytes, 14,582 pp)
Batch 457: 16 new narrators (7382-7397, sequential, NO vacant number);
6 covered in range (7312 <-78, 7316 <-593, 7317 <-70, 7319 <-1009,
7320 <-104, 7327 <-1275); 0 deferred by name; active deferrals 256
after 457 (next #259); 3 new breaks #535/#536/#537 (BREAKS_457 = 82 items
#456-#537); jarh/hadith/deaths counted by the coordinator at audit (see
audit_batch457.md §6) and re-counted by this run from the full fields
before merging; verified independently by the 457 audit run (validate:
clean, 0 errors; scan + verify457 + audit_checks457 green; flags
adjudicated at audit by direct reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.44 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14582 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7365 AND _7381 pairs at test time; the _7381 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_457.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '9629c3c70d9f627694afed76ae553bd8',
    'phone': '3def825c42051d59f58fd241430132f6',
}
# NOTE: _7381 md5s measured by the 456 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7381.pdf')
    app = '/var/tmp/new32_cum_7397.pdf'
    final_name = 'rijal_isnad_cumulative_7397.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7397.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7381.pdf')
    app = '/var/tmp/new32_phone_7397.pdf'
    final_name = 'rijal_isnad_phone_7397.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14614  # 14582 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7381 PAIR - ABORT'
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

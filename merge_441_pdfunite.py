#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-441 appendix into _7141 (batch 441 on the DELIVERED _7125 base).
Usage: python3 merge_441_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7141 from the DELIVERED _7125 pair in
goal files (14,070 pages) — batch 440 delivered 2026-12-09 by this run
(16 new 7110-7125; 2 covered; 1 deferred by name #250; no new break;
audit_batch440.md; md5s measured by the delivering run from the files on
disk via pdfinfo + md5sum, after merging, and re-verified by this run
before merging: cum 25a6dd81a57fbc914cbc8fe60e0e5a6e, phone
e9aed7ff5be9806cf8cffbd0b77a969b).
BASE IS THE _7125 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~03:0x EET, before merging, pdfinfo + md5sum).
  cum   25a6dd81a57fbc914cbc8fe60e0e5a6e (4,391,512,148 bytes, 14,070 pp)
  phone e9aed7ff5be9806cf8cffbd0b77a969b (2,371,052,846 bytes, 14,070 pp)
Batch 441: 16 new narrators (7126-7141, sequential, NO vacant number);
3 covered (7002<-1638, 7010<-1279, 7018<-1089);
1 deferred by name #251 (7022, after the range); NO new break inside the
range (breaks 456-516 carried, #510-#516 entering first time);
jarh 6/5/5 and hadith 4/0/12 and deaths 3/1/12 by my own full-field reads;
verified independently by this run (validate + scan + verify441 green,
audit_checks441 0 numbering violations; 9 jarh/hadith mismatches all false
positives verified live in saved bodies; assembly fixes FIX 2b/4/5/6
documented in audit_batch441.md; no WIDTH_OK exception — widest chain
title 1063px; centre-node truncation 14/16 — known display defect).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14102 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _7125 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_441.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '25a6dd81a57fbc914cbc8fe60e0e5a6e',
    'phone': 'e9aed7ff5be9806cf8cffbd0b77a969b',
}
# NOTE: _7125 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~03:0x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7125.pdf')
    app = '/var/tmp/new32_cum_7141.pdf'
    final_name = 'rijal_isnad_cumulative_7141.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7141.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7125.pdf')
    app = '/var/tmp/new32_phone_7141.pdf'
    final_name = 'rijal_isnad_phone_7141.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14102  # 14070 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7125 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-440 appendix into _7125 (batch 440 on the DELIVERED _7109 base).
Usage: python3 merge_440_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7125 from the DELIVERED _7109 pair in
goal files (14,038 pages) — batch 439 delivered 2026-12-09 by this run
(16 new 7094-7109; 4 covered; 1 deferred by name #249; 1 new break #509;
audit_batch439.md; md5s measured by the delivering run from the files on
disk via pdfinfo + md5sum, after merging, and re-verified by this run
before merging: cum f097ba15497f64aaa3da22217fdcfd1e, phone
0e693ef872433ac3f9dc799d25ad3ffe).
BASE IS THE _7109 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~01:5x EET, before merging, pdfinfo + md5sum).
  cum   f097ba15497f64aaa3da22217fdcfd1e (4,381,246,285 bytes, 14,038 pp)
  phone 0e693ef872433ac3f9dc799d25ad3ffe (2,365,498,629 bytes, 14,038 pp)
Batch 440: 16 new narrators (7110-7125, sequential, NO vacant number);
2 covered (6992<-235, 6994<-1054);
1 deferred by name #250; NO new break inside the range (breaks 456-509 carried);
jarh 11/2/3 and hadith 5/0/11 and deaths 5/0/11 by my own full-field reads;
verified independently by this run (validate + scan + verify440 green,
audit_checks440 0 numbering violations; 6 jarh/hadith mismatches all false
positives verified live in saved bodies; assembly fixes FIX 2/2b/2c/4
documented in audit_batch440.md; new render-level finding: 7110 chain-title
width 1605px over the 1460 limit — data correct, WIDTH_OK exception in
verify440.py).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14070 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _7109 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_440.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'f097ba15497f64aaa3da22217fdcfd1e',
    'phone': '0e693ef872433ac3f9dc799d25ad3ffe',
}
# NOTE: _7109 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~01:5x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7109.pdf')
    app = '/var/tmp/new32_cum_7125.pdf'
    final_name = 'rijal_isnad_cumulative_7125.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7125.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7109.pdf')
    app = '/var/tmp/new32_phone_7125.pdf'
    final_name = 'rijal_isnad_phone_7125.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14070  # 14038 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7109 PAIR - ABORT'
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

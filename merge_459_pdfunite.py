#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-459 appendix into _7429 (batch 459 on the DELIVERED _7413 base).
Usage: python3 merge_459_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7429 from the DELIVERED _7413 pair in
goal files (14,646 pages) — batch 458 delivered 2026-12-10 by the serial
verification run (16 new 7398-7413; 2 covered; 1 deferred by name #259;
6 new breaks #538-#543; audit_batch458.md; md5s measured by that run
from the files on disk via pdfinfo + md5sum, and RE-MEASURED by this run
before merging: cum 5ba7b3546042ca2b329547b056eb7f0e, phone
c5e822002f86287b6483d0caff8ea560).
BASE IS THE _7413 PAIR **AS DELIVERED**:
expected md5s below — measured by the 458 run from the files on disk
(2026-12-10, before merging), and RE-MEASURED by this run before merging
(2026-12-10, md5sum + pdfinfo: both match);
the script aborts on mismatch, so it cannot run on a stale base.
  cum   5ba7b3546042ca2b329547b056eb7f0e (4,565,255,966 bytes, 14,646 pp)
  phone c5e822002f86287b6483d0caff8ea560 (2,464,020,044 bytes, 14,646 pp)
Batch 459: 16 new narrators (7414-7429, sequential, NO vacant number);
3 covered in range (7359 <-1325, 7362 <-1114, 7364 <-1351); 2 deferred by
name (#260 7361 الهيثم بن حبيب شيخ محمد بن رزيق, #261 7367 الهيثم بن خالد
بن يزيد أبو صالح الكوفي وراق أبي نعيم); active deferrals 259 after 459
(next #262); 0 new breaks (BREAKS_459 = BREAKS_458, 88 items #456-#543);
jarh 9/2/5, hadith 4/3/9, deaths 4/1/11, relations 193/112/81, alerts 86
— counted by the coordinator at audit (see audit_batch459.md §6) and
re-counted by this run from the full fields before merging; verified
independently by the 459 audit run (validate: clean, 0 errors; scan +
verify459 + audit_checks459 green; flags adjudicated at audit by direct
reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.46 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14678 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7397 AND _7413 pairs at test time; the _7413 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_459.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '5ba7b3546042ca2b329547b056eb7f0e',
    'phone': 'c5e822002f86287b6483d0caff8ea560',
}
# NOTE: _7413 md5s measured by the 458 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7413.pdf')
    app = '/var/tmp/new32_cum_7429.pdf'
    final_name = 'rijal_isnad_cumulative_7429.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7429.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7413.pdf')
    app = '/var/tmp/new32_phone_7429.pdf'
    final_name = 'rijal_isnad_phone_7429.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14678  # 14646 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7413 PAIR - ABORT'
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

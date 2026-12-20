#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-461 appendix into _7461 (batch 461 on the DELIVERED _7445 base).
Usage: python3 merge_461_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7461 from the DELIVERED _7445 pair in
goal files (14,710 pages) — batch 460 closed 2026-12-10 (16 new 7430-7445;
1 covered; 0 deferred by name; 1 new break #544; audit_batch460.md; md5s
measured by that run from the files on disk via pdfinfo + md5sum, and
RE-MEASURED by this run before merging: cum
e6ce27fe5993dc3bdb8ae8dc1f34797e, phone 6c98a361f9a8460991c238063b415290).
BASE IS THE _7445 PAIR **AS DELIVERED**:
expected md5s below — measured by the 460 run from the files on disk
(2026-12-10, before merging), and RE-MEASURED by this run before merging
(2026-12-10, md5sum: both match);
the script aborts on mismatch, so it cannot run on a stale base.
  cum   e6ce27fe5993dc3bdb8ae8dc1f34797e (4,585,036,026 bytes, 14,710 pp)
  phone 6c98a361f9a8460991c238063b415290 (2,474,647,081 bytes, 14,710 pp)
Batch 461: 16 new narrators (7446-7461, sequential, NO vacant number);
4 covered in range (7392 واهب بن عبد الله <-860, 7393 وائل بن حجر <-340,
7403 ورقاء بن عمر <-1057, 7407 وضاح بن عبد الله اليشكري <-240);
0 deferred by name; active deferrals 259 after 461 (next #262);
1 new break (#545 IW 7980 wahm وائل بن علقمة, between entries 7394/7395);
jarh 8/5/3, hadith 5/3/8, deaths 2/1/13, relations 192/110/82, alerts 89
— counted by the coordinator at audit (see audit_batch461.md §6) and
re-counted by this run from the full fields before merging; verified
independently by the 461 audit run (validate: clean, 0 errors; scan +
verify461 + audit_checks461 green; flags adjudicated at audit by direct
reads of the live bodies).
- phone: merge on the HOME disk (phone output is ~2.48 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14742 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7429 AND _7445 pairs at test time; the _7445 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_461.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'e6ce27fe5993dc3bdb8ae8dc1f34797e',
    'phone': '6c98a361f9a8460991c238063b415290',
}
# NOTE: _7445 md5s measured by the 460 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7445.pdf')
    app = '/var/tmp/new32_cum_7461.pdf'
    final_name = 'rijal_isnad_cumulative_7461.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7461.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7445.pdf')
    app = '/var/tmp/new32_phone_7461.pdf'
    final_name = 'rijal_isnad_phone_7461.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14742  # 14710 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7445 PAIR - ABORT'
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

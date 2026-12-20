#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-462 appendix into _7477 (batch 462 on the DELIVERED _7461 base).
Usage: python3 merge_462_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7477 from the DELIVERED _7461 pair in
goal files (14,742 pages) — batch 461 closed 2026-12-10 (16 new 7446-7461;
4 covered; 0 deferred by name; 1 new break #545; audit_batch461.md; md5s
measured by that run from the files on disk via pdfinfo + md5sum, and
RE-MEASURED by this run before merging: cum
244656f15da0ca8464d3a5e358fdc652, phone 78e4e41832b8230caf54347c442c36ab).
BASE IS THE _7461 PAIR **AS DELIVERED**:
expected md5s below — measured by the 461 run from the files on disk
(2026-12-10, before merging), and RE-MEASURED by this run before merging
(2026-12-10, md5sum: both match);
the script aborts on mismatch, so it cannot run on a stale base.
  cum   244656f15da0ca8464d3a5e358fdc652 (4,594,589,262 bytes, 14,742 pp)
  phone 78e4e41832b8230caf54347c442c36ab (2,479,756,916 bytes, 14,742 pp)
Batch 462: 16 new narrators (7462-7477, sequential, NO vacant number)
from entries 7411-7429; 3 covered in range (7413 وقدان أبو يعفور <-745,
7414 وكيع بن الجراح <-52, 7428 الوليد بن شجاع <-1504);
0 deferred by name; active deferrals 259 after 462 (next #262);
6 new breaks (#546-#551, IW 8005/8006/8011/8013/8014/8018);
jarh 9/6/1, hadith 5/4/7, deaths 1/0/15, relations full 92/130,
displayed 48/67, alerts 89 (audit_batch462.md §6; validate clean,
scan + verify462 + audit_checks462 green).
HEADER CORRECTED 2026-12-10 by the merge-completion run: the copied
461 composition/counts in this docstring were stale; the CODE already
pointed at base _7461, appendices _7477, destination _7477.
- phone: merge on the HOME disk (phone output is ~2.48 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14774 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7445 AND _7461 pairs at test time; the _7461 base
  pair MUST NEVER be deleted before both merges complete (batch-402 lesson).
  If the test fails before the PHONE merge after the cum merge, merge the
  phone on the available margin instead (phone alone needs ~2.5 GB, not
  6.0 GB). Delete stale .quota_test_* files first (they eat quota
  themselves).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_462.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '244656f15da0ca8464d3a5e358fdc652',
    'phone': '78e4e41832b8230caf54347c442c36ab',
}
# NOTE: _7461 md5s measured by the 461 run from the delivered pair on disk
# (2026-12-10, before merging); re-measured by this run before merging;
# the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7461.pdf')
    app = '/var/tmp/new32_cum_7477.pdf'
    final_name = 'rijal_isnad_cumulative_7477.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7477.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7461.pdf')
    app = '/var/tmp/new32_phone_7477.pdf'
    final_name = 'rijal_isnad_phone_7477.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14774  # 14742 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7461 PAIR - ABORT'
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

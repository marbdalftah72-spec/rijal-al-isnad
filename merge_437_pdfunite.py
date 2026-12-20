#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-437 appendix into _7077 (batch 437 on the DELIVERED _7061 base).
Usage: python3 merge_437_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7077 from the DELIVERED _7061 pair in
goal files (13,942 pages) — batch 436 delivered 2026-12-08 (16 new 7046-7061;
2 covered; 1 deferred by name #248; 2 new breaks #502/#503; audit_batch436.md;
md5s measured by the delivering run's coordinator from the files on disk via
pdfinfo + md5sum, after merging, and re-verified by the script before merging).
BASE IS THE _7061 PAIR **AS DELIVERED**:
expected md5s below — measured by the delivering run's coordinator from the
files on disk (2026-12-08 ~22:0x EET, after merging, pdfinfo + md5sum).
  cum   81a0ab81fb0633363682baf7e86134f0 (4,351,676,247 bytes, 13,942 pp)
  phone 7be8047826fa15568d5f2d512d95d383 (2,349,614,068 bytes, 13,942 pp)
Batch 437: 16 new narrators (7062-7077, sequential, NO vacant number);
2 covered (6932<-1067, 6937<-626); 0 deferred by name; 2 new breaks #504/#505;
jarh 9/5/2 and hadith 8/1/7 and deaths 2/1/13 by the audit's own full-field reads;
verified (validate + scan + verify437 green, audit_checks437 0 numbering
violations after MAP/BREAKS rebuild; 3 jarh/hadith mismatches all false positives
verified live; 7077 full correction applied and re-verified green).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13974 pages with pdfinfo, then rename to _7077.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _7061 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_437.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '81a0ab81fb0633363682baf7e86134f0',
    'phone': '7be8047826fa15568d5f2d512d95d383',
}
# NOTE: _7061 md5s measured by the delivering run's coordinator from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7061.pdf')
    app = '/var/tmp/new32_cum_7077.pdf'
    final_name = 'rijal_isnad_cumulative_7077.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7077.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7061.pdf')
    app = '/var/tmp/new32_phone_7077.pdf'
    final_name = 'rijal_isnad_phone_7077.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13974  # 13942 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7061 PAIR - ABORT'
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

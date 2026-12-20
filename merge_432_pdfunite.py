#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-432 appendix into _6997 (batch 432 on the DELIVERED _6981 base).
Usage: python3 merge_432_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6997 from the DELIVERED _6981 pair in
goal files (13,782 pages) — batch 431 delivered 2026-12-08 (16 new 6966-6981;
8 covered; 0 deferred by name; 2 new breaks #496/#497; audit_batch431.md; md5s
measured by that run's verifier from the files on disk).
BASE IS THE _6981 PAIR **AS DELIVERED**:
expected md5s below — measured by the 431 verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum), and re-verified by this
run's coordinator from the files on disk (md5sum, 2026-12-08 17:11 EET),
and re-verified by the script before merging.
  cum   7d157067f104ee9564955ad6060b0b12 (4,302,325,243 bytes, 13,782 pp)
  phone 26e4faffc475286b2e43fa2eb4a309c9 (2,323,121,411 bytes, 13,782 pp)
Batch 432: 16 new narrators (6982-6997, sequential, NO vacant number);
4 covered (6820<-1185, 6824<-6985, 6825<-460, 6834<-996);
0 deferred by name; 0 new breaks;
jarh 6/6/4 and hadith 9/1/6 by the verifier's own full-field reads;
verified independently (validate + scan + verify432 green,
audit_checks432 0 violations; Shamela-468 correction for 6992/6993 applied;
box deaths 218/114/57 applied).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13814 pages with pdfinfo, then rename to _6997.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _6981 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_432.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '7d157067f104ee9564955ad6060b0b12',
    'phone': '26e4faffc475286b2e43fa2eb4a309c9',
}
# NOTE: _6981 md5s measured by the 431 verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6981.pdf')
    app = '/var/tmp/new32_cum_6997.pdf'
    final_name = 'rijal_isnad_cumulative_6997.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6997.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6981.pdf')
    app = '/var/tmp/new32_phone_6997.pdf'
    final_name = 'rijal_isnad_phone_6997.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13814  # 13782 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6981 PAIR - ABORT'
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

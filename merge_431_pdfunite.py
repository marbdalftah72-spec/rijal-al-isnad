#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-431 appendix into _6981 (batch 431 on the DELIVERED _6965 base).
Usage: python3 merge_431_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6981 from the DELIVERED _6965 pair in
goal files (13,750 pages) — batch 430 delivered 2026-12-08 (16 new 6950-6965;
3 covered; 1 deferred by name #247; 0 new breaks; audit_batch430.md; md5s
measured by that run's verifier from the files on disk).
BASE IS THE _6965 PAIR **AS DELIVERED**:
expected md5s below — measured by the 430 verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   2490886b2b9659ed4c244d42286bb88d (4,292,376,763 bytes, 13,750 pp)
  phone 34be9164cd7267f23fd2ac95860e68dc (2,317,765,097 bytes, 13,750 pp)
Batch 431: 16 new narrators (6966-6981, sequential, NO vacant number);
8 covered (6796<-469, 6797<-1021, 6800<-358, 6802<-1369, 6806<-1315,
6809<-45, 6812<-1234, 6815<-1166);
0 deferred by name; 2 new breaks (#496 IW 7364, #497 IW 7365);
jarh 9/4/3 and hadith 5/4/7 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify431 green,
numbering 16/16 exact (672 distance phrases), coverage checked in main
files + audit lines, audit_batch431.md; 6 jarh/hadith mismatches all the
book formula, 0 missing in quoted jarh phrases; 0 tofu in the whole batch).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13782 pages with pdfinfo, then rename to _6981.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _6965 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_431.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '2490886b2b9659ed4c244d42286bb88d',
    'phone': '34be9164cd7267f23fd2ac95860e68dc',
}
# NOTE: _6965 md5s measured by the 430 verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6965.pdf')
    app = '/var/tmp/new32_cum_6981.pdf'
    final_name = 'rijal_isnad_cumulative_6981.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6981.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6965.pdf')
    app = '/var/tmp/new32_phone_6981.pdf'
    final_name = 'rijal_isnad_phone_6981.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13782  # 13750 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6965 PAIR - ABORT'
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

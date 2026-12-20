#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-430 appendix into _6965 (batch 430 on the DELIVERED _6949 base).
Usage: python3 merge_430_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6965 from the DELIVERED _6949 pair in
goal files (13,718 pages) — batch 429 delivered 2026-12-08 by the parallel run
(16 new 6934-6949; 5 covered; 0 deferred by name; 5 breaks #491-#495;
audit_batch429.md; md5s measured by that run's verifier from the files on disk).
BASE IS THE _6949 PAIR **AS DELIVERED**:
expected md5s below — measured by the 429 verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum),
and re-verified by the script before merging.
  cum   8a0d175f0b81f924554d424587eb8c79 (4,282,800,553 bytes, 13,718 pp)
  phone 80d9aaff4f7fb3b6941994931df371c5 (2,312,637,593 bytes, 13,718 pp)
Batch 430: 16 new narrators (6950-6965, sequential, NO vacant number);
3 covered (6777<-572, 6785<-1130, 6790<-565);
1 deferred by name (#247: 6776 معبد بن خالد الجهني الصحابي — no TK tarjama);
0 new breaks (#496 not yet seen);
jarh 7/5/4 and hadith 7/3/6 by the verifier's own full-field reads;
verified independently in this run (validate + scan + verify430 green,
numbering 16/16 exact (640 distance phrases), coverage checked in main
files + audit lines, audit_batch430.md; 0 clause mismatches; 0 tofu in the whole batch).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13750 pages with pdfinfo, then rename to _6965.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _6949 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_430.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs — a stray `render.py --help` did exactly this in
  this run and had to be killed).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '8a0d175f0b81f924554d424587eb8c79',
    'phone': '80d9aaff4f7fb3b6941994931df371c5',
}
# NOTE: _6949 md5s measured by the verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6949.pdf')
    app = '/var/tmp/new32_cum_6965.pdf'
    final_name = 'rijal_isnad_cumulative_6965.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6965.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6949.pdf')
    app = '/var/tmp/new32_phone_6965.pdf'
    final_name = 'rijal_isnad_phone_6965.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13750  # 13718 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6949 PAIR - ABORT'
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

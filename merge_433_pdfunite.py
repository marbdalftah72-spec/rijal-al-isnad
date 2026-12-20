#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-433 appendix into _7013 (batch 433 on the DELIVERED _6997 base).
Usage: python3 merge_433_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7013 from the DELIVERED _6997 pair in
goal files (13,814 pages) — batch 432 delivered 2026-12-08 (16 new 6982-6997;
4 covered; 0 deferred by name; 0 new breaks; audit_batch432.md; md5s
measured by that run's verifier from the files on disk).
BASE IS THE _6997 PAIR **AS DELIVERED**:
expected md5s below — measured by the 432 verifier from the files on disk
(2026-12-08, after merging, pdfinfo + md5sum), and re-verified by this
run's coordinator from the files on disk (md5sum, 2026-12-08 17:5x EET),
and re-verified by the script before merging.
  cum   79268b73f3434b99ca90f3a5292fdea8 (4,311,874,072 bytes, 13,814 pp)
  phone 15c483ab242f678c06007a4ca86f97b5 (2,328,219,549 bytes, 13,814 pp)
Batch 433: 16 new narrators (6998-7013, sequential, NO vacant number);
5 covered (6840<-292, 6845<-1072, 6850<-1081, 6857<-1098, 6858<-1074);
0 deferred by name; 2 new breaks #498/#499;
jarh 9/5/2 and hadith 8/1/7 by the audit's own full-field reads;
verified (validate + scan + verify433 green,
audit_checks433 0 numbering violations, 6 book-phrasing hadith framings
verified against the live bodies; Shamela-470 correction for 7009 applied;
box deaths 120/104/129/155 applied).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13846 pages with pdfinfo, then rename to _7013.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _6997 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_433.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '79268b73f3434b99ca90f3a5292fdea8',
    'phone': '15c483ab242f678c06007a4ca86f97b5',
}
# NOTE: _6997 md5s measured by the 432 verifier from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6997.pdf')
    app = '/var/tmp/new32_cum_7013.pdf'
    final_name = 'rijal_isnad_cumulative_7013.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7013.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6997.pdf')
    app = '/var/tmp/new32_phone_7013.pdf'
    final_name = 'rijal_isnad_phone_7013.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13846  # 13814 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6997 PAIR - ABORT'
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

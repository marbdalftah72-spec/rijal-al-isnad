#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-435 appendix into _7045 (batch 435 on the DELIVERED _7029 base).
Usage: python3 merge_435_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7045 from the DELIVERED _7029 pair in
goal files (13,878 pages) — batch 434 delivered 2026-12-08 (16 new 7014-7029;
8 covered; 0 deferred by name; 1 new break #500; audit_batch434.md; md5s
measured by this run's coordinator from the files on disk via pdfinfo +
md5sum, after merging, and re-verified by the script before merging).
BASE IS THE _7029 PAIR **AS DELIVERED**:
expected md5s below — measured by this run's coordinator from the files on
disk (2026-12-08 ~20:24 EET, after merging, pdfinfo + md5sum).
  cum   c286a192745a924c77f2353579dd05b1 (4,331,590,959 bytes, 13,878 pp)
  phone 7a457285afc55723e1ae0f1d3077a4ce (2,338,817,125 bytes, 13,878 pp)
Batch 435: 16 new narrators (7030-7045, sequential, NO vacant number);
3 covered (6890<-662, 6898<-814, 6901<-1269); 0 deferred by name; 1 new
break #501; jarh 7/7/2 and hadith 11/0/5 and deaths 1/0/15 by the audit's
own full-field reads; verified (validate + scan + verify435 green,
audit_checks435 0 numbering violations, 2 book-phrasing hadith framings
verified against the live bodies; 6884 norm-dump corruption handled by
LIVE exception; 7045 full corrected 'المدني' -> 'مدني' before delivery,
re-verified green; box death 218 applied; أبان mursal in box documented).
- phone: merge on the HOME disk (phone output is ~2.3 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 13910 pages with pdfinfo, then rename to _7045.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold ONLY the _7029 base pair, which MUST NEVER be deleted
  before both merges complete (batch-402 lesson). If the test fails, free
  quota ONLY by permanently deleting the OLDEST TRASH pair WITH actual
  content (check du, not the list — many old trash entries are empty shells;
  per AGENTS.md batch 393: when headroom is ~0, TWO oldest pairs may be needed).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.3 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_435.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'c286a192745a924c77f2353579dd05b1',
    'phone': '7a457285afc55723e1ae0f1d3077a4ce',
}
# NOTE: _7029 md5s measured by this run's coordinator from the delivered pair
# on disk (2026-12-08, after merging); the script aborts on
# mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7029.pdf')
    app = '/var/tmp/new32_cum_7045.pdf'
    final_name = 'rijal_isnad_cumulative_7045.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7045.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7029.pdf')
    app = '/var/tmp/new32_phone_7045.pdf'
    final_name = 'rijal_isnad_phone_7045.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 13910  # 13878 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7029 PAIR - ABORT'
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

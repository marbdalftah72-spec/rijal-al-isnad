#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-442 appendix into _7157 (batch 442 on the DELIVERED _7141 base).
Usage: python3 merge_442_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7157 from the DELIVERED _7141 pair in
goal files (14,102 pages) — batch 441 delivered 2026-12-09 by the serial
verification run (16 new 7126-7141; 3 covered; 1 deferred by name #251;
no new break; audit_batch441.md; md5s measured by this run from the files
on disk via pdfinfo + md5sum, before merging, and re-verified before merging:
cum 7725997635ba52d168bd0eb2f26e2228, phone c2eb826a98c8fff7ba02c320ec5c1977).
BASE IS THE _7141 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~05:0x EET, before merging, pdfinfo + md5sum).
  cum   7725997635ba52d168bd0eb2f26e2228 (4,401,243,425 bytes, 14,102 pp)
  phone c2eb826a98c8fff7ba02c320ec5c1977 (2,376,282,989 bytes, 14,102 pp)
Batch 442: 16 new narrators (7142-7157, sequential, NO vacant number);
4 covered (7023<-717, 7024<-715, 7029<-1272, 7030<-1557);
2 deferred by name (#251: 7022, counted in 441; #252: 7036 ميزان NEW);
NO new break inside the range (breaks 456-516 carried, #510-#516 entered
441 first); jarh/hadith/deaths counted by the coordinator at audit;
verified independently by this run (validate + scan + verify442 green,
audit_checks442 0 numbering violations; jarh/hadith mismatches adjudicated
by direct reads; assembly fixes FIX 2b/4/5/6 documented in audit_batch442.md).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14134 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7125 AND _7141 pairs; the _7141 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST TRASH pair
  WITH actual content (check du, not the list — many old trash entries are
  empty shells; per AGENTS.md batch 393: when headroom is ~0, TWO oldest
  pairs may be needed). NEVER delete the _7141 base pair; the _7125 pair
  may be deleted ONLY after both 442 merges complete (it is then the
  oldest pair with content, fully inside _7157 by construction).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_442.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '7725997635ba52d168bd0eb2f26e2228',
    'phone': 'c2eb826a98c8fff7ba02c320ec5c1977',
}
# NOTE: _7141 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~03:0x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7141.pdf')
    app = '/var/tmp/new32_cum_7157.pdf'
    final_name = 'rijal_isnad_cumulative_7157.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7157.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7141.pdf')
    app = '/var/tmp/new32_phone_7157.pdf'
    final_name = 'rijal_isnad_phone_7157.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14134  # 14102 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7141 PAIR - ABORT'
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

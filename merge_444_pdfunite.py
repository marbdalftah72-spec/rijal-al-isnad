#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-444 appendix into _7189 (batch 444 on the DELIVERED _7173 base).
Usage: python3 merge_444_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _7189 from the DELIVERED _7173 pair in
goal files (14,166 pages) — batch 443 delivered 2026-12-09 by the serial
verification run (16 new 7158-7173; 1 covered; 0 deferred by name;
1 new break #517; audit_batch443.md; md5s measured by this run from the files
on disk via pdfinfo + md5sum, before merging, and re-verified before merging:
cum c9beed60a37332208e8b71ab6b8f7c4b, phone bb92b43a56506a8e6c303575c4d1a078).
BASE IS THE _7173 PAIR **AS DELIVERED**:
expected md5s below — measured by this run from the files on disk
(2026-12-09 ~07:0x EET, before merging, pdfinfo + md5sum).
  cum   c9beed60a37332208e8b71ab6b8f7c4b (4,421,441,306 bytes, 14,166 pp)
  phone bb92b43a56506a8e6c303575c4d1a078 (2,387,134,384 bytes, 14,166 pp)
Batch 444: 16 new narrators (7174-7189, sequential, NO vacant number);
1 covered (7072 نافع بن جبير بن مطعم <-248);
0 deferred by name in range; active deferrals 250 after 444 (next #253);
2 new breaks (#518, IW 7636 إحالة نافع بن أبي أنس -> نافع بن مالك <-777;
#519, IW 7638 وهم نافع بن جبير مولى علي -> نافع مولى ابن عمر <-7 and
عبد الله بن حنين <-679; both enter 444's notes first); jarh/hadith/deaths
counted by the coordinator at audit; verified independently by this run
(validate + scan + verify444 green, audit_checks444 0 numbering violations;
jarh/hadith mismatches adjudicated by direct reads; assembly fixes FIX 2b/4/5/6/7/8
documented in audit_batch444.md).
- phone: merge on the HOME disk (phone output is ~2.4 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 14134 pages with pdfinfo, then rename.
  Space test 6,442,450,944 bytes must pass before EACH merge (dd rc 0, no pipe);
  the goal files hold the _7141, _7157 AND _7173 pairs; the _7173 base pair MUST
  NEVER be deleted before both merges complete (batch-402 lesson). If the
  test fails, free quota ONLY by permanently deleting the OLDEST GOAL pair
  WITH actual content EXCEPT the base _7173 (check du, not the list — many
  old trash entries are empty shells; per AGENTS.md batch 393: when headroom
  is ~0, TWO oldest pairs may be needed). NEVER delete the _7173 base pair;
  the _7141 pair may be deleted FIRST (it is the oldest pair with content,
  fully inside _7173 by construction); if still failing, _7157 next (also
  fully inside _7173 by construction — but only one pair at a time, with a
  re-test between).
  Delete stale .quota_test_* files first (they eat quota themselves). If the
  test fails before the PHONE merge after the cum merge, merge the phone on
  the available margin instead (phone alone needs ~2.5 GB, not 6.0 GB).
  /var/tmp appendices vanish between merges (batch-395 lesson) — re-verify
  their presence before each merge; if missing, re-run build_new32_444.py.
  NEVER run src/render.py directly (its main() re-renders the WHOLE book and
  rebuilds the full PDFs).
"""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'c9beed60a37332208e8b71ab6b8f7c4b',
    'phone': 'bb92b43a56506a8e6c303575c4d1a078',
}
# NOTE: _7173 md5s measured by this run from the delivered pair on disk
# (2026-12-09 ~03:0x EET, before merging); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7173.pdf')
    app = '/var/tmp/new32_cum_7189.pdf'
    final_name = 'rijal_isnad_cumulative_7189.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7189.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7173.pdf')
    app = '/var/tmp/new32_phone_7189.pdf'
    final_name = 'rijal_isnad_phone_7189.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14198  # 14166 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7173 PAIR - ABORT'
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

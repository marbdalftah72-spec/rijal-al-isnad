#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-400 appendix into _6483 (batch 400 on the DELIVERED _6467 base).
Usage: python3 merge_400_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6483 from the DELIVERED _6467 pair in
goal files (12,758 pages) — batch 399 delivered 2026-12-07 ~12:0x EET after the
coordinator's own independent verification (16 new 6452-6467; 5 covered;
0 deferred by name; 1 break #422 in range; jarh 11/2/3 and hadith 3/1/12 by the
coordinator's own full-field reads).
BASE IS THE _6467 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-399 section),
and re-verified by this run before merging.
  cum   94c272e68c127ff118c79884a7b98003 (3,988,411,007 bytes, 12,758 pp)
  phone 80a78aa9406ffee858fa0122669495d2 (2,154,907,433 bytes, 12,758 pp)
Batch 400: 16 new narrators (6468-6483); 1 covered (6151<-245); 0 deferred by name;
2 breaks in range (#426 TK 5472 no Taqrib entry -> al-Asadi 6141 <- 6472;
#425 IW 6659 wahm ibn Bakkar, correct Ali ibn Bakkar);
0 skipped; no vacant number (6400 stays vacant from 395).
- phone: merge on the HOME disk (phone output is ~2.10 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12790 pages with pdfinfo, then rename to _6483.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6451.
"""


import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '94c272e68c127ff118c79884a7b98003',
    'phone': '80a78aa9406ffee858fa0122669495d2',
}
# NOTE: _6467 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-399 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6467.pdf')
    app = '/var/tmp/new32_cum_6483.pdf'
    final_name = 'rijal_isnad_cumulative_6483.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6467.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6467.pdf')
    app = '/var/tmp/new32_phone_6483.pdf'
    final_name = 'rijal_isnad_phone_6483.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12790  # 12758 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6467 PAIR - ABORT'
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

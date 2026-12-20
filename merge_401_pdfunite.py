#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-401 appendix into _6499 (batch 401 on the DELIVERED _6483 base).
Usage: python3 merge_401_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6499 from the DELIVERED _6483 pair in
goal files (12,790 pages) — batch 400 delivered 2026-12-07 ~12:3x EET after the
coordinator's own independent verification (16 new 6468-6483; 1 covered;
0 deferred by name; 2 breaks #426/#425 in range; jarh 11/4/1 and hadith 5/0/11
by the coordinator's own full-field reads).
BASE IS THE _6483 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-400 second-verification section),
and re-verified by this run before merging.
  cum   ed0a91bc8217913ede0de13bd3bb4d29 (3,998,675,340 bytes, 12,790 pp)
  phone 7a8984a516542a04e5b9cdff57c9890d (2,160,447,999 bytes, 12,790 pp)
Batch 401: 16 new narrators (6484-6499); 2 covered (6157<-548, 6169<-1328);
1 deferred by name (6168 <- #208, no numbered TK tarjama);
1 break in range (#427 IW 6667 referral ibn Rukana -> 6160);
0 skipped; no vacant number (6400 stays vacant from 395).
- phone: merge on the HOME disk (phone output is ~2.10 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12822 pages with pdfinfo, then rename to _6499.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6467.
"""



import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'ed0a91bc8217913ede0de13bd3bb4d29',
    'phone': '7a8984a516542a04e5b9cdff57c9890d',
}
# NOTE: _6483 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-400 second-verification section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6483.pdf')
    app = '/var/tmp/new32_cum_6499.pdf'
    final_name = 'rijal_isnad_cumulative_6499.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6499.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6483.pdf')
    app = '/var/tmp/new32_phone_6499.pdf'
    final_name = 'rijal_isnad_phone_6499.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12822  # 12790 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6483 PAIR - ABORT'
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

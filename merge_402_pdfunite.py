#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-402 appendix into _6515 (batch 402 on the DELIVERED _6499 base).
Usage: python3 merge_402_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6515 from the DELIVERED _6499 pair in
goal files (12,822 pages) — batch 401 delivered 2026-12-07 ~13:0x EET after the
coordinator's own independent verification (16 new 6484-6499; 2 covered;
1 deferred by name #208; 1 break #427 in range; jarh 8/3/5 and hadith 5/0/11
by the coordinator's own full-field reads).
BASE IS THE _6499 PAIR **AS DELIVERED**:
expected md5s below — measured by the coordinator from the files on disk
(2026-12-07, PROGRESS.md batch-401 section),
and re-verified by this run before merging.
  cum   02d27ff1beee85b5c3749d1bf9cfbfab (4,008,678,469 bytes, 12,822 pp)
  phone 0f0c50fd9f23e560c625d76bd8f9b868 (2,165,815,069 bytes, 12,822 pp)
Batch 402: 16 new narrators (6500-6515); 3 covered (6175<-1236, 6187<-750,
6188<-255); 1 deferred by name (6181 <- #209, no numbered TK tarjama);
2 breaks in range (#428 IW 6691 referral -> 1516; #429 IW 6698 referral,
target in kunya section unwritten); 0 skipped; no vacant number
(6400 stays vacant from 395).
- phone: merge on the HOME disk (phone output is ~2.10 GB; /var/tmp is a
  2.0 GiB tmpfs, so /var/tmp merging is DEAD for the phone — batch 387
  repair). Delete any partial from an aborted run first.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12854 pages with pdfinfo, then rename to _6515.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6483.
"""



import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '02d27ff1beee85b5c3749d1bf9cfbfab',
    'phone': '0f0c50fd9f23e560c625d76bd8f9b868',
}
# NOTE: _6499 md5s measured by the coordinator from the delivered pair on disk
# (2026-12-07, PROGRESS.md batch-401 section); the script aborts on mismatch,
# so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6499.pdf')
    app = '/var/tmp/new32_cum_6515.pdf'
    final_name = 'rijal_isnad_cumulative_6515.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6515.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6499.pdf')
    app = '/var/tmp/new32_phone_6515.pdf'
    final_name = 'rijal_isnad_phone_6515.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12854  # 12822 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6499 PAIR - ABORT'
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

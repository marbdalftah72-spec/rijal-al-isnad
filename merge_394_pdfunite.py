#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-394 appendix into _6387 (batch 394 on the DELIVERED _6371 base).
Usage: python3 merge_394_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6387 from the DELIVERED _6371 pair in
goal files (12,568 pages) — batch 393 delivered 2026-12-07 ~08:2x EET after my
own independent verification (16 new 6356-6371; 2 covered 5989<-1420,
5992<-714; 3 deferred by name #202-#204 (5985-5987); 3 breaks #398-#400; jarh 12/2/2
and hadith 6/2/8 by my own full-field reads).
BASE IS THE _6371 PAIR **AS DELIVERED**:
expected md5s below — measured by me from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   efe35f27227f5f9128eaeedec6051e78 (3,929,316,621 bytes, 12,568 pp)
  phone bdfdc0758496c9bd6361573c351af950 (2,123,194,314 bytes, 12,568 pp)
Batch 394: 16 new narrators (6372-6387); 2 covered (6010<-896, 6017<-1260);
2 deferred by name #205-#206 (6014, 6016); 2 breaks #401-#402; 0 skipped;
no vacant number.
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12600 pages with pdfinfo, then rename to _6387.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  the 4.0 GB gate is INSUFFICIENT now (cum 3.9 GB + phone 2.1 GB = ~6.0 GB);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6323.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'efe35f27227f5f9128eaeedec6051e78',
    'phone': 'bdfdc0758496c9bd6361573c351af950',
}
# NOTE: _6371 md5s measured by me from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6371.pdf')
    app = '/var/tmp/new32_cum_6387.pdf'
    final_name = 'rijal_isnad_cumulative_6387.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6387.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6371.pdf')
    app = '/var/tmp/new32_phone_6387.pdf'
    final_name = 'rijal_isnad_phone_6387.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.10 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12600
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6371 PAIR - ABORT'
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

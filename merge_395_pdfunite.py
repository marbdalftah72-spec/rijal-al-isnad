#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-395 appendix into _6403 (batch 395 on the DELIVERED _6387 base).
Usage: python3 merge_395_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6403 from the DELIVERED _6387 pair in
goal files (12,600 pages) — batch 394 delivered 2026-12-07 ~09:1x EET after my
own independent verification (16 new 6372-6387; 2 covered 6010<-896,
6017<-1260; 2 deferred by name #205-#206 (6014, 6016); 2 breaks #401-#402;
jarh 8/4/4 and hadith 8/0/8 by my own full-field reads).
BASE IS THE _6387 PAIR **AS DELIVERED**:
expected md5s below — measured by me from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   152d4169778fc4cafffd788959d10cdf (3,938,950,585 bytes, 12,600 pp)
  phone 3e20c90a78a53894c150e2878afd592b (2,128,334,568 bytes, 12,600 pp)
Batch 395: 15 new narrators (6388-6399 + 6401-6403); 10 covered (6025<-6361,
6027<-1255, 6028<-1612, 6032<-1637, 6036<-1474, 6037<-726, 6038<-897,
6040<-1015, 6045<-1564, 6046<-200); 0 deferred by name; 3 breaks #403-#405;
0 skipped; 6400 VACANT (6046 covered <- 200).
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12630 pages with pdfinfo, then rename to _6403.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  the 4.0 GB gate is INSUFFICIENT now (cum 3.9 GB + phone 2.1 GB = ~6.0 GB);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Oldest pair with content now: _6355.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '152d4169778fc4cafffd788959d10cdf',
    'phone': '3e20c90a78a53894c150e2878afd592b',
}
# NOTE: _6387 md5s measured by me from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6387.pdf')
    app = '/var/tmp/new32_cum_6403.pdf'
    final_name = 'rijal_isnad_cumulative_6403.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6403.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6387.pdf')
    app = '/var/tmp/new32_phone_6403.pdf'
    final_name = 'rijal_isnad_phone_6403.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.10 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12630  # 12600 + 30 (15 narrators x 2; 6400 vacant)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6387 PAIR - ABORT'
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

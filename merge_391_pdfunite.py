#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-391 appendix into _6339 (batch 391 on the DELIVERED _6323 base).
Usage: python3 merge_391_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6339 from the DELIVERED _6323 pair in
goal files (12,472 pages) — batch 390 delivered 2026-12-07 ~06:5x EET after my
own independent verification (16 new 6308-6323; 2 covered 5925<-1482, 5935<-1321;
1 deferred by name #199 (5924); 2 breaks #391-#392; jarh 12/3/1 and hadith
4/1/11 by my rulings — 6321 worded, not literal as the audit counted).
BASE IS THE _6323 PAIR **AS DELIVERED**:
expected md5s below — measured by me from the files on disk
(2026-12-07, independent md5sum check in this run),
and re-verified by this run before merging.
  cum   0add190189a191918f438e97f35eb3fe (3,899,090,432 bytes, 12,472 pp)
  phone db515ae326fa0c43773ac393a19ec757 (2,106,961,915 bytes, 12,472 pp)
Batch 391: 16 new narrators (6324-6339); 5 covered (5942<-849, 5945<-1371,
5947<-30, 5958<-1203, 5962<-1616); 1 deferred by name #200 (5950);
3 breaks #393-#395; 0 skipped; no vacant number.
CORRECTIONS (verified by me, not in the parallel-run notes): the 390 boundary
note was wrong on 5942/5943/5944 — 5942 is covered <-849 (not new), 5943 is
محمد بن سويد بن كلثوم الفهري (not سواء), 5944 is محمد بن أبي سويد الثقفي
الطائفي (not الهروي — that name came from the compacted summary); and the
audit391 survey table names 5947 «محمد بن سلامة الحراني» — WRONG, the live
Taqrib text (Shamela 409) and IW 6432 (TK 5280) both say محمد بن سيرين, and
«سلامة الحراني» occurs 0 times in Taqrib; the coverage 5947<-30 stands.
- phone: streaming pdfunite in /var/tmp when free >= 2.2 GB, else on the home
  disk like the cum merge (2026-12-07 repair: phone output is ~2.10 GB;
  /var/tmp is a 2.0 GiB tmpfs, so the old 1.8 GB threshold chose /var/tmp and
  the merge died mid-write leaving a 187 MB partial).
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12504 pages with pdfinfo, then rename to _6339.
  Space test 6,144,000,000 bytes must pass before EACH merge (dd rc 0, no pipe);
  the 4.0 GB gate is INSUFFICIENT now (cum 3.9 GB + phone 2.1 GB = ~6.0 GB);
  if it fails, permanently delete only the OLDEST goal pair WITH content.
  Quota 2026-12-07: the 6.0 GB test failed at 3.8 GB before this merge —
  the _6275 pair (oldest with content, ~5.96 GB, fully inside _6323 by
  construction) was permanently deleted first, then the test passed.
  Oldest pair with content now: _6291.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '0add190189a191918f438e97f35eb3fe',
    'phone': 'db515ae326fa0c43773ac393a19ec757',
}
# NOTE: _6323 md5s measured by me from the delivered pair on disk
# (2026-12-07, independent md5sum check in this run); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6323.pdf')
    app = '/var/tmp/new32_cum_6339.pdf'
    final_name = 'rijal_isnad_cumulative_6339.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6339.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6323.pdf')
    app = '/var/tmp/new32_phone_6339.pdf'
    final_name = 'rijal_isnad_phone_6339.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    # 2026-12-07 repair: phone output is ~2.10 GB; /var/tmp is a 2.0 GiB tmpfs, so
    # the old 1.8 GB threshold still chose /var/tmp and the merge died mid-write
    # (partial 187 MB left behind). Require 2.2 GB free, else merge on the home
    # disk like the cum merge does.
    tmp_out = f'/var/tmp/{final_name}' if free >= 2_200_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12504
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6323 PAIR - ABORT'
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

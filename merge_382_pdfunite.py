#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-382 appendix into _6195 (REBUILT batch 382 on the RE-MERGED _6179 base).
Usage: python3 merge_382_pdfunite.py cum|phone
DO NOT RUN while any other merge is running (no-two-merges rule).
Re-check ps before each merge. Builds _6195 from the RE-MERGED _6179 pair in
goal files (12,190 pages) — batch 381 re-merged 2026-12-06 23:35-23:38 EET
on the REBUILT _6163 base (record 6159 removed, duplicate of 1567).
BASE IS THE _6179 PAIR **AS RE-MERGED**:
expected md5s below — measured by the coordinator from the files on disk
(23:41 EET, independent pdfinfo + md5sum check after the re-merge landed),
and re-verified by this run before merging.
  cum   b6d8b2ab68c13e2c05a3467421f66c6b (3,809,561,565 bytes, 12,190 pp)
  phone fdbdd5351bb20a0e1055d4bc8e05bb0b (2,058,679,818 bytes, 12,190 pp)
Batch 382 rebuilt: 14 new narrators (6180, 6182, 6184-6195); records 6181 and
6183 removed as duplicates of 102 (بندار) and 1425 (محمد بن بكار بن الريان),
both left vacant, no renumbering; 6195's name corrected to «حصين»;
31 ASCII colons stripped from jarh/hadith fields (coordinator's ruling).
- phone: streaming pdfunite in /var/tmp (fits: ~2.0 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 12218 pages with pdfinfo, then rename to _6195.
  Space test 4,294,967,296 bytes must pass before merging (dd exit 0);
  if it fails, permanently delete ONLY the oldest pair WITH content
  (currently _6115) after verifying its narrators are inside later cumulatives.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'b6d8b2ab68c13e2c05a3467421f66c6b',
    'phone': 'fdbdd5351bb20a0e1055d4bc8e05bb0b',
}
# NOTE: _6179 md5s measured by the coordinator from the re-merged pair on disk
# (23:41 EET); the script aborts on mismatch, so it cannot run on a stale base.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_6179.pdf')
    app = '/var/tmp/new32_cum_6195.pdf'
    final_name = 'rijal_isnad_cumulative_6195.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_6195.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_6179.pdf')
    app = '/var/tmp/new32_phone_6195.pdf'
    final_name = 'rijal_isnad_phone_6195.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 12218
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _6179 PAIR - ABORT'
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

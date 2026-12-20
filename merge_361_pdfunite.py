#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-361 appendix into _5859.
Usage: python3 merge_361_pdfunite.py cum|phone
Builds _5859 from the _5843 pair in goal files (11,522 pages).
Base md5s (coordinator-verified, PROGRESS.md batch-360 section):
  cum   42189f476f8058ca3db56bc764537632
  phone d5a916d55d556535112d80f40e3e4a34
- phone: streaming pdfunite in /var/tmp (fits: ~1.97 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 11554 pages with pdfinfo, then rename to _5859.
  Space test 4,294,967,296 bytes FAILED this run (dd wrote 3,910,156,288
  bytes then "Disk quota exceeded", exit 1 - headroom ~3.64 GiB);
  remedy before merging: permanently delete the oldest trash pair with
  content (_5811 corrected .2, md5s verified below) per the bounded user
  rule, then re-run the 4 GiB test. Re-check ps before each merge:
  never two merges.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '42189f476f8058ca3db56bc764537632',
    'phone': 'd5a916d55d556535112d80f40e3e4a34',
}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5843.pdf')
    app = '/var/tmp/new32_cum_5859.pdf'
    final_name = 'rijal_isnad_cumulative_5859.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5859.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5843.pdf')
    app = '/var/tmp/new32_phone_5859.pdf'
    final_name = 'rijal_isnad_phone_5859.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 11554
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _5843 - ABORT'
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

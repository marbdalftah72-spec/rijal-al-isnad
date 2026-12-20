#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-363 appendix into _5891.
Usage: python3 merge_363_pdfunite.py cum|phone
Builds _5891 from the _5875 pair in goal files (11,586 pages).
Base md5s (coordinator-verified, PROGRESS.md batch-362 section):
  cum   0c4049f133973ed486df5bcda9690bee
  phone a9224c05d606bd44c06ec196cfa9e5fc
- phone: streaming pdfunite in /var/tmp (fits: ~1.97 GB), then move to goal files.
- cum: merge directly on the home disk into a .tmp file in the goal files
  dir, verify 11618 pages with pdfinfo, then rename to _5891.
  Space test 4,294,967,296 bytes must pass before merging (after the 362
  merge the trash holds _5843 + _5859 with content (_5827 corrected
  (.2) was deleted permanently as the 363 quota remedy); if the test
  fails, permanently delete the oldest trash pair with content per the
  bounded user rule, then re-test). Re-check ps
  before each merge: never two merges.
"""
import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '0c4049f133973ed486df5bcda9690bee',
    'phone': 'a9224c05d606bd44c06ec196cfa9e5fc',
}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_5875.pdf')
    app = '/var/tmp/new32_cum_5891.pdf'
    final_name = 'rijal_isnad_cumulative_5891.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_5891.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_5875.pdf')
    app = '/var/tmp/new32_phone_5891.pdf'
    final_name = 'rijal_isnad_phone_5891.pdf'
    free = shutil.disk_usage('/var/tmp').free
    print('/var/tmp free:', free, 'bytes', flush=True)
    tmp_out = f'/var/tmp/{final_name}' if free >= 1_800_000_000 else os.path.join(gf, f'{final_name}.tmp.pdf')
total = 11618
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _5875 - ABORT'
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

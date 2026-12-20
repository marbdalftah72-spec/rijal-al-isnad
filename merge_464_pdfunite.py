#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-464 appendix into _7509 (on DELIVERED _7493 base, 14,806 pp).
Usage: python3 merge_464_pdfunite.py cum|phone
Base md5s (PROGRESS 463 close, re-measured by this script, abort on mismatch):
  cum   d690c51ea554025381ed00e0b4c81989 (4,614,645,957 bytes)
  phone a4f36d314d2fdd977e16a75abb2e2386 (2,490,552,945 bytes)
Batch 464: 16 new 7494-7509, entries 7447-7466, covered 7447<-1231,
7452<-962, 7454<-1217, 7456<-140, 0 deferred (259 active, next #262),
breaks #553-#555; jarh 10/3/3, hadith 3/4/9, deaths 2/2/12,
relations full 78/102, boxes 60/70, alerts 80.
Both merges on HOME disk into .tmp then rename. Quota test
6,442,450,944 bytes dd random no pipe before EACH merge; base _7493
NEVER deleted before both complete. Appendices _7509 in /var/tmp,
re-verify before each merge. NEVER run src/render.py directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'd690c51ea554025381ed00e0b4c81989',
    'phone': 'a4f36d314d2fdd977e16a75abb2e2386',
}
# NOTE: _7493 md5s from PROGRESS 463 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7493.pdf')
    app = '/var/tmp/new32_cum_7509.pdf'
    final_name = 'rijal_isnad_cumulative_7509.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7509.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7493.pdf')
    app = '/var/tmp/new32_phone_7509.pdf'
    final_name = 'rijal_isnad_phone_7509.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14838  # 14806 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7493 PAIR - ABORT'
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

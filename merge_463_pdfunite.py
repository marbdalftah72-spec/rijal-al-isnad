#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-463 appendix into _7493 (on DELIVERED _7477 base, 14,774 pp).
Usage: python3 merge_463_pdfunite.py cum|phone
Base md5s (PROGRESS 462 close, re-measured by this script, abort on mismatch):
  cum   71617e292ce562164d96e6d18d33572e (4,604,435,071 bytes)
  phone 60a51614e5581405413f3d597872d325 (2,485,035,760 bytes)
Batch 463: 16 new 7478-7493, entries 7430-7446, covered 7442<-488,
0 deferred (259 active, next #262), break #552; jarh 11/4/1, hadith
3/1/12, deaths 5/1/10, relations full 93/142, boxes 61/63, alerts 86.
Both merges on HOME disk into .tmp then rename. Quota test
6,442,450,944 bytes dd random no pipe before EACH merge; base _7477
NEVER deleted before both complete. Appendices _7493 in /var/tmp,
re-verify before each merge. NEVER run src/render.py directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '71617e292ce562164d96e6d18d33572e',
    'phone': '60a51614e5581405413f3d597872d325',
}
# NOTE: _7477 md5s from PROGRESS 462 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7477.pdf')
    app = '/var/tmp/new32_cum_7493.pdf'
    final_name = 'rijal_isnad_cumulative_7493.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7493.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7477.pdf')
    app = '/var/tmp/new32_phone_7493.pdf'
    final_name = 'rijal_isnad_phone_7493.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14806  # 14774 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7477 PAIR - ABORT'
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

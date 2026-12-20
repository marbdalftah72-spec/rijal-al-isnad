#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-472 appendix into _7637 (on DELIVERED _7621 base, 15,062 pp).
Usage: python3 merge_472_pdfunite.py cum|phone
Base md5s (471 close, re-measured by this script, abort on mismatch):
  cum   861111448d0f00ead64c74f92dbc095b (4,695,657,429 bytes)
  phone 9dd921a4619559092036b10cb09cc9a2 (2,534,377,901 bytes)
Batch 472: 16 new 7622-7637, entries 7625-7648, covered 6
(7629<-1261, 7631<-1262, 7632<-113, 7639<-1178, 7641<-1566,
7645<-796), deferred 269/270 in range (269 active, next 271),
breaks 576/577; jarh 13/2/1, hadith 2/0/14, deaths 2/2/12,
relations full 124/136, boxes 61/58, alerts 80.
Both merges on HOME disk into .tmp then rename. Quota test
6,442,450,944 bytes dd random no pipe before EACH merge; base _7621
NEVER deleted before both complete. Appendices _7637 in /var/tmp,
re-verify before each merge. NEVER run src/render.py directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '861111448d0f00ead64c74f92dbc095b',
    'phone': '9dd921a4619559092036b10cb09cc9a2',
}
# NOTE: _7621 md5s from 471 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7621.pdf')
    app = '/var/tmp/new32_cum_7637.pdf'
    final_name = 'rijal_isnad_cumulative_7637.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7637.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7621.pdf')
    app = '/var/tmp/new32_phone_7637.pdf'
    final_name = 'rijal_isnad_phone_7637.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 15094  # 15062 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7621 PAIR - ABORT'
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

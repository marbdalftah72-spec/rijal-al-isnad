#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-468 appendix into _7573 (on DELIVERED _7557 base, 14,934 pp).
Usage: python3 merge_468_pdfunite.py cum|phone
Base md5s (467 close, re-measured by this script, abort on mismatch):
  cum   df536d52da876faf6efef9306e06e050 (4,654,491,482 bytes)
  phone c1b2115ee40068e992dd1280623e9854 (2,512,073,170 bytes)
Batch 468: 16 new 7558-7573, entries 7541-7566, covered 7548<-167,
7549<-1680, 7554<-1160, 7557<-54, 7558<-1237, 7559<-149,
7563<-1186, deferred 264/265/266 (265 active, next 267),
breaks 565-569; jarh 11/4/1, hadith 8/0/8, deaths 5/3/8,
relations full 114/169, boxes 70/73, alerts 80.
Both merges on HOME disk into .tmp then rename (phone ~2.5 GB does not
fit /var/tmp). Quota test 6,442,450,944 bytes dd random no pipe before
EACH merge; base _7557 NEVER deleted before both complete. Appendices
_7573 in /var/tmp, re-verify before each merge. NEVER run src/render.py
directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'df536d52da876faf6efef9306e06e050',
    'phone': 'c1b2115ee40068e992dd1280623e9854',
}
# NOTE: _7557 md5s from 467 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7557.pdf')
    app = '/var/tmp/new32_cum_7573.pdf'
    final_name = 'rijal_isnad_cumulative_7573.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7573.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7557.pdf')
    app = '/var/tmp/new32_phone_7573.pdf'
    final_name = 'rijal_isnad_phone_7573.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14966  # 14934 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7557 PAIR - ABORT'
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

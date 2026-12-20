#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-466 appendix into _7541 (on DELIVERED _7525 base, 14,870 pp).
Usage: python3 merge_466_pdfunite.py cum|phone
Base md5s (465 close, re-measured by this script, abort on mismatch):
  cum   99f5cf45182cf5a9d5cf2690a61ba8b7 (4,634,320,292 bytes)
  phone ded1c28453eec83fb84bf3cc1e813c86 (2,501,143,296 bytes)
Batch 466: 16 new 7526-7541, entries 7489-7515, covered 7489<-997,
7490<-163, 7496<-122, 7499<-1253, 7507<-1502, 7509<-1663, 7510<-1066,
7511<-1065, 7512<-1453, 7513<-1379, deferred #262 (260 active, next
#263), breaks #560-#562; jarh 9/4/3, hadith 5/1/10, deaths 5/0/11,
relations full 107/133, boxes 68/70, alerts 80.
Both merges on HOME disk into .tmp then rename (phone ~2.5 GB does not
fit /var/tmp). Quota test 6,442,450,944 bytes dd random no pipe before
EACH merge; base _7525 NEVER deleted before both complete. Appendices
_7541 in /var/tmp, re-verify before each merge. NEVER run src/render.py
directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '99f5cf45182cf5a9d5cf2690a61ba8b7',
    'phone': 'ded1c28453eec83fb84bf3cc1e813c86',
}
# NOTE: _7525 md5s from 465 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7525.pdf')
    app = '/var/tmp/new32_cum_7541.pdf'
    final_name = 'rijal_isnad_cumulative_7541.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7541.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7525.pdf')
    app = '/var/tmp/new32_phone_7541.pdf'
    final_name = 'rijal_isnad_phone_7541.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14902  # 14870 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7525 PAIR - ABORT'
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

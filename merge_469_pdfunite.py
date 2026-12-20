#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-469 appendix into _7589 (on DELIVERED _7573 base, 14,966 pp).
Usage: python3 merge_469_pdfunite.py cum|phone
Base md5s (468 close, re-measured by this script, abort on mismatch):
  cum   b5d07d9942048ca5ae314e70ebba478b (4,664,876,859 bytes)
  phone 816da4c1904a2a729996aed8b4b0a000 (2,517,718,565 bytes)
Batch 469: 16 new 7574-7589, entries 7567-7587, covered 7568<-1349,
7571<-1249, 7580<-143, 7585<-1306, deferred 267 (266 active, next 268),
breaks 570-572; jarh 9/5/2, hadith 4/0/12, deaths 3/3/10,
relations full 91/114, boxes 61/61, alerts 80.
Both merges on HOME disk into .tmp then rename (phone ~2.5 GB does not
fit /var/tmp). Quota test 6,442,450,944 bytes dd random no pipe before
EACH merge; base _7573 NEVER deleted before both complete. Appendices
_7589 in /var/tmp, re-verify before each merge. NEVER run src/render.py
directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'b5d07d9942048ca5ae314e70ebba478b',
    'phone': '816da4c1904a2a729996aed8b4b0a000',
}
# NOTE: _7573 md5s from 468 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7573.pdf')
    app = '/var/tmp/new32_cum_7589.pdf'
    final_name = 'rijal_isnad_cumulative_7589.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7589.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7573.pdf')
    app = '/var/tmp/new32_phone_7589.pdf'
    final_name = 'rijal_isnad_phone_7589.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14998  # 14966 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7573 PAIR - ABORT'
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

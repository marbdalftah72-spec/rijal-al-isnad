#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-465 appendix into _7525 (on DELIVERED _7509 base, 14,838 pp).
Usage: python3 merge_465_pdfunite.py cum|phone
Base md5s (PROGRESS 464 close, re-measured by this script, abort on mismatch):
  cum   7bf04f88e43627ae215f1caaba09b405 (4,624,842,240 bytes)
  phone 728e11ff1f1b2343b3699733d1c83a40 (2,496,080,617 bytes)
Batch 465: 16 new 7510-7525, entries 7467-7488, covered 7469<-1473,
7472<-1233, 7479<-311, 7483<-751, 7485<-88, 7487<-1087, 0 deferred
(259 active, next #262), breaks #556-#559; jarh 6/7/3, hadith 6/4/6,
deaths 1/1/14, relations full 46/65, boxes 38/42, alerts 80.
Both merges on HOME disk into .tmp then rename. Quota test
6,442,450,944 bytes dd random no pipe before EACH merge; base _7509
NEVER deleted before both complete. Appendices _7525 in /var/tmp,
re-verify before each merge. NEVER run src/render.py directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': '7bf04f88e43627ae215f1caaba09b405',
    'phone': '728e11ff1f1b2343b3699733d1c83a40',
}
# NOTE: _7509 md5s from PROGRESS 464 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7509.pdf')
    app = '/var/tmp/new32_cum_7525.pdf'
    final_name = 'rijal_isnad_cumulative_7525.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7525.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7509.pdf')
    app = '/var/tmp/new32_phone_7525.pdf'
    final_name = 'rijal_isnad_phone_7525.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14870  # 14838 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7509 PAIR - ABORT'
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

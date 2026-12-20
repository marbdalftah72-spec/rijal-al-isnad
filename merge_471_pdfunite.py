#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-471 appendix into _7621 (on DELIVERED _7605 base, 15,030 pp).
Usage: python3 merge_471_pdfunite.py cum|phone
Base md5s (470 close, re-measured by this script, abort on mismatch):
  cum   ea222b850fb8454cfdb1d496f86b7d66 (4,685,451,569 bytes)
  phone c7f1a475f45975bad762ab2674688b75 (2,528,851,146 bytes)
Batch 471: 16 new 7606-7621, entries 7607-7624, covered 7619<-1220,
deferred 268 in range, 269/270 boundary (269 active, next 271),
breaks 574/575; jarh 8/4/4, hadith 3/1/12, deaths 5/0/11,
relations full 107/135, boxes 51/69, alerts 80.
Both merges on HOME disk into .tmp then rename. Quota test
6,442,450,944 bytes dd random no pipe before EACH merge; base _7605
NEVER deleted before both complete. Appendices _7621 in /var/tmp,
re-verify before each merge. NEVER run src/render.py directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'ea222b850fb8454cfdb1d496f86b7d66',
    'phone': 'c7f1a475f45975bad762ab2674688b75',
}
# NOTE: _7605 md5s from 470 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7605.pdf')
    app = '/var/tmp/new32_cum_7621.pdf'
    final_name = 'rijal_isnad_cumulative_7621.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7621.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7605.pdf')
    app = '/var/tmp/new32_phone_7621.pdf'
    final_name = 'rijal_isnad_phone_7621.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 15062  # 15030 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7605 PAIR - ABORT'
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

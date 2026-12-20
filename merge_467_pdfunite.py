#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-467 appendix into _7557 (on DELIVERED _7541 base, 14,902 pp).
Usage: python3 merge_467_pdfunite.py cum|phone
Base md5s (466 close, re-measured by this script, abort on mismatch):
  cum   a0b31e0068d00f12692f50834104f485 (4,644,484,116 bytes)
  phone cea8fdcb9a75c5a53c293a3c705e0142 (2,506,664,884 bytes)
Batch 467: 16 new 7542-7557, entries 7516-7540, covered 7516<-1248,
7521<-1518, 7522<-886, 7526<-1443, 7529<-1276, 7534<-1570, 7535<-204,
7536<-1115, deferred #263 (262 active incl boundary #264, next #265),
breaks #563-#564; jarh 9/5/2, hadith 3/2/11, deaths 5/1/10,
relations full 138/142, boxes 64/64, alerts 80.
Both merges on HOME disk into .tmp then rename (phone ~2.5 GB does not
fit /var/tmp). Quota test 6,442,450,944 bytes dd random no pipe before
EACH merge; base _7541 NEVER deleted before both complete. Appendices
_7557 in /var/tmp, re-verify before each merge. NEVER run src/render.py
directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'a0b31e0068d00f12692f50834104f485',
    'phone': 'cea8fdcb9a75c5a53c293a3c705e0142',
}
# NOTE: _7541 md5s from 466 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7541.pdf')
    app = '/var/tmp/new32_cum_7557.pdf'
    final_name = 'rijal_isnad_cumulative_7557.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7557.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7541.pdf')
    app = '/var/tmp/new32_phone_7557.pdf'
    final_name = 'rijal_isnad_phone_7557.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 14934  # 14902 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7541 PAIR - ABORT'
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

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-470 appendix into _7605 (on DELIVERED _7589 base, 14,998 pp).
Usage: python3 merge_470_pdfunite.py cum|phone
Base md5s (469 close, re-measured by this script, abort on mismatch):
  cum   ce7cb539ddfb683e46e63cf5517b2802 (4,675,079,711 bytes)
  phone cadaa4c94948ce947553f6f8d535b596 (2,523,234,801 bytes)
Batch 470: 16 new 7590-7605, entries 7588-7606, covered 7591<-216,
7604<-1576, 7605<-1659, deferred 268 after range (267 active, next 269),
break 573; jarh 13/2/1, hadith 2/0/14, deaths 3/1/12,
relations full 78/125, boxes 55/64, alerts 80.
Both merges on HOME disk into .tmp then rename (phone ~2.5 GB does not
fit /var/tmp). Quota test 6,442,450,944 bytes dd random no pipe before
EACH merge; base _7589 NEVER deleted before both complete. Appendices
_7605 in /var/tmp, re-verify before each merge. NEVER run src/render.py
directly."""

import os, sys, subprocess, shutil, hashlib, re

which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {
    'cum': 'ce7cb539ddfb683e46e63cf5517b2802',
    'phone': 'cadaa4c94948ce947553f6f8d535b596',
}
# NOTE: _7589 md5s from 469 close; re-measured here; abort on mismatch.
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_7589.pdf')
    app = '/var/tmp/new32_cum_7605.pdf'
    final_name = 'rijal_isnad_cumulative_7605.pdf'
    tmp_out = os.path.join(gf, 'rijal_isnad_cumulative_7605.tmp.pdf')
else:
    old = os.path.join(gf, 'rijal_isnad_phone_7589.pdf')
    app = '/var/tmp/new32_phone_7605.pdf'
    final_name = 'rijal_isnad_phone_7605.pdf'
    tmp_out = os.path.join(gf, f'{final_name}.tmp.pdf')
total = 15030  # 14998 + 32 (16 narrators x 2)
for f in (old, app):
    assert os.path.exists(f), f'missing {f}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE IS NOT THE _7589 PAIR - ABORT'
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

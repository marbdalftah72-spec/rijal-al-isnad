#!/usr/bin/env python3
"""Generate build_new32_NNN.py + merge_NNN_pdfunite.py with explicit numbers.
Usage: make_merge_scripts.py <batch> <base_last> <new_last> <total_pages> <base_cum_md5> <base_phone_md5> <base_cum_bytes> <base_phone_bytes>
No sed chaining (lessons 386/398/445): every number written explicitly.
"""
import sys, os, json
batch, base, new, total = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
cum_md5, phone_md5 = sys.argv[5], sys.argv[6]
cum_bytes, phone_bytes = sys.argv[7], sys.argv[8]
root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', f'batch{batch}.json')))
nums = [r['n'] for r in data]
assert nums == list(range(new - 15, new + 1)), nums
assert len(nums) == 16

build = f'''#!/usr/bin/env python3
"""Batch {batch} appendix build: 32 pages ({nums[0]}-{new}) in /var/tmp:
new32_cum_{new}.pdf / new32_phone_{new}.pdf (named by NEW batch last
number, batch-336 lesson). List asserted = batch{batch}.json composition
exactly (batch-331 lesson). DO NOT RUN while another merge runs."""
import os, re, subprocess, json
from PIL import Image
def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\\s+(\\d+)', info.stdout, re.M).group(1))
root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch{batch}.json')))
nums = [r['n'] for r in data]
assert nums == {nums}, nums
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(root, 'pages', f"{{n:03d}}{{suf}}.png")
        assert os.path.exists(p), f'missing {{p}}'
        pages.append(p)
assert len(pages) == 32
print('pages:', pages[0], '...', pages[-1], flush=True)
for which, out, phone in [('cum', '/var/tmp/new32_cum_{new}.pdf', False), ('phone', '/var/tmp/new32_phone_{new}.pdf', True)]:
    assert not os.path.exists(out), f'appendix already exists: {{out}}'
    ims = []
    for p in pages:
        im = Image.open(p).convert('RGB')
        if phone: im.thumbnail((900, 1273))
        ims.append(im)
    if phone:
        ims[0].save(out, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
    else:
        ims[0].save(out, save_all=True, append_images=ims[1:], resolution=150.0)
    for im in ims: im.close()
    print(which, out, os.path.getsize(out), 'bytes, pages:', _page_count(out), flush=True)
print('BUILD_NEW32_{batch} OK')
'''

merge = f'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch-{batch} appendix into _{new} (on DELIVERED _{base} base, {total-32} pp).
Usage: python3 merge_{batch}_pdfunite.py cum|phone
Base md5s (re-measured by this script, abort on mismatch):
  cum   {cum_md5} ({cum_bytes} bytes)
  phone {phone_md5} ({phone_bytes} bytes)
Batch {batch}: 16 new {nums[0]}-{new}. Both merges on HOME disk into
.tmp then rename (lessons 210/387). Quota test 6,442,450,944 bytes dd
random no pipe before EACH merge (driver); base _{base} NEVER
deleted before both complete. Appendices _{new} in /var/tmp.
NEVER run src/render.py directly."""
import os, sys, subprocess, shutil, hashlib, re
which = sys.argv[1]
assert which in ('cum', 'phone'), which
gf = os.path.expanduser('~/workspace/goals/goal/files')
BASE_MD5 = {{'cum': '{cum_md5}', 'phone': '{phone_md5}'}}
if which == 'cum':
    old = os.path.join(gf, 'rijal_isnad_cumulative_{base}.pdf')
    app = '/var/tmp/new32_cum_{new}.pdf'
    final_name = 'rijal_isnad_cumulative_{new}.pdf'
else:
    old = os.path.join(gf, 'rijal_isnad_phone_{base}.pdf')
    app = '/var/tmp/new32_phone_{new}.pdf'
    final_name = 'rijal_isnad_phone_{new}.pdf'
tmp_out = os.path.join(gf, final_name + '.tmp.pdf')
total = {total}
for f in (old, app):
    assert os.path.exists(f), f'missing {{f}}'
    print(f, os.path.getsize(f), 'bytes', flush=True)
assert not os.path.exists(os.path.join(gf, final_name)), 'destination exists'
assert not os.path.exists(tmp_out), 'tmp exists - inspect before deleting'
h = hashlib.md5()
with open(old, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''): h.update(chunk)
print('base md5:', h.hexdigest(), 'expected:', BASE_MD5[which], flush=True)
assert h.hexdigest() == BASE_MD5[which], 'BASE MISMATCH - ABORT'
r = subprocess.run(['pdfunite', old, app, tmp_out], capture_output=True, text=True)
print('pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
assert r.returncode == 0, 'pdfunite failed'
info = subprocess.run(['pdfinfo', tmp_out], capture_output=True, text=True)
got = int(re.search(r'^Pages:\\s+(\\d+)', info.stdout, re.M).group(1))
print('merged pages (pdfinfo):', got, flush=True)
assert got == total, f'page mismatch {{got}} != {{total}}'
h = hashlib.md5()
with open(tmp_out, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''): h.update(chunk)
dest = os.path.join(gf, final_name)
shutil.move(tmp_out, dest)
print('MOVED to', dest, os.path.getsize(dest), 'bytes md5', h.hexdigest(), flush=True)
'''

for name, content in [(f'build_new32_{batch}.py', build), (f'merge_{batch}_pdfunite.py', merge)]:
    p = os.path.join(root, name)
    assert not os.path.exists(p), f'exists: {p}'
    open(p, 'w').write(content)
    print('wrote', p)
print('old/final check: base', base, '-> new', new, 'total', total)

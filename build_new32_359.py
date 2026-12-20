#!/usr/bin/env python3
"""Batch 359 appendix build (quota-safe): build the 32 new pages
(narrators 5812-5827) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5811 PDF + new32) without writing ~3.6 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_359.py
LIST CHECKED against batch composition 2026-12-06 (REBUILD): [5812-5827] = the 16 new
narrators of batch 359 (entries 5314-5333 swept: 16 new in this batch + 3 covered
(5315←999, 5321←1507, 5331←1133) + 0 deferred + 1 new break #342 (IW 5759)
+ numbered surplus TK 4664 + entry 5333 first new of 360; next break 343,
next deferral #196; 5314 first new by coordinator's ruling 03:56 EET,
5329 WRITTEN as 5825 by coordinator's ruling 04:55 EET).
Batch-331 lesson: always match
the list against the batch composition BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_5827.pdf / new32_phone_5827.pdf - never overwrite a
previous batch's appendix names.
"""
import os, re, subprocess, json
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
# assert list matches the batch composition before running
data = json.load(open(os.path.join(root, 'data', 'batch359.json')))
nums = [r['n'] for r in data]
assert nums == list(range(5812, 5828)), nums
outdir = os.path.join(root, 'pages')
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5827.pdf', False),
    ('phone', '/var/tmp/new32_phone_5827.pdf', True),
]:
    ims = []
    for p in pages:
        im = Image.open(p).convert('RGB')
        if phone:
            im.thumbnail((900, 1273))
        ims.append(im)
    if phone:
        ims[0].save(out, save_all=True, append_images=ims[1:],
                    resolution=110.0, quality=82)
    else:
        ims[0].save(out, save_all=True, append_images=ims[1:],
                    resolution=150.0)
    for im in ims:
        im.close()
    got = _page_count(out)
    assert got == 32, (which, got)
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_359')

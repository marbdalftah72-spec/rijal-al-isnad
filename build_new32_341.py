#!/usr/bin/env python3
"""Batch 341 appendix build (quota-safe): build the 32 new pages
(narrators 5524-5539) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5523 PDF + new32) without writing ~3.4 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_341.py
LIST CHECKED against batch composition 2026-12-05: [5524-5539] = the 16 new
narrators of batch 341 (entries 4932, 4933, 4934, 4935, 4936, 4937, 4938,
4939, 4941, 4942, 4943, 4944, 4946, 4947, 4948, 4949). Batch-331 lesson:
always match the list against the batch composition BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_5539.pdf / new32_phone_5539.pdf - never overwrite a
previous batch's appendix names.
DO NOT RUN until the _5523 phone pair exists (batch 340's phone merge
is still pending at the time this script was written).
"""
import os, re, subprocess
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
outdir = os.path.join(root, 'pages')
pages = []
for n in [5524, 5525, 5526, 5527, 5528, 5529, 5530, 5531, 5532, 5533, 5534, 5535, 5536, 5537, 5538, 5539]:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5539.pdf', False),
    ('phone', '/var/tmp/new32_phone_5539.pdf', True),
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
print('DONE build_new32_341')

#!/usr/bin/env python3
"""Batch 313 appendix build (quota-safe): build the 32 new pages
(narrators 5076-5091) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5075 PDF + new32) without writing ~3.2 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_313.py
"""
import os
from PIL import Image
from pypdf import PdfReader

root = os.path.expanduser('~/workspace/rijal_isnad')
outdir = os.path.join(root, 'pages')
pages = []
for n in [5076, 5077, 5078, 5079, 5080, 5081, 5082, 5083, 5084, 5085, 5086, 5087, 5088, 5089, 5090, 5091]:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5091.pdf', False),
    ('phone', '/var/tmp/new32_phone_5091.pdf', True),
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
    got = len(PdfReader(out).pages)
    assert got == 32, (which, got)
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_313')

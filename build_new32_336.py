#!/usr/bin/env python3
"""Batch 336 appendix build (quota-safe): build the 32 new pages
(narrators 5444-5459) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5427 PDF + new32) without writing ~3.4 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_336.py
LIST CHECKED against batch composition 2026-12-05: [5444-5459] = the 16 new
narrators of batch 336 (entries 4831, 4832, 4834, 4837, 4838, 4839, 4840,
4841, 4842, 4844, 4845, 4847, 4848, 4849, 4850, 4851). Batch-331 lesson:
always match the list against the batch composition BEFORE running.
"""
import os, re, subprocess
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
outdir = os.path.join(root, 'pages')
pages = []
for n in [5444, 5445, 5446, 5447, 5448, 5449, 5450, 5451, 5452, 5453, 5454, 5455, 5456, 5457, 5458, 5459]:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5459.pdf', False),
    ('phone', '/var/tmp/new32_phone_5459.pdf', True),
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
print('DONE build_new32_336')

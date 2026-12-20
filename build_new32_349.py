#!/usr/bin/env python3
"""Batch 349 appendix build (quota-safe): build the 32 new pages
(narrators 5652-5667) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5635 PDF + new32) without writing ~3.5 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_349.py
LIST CHECKED against batch composition 2026-12-05: [5652-5667] = the 16 new
narrators of batch 349 (entries 5107, 5108, 5111, 5113, 5114, 5115, 5116,
5117, 5118, 5120, 5123, 5124, 5125, 5126, 5127, 5128; entries 5109<-647,
5110<-218, 5112<-136, 5119<-1661, 5121<-929, 5122<-560 covered; 0 deferred
by name; 4 new breaks 321-324).
Batch-331 lesson: always match
the list against the batch composition BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_5667.pdf / new32_phone_5667.pdf - never overwrite a
previous batch's appendix names.
"""
import os, re, subprocess
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
outdir = os.path.join(root, 'pages')
pages = []
for n in [5652, 5653, 5654, 5655, 5656, 5657, 5658, 5659, 5660, 5661, 5662, 5663, 5664, 5665, 5666, 5667]:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5667.pdf', False),
    ('phone', '/var/tmp/new32_phone_5667.pdf', True),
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
print('DONE build_new32_349')

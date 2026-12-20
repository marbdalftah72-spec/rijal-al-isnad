#!/usr/bin/env python3
"""Batch 344 appendix build (quota-safe): build the 32 new pages
(narrators 5572-5587) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5571 PDF + new32) without writing ~3.4 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_344.py
LIST CHECKED against batch composition 2026-12-05: [5572-5587] = the 16 new
narrators of batch 344 (entries 4992, 4993, 4995, 4996, 4997, 4998, 4999,
5000, 5001, 5002, 5005, 5006, 5007, 5010, 5012, 5013; entries 4994<-402,
5004<-931, 5008<-491, 5011<-401 covered; 5003/5009 deferred by name
179/180; breaks 307/308/309). Batch-331 lesson: always match the list
against the batch composition BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_5587.pdf / new32_phone_5587.pdf - never overwrite a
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
for n in [5572, 5573, 5574, 5575, 5576, 5577, 5578, 5579, 5580, 5581, 5582, 5583, 5584, 5585, 5586, 5587]:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5587.pdf', False),
    ('phone', '/var/tmp/new32_phone_5587.pdf', True),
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
print('DONE build_new32_344')

#!/usr/bin/env python3
"""Batch 399 appendix build (quota-safe): build the 32 new pages
(narrators 6452-6467) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6451 PDF + new32) without writing ~4.0 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_399.py
LIST CHECKED against batch composition 2026-12-07: [6452-6467] = the 16 new
narrators of batch 399 (entries 6113-6133; 5 covered: 6113<-1619, 6114<-175,
6117<-1496, 6126<-1523, 6128<-1464; 0 deferred by name; 1 break #422 in range
(IW 6633 referral ibn Abi Atiq -> covered <-6401); 0 skipped no-number;
no vacant number; composition confirmed by the coordinator from the
survey tmp/399/survey_heads.md before running, and the list is asserted
against data/batch399.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6467.pdf / new32_phone_6467.pdf - never overwrite a
previous batch's appendix names.
DO NOT RUN while any other merge is running (no-two-merges rule).
"""
import os, re, subprocess, json
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
# assert list matches the batch composition before running
data = json.load(open(os.path.join(root, 'data', 'batch399.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6452, 6468)), nums  # 16 new, sequential, no vacant
outdir = os.path.join(root, 'pages')
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)  # 16 narrators x 2
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_6467.pdf', False),
    ('phone', '/var/tmp/new32_phone_6467.pdf', True),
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
    assert got == 32, (which, got)  # 16 narrators x 2
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_399')

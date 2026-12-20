#!/usr/bin/env python3
"""Batch 379 appendix build (quota-safe): build the 30 new pages
(narrators 6132-6143 + 6145-6147; 6144 vacant — duplicate of 1678 removed
in the rebuild) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6131 PDF + new32) without writing ~3.8 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_379.py
LIST CHECKED against batch composition 2026-12-06 (REBUILT): [6132-6143,
6145-6147] = the 15 new narrators of batch 379 (entries 5696-5712; 5706
covered <- 6127; 5709 covered <- 1678; 6144 vacant, no renumbering;
composition confirmed by the coordinator from the survey before running.
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6147.pdf / new32_phone_6147.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch379.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6132, 6144)) + list(range(6145, 6148)), nums  # 6144 vacant — duplicate of 1678 removed in the rebuild
outdir = os.path.join(root, 'pages')
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 30, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_6147.pdf', False),
    ('phone', '/var/tmp/new32_phone_6147.pdf', True),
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
    assert got == 30, (which, got)
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_379')

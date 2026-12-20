#!/usr/bin/env python3
"""Batch 382 appendix build (quota-safe): build the 28 new pages
(narrators 6180, 6182, 6184-6195) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6179 PDF + new32) without writing ~3.8 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_382.py
LIST CHECKED against batch composition 2026-12-06: [6180, 6182, 6184-6195] = the 14 new
narrators of batch 382 REBUILT (entries 5753-5774; 8 covered: 5754<-102, 5756<-173,
5757<-1426, 5758<-1425, 5759<-1427, 5760<-1218, 5761<-1387, 5764<-360;
0 deferred; 1 break #370; 6181 and 6183 REMOVED as duplicates of 102 and 1425
and left vacant, no renumbering; composition confirmed by the coordinator from
the survey before running, and the list is asserted against
data/batch382.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6195.pdf / new32_phone_6195.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch382.json')))
nums = [r['n'] for r in data]
assert nums == [n for n in range(6180, 6196) if n not in (6181, 6183)], nums
outdir = os.path.join(root, 'pages')
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 28, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_6195.pdf', False),
    ('phone', '/var/tmp/new32_phone_6195.pdf', True),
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
    assert got == 28, (which, got)
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_382')

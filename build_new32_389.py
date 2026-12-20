#!/usr/bin/env python3
"""Batch 389 appendix build (quota-safe): build the 32 new pages
(narrators 6292-6307) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6275 PDF + new32) without writing ~3.8 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_389.py
LIST CHECKED against batch composition 2026-12-07: [6292-6307] = the 16 new
narrators of batch 389 (entries 5901-5922; 5 covered: 5901<-899, 5903<-1390, 5904<-603, 5912<-1590, 5922<-1147;
0 deferred; 4 breaks #386-#389; 1 skipped no-number (5908); composition
confirmed by the coordinator from the survey before running, and the list is
asserted against data/batch389.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6307.pdf / new32_phone_6307.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch389.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6292, 6308)), nums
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
    ('cum', '/var/tmp/new32_cum_6307.pdf', False),
    ('phone', '/var/tmp/new32_phone_6307.pdf', True),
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
print('DONE build_new32_389')

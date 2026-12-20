#!/usr/bin/env python3
"""Batch 395 appendix build (quota-safe): build the 30 new pages
(narrators 6388-6399 + 6401-6403; 6400 VACANT, 6046 covered <- 200) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6371 PDF + new32) without writing ~3.8 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_395.py
LIST CHECKED against batch composition 2026-12-07: [6388-6399 + 6401-6403] = the 15 new
narrators of batch 395 (entries 6025-6050; 10 covered: 6025<-6361, 6027<-1255,
6028<-1612, 6032<-1637, 6036<-1474, 6037<-726, 6038<-897, 6040<-1015,
6045<-1564, 6046<-200; 6400 VACANT; 0 deferred by name; 3 breaks #403-#405; 0 skipped no-number;
composition confirmed by the coordinator from the survey before running, and
the list is asserted against data/batch395.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6403.pdf / new32_phone_6403.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch395.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6388, 6400)) + [6401, 6402, 6403], nums  # 6400 VACANT
outdir = os.path.join(root, 'pages')
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 30, len(pages)  # 15 narrators x 2
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_6403.pdf', False),
    ('phone', '/var/tmp/new32_phone_6403.pdf', True),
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
    assert got == 30, (which, got)  # 15 narrators x 2
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_395')

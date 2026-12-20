#!/usr/bin/env python3
"""Batch 383 appendix build (quota-safe): build the 32 new pages
(narrators 6196-6211) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6195 PDF + new32) without writing ~3.8 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_383.py
LIST CHECKED against batch composition 2026-12-07: [6196-6211] = the 16 new
narrators of batch 383 (entries 5775-5801; 11 covered: 5775<-1181, 5777<-1093,
5780<-665, 5781<-880, 5784<-1023, 5785<-1673, 5787<-92, 5792<-1469, 5793<-1467,
5795<-1468, 5800<-496; 0 deferred; 2 breaks #371/#372; 6211 alert corrected
4818->4820 by the coordinator after independent verification; composition
confirmed by the coordinator from the survey before running, and the list is
asserted against data/batch383.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6211.pdf / new32_phone_6211.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch383.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6196, 6212)), nums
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
    ('cum', '/var/tmp/new32_cum_6211.pdf', False),
    ('phone', '/var/tmp/new32_phone_6211.pdf', True),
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
print('DONE build_new32_383')

#!/usr/bin/env python3
"""Batch 422 appendix build (quota-safe): build the 32 new pages
(narrators 6822-6837) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6821 PDF + new32) without writing ~4.2 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_422.py
LIST CHECKED against batch composition 2026-12-08: [6822-6837] = the 16 new
narrators of batch 422 (entries 6601-6621; 4 covered: 6601<-130, 6605<-982,
6615<-1165, 6616<-1305; 1 deferred by name #239 (6607 مسعود بن الأسود صحابي
آخر); 0 breaks; NO vacant number; composition confirmed from
data/audit_batch422.md before running, and the list is asserted against
data/batch422.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6837.pdf / new32_phone_6837.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch422.json')))
nums = [r['n'] for r in data]
assert nums == [6822,6823,6824,6825,6826,6827,6828,6829,6830,6831,6832,6833,6834,6835,6836,6837], nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_6837.pdf', False),
    ('phone', '/var/tmp/new32_phone_6837.pdf', True),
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
    print(which, out, os.path.getsize(out), 'bytes, pages:', _page_count(out), flush=True)
print('BUILD_NEW32_422 OK')

#!/usr/bin/env python3
"""Batch 427 appendix build (quota-safe): build the 32 new pages
(narrators 6902-6917) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6821 PDF + new32) without writing ~4.2 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_427.py
LIST CHECKED against batch composition 2026-12-08: [6902-6917] = the 16 new
narrators of batch 427 (entries 6704-6727; 8 covered: 6705<-844, 6706<-133,
6709<-1106, 6710<-790, 6712<-371, 6722<-224, 6725<-271, 6726<-452;
0 deferred by name; 1 break #487;
NO vacant number; composition confirmed from
data/audit_batch427.md before running, and the list is asserted against
data/batch427.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6917.pdf / new32_phone_6917.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch427.json')))
nums = [r['n'] for r in data]
assert nums == [6902,6903,6904,6905,6906,6907,6908,6909,6910,6911,6912,6913,6914,6915,6916,6917], nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_6917.pdf', False),
    ('phone', '/var/tmp/new32_phone_6917.pdf', True),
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
print('BUILD_NEW32_427 OK')

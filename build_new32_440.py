#!/usr/bin/env python3
"""Batch 440 appendix build (quota-safe): build the 32 new pages
(narrators 7110-7125) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _7109 PDF + new32) without writing ~4.4 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_440.py
LIST CHECKED against batch composition 2026-12-09: [7110-7125] = the 16 new
narrators of batch 440 (entries 6982-7000; 2 covered: 6992<-235,
6994<-1054; 1 deferred by name #250: 6991 موسى بن أبي عثمان الكوفي;
NO new break inside the range (breaks 456-509 carried); NO vacant number;
composition confirmed from data/audit_batch440.md before running, and the
list is asserted against data/batch440.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_7125.pdf / new32_phone_7125.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch440.json')))
nums = [r['n'] for r in data]
assert nums == [7110,7111,7112,7113,7114,7115,7116,7117,7118,7119,7120,7121,7122,7123,7124,7125], nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_7125.pdf', False),
    ('phone', '/var/tmp/new32_phone_7125.pdf', True),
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
print('BUILD_NEW32_440 OK')

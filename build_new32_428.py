#!/usr/bin/env python3
"""Batch 428 appendix build (quota-safe): build the 32 new pages
(narrators 6918-6933) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6917 PDF + new32) without writing ~4.2 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_428.py
LIST CHECKED against batch composition 2026-12-08: [6918-6933] = the 16 new
narrators of batch 428 (entries 6728-6752; 6 covered: 6740<-1149, 6742<-206,
6744<-1430, 6745<-1151, 6746<-1152, 6750<-405;
3 deferred by name (#244-#246); 3 breaks #488-#490;
NO vacant number; composition confirmed from
data/audit_batch428.md before running, and the list is asserted against
data/batch428.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6933.pdf / new32_phone_6933.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch428.json')))
nums = [r['n'] for r in data]
assert nums == [6918,6919,6920,6921,6922,6923,6924,6925,6926,6927,6928,6929,6930,6931,6932,6933], nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_6933.pdf', False),
    ('phone', '/var/tmp/new32_phone_6933.pdf', True),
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
print('BUILD_NEW32_428 OK')

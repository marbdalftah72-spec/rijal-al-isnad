#!/usr/bin/env python3
"""Batch 439 appendix build (quota-safe): build the 32 new pages
(narrators 7094-7109) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _7061 PDF + new32) without writing ~4.3 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_439.py
LIST CHECKED against batch composition 2026-12-09: [7094-7109] = the 16 new
narrators of batch 439 (entries 6961-6981; 4 covered: 6972<-1554,
6977<-1198, 6978<-616, 6980<-866; 1 deferred by name #249: 6973 موسى بن
سهل بن كثير البغدادي الوشاء; 1 new break #509; NO vacant number;
composition confirmed from data/audit_batch439.md before running, and the
list is asserted against data/batch439.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_7109.pdf / new32_phone_7109.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch439.json')))
nums = [r['n'] for r in data]
assert nums == [7094,7095,7096,7097,7098,7099,7100,7101,7102,7103,7104,7105,7106,7107,7108,7109], nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_7109.pdf', False),
    ('phone', '/var/tmp/new32_phone_7109.pdf', True),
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
print('BUILD_NEW32_439 OK')

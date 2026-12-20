#!/usr/bin/env python3
"""Batch 418 appendix build (quota-safe): build the 32 new pages
(narrators 6757-6773 except vacant 6764) as small standalone PDFs
in /var/tmp (tmpfs), so the final books can be made with streaming pdfunite
(old _6740 PDF + new32) without writing ~4.0 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_418.py
LIST CHECKED against batch composition 2026-12-08: [6757-6773 except 6764] = the 16 new
narrators of batch 418 (entries 6520-6539; 3 covered: 6524<-840, 6527<-807, 6530<-1170; 1 deferred
by name: 6529 -> #236; 1 break in range (#468 IW 7055 ->6745);
0 skipped no-number; ONE vacant number 6764; composition confirmed from
data/audit_batch418.md before running, and the list is asserted against
data/batch418.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6773.pdf / new32_phone_6773.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch418.json')))
nums = [r['n'] for r in data]
assert nums == [6757,6758,6759,6760,6761,6762,6763,6765,6766,6767,6768,6769,6770,6771,6772,6773], nums  # 16 new, 6764 vacant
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
    ('cum', '/var/tmp/new32_cum_6773.pdf', False),
    ('phone', '/var/tmp/new32_phone_6773.pdf', True),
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
print('BUILD_NEW32_418 OK')

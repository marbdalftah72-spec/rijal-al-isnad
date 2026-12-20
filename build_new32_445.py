#!/usr/bin/env python3
"""Batch 445 appendix build (quota-safe): build the 32 new pages
(narrators 7190-7205) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _7109 PDF + new32) without writing ~4.4 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_445.py
LIST CHECKED against batch composition 2026-12-09: [7190-7205] = the 16 new
narrators of batch 445 (entries 7076-7096; 4 covered: 7077 نافع بن عبد الرحمن
بن أبي نعيم القارئ <-1032, 7080 نافع بن عمر الجمحي <-1063, 7081 نافع بن مالك
<-777, 7086 نافع مولى ابن عمر <-7; 1 deferred by name #253 (7087 نافع مولى
عامر بن سعد); 1 new break #520 enters 445's notes first; NO vacant number;
composition confirmed from data/audit_batch445.md before running, and the list
is asserted against data/batch445.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_7205.pdf / new32_phone_7205.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch445.json')))
nums = [r['n'] for r in data]
assert nums == [7190,7191,7192,7193,7194,7195,7196,7197,7198,7199,7200,7201,7202,7203,7204,7205], nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_7205.pdf', False),
    ('phone', '/var/tmp/new32_phone_7205.pdf', True),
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
print('BUILD_NEW32_445 OK')

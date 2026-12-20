#!/usr/bin/env python3
"""Batch 380 appendix build (quota-safe): build the 30 new pages
(narrators 6148-6158 + 6160-6163 — 15 narrators; 6159 removed as a duplicate
of 1567 in the rebuild) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _6147 PDF + new32) without writing ~3.8 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_380.py
LIST CHECKED against batch composition 2026-12-06: [6148-6158, 6160-6163] = the 15 new
narrators of batch 380 (REBUILT: 6159 removed — duplicate of 1567, entry 5728,
batch 97; 6159 stays vacant; entries 5713-5734; 7 covered: 5717<-12, 5718<-63,
5725<-161, 5727<-14, 5731<-1650, 5733<-1409, 5728<-1567; break #369 TK 5047/IW 6179;
composition confirmed by the coordinator from the survey before running,
and re-verified arithmetically by the parent from survey_final.md.
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6163.pdf / new32_phone_6163.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch380.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6148, 6159)) + list(range(6160, 6164)), nums
outdir = os.path.join(root, 'pages')
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 30, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_6163.pdf', False),
    ('phone', '/var/tmp/new32_phone_6163.pdf', True),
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
    assert got == 30, (which, got)
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_380')

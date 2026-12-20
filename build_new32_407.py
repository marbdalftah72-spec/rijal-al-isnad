#!/usr/bin/env python3
"""Batch 407 appendix build (quota-safe): build the 32 new pages
(narrators 6581-6596 sequential, NO vacant number) as small standalone PDFs
in /var/tmp (tmpfs), so the final books can be made with streaming pdfunite
(old _6564 PDF + new32) without writing ~4.0 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_407.py
LIST CHECKED against batch composition 2026-12-07: [6581-6596] = the 16 new
narrators of batch 407 (entries 6282-6310; 8 covered: 6288<-1558, 6291<-71,
6293<-1075, 6296<-9, 6297<-1635, 6300<-453, 6304<-1515, 6305<-1008; 5 deferred
by name (6287 <- #222, 6289 <- #223, 6294 <- #224, 6303 <- #225, 6307 <- #226);
2 breaks in range (#436 IW 6791 referral <- 3568, #437 IW 6802 referral
<- 6137); 0 skipped no-number; no vacant number; composition confirmed by
the coordinator from the survey tmp/407/survey_heads.md + coverage407
before running, and the list is asserted against data/batch407.json itself below).
Batch-331 lesson: always match the list against the batch composition
BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_6596.pdf / new32_phone_6596.pdf - never overwrite a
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
data = json.load(open(os.path.join(root, 'data', 'batch407.json')))
nums = [r['n'] for r in data]
assert nums == list(range(6581, 6597)), nums  # 16 new, sequential, no vacant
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
    ('cum', '/var/tmp/new32_cum_6596.pdf', False),
    ('phone', '/var/tmp/new32_phone_6596.pdf', True),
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
    assert got == 32, (which, got)  # 16 narrators x 2
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_407')

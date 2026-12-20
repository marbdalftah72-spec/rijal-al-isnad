#!/usr/bin/env python3
"""Batch 369 appendix build (quota-safe): build the 32 new pages
(narrators 5972-5987) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5971 PDF + new32) without writing ~3.7 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_369.py
LIST CHECKED against batch composition 2026-12-06: [5972-5987] = the 16 new
narrators of batch 369 (entries 5507-5529 swept: 16 new + 7 covered
+ 0 deferred + 2 new breaks #351 (wahm IW 5961 after entry 5513)
and #352 (referral IW 5978 after entry 5528);
next break 353, next deferral #198).
Batch-331 lesson: always match
the list against the batch composition BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_5987.pdf / new32_phone_5987.pdf - never overwrite a
previous batch's appendix names.
"""
import os, re, subprocess, json
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
# assert list matches the batch composition before running
data = json.load(open(os.path.join(root, 'data', 'batch369.json')))
nums = [r['n'] for r in data]
assert nums == list(range(5972, 5988)), nums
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
    ('cum', '/var/tmp/new32_cum_5987.pdf', False),
    ('phone', '/var/tmp/new32_phone_5987.pdf', True),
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
print('DONE build_new32_369')

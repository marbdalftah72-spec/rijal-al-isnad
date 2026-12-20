#!/usr/bin/env python3
"""Batch 331 appendix REBUILD (fix): the delivered _5379 was built from a
copy-paste-wrong page list in build_new32_331.py — [5364, 5349..5362, 5379]
— so its pages 10565-10592 duplicated batch-330 narrators 5349-5362 and
narrators 5365-5378 were MISSING from the delivered cumulative (verified
visually on pp. 10565/10566 = 5349 and p. 10579 = 5356). Batches 325-330
lists were all checked sequential and correct; the defect is isolated to
331. Batch DATA (data/batch331.json) is correct and untouched; only the
appendix assembly was wrong. This script rebuilds the 32 new pages in the
correct order [5364..5379] from the already-rendered pages/*.png (05:18)
as standalone PDFs in /var/tmp, for re-merging onto _5363.
Usage: python3 build_new32_331_fix.py
"""
import os, re, subprocess
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
outdir = os.path.join(root, 'pages')
pages = []
for n in list(range(5364, 5380)):
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5379_fix.pdf', False),
    ('phone', '/var/tmp/new32_phone_5379_fix.pdf', True),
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
print('DONE build_new32_331_fix')

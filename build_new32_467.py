#!/usr/bin/env python3
"""Batch 467 appendix build: 32 new pages (7542-7557) as standalone PDFs
in /var/tmp: new32_cum_7557.pdf / new32_phone_7557.pdf (named by NEW
batch last number, batch-336 lesson). List asserted = batch467.json.
Entries 7516-7540; covered 7516<-1248, 7521<-1518, 7522<-886,
7526<-1443, 7529<-1276, 7534<-1570, 7535<-204, 7536<-1115;
deferred #263; breaks #563-#564. DO NOT RUN while
another merge runs."""
import os, re, subprocess, json
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
# assert list matches the batch composition before running
data = json.load(open(os.path.join(root, 'data', 'batch467.json')))
nums = [r['n'] for r in data]
assert nums == list(range(7542, 7558)), nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_7557.pdf', False),
    ('phone', '/var/tmp/new32_phone_7557.pdf', True),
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
print('BUILD_NEW32_467 OK')

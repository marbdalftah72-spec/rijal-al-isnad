#!/usr/bin/env python3
"""Batch 466 appendix build: 32 new pages (7526-7541) as standalone PDFs
in /var/tmp: new32_cum_7541.pdf / new32_phone_7541.pdf (named by NEW
batch last number, batch-336 lesson). List asserted = batch466.json.
Entries 7489-7515; covered 7489<-997, 7490<-163, 7496<-122,
7499<-1253, 7507<-1502, 7509<-1663, 7510<-1066, 7511<-1065,
7512<-1453, 7513<-1379; deferred #262; breaks #560-#562. DO NOT RUN while
another merge runs."""
import os, re, subprocess, json
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
# assert list matches the batch composition before running
data = json.load(open(os.path.join(root, 'data', 'batch466.json')))
nums = [r['n'] for r in data]
assert nums == list(range(7526, 7542)), nums  # 16 new, no vacancy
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
    ('cum', '/var/tmp/new32_cum_7541.pdf', False),
    ('phone', '/var/tmp/new32_phone_7541.pdf', True),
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
print('BUILD_NEW32_466 OK')

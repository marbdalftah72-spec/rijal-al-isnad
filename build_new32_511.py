#!/usr/bin/env python3
"""Batch 511 appendix build: 32 pages (8246-8261) in /var/tmp:
new32_cum_8261.pdf / new32_phone_8261.pdf (named by NEW batch last
number, batch-336 lesson). List asserted = batch511.json composition
exactly (batch-331 lesson). DO NOT RUN while another merge runs."""
import os, re, subprocess, json
from PIL import Image
def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))
root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch511.json')))
nums = [r['n'] for r in data]
assert nums == [8246, 8247, 8248, 8249, 8250, 8251, 8252, 8253, 8254, 8255, 8256, 8257, 8258, 8259, 8260, 8261], nums
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(root, 'pages', f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32
print('pages:', pages[0], '...', pages[-1], flush=True)
for which, out, phone in [('cum', '/var/tmp/new32_cum_8261.pdf', False), ('phone', '/var/tmp/new32_phone_8261.pdf', True)]:
    assert not os.path.exists(out), f'appendix already exists: {out}'
    ims = []
    for p in pages:
        im = Image.open(p).convert('RGB')
        if phone: im.thumbnail((900, 1273))
        ims.append(im)
    if phone:
        ims[0].save(out, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
    else:
        ims[0].save(out, save_all=True, append_images=ims[1:], resolution=150.0)
    for im in ims: im.close()
    print(which, out, os.path.getsize(out), 'bytes, pages:', _page_count(out), flush=True)
print('BUILD_NEW32_511 OK')

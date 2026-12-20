#!/usr/bin/env python3
"""Batch 485 appendix build: 32 pages (7830-7845) in /var/tmp:
new32_cum_7845.pdf / new32_phone_7845.pdf (named by NEW batch last
number, batch-336 lesson). List asserted = batch485.json composition
exactly (batch-331 lesson). DO NOT RUN while another merge runs."""
import os, re, subprocess, json
from PIL import Image
def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))
root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch485.json')))
nums = [r['n'] for r in data]
assert nums == [7830, 7831, 7832, 7833, 7834, 7835, 7836, 7837, 7838, 7839, 7840, 7841, 7842, 7843, 7844, 7845], nums
pages = []
for n in nums:
    for suf in ('', 'b'):
        p = os.path.join(root, 'pages', f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32
print('pages:', pages[0], '...', pages[-1], flush=True)
for which, out, phone in [('cum', '/var/tmp/new32_cum_7845.pdf', False), ('phone', '/var/tmp/new32_phone_7845.pdf', True)]:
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
print('BUILD_NEW32_485 OK')

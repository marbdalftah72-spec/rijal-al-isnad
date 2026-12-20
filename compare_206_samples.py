#!/usr/bin/env python3
"""Pixel-compare sample pages of new _3376 vs old _3360 (cumulative + phone).
Phone _3376 lives in /var/tmp (quota blocked its copy to goal files).
Renders at 72 dpi into /var/tmp (small PNGs, never /tmp).
"""
import os, subprocess, glob
from PIL import Image, ImageChops

gf = os.path.expanduser('~/workspace/goals/goal/files')
SAMPLES = [1, 100, 1001, 3001, 5000, 6000]
work = '/var/tmp/cmp206'
os.makedirs(work, exist_ok=True)

def render(pdf, page, tag):
    out = os.path.join(work, f'{tag}p{page}')
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '72',
                    '-png', pdf, out], check=True, capture_output=True)
    hits = glob.glob(out + '-*.png')
    assert len(hits) == 1, (page, hits)
    return hits[0]

def pct_diff(a, b):
    ia = Image.open(a).convert('L')
    ib = Image.open(b).convert('L')
    if ia.size != ib.size:
        return None, f'size mismatch {ia.size} vs {ib.size}'
    diff = ImageChops.difference(ia, ib)
    px = list(diff.getdata())
    n = len(px)
    d = sum(1 for v in px if v > 10) / n * 100
    return d, None

for which, new_name, old_name in [
    ('cum', 'rijal_isnad_cumulative_3376.pdf', 'rijal_isnad_cumulative_3360.pdf'),
    ('phone', '/var/tmp/rijal_isnad_phone_3376.pdf', 'rijal_isnad_phone_3360.pdf'),
]:
    print(which, flush=True)
    for page in SAMPLES:
        new_path = new_name if os.path.isabs(new_name) else os.path.join(gf, new_name)
        a = render(new_path, page, which + 'n')
        b = render(os.path.join(gf, old_name), page, which + 'o')
        pct, err = pct_diff(a, b)
        if err:
            print(f'  page {page}: {err}', flush=True)
        else:
            print(f'  page {page}: {pct:.2f}%', flush=True)
print('DONE', flush=True)

#!/usr/bin/env python3
"""Pixel-compare sample pages of new _3296 vs old _3280 (cumulative + phone).
Precedent (batches 180-187): samples 1, 100, 1001, 3001, 5000, 6000 must match
0.00% in the cumulative; phone may show JPEG re-encode diffs (6-18% band
documented in batch 176) which then need a visual check.
Renders at 72 dpi into /var/tmp (small PNGs, never /tmp).
"""
import os, subprocess, glob
from PIL import Image, ImageChops

gf = os.path.expanduser('~/workspace/goals/goal/files')
SAMPLES = [1, 100, 1001, 3001, 5000, 6000]
work = '/var/tmp/cmp201'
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
    ('cum', 'rijal_isnad_cumulative_3296.pdf', 'rijal_isnad_cumulative_3280.pdf'),
    ('phone', 'rijal_isnad_phone_3296.pdf', 'rijal_isnad_phone_3280.pdf'),
]:
    print(which, flush=True)
    for page in SAMPLES:
        a = render(os.path.join(gf, new_name), page, which + 'n')
        b = render(os.path.join(gf, old_name), page, which + 'o')
        pct, err = pct_diff(a, b)
        if err:
            print(f'  page {page}: {err}', flush=True)
        else:
            print(f'  page {page}: {pct:.2f}%', flush=True)
print('DONE', flush=True)

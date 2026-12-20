#!/usr/bin/env python3
"""Pixel-compare sample pages of new _3004 vs old _2986 (cumulative + phone).
Precedent (batches 180-182): samples 1, 100, 1001, 3001, 5000, 5794 must match
0.00% in the cumulative; phone may show JPEG re-encode diffs (6-18% band
documented in batch 176) which then need a visual check.
Renders at 72 dpi into /var/tmp (small PNGs, never /tmp).
"""
import os, subprocess
from PIL import Image, ImageChops

gf = os.path.expanduser('~/workspace/goals/goal/files')
SAMPLES = [1, 100, 1001, 3001, 5000, 5794]
work = '/var/tmp/cmp183'
os.makedirs(work, exist_ok=True)

def render(pdf, page):
    out = os.path.join(work, f'p{page}')
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '72',
                    '-png', pdf, out], check=True, capture_output=True)
    import glob as _g
    hits = _g.glob(out + '-*.png')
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

for which, new, old in [
    ('cum', 'rijal_isnad_cumulative_3004.pdf', 'rijal_isnad_cumulative_2986.pdf'),
    ('phone', 'rijal_isnad_phone_3004.pdf', 'rijal_isnad_phone_2986.pdf'),
]:
    print(f'--- {which} ---', flush=True)
    for pg in SAMPLES:
        a = render(os.path.join(gf, new), pg)
        b = render(os.path.join(gf, old), pg)
        d, err = pct_diff(a, b)
        print(f'page {pg}: {d:.2f}%' if d is not None else f'page {pg}: ERROR {err}', flush=True)
print('DONE')

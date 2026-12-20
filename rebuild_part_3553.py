#!/usr/bin/env python3
"""Rebuild ONE part of a _3553 PDF from pages/ (low-memory).
Generalized from rebuild_part_3409.py: builds any 40-page part (or the
final 26-page part 173) from pages/ without opening a PDF except to
verify the rebuilt part. The split must already exist in pdf/.
Usage: python3 rebuild_part_3553.py cum|phone <part_no>
"""
import os, sys, json, glob
from PIL import Image
from pypdf import PdfReader

which = sys.argv[1]
part_no = int(sys.argv[2])
assert which in ('cum', 'phone'), which
root = os.path.expanduser('~/workspace/rijal_isnad')
CH = 40
TOTAL = 6946
phone = (which == 'phone')
base = 'rijal_isnad_phone.pdf' if phone else 'rijal_isnad_cumulative.pdf'

data = []
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f):
        continue
    _d = json.load(open(f))
    if isinstance(_d, list):
        data.extend(_d)
seen = set(); uniq = []
for rec in sorted(data, key=lambda x: x['n']):
    if rec['n'] > 3553:
        continue
    if rec['n'] in seen: continue
    seen.add(rec['n']); uniq.append(rec)
outdir = os.path.join(root, 'pages')
fronts = [os.path.join(outdir, n) for n in ['000_cover.png', '000_guide.png', '000_tabaqat.png', '000_chains.png']]
pages = []
for rec in uniq:
    for suf in ('', 'b'):
        pages.append(os.path.join(outdir, f"{rec['n']:03d}{suf}.png"))
allp = fronts + pages
print('narrators:', len(uniq), 'total pages:', len(allp), flush=True)
assert len(allp) == TOTAL, len(allp)
s = part_no * CH
chunk_pages = allp[s:s + CH]
expected = min(CH, TOTAL - s)
assert len(chunk_pages) == expected, (len(chunk_pages), expected)
print(f'part {part_no} pages:', chunk_pages[0], '...', chunk_pages[-1], flush=True)
ims = []
for p in chunk_pages:
    im = Image.open(p).convert('RGB')
    if phone:
        im.thumbnail((900, 1273))
    ims.append(im)
part = os.path.join(root, 'pdf', base) + f'.part{part_no}.pdf'
if phone:
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
else:
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=150.0)
for im in ims:
    im.close()
got = len(PdfReader(part).pages)
assert got == expected, got
print(f'{which}: part {part_no} rebuilt ({got} pages)', flush=True)

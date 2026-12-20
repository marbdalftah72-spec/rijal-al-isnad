#!/usr/bin/env python3
"""Rebuild ONLY part 165 of a _3409 PDF from pages/ (low-memory).
The full rebuild_3409_fix.py was OOM-killed during the PIL phase because
it still held the 2.1 GB PdfReader while loading 40 page images. This
script does the PIL rebuild alone (no PDF is opened except to verify the
rebuilt part). The 167-way split must already exist in pdf/.
Usage: python3 rebuild_part165_3409.py cum|phone
"""
import os, sys, json, glob
from PIL import Image
from pypdf import PdfReader

which = sys.argv[1]
assert which in ('cum', 'phone'), which
root = os.path.expanduser('~/workspace/rijal_isnad')
CH = 40
TOTAL = 6658
PART = 165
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
    if rec['n'] > 3409:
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
s = PART * CH
chunk_pages = allp[s:s + CH]
assert len(chunk_pages) == 40, len(chunk_pages)
assert any('3382' in p for p in chunk_pages), '3382 pages not in chunk 165'
assert any('3392' in p for p in chunk_pages), '3392 pages not in chunk 165'
print('chunk 165 pages:', chunk_pages[0], '...', chunk_pages[-1], flush=True)
ims = []
for p in chunk_pages:
    im = Image.open(p).convert('RGB')
    if phone:
        im.thumbnail((900, 1273))
    ims.append(im)
part = os.path.join(root, 'pdf', base) + '.part165.pdf'
if phone:
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
else:
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=150.0)
for im in ims:
    im.close()
got = len(PdfReader(part).pages)
assert got == 40, got
print(f'{which}: chunk 165 rebuilt ({got} pages)', flush=True)

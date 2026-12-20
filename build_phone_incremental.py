#!/usr/bin/env python3
"""Build the phone PDF incrementally to /var/tmp without writing chunk
part-files to home (quota workaround, batch 124): each 40-page chunk is
rendered in memory, appended to a single PdfWriter, and discarded.
Same page order, thumbnail and quality as build_phone_tmp.py.
Usage: python3 build_phone_incremental.py
"""
import os, sys, json, glob, io
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
data = []
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f):
        continue
    _d = json.load(open(f))
    if isinstance(_d, list):
        data.extend(_d)
seen = set(); uniq = []
for r in sorted(data, key=lambda x: x['n']):
    if r['n'] in seen: continue
    seen.add(r['n']); uniq.append(r)
outdir = os.path.join(root, 'pages')
fronts = [os.path.join(outdir, n) for n in ['000_cover.png', '000_guide.png', '000_tabaqat.png', '000_chains.png']]
pages = []
missing = []
for r in uniq:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{r['n']:03d}{suf}.png")
        if not os.path.exists(p): missing.append(p)
        pages.append(p)
assert not missing, f'missing pages: {missing}'
allp = fronts + pages
print('narrators:', len(uniq), 'total pages:', len(allp), flush=True)
CH = 40
nchunks = (len(allp) + CH - 1) // CH
tmp_pdf = '/var/tmp/rijal_isnad_phone.pdf'
w = PdfWriter()
for i in range(nchunks):
    ims = []
    for p in allp[i * CH:(i + 1) * CH]:
        im = Image.open(p).convert('RGB')
        im.thumbnail((900, 1273))
        ims.append(im)
    buf = io.BytesIO()
    ims[0].save(buf, save_all=True, append_images=ims[1:], resolution=110.0, quality=82, format='PDF')
    for im in ims: im.close()
    buf.seek(0)
    r = PdfReader(buf)
    for pg in r.pages:
        w.add_page(pg)
    print(f'chunk {i} appended ({len(r.pages)} pages)', flush=True)
with open(tmp_pdf, 'wb') as fh:
    w.write(fh)
got = len(PdfReader(tmp_pdf).pages)
print('merged pages:', got, flush=True)
assert got == len(allp), f'page mismatch {got} != {len(allp)}'
print('DONE phone incremental via tmp')

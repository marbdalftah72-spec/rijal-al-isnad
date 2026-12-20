"""Build cumulative/phone PDF chunk part-files for a slice of chunks only.
Usage: build_chunks.py cum|phone START END   (END exclusive)
Part files are named exactly as render.build_pdf_chunked does:
  pdf/rijal_isnad_cumulative.pdf.part{i}.pdf  /  pdf/rijal_isnad_phone.pdf.part{i}.pdf
so a later merge step (merge_chunks.py) can assemble them, and a later run can
rebuild only the missing slices. Each chunk = 40 pages; keep slices small
enough to finish inside one ~100 s exec.
"""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R
from PIL import Image

which, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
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
allp = fronts + pages
print('narrators:', len(uniq), 'total pages:', len(allp), 'missing:', missing, flush=True)
assert not missing, f'missing pages: {missing}'
CH = 40
nchunks = (len(allp) + CH - 1) // CH
print('chunks:', nchunks, flush=True)
if which == 'cum':
    out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf')
    thumb, resolution, quality = None, 150.0, None
else:
    out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
    thumb, resolution, quality = (900, 1273), 110.0, 82
for i in range(start, min(end, nchunks)):
    ims = []
    for p in allp[i * CH:(i + 1) * CH]:
        im = Image.open(p).convert('RGB')
        if thumb: im.thumbnail(thumb)
        ims.append(im)
    part = out_pdf + f'.part{i}.pdf'
    kw = dict(save_all=True, append_images=ims[1:], resolution=resolution)
    if quality: kw['quality'] = quality
    ims[0].save(part, **kw)
    for im in ims: im.close()
    print(f'chunk {i}: built ({min(CH, len(allp)-i*CH)} pages)', flush=True)
print('DONE', which, start, min(end, nchunks), flush=True)

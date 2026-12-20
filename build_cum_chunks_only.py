"""Build cumulative chunk part-files ONLY (no merge) — quota-workaround companion.

Writes the 40-page chunk PDFs (rijal_isnad_cumulative.pdf.partN.pdf) into pdf/
from the already-rendered pages/, exactly like src/render.py's build_pdf_chunked
but WITHOUT merging them on home. Then run merge_cum_tmp.py, which merges the
chunks via /var/tmp, deletes them, and leaves the final in /var/tmp for moving
into goal files. This keeps the home peak at chunks-only (~1.25 GB) instead of
chunks + final (~2.6 GB), which is what killed the batch-130 render.py run
with Errno 122 Disk quota exceeded.

Usage: python3 build_cum_chunks_only.py
"""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
from PIL import Image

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
print('narrators:', len(uniq), 'missing:', missing, flush=True)
assert not missing, 'missing pages, aborting'
allp = fronts + pages
print('total pages:', len(allp), flush=True)

out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf')
CH = 40
for s in range(0, len(allp), CH):
    ims = []
    for p in allp[s:s+CH]:
        im = Image.open(p).convert('RGB')
        ims.append(im)
    part = out_pdf + f'.part{s//CH}.pdf'
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=150.0)
    for im in ims:
        im.close()
    print('chunk', s//CH, 'written', flush=True)
print('DONE chunks only', flush=True)

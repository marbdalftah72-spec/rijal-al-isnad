"""Build the phone PDF from already-rendered pages/ via /var/tmp (quota workaround).
Writes phone chunks (40 pages each) to pdf/, merges them to /var/tmp (2.0 GB tmpfs),
verifies the page count, deletes the chunks; the caller then moves the final into pdf/.
Same quota logic as merge_cum_tmp.py: chunks (0.6 GB) + final (0.65 GB) peak on home
would exceed the remaining headroom once the cumulative PDF is in place.
Usage: python3 build_phone_tmp.py
"""
import os, sys, json, glob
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
print('narrators:', len(uniq), 'missing:', missing, flush=True)
allp = fronts + pages
print('total pages:', len(allp), flush=True)

out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
tmp_pdf = '/var/tmp/rijal_isnad_phone.pdf'
CH = 40
parts = []
for s in range(0, len(allp), CH):
    ims = []
    for p in allp[s:s+CH]:
        im = Image.open(p).convert("RGB")
        im.thumbnail((900, 1273))
        ims.append(im)
    part = out_pdf + f".part{s//CH}.pdf"
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
    for im in ims:
        im.close()
    parts.append(part)
    print('chunk', s//CH, 'written', flush=True)
w = PdfWriter()
for part in parts:
    r = PdfReader(part)
    for pg in r.pages:
        w.add_page(pg)
with open(tmp_pdf, 'wb') as fh:
    w.write(fh)
n = len(PdfReader(tmp_pdf).pages)
print('phone pages:', n, flush=True)
assert n == len(allp), f'page mismatch {n} != {len(allp)}'
for part in parts:
    os.remove(part)
print('DONE phone via tmp, parts cleaned', flush=True)

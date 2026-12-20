"""Surgical recovery: rebuild only missing/corrupt phone-PDF chunks, then merge.
Used when build_phone_only.py died mid-chunk-writing (58/77 parts present).
Reuses verified-good part files; verifies every part before merging; only
deletes parts after the merged phone PDF verifies at the full page count."""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R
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
for r in uniq:
    for suf in ('', 'b'):
        pages.append(os.path.join(outdir, f"{r['n']:03d}{suf}.png"))
allp = fronts + pages
print('narrators:', len(uniq), 'total pages:', len(allp), flush=True)

out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
CH = 40
nchunks = (len(allp) + CH - 1) // CH
parts = []
rebuilt = []
kept = 0
for i in range(nchunks):
    part = out_pdf + f".part{i}.pdf"
    expected = min(CH, len(allp) - i * CH)
    ok = False
    if os.path.exists(part):
        try:
            if len(PdfReader(part).pages) == expected:
                ok = True
        except Exception as e:
            print(f'chunk {i}: unreadable ({e}) - rebuilding', flush=True)
    if ok:
        kept += 1
    else:
        ims = []
        for p in allp[i * CH:(i + 1) * CH]:
            im = Image.open(p).convert("RGB")
            im.thumbnail((900, 1273))
            ims.append(im)
        kw = dict(save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
        ims[0].save(part, **kw)
        for im in ims:
            im.close()
        rebuilt.append(i)
        print(f'chunk {i}: rebuilt ({expected} pages)', flush=True)
    parts.append(part)
print('kept chunks:', kept, 'rebuilt chunks:', rebuilt, flush=True)

w = PdfWriter()
for part in parts:
    r = PdfReader(part)
    for pg in r.pages:
        w.add_page(pg)
with open(out_pdf, "wb") as fh:
    w.write(fh)
print('phone merged', flush=True)
n = len(PdfReader(out_pdf).pages)
print('phone pages:', n, flush=True)
assert n == len(allp), f'page mismatch {n} != {len(allp)}'
for part in parts:
    os.remove(part)
print('phone built, parts cleaned', flush=True)

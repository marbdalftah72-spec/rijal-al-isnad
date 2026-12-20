"""Build only the phone PDF from already-rendered pages/ (no re-render).
Used when the full render was killed after writing the cumulative PDF."""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R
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
print('narrators:', len(uniq), flush=True)
outdir = os.path.join(root, 'pages')
fronts = [os.path.join(outdir, n) for n in ['000_cover.png','000_guide.png','000_tabaqat.png','000_chains.png']]
pages = []
missing = []
for r in uniq:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{r['n']:03d}{suf}.png")
        if not os.path.exists(p): missing.append(p)
        pages.append(p)
print('missing:', missing, flush=True)
allp = fronts + pages
print('total pages:', len(allp), flush=True)
R.build_pdf_chunked(allp, os.path.join(root,'pdf','rijal_isnad_phone.pdf'), thumb=(900,1273), resolution=110.0, quality=82)
print('phone built', flush=True)

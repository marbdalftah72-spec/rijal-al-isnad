"""Build both PDFs from already-rendered pages/ (no re-render of narrators).
Used when the full render was killed after writing the page images.
Re-renders only the 4 front pages (the tabaqat map depends on the data)."""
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
fronts = [R.render_cover(outdir), R.render_guide(outdir), R.render_tabaqat(outdir, uniq), R.render_chains(outdir)]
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
R.build_pdf_chunked(allp, os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf'), thumb=None, resolution=150.0, quality=None)
print('cumulative built', flush=True)
R.build_pdf_chunked(allp, os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf'), thumb=(900, 1273), resolution=110.0, quality=82)
print('phone built', flush=True)

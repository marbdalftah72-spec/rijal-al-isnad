"""Render only batch 104 pages (1665-1680) + fronts, reusing existing pages/ for the rest.
Full render.py re-renders all 1659 narrators (~30 min) and gets SIGTERM'd in this
environment (~120 s per exec); the new pages are the only ones missing."""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch104.json')))
outdir = os.path.join(root, 'pages')
fronts = [R.render_cover(outdir), R.render_guide(outdir),
          R.render_tabaqat(outdir, data), R.render_chains(outdir)]
print('fronts done', flush=True)
for r in data:
    R.render_narrator(r, outdir)
    R.render_details(r, outdir)
    print('rendered', r['n'], r['name'], flush=True)
print('DONE 32 pages', flush=True)

"""Render only batch 138 pages (2209-2224), reusing existing pages/ for the rest.
Full render.py re-renders all narrators and gets SIGTERM'd in this
environment (~120 s per exec); the new pages are the only ones missing.
Usage: render_new137.py [start_n end_n]  (default: all 16)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch138.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 2209
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 2224
outdir = os.path.join(root, 'pages')
n = 0
for r in data:
    if not (start_n <= int(r['n']) <= end_n):
        continue
    R.render_narrator(r, outdir)
    R.render_details(r, outdir)
    n += 1
    print('rendered', int(r['n']), r['name'], flush=True)
print('DONE', n, 'narrators =', 2 * n, 'pages', flush=True)

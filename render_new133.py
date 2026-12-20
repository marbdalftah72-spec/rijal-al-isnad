"""Render only batch 133 pages (2129-2144), reusing existing pages/ for the rest.
Full render.py re-renders all narrators and gets SIGTERM'd in this
environment (~120 s per exec); the new pages are the only ones missing.
Usage: render_new133.py [start_n end_n]  (default: all 16)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch133.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 2129
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 2144
outdir = os.path.join(root, 'pages')
n = 0
for r in data:
    if not (start_n <= r['n'] <= end_n):
        continue
    R.render_narrator(r, outdir)
    R.render_details(r, outdir)
    n += 1
    print('rendered', r['n'], r['name'], flush=True)
print('DONE', n, 'narrators =', 2 * n, 'pages', flush=True)

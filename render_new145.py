"""Render only batch 145 pages (2321-2336), reusing existing pages/ for the rest.
Full render.py re-renders all narrators and gets SIGTERM'd in this
environment (~120 s per exec); the new pages are the only ones missing.
Usage: render_new143.py [start_n end_n]  (default: all 16)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch145.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 2321
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 2336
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

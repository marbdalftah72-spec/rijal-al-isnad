"""Render only batch 405 pages (6549-6564 sequential, NO vacant number), reusing existing pages/ for the rest.
Pattern copied from render_new395.py.
Usage: render_new395.py [start_n end_n]  (default: all 15)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch405.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 6549
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 6564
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

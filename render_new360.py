"""Render only batch 360 pages (5828-5843), reusing existing pages/ for the rest.
Pattern copied from render_new359.py.
Usage: render_new359.py [start_n end_n]  (default: all 16)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch360.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 5828
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 5843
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

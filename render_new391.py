"""Render only batch 391 pages (6324-6339), reusing existing pages/ for the rest.
Pattern copied from render_new388.py.
Usage: render_new391.py [start_n end_n]  (default: all 16)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch391.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 6324
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 6339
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

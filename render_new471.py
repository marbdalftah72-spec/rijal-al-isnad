"""Render only batch 471 pages (7606-7621 sequential, NO vacant number), reusing existing pages/ for the rest.
Pattern copied from render_new470.py.
Usage: render_new471.py [start_n end_n]  (default: all 16)
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch471.json')))
start_n = int(sys.argv[1]) if len(sys.argv) > 1 else 7606
end_n = int(sys.argv[2]) if len(sys.argv) > 2 else 7621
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

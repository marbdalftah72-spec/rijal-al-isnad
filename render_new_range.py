"""Render narrators of one batch file (all), reusing render.py functions.
Usage: render_new_range.py <batchNNN> [start_n end_n]
"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R

root = os.path.expanduser('~/workspace/rijal_isnad')
bn = sys.argv[1]
data = json.load(open(os.path.join(root, 'data', f'batch{bn}.json')))
start_n = int(sys.argv[2]) if len(sys.argv) > 2 else 0
end_n = int(sys.argv[3]) if len(sys.argv) > 3 else 99999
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

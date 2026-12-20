"""Re-render specific narrators' pages (map + details) after a data fix.

Reuses src/render.py's own render_narrator/render_details so the output is
identical to a full render.py run, but only touches the requested pages —
useful when a full re-render would rewrite 4000+ pages (e.g. after fixing a
Latin fragment in a few alert notes).

Usage: python3 rerender_narrators.py 2086 2090 2091
"""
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
seen = set(); uniq = {}
for r in sorted(data, key=lambda x: x['n']):
    if r['n'] in seen: continue
    seen.add(r['n']); uniq[r['n']] = r
outdir = os.path.join(root, 'pages')
for arg in sys.argv[1:]:
    n = int(arg)
    r = uniq[n]
    p1 = R.render_narrator(r, outdir)
    p2 = R.render_details(r, outdir)
    print('re-rendered', n, r['name'], '->', p1, p2, flush=True)
print('DONE', flush=True)

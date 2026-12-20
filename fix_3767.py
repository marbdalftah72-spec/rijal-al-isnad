"""Re-render narrator 3767 (Sahl ibn Salih) — its details PNG was left 0 bytes
when the full src/render.py run was SIGTERM'd mid-write (2026-12-01 13:25).
Usage: python3 fix_3767.py"""
import os, sys, json
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R
root = os.path.expanduser('~/workspace/rijal_isnad')
data = json.load(open(os.path.join(root, 'data', 'batch231.json')))
r = [x for x in data if x['n'] == 3767][0]
R.render_narrator(r, os.path.join(root, 'pages'))
R.render_details(r, os.path.join(root, 'pages'))
print('re-rendered 3767', r['name'], flush=True)

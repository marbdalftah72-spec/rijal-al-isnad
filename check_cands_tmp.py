#!/usr/bin/env python3
"""One-off disk check for the 12 parallel-assembly candidate files + /tmp staged file."""
import json, os, shutil

base = os.path.expanduser('~/workspace/rijal_isnad/data/ahead_candidates')
slices = ['4928_4959','4960_4991','4992_5023','5024_5055','5056_5087','5088_5119',
          '5120_5151','5179_5210','5211_5242','5243_5274','5275_5306','5307_5338']
for s in slices:
    p = os.path.join(base, 'cand_' + s + '.json')
    if not os.path.exists(p):
        print(s, 'MISSING')
        continue
    try:
        d = json.load(open(p))
        recs = d.get('records', [])
        pend = d.get('pending_records', []) or d.get('pending_iw_verification', []) or d.get('pending_tk_verification', [])
        excl = d.get('excluded', []) or d.get('excluded_pending_iw', [])
        cov = d.get('covered', [])
        print(s, 'records', len(recs), 'pending', len(pend), 'excluded', len(excl), 'covered', len(cov),
              'bytes', os.path.getsize(p))
    except Exception as e:
        print(s, 'present but unparsed:', e)

tmp = '/tmp/final_5120_5151.json'
dest = os.path.join(base, 'staged_5120_5151.json')
if os.path.exists(tmp):
    shutil.copy(tmp, dest)
    print('staged file COPIED:', os.path.getsize(dest), 'bytes')
else:
    print('staged /tmp file MISSING (already gone?)', 'dest exists:', os.path.exists(dest))

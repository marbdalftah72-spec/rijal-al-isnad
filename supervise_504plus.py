#!/usr/bin/env python3
"""Finish 504 missing renders, merge 504, then chain 505..531.
Run as background process inside supervising agent run."""
import os, sys, json, subprocess, time
ROOT = os.path.expanduser('~/workspace/rijal_isnad')
def log(*a): print(time.strftime('%Y-%m-%d %H:%M:%S'), *a, flush=True)

def render_missing(N):
    data = json.load(open(os.path.join(ROOT, 'data', f'batch{N}.json')))
    nums = [r['n'] for r in data]
    missing = [n for n in nums if not all(
        os.path.exists(os.path.join(ROOT, 'pages', f'{n}{s}.png')) for s in ('', 'b'))]
    if missing:
        # split missing into 4 parallel chunks (ranges may re-render done
        # narrators between chunk ends - harmless overwrite)
        k = (len(missing) + 3) // 4
        chunks = [missing[i*k:(i+1)*k] for i in range(4) if missing[i*k:(i+1)*k]]
        ranges = [[c[0], c[-1]] for c in chunks]
        procs = []
        for i, (a, b) in enumerate(ranges):
            lf = open(os.path.join(ROOT, f'render{N}_{"abcd"[i]}.log'), 'a')
            p = subprocess.Popen([sys.executable, os.path.join(ROOT, 'render_new_range.py'),
                                  str(N), str(a), str(b)],
                                 cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT)
            procs.append(p)
            log(f'batch {N} render missing range {a}-{b} pid {p.pid}')
        for p in procs:
            rc = p.wait(); log(f'batch {N} render pid {p.pid} rc={rc}')
            assert rc == 0, f'render {N} failed'
    still = [n for n in nums for s in ('', 'b')
             if not os.path.exists(os.path.join(ROOT, 'pages', f'{n}{s}.png'))]
    assert not still, f'batch {N} missing pages {still}'
    log(f'batch {N} pages complete')

START = int(sys.argv[1]) if len(sys.argv) > 1 else 504
for N in range(START, 532):
    render_missing(N)
    log(f'batch {N} running merge driver')
    with open(os.path.join(ROOT, f'merge_{N}_driver.log'), 'w') as lf:
        rc = subprocess.run([sys.executable, os.path.join(ROOT, 'merge_driver_482plus.py'), str(N)],
                            cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT).returncode
    log(f'batch {N} driver rc={rc}')
    assert rc == 0, f'driver {N} failed - see merge_{N}_driver.log'
    log(f'batch {N} CLOSED by supervisor')
log('SUPERVISOR 504-531 COMPLETE')

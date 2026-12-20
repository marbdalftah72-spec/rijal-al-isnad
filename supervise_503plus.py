#!/usr/bin/env python3
"""Supervised chain 503..531: render only missing narrators (parallel ranges),
then merge_driver_482plus per batch. Stops on failure."""
import os, sys, json, subprocess, time
ROOT = os.path.expanduser('~/workspace/rijal_isnad')
def log(*a): print(time.strftime('%Y-%m-%d %H:%M:%S'), *a, flush=True)
for N in range(503, 532):
    data = json.load(open(os.path.join(ROOT, 'data', f'batch{N}.json')))
    nums = [r['n'] for r in data]
    missing = [n for n in nums if not (os.path.exists(os.path.join(ROOT,'pages',f'{n}.png'))
               and os.path.exists(os.path.join(ROOT,'pages',f'{n}b.png')))]
    if missing:
        # contiguous runs of missing, split into <=4 parallel jobs
        runs=[]; s=missing[0]; prev=missing[0]
        for n in missing[1:]:
            if n==prev+1: prev=n
            else: runs.append((s,prev)); s=prev=n
        runs.append((s,prev))
        # balance: if fewer runs than 4, split longest
        while len(runs)<4:
            runs.sort(key=lambda r:-(r[1]-r[0]))
            a,b=runs[0]
            if b-a<1: break
            m=(a+b)//2; runs=runs[1:]+[(a,m),(m+1,b)]
        procs=[]
        for i,(a,b) in enumerate(runs):
            lf=open(os.path.join(ROOT,f'render{N}_{"abcdefgh"[i]}.log'),'w')
            p=subprocess.Popen([sys.executable,os.path.join(ROOT,'render_new_range.py'),
                                str(N),str(a),str(b)],cwd=ROOT,stdout=lf,stderr=subprocess.STDOUT)
            procs.append(p); log(f'batch {N} render range {a}-{b} pid {p.pid}')
        for p in procs:
            rc=p.wait(); log(f'batch {N} render pid {p.pid} rc={rc}')
            assert rc==0, f'render {N} failed'
    else:
        log(f'batch {N} pages already rendered')
    missing=[n for n in nums for s in ('','b')
             if not os.path.exists(os.path.join(ROOT,'pages',f'{n}{s}.png'))]
    assert not missing, f'batch {N} missing pages {missing}'
    log(f'batch {N} running merge driver')
    with open(os.path.join(ROOT,f'merge_{N}_driver.log'),'w') as lf:
        rc=subprocess.run([sys.executable,os.path.join(ROOT,'merge_driver_482plus.py'),str(N)],
                          cwd=ROOT,stdout=lf,stderr=subprocess.STDOUT).returncode
    log(f'batch {N} driver rc={rc}')
    assert rc==0, f'driver {N} failed - see merge_{N}_driver.log'
    log(f'batch {N} CLOSED')
log('CHAIN 503-531 COMPLETE')

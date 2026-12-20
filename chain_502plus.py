#!/usr/bin/env python3
"""Chain: batches 496..531 render (4 parallel ranges) + merge driver.
Waits for already-running 497 renders first. Stops on any failure.
Progress in chain_496plus.log; per-batch driver logs merge_N_driver.log
and summaries /tmp/merge_summary_N.json. PROGRESS.md closure entries
are written by the supervising agent runs, not here."""
import os, sys, json, subprocess, time
ROOT = os.path.expanduser('~/workspace/rijal_isnad')
def log(*a): print(time.strftime('%Y-%m-%d %H:%M:%S'), *a, flush=True)
# wait for pre-existing 496 render processes
while True:
    r = subprocess.run(['pgrep', '-f', 'render_new_range.py 502'], capture_output=True, text=True)
    if r.returncode != 0:
        break
    log('waiting for existing 497 renders'); time.sleep(60)
for N in range(502, 532):
    data = json.load(open(os.path.join(ROOT, 'data', f'batch{N}.json')))
    nums = [r['n'] for r in data]
    pages_ok = all(os.path.exists(os.path.join(ROOT, 'pages', f'{n}{s}.png'))
                   for n in nums for s in ('', 'b'))
    if not pages_ok:
        # 4 parallel ranges
        k=(len(nums)+3)//4; q=[nums[i*k:(i+1)*k] for i in range(4)]
        procs = []
        for i, part in enumerate(q):
            if not part: continue
            lf = open(os.path.join(ROOT, f'render{N}_{"abcd"[i]}.log'), 'w')
            p = subprocess.Popen([sys.executable, os.path.join(ROOT, 'render_new_range.py'),
                                  str(N), str(min(part)), str(max(part))],
                                 cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT)
            procs.append(p)
            log(f'batch {N} render range {min(part)}-{max(part)} pid {p.pid}')
        # NOTE ranges above are contiguous quarters only if nums contiguous;
        # gaps (vacancies) render extra narrators harmlessly (same data file)
        for p in procs:
            rc = p.wait()
            log(f'batch {N} render pid {p.pid} rc={rc}')
            assert rc == 0, f'render {N} failed'
    else:
        log(f'batch {N} pages already rendered')
    # verify all pages
    missing = [n for n in nums for s in ('', 'b')
               if not os.path.exists(os.path.join(ROOT, 'pages', f'{n}{s}.png'))]
    assert not missing, f'batch {N} missing pages {missing}'
    log(f'batch {N} running merge driver')
    with open(os.path.join(ROOT, f'merge_{N}_driver.log'), 'w') as lf:
        rc = subprocess.run([sys.executable, os.path.join(ROOT, 'merge_driver_482plus.py'), str(N)],
                            cwd=ROOT, stdout=lf, stderr=subprocess.STDOUT).returncode
    log(f'batch {N} driver rc={rc}')
    assert rc == 0, f'driver {N} failed - see merge_{N}_driver.log'
    log(f'batch {N} CLOSED by chain')
log('CHAIN 502-531 COMPLETE')

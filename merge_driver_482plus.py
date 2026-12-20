#!/usr/bin/env python3
"""Merge driver for batches >=483: render, appendices, quota test before
EACH merge (dd urandom 6,442,450,944 no pipe, rc checked), pdfunite cum
then phone on home disk .tmp+rename, pdfinfo/md5/size verify, samples.
Deletes oldest complete pair inside base (never _7669, never base/target)
only when quota test fails. Usage: merge_driver_482plus.py <batchN>"""
import os, sys, json, re, subprocess, hashlib, time

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
GF = os.path.expanduser('~/workspace/goals/goal/files')
QUOTA = 6442450944
N = int(sys.argv[1])
assert N >= 483

data = json.load(open(os.path.join(ROOT, 'data', f'batch{N}.json')))
nums = [r['n'] for r in data]
assert 1 <= len(nums) <= 16 and nums == sorted(nums) and len(set(nums)) == len(nums), nums
app_pages = 2 * len(nums)
first, last = nums[0], nums[-1]
base_last = first - 1
print(f'batch {N}: narrators {first}-{last}, base _{base_last}', flush=True)

def md5_of(p):
    h = hashlib.md5()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()

def pages_of(p):
    info = subprocess.run(['pdfinfo', p], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

def run(cmd, **kw):
    print('+', ' '.join(cmd), flush=True)
    r = subprocess.run(cmd, **kw)
    print('rc=', r.returncode, flush=True)
    assert r.returncode == 0, cmd
    return r

base_cum = os.path.join(GF, f'rijal_isnad_cumulative_{base_last}.pdf')
base_phone = os.path.join(GF, f'rijal_isnad_phone_{base_last}.pdf')
tgt_cum = os.path.join(GF, f'rijal_isnad_cumulative_{last}.pdf')
tgt_phone = os.path.join(GF, f'rijal_isnad_phone_{last}.pdf')
for f in (base_cum, base_phone):
    assert os.path.exists(f), f'missing base {f}'
for f in (tgt_cum, tgt_phone, tgt_cum + '.tmp.pdf', tgt_phone + '.tmp.pdf'):
    assert not os.path.exists(f), f'target/tmp already exists: {f}'
base_pages = pages_of(base_cum)
assert pages_of(base_phone) == base_pages
total = base_pages + app_pages
print(f'base pages {base_pages}, target pages {total}', flush=True)

# 1) render (skip only if all 32 pages already present, e.g. rerun)
if all(os.path.exists(os.path.join(ROOT, 'pages', f'{n:03d}{suf}.png'))
       for n in nums for suf in ('', 'b')):
    print('pages already rendered, skipping render', flush=True)
else:
    run([sys.executable, os.path.join(ROOT, 'render_new_range.py'), str(N)], cwd=ROOT)
for n in nums:
    for suf in ('', 'b'):
        assert os.path.exists(os.path.join(ROOT, 'pages', f'{n:03d}{suf}.png'))

# 2) build_new32_N.py from 482 template, list asserted = composition
tpl = open(os.path.join(ROOT, 'build_new32_482.py')).read()
old_list = '[7782, 7783, 7784, 7785, 7786, 7787, 7788, 7789, 7790, 7791, 7792, 7793, 7794, 7795, 7796, 7797]'
assert old_list in tpl
# '482' first: narrator numbers can contain it (8482 in batch 526)
s = tpl.replace('482', str(N))
s = s.replace(old_list, repr(nums))
s = s.replace('7782-7797', f'{first}-{last}')
s = s.replace('_7797', f'_{last}')
assert '7797' not in s and '7782' not in s, 'stale numbers in build script'
s = s.replace('assert len(pages) == 32', f'assert len(pages) == {app_pages}')
assert f'new32_cum_{last}.pdf' in s and f'new32_phone_{last}.pdf' in s
build_path = os.path.join(ROOT, f'build_new32_{N}.py')
open(build_path, 'w').write(s)
apps = (f'/var/tmp/new32_cum_{last}.pdf', f'/var/tmp/new32_phone_{last}.pdf')
if all(os.path.exists(a) and pages_of(a) == app_pages for a in apps):
    print(f'appendices already built ({app_pages}pp), reusing', flush=True)
else:
    for app in apps:
        assert not os.path.exists(app), f'appendix already exists {app}'
    run([sys.executable, build_path], cwd=ROOT)

# 3) merge_N_pdfunite.py from 482 template; old = delivered base pair
base_md5 = {'cum': md5_of(base_cum), 'phone': md5_of(base_phone)}
print('base md5s', base_md5, flush=True)
tpl = open(os.path.join(ROOT, 'merge_482_pdfunite.py')).read()
s = tpl.replace('482', str(N))
s = s.replace('15414', str(total)).replace('15382', str(base_pages))
s = s.replace('_7781', '_@@BASE@@').replace('_7797', f'_{last}').replace('_@@BASE@@', f'_{base_last}')
s = s.replace('7782-7797', f'{first}-{last}')
# md5s/sizes inserted LAST so no later replacement can corrupt them
s = s.replace('71d98fc43a4075c0a87de8bffeb548e3', base_md5['cum'])
s = s.replace('314fdaa29e298861feb176425a27e767', base_md5['phone'])
s = s.replace('4796700394', str(os.path.getsize(base_cum)))
s = s.replace('2588955642', str(os.path.getsize(base_phone)))
assert base_md5['cum'] in s and base_md5['phone'] in s, 'base md5 not in merge script'
assert '7781' not in s and '7782' not in s, 'stale numbers in merge script'
s_nomd5 = s.replace(base_md5['cum'],'').replace(base_md5['phone'],'')
assert ('7797' not in s_nomd5) or base_last == 7797, 'stale 7797 in merge script'
assert f"rijal_isnad_cumulative_{base_last}.pdf" in s
assert f"rijal_isnad_phone_{base_last}.pdf" in s
assert f"'rijal_isnad_cumulative_{last}.pdf'" in s
assert f"'rijal_isnad_phone_{last}.pdf'" in s
assert f'new32_cum_{last}.pdf' in s and f'new32_phone_{last}.pdf' in s
merge_path = os.path.join(ROOT, f'merge_{N}_pdfunite.py')
open(merge_path, 'w').write(s)
print('scripts written:', build_path, merge_path, flush=True)

deleted = []
def quota_test(tag):
    # remove stale quota test files first (batch-402 lesson)
    for f in os.listdir(GF):
        if f.startswith('.quota_test'):
            os.remove(os.path.join(GF, f))
            print('removed stale quota file', f, flush=True)
    while True:
        tf = os.path.join(GF, f'.quota_test_{N}_{tag}')
        r = subprocess.run(['dd', 'if=/dev/urandom', f'of={tf}',
                            'bs=1048576', 'count=6144', 'status=none'])
        size = os.path.getsize(tf) if os.path.exists(tf) else 0
        # remove test file BEFORE printing: a failed test fills the quota,
        # so any log write before removal dies with Disk quota exceeded
        if os.path.exists(tf):
            os.remove(tf)
        print(f'quota test {tag}: rc={r.returncode} size={size}', flush=True)
        if r.returncode == 0 and size == QUOTA:
            return
        # delete oldest pair with content strictly inside base
        pairs = {}
        for f in os.listdir(GF):
            m = re.match(r'rijal_isnad_(cumulative|phone)_(\d+)\.pdf$', f)
            if m:
                pairs.setdefault(int(m.group(2)), []).append(f)
        cands = sorted(k for k in pairs if k < base_last and k != 7669)
        assert cands, 'quota failed and no deletable pair'
        victim = cands[0]
        for f in sorted(pairs[victim]):
            p = os.path.join(GF, f)
            sz = os.path.getsize(p)
            assert sz > 0, f'zero shell {f}'
            os.remove(p)
            deleted.append({'file': f, 'bytes': sz})
            print(f'DELETED oldest pair file {f} {sz} bytes', flush=True)

summary = {'batch': N, 'first': first, 'last': last, 'base_last': base_last,
           'base_pages': base_pages, 'total_pages': total, 'deleted': deleted}
for which, tgt in (('cum', tgt_cum), ('phone', tgt_phone)):
    app = f'/var/tmp/new32_{which}_{last}.pdf'
    assert os.path.exists(app), f'appendix vanished {app} - rebuild needed'
    quota_test(which)
    run([sys.executable, merge_path, which], cwd=ROOT)
    assert os.path.exists(tgt)
    pg = pages_of(tgt)
    assert pg == total, (which, pg, total)
    summary[which] = {'bytes': os.path.getsize(tgt), 'md5': md5_of(tgt), 'pages': pg}
    print(which, summary[which], flush=True)

# samples: first map, 8th narrator map, last details
sdir = f'/tmp/samples{N}'
os.makedirs(sdir, exist_ok=True)
mid = len(nums) // 2
for tag, pg in (('p', total - app_pages + 1), ('m', total - app_pages + 2 * mid + 1), ('l', total)):
    run(['pdftoppm', '-png', '-r', '80', '-f', str(pg), '-l', str(pg),
         tgt_cum, os.path.join(sdir, tag)])
summary['samples'] = {'dir': sdir,
                      'pages': [total - app_pages + 1, total - app_pages + 2 * mid + 1, total],
                      'narrators': [nums[0], nums[mid], last]}
summary['goal_files'] = sorted(f for f in os.listdir(GF) if f.endswith('.pdf'))
json.dump(summary, open(f'/tmp/merge_summary_{N}.json', 'w'), indent=1)
print('SUMMARY', json.dumps(summary), flush=True)
print(f'MERGE_DRIVER_{N} OK', flush=True)

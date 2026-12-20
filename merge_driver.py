#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sequential merge driver for one assembled+audited batch.
Usage: merge_driver.py <batch> <base_last> <base_pages>
Steps: assert batch list sequential (16) -> render pages -> build
appendices /var/tmp/new32_{cum,phone}_<last>.pdf (list asserted) ->
for cum then phone: quota test 6,442,450,944 random bytes (dd, no
pipe, rc checked) -> pdfunite base+appendix on HOME disk .tmp ->
pdfinfo pages assert -> md5 -> rename. Base pair never deleted.
Prints RESULT lines with sizes/md5/pages. Exit 3 if quota fails
(caller handles trash deletion, then rerun with --skip-render-build
via env SKIP_RB=1; merges already done are detected by existing
final file with correct pages and skipped)."""
import os, sys, json, subprocess, hashlib, re, shutil

batch = int(sys.argv[1]); base_last = int(sys.argv[2]); base_pages = int(sys.argv[3])
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
data = json.load(open(os.path.join(root, 'data', f'batch{batch}.json')))
nums = [r['n'] for r in data]
assert len(nums) == 16 and nums == list(range(nums[0], nums[0] + 16)), nums
last = nums[-1]
assert last == base_last + 16, (last, base_last)
total = base_pages + 32
print(f'batch {batch}: {nums[0]}-{last}, base _{base_last} {base_pages}pp -> {total}pp', flush=True)

def pages_of(p):
    info = subprocess.run(['pdfinfo', p], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

def md5_of(p):
    h = hashlib.md5()
    with open(p, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

if not os.environ.get('SKIP_RB'):
    sys.path.insert(0, os.path.join(root, 'src'))
    import render as R
    outdir = os.path.join(root, 'pages')
    for r in data:
        R.render_narrator(r, outdir)
        R.render_details(r, outdir)
        print('rendered', r['n'], flush=True)
    from PIL import Image
    plist = []
    for n in nums:
        for suf in ('', 'b'):
            p = os.path.join(outdir, f'{n:03d}{suf}.png')
            assert os.path.exists(p), p
            plist.append(p)
    assert len(plist) == 32
    for which, phone in [('cum', False), ('phone', True)]:
        out = f'/var/tmp/new32_{which}_{last}.pdf'
        ims = []
        for p in plist:
            im = Image.open(p).convert('RGB')
            if phone:
                im.thumbnail((900, 1273))
            ims.append(im)
        if phone:
            ims[0].save(out, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
        else:
            ims[0].save(out, save_all=True, append_images=ims[1:], resolution=150.0)
        for im in ims:
            im.close()
        assert pages_of(out) == 32, out
        print('appendix', out, os.path.getsize(out), 'bytes 32pp', flush=True)

for which, kind in [('cum', 'cumulative'), ('phone', 'phone')]:
    final = os.path.join(gf, f'rijal_isnad_{kind}_{last}.pdf')
    if os.path.exists(final) and pages_of(final) == total:
        print(f'RESULT {which} {final} {total} {os.path.getsize(final)} {md5_of(final)} ALREADY', flush=True)
        continue
    old = os.path.join(gf, f'rijal_isnad_{kind}_{base_last}.pdf')
    app = f'/var/tmp/new32_{which}_{last}.pdf'
    assert os.path.exists(old) and os.path.exists(app), (old, app)
    assert pages_of(app) == 32
    base_md5 = md5_of(old)
    print(f'{which} base _{base_last} md5 {base_md5} {os.path.getsize(old)} bytes', flush=True)
    # quota test: random, no pipe, rc checked directly
    qt = os.path.join(root, 'quota_test.bin')
    r = subprocess.run(['dd', 'if=/dev/urandom', f'of={qt}', 'bs=1048576',
                        'count=6144', 'status=none'])
    print('quota dd rc', r.returncode, flush=True)
    if os.path.exists(qt):
        sz = os.path.getsize(qt); os.remove(qt)
    else:
        sz = 0
    if r.returncode != 0 or sz != 6442450944:
        print(f'QUOTA_FAIL {which} rc={r.returncode} size={sz}', flush=True)
        sys.exit(3)
    tmp_out = final + '.tmp.pdf'
    if os.path.exists(tmp_out):
        os.remove(tmp_out)
    r = subprocess.run(['pdfunite', old, app, tmp_out], capture_output=True, text=True)
    print('pdfunite rc', r.returncode, r.stderr[-500:], flush=True)
    assert r.returncode == 0
    got = pages_of(tmp_out)
    assert got == total, (got, total)
    m = md5_of(tmp_out)
    shutil.move(tmp_out, final)
    print(f'RESULT {which} {final} {total} {os.path.getsize(final)} {m}', flush=True)
print('DRIVER_OK', batch, flush=True)

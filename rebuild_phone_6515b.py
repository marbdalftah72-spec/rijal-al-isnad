#!/usr/bin/env python3
"""Continue the phone _6515 rebuild from the verified _6435 intermediate.

WHY md5 is NOT asserted here: PIL embeds a build timestamp
(/CreationDate + /ModDate) in every appendix it writes, so two builds of the
same appendix from the same PNGs differ in md5 (proven: rebuild #1
ae89419d..., rebuild #2 289d391d... seconds apart). The _6435 intermediate
was therefore verified by CONTENT instead: 12,694 pages, size EXACTLY
2,144,054,891 bytes (the recorded original size), and its pages 12659/12690
pixel-compared against the cum _6515 (mean abs diff 6.5/4.9, vs 19.8 for two
different narrators) plus a visual read of p.12659 (6418, numbering correct).
The remaining appendices (398..402) are the ORIGINALS, so each intermediate
is verified by exact page count AND exact byte size against the PROGRESS
record. A size mismatch aborts the chain; intermediates are kept.
Final: ~/workspace/goals/goal/files/rijal_isnad_phone_6515.pdf (12854 pp).
"""
import os, subprocess, shutil, hashlib, re

GF = os.path.expanduser('~/workspace/goals/goal/files')
STEPS = [
    # (last_number, appendix, expected_pages, expected_size or None)
    (6451, '/var/tmp/new32_phone_6451.pdf', 12726, 2149467919),
    (6467, '/var/tmp/new32_phone_6467.pdf', 12758, 2154907433),
    (6483, '/var/tmp/new32_phone_6483.pdf', 12790, 2160447999),
    (6499, '/var/tmp/new32_phone_6499.pdf', 12822, 2165815069),
    (6515, '/var/tmp/new32_phone_6515.pdf', 12854, None),
]

def md5_of(path):
    h = hashlib.md5()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def pages_of(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

# promote the verified _6435 tmp file to the chain base
tmp6435 = os.path.join(GF, 'rijal_isnad_phone_6435_rebuild.tmp.pdf')
assert os.path.exists(tmp6435), 'missing _6435 tmp'
assert pages_of(tmp6435) == 12694, 'tmp _6435 pages wrong'
assert os.path.getsize(tmp6435) == 2144054891, 'tmp _6435 size wrong'
base = os.path.join(GF, 'rijal_isnad_phone_6435_rebuild.pdf')
shutil.move(tmp6435, base)
print('base _6435 promoted:', base, os.path.getsize(base), 'bytes', flush=True)

for last, app, exp_pages, exp_size in STEPS:
    assert os.path.exists(app), f'missing appendix {app}'
    tmp_out = os.path.join(GF, f'rijal_isnad_phone_{last}_rebuild.tmp.pdf')
    r = subprocess.run(['pdfunite', base, app, tmp_out], capture_output=True, text=True)
    print(f'step _{last}: pdfunite rc {r.returncode}', r.stdout, r.stderr, flush=True)
    assert r.returncode == 0, f'pdfunite failed at _{last}'
    got_pages = pages_of(tmp_out)
    got_size = os.path.getsize(tmp_out)
    print(f'step _{last}: pages {got_pages} (expected {exp_pages}), size {got_size} (expected {exp_size})', flush=True)
    assert got_pages == exp_pages, f'page mismatch at _{last}'
    if exp_size is not None:
        assert got_size == exp_size, f'SIZE MISMATCH at _{last} - ABORT, intermediates kept'
    if last == 6515:
        dest = os.path.join(GF, 'rijal_isnad_phone_6515.pdf')
    else:
        dest = os.path.join(GF, f'rijal_isnad_phone_{last}_rebuild.pdf')
    shutil.move(tmp_out, dest)
    print(f'step _{last}: MOVED to {dest}', flush=True)
    if base != dest:
        os.remove(base)
        print(f'step _{last}: deleted previous base {base}', flush=True)
    base = dest

print('REBUILD DONE: phone _6515 at', base, os.path.getsize(base), 'bytes md5', md5_of(base), 'pages', pages_of(base), flush=True)

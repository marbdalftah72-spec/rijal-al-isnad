#!/usr/bin/env python3
"""Rebuild phone _6515 via the appendix chain (recovery).

WHY: the _6499 phone base for merge_402 was permanently deleted before the
phone merge ran (my error: the "oldest pair" rule was applied to the base
pair itself). The phone _6515 is rebuilt from the surviving chain instead:
  trash _6419 phone (md5-verified, byte-identical to the delivered pair)
  + per-batch phone appendices 397..402 from /var/tmp (397 rebuilt from
    pages/ PNGs with build_new32_397.py; 398..402 are the originals).
Each intermediate is verified against the md5 recorded in PROGRESS.md for
that pair (measured by me at delivery time), so a byte-exact rebuild is
PROVEN step by step, not assumed. Abort on any mismatch; keep everything.
Intermediates are deleted only after the NEXT step verifies.
Final: ~/workspace/goals/goal/files/rijal_isnad_phone_6515.pdf (12854 pp).
"""
import os, sys, subprocess, shutil, hashlib, re

GF = os.path.expanduser('~/workspace/goals/goal/files')
STEPS = [
    # (last_number, appendix, expected_pages, expected_md5 or None)
    (6435, '/var/tmp/new32_phone_6435.pdf', 12694, '1c3c326b606b21b0f066df501b310356'),
    (6451, '/var/tmp/new32_phone_6451.pdf', 12726, 'e595903ba647ab08d16499fb9ac49008'),
    (6467, '/var/tmp/new32_phone_6467.pdf', 12758, '80a78aa9406ffee858fa0122669495d2'),
    (6483, '/var/tmp/new32_phone_6483.pdf', 12790, '7a8984a516542a04e5b9cdff57c9890d'),
    (6499, '/var/tmp/new32_phone_6499.pdf', 12822, '0f0c50fd9f23e560c625d76bd8f9b868'),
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

base = os.path.join(GF, 'rijal_isnad_phone_6419_rebuild.pdf')
assert os.path.exists(base), f'missing base {base}'
got = md5_of(base)
print('base _6419 md5:', got, flush=True)
assert got == '9a6fff3775e38ecef0db15c5998a42d5', 'BASE IS NOT THE _6419 PHONE - ABORT'

for last, app, exp_pages, exp_md5 in STEPS:
    assert os.path.exists(app), f'missing appendix {app}'
    tmp_out = os.path.join(GF, f'rijal_isnad_phone_{last}_rebuild.tmp.pdf')
    r = subprocess.run(['pdfunite', base, app, tmp_out], capture_output=True, text=True)
    print(f'step _{last}: pdfunite rc {r.returncode}', r.stdout, r.stderr, flush=True)
    assert r.returncode == 0, f'pdfunite failed at _{last}'
    got_pages = pages_of(tmp_out)
    print(f'step _{last}: pages {got_pages} (expected {exp_pages})', flush=True)
    assert got_pages == exp_pages, f'page mismatch at _{last}'
    got_md5 = md5_of(tmp_out)
    print(f'step _{last}: md5 {got_md5} (expected {exp_md5})', flush=True)
    if exp_md5 is not None:
        assert got_md5 == exp_md5, f'MD5 MISMATCH at _{last} - ABORT, intermediates kept'
    if last == 6515:
        dest = os.path.join(GF, 'rijal_isnad_phone_6515.pdf')
    else:
        dest = os.path.join(GF, f'rijal_isnad_phone_{last}_rebuild.pdf')
    shutil.move(tmp_out, dest)
    print(f'step _{last}: MOVED to {dest} ({os.path.getsize(dest)} bytes)', flush=True)
    # delete the previous base now that the next step verified
    if base != dest:
        os.remove(base)
        print(f'step _{last}: deleted previous base {base}', flush=True)
    base = dest

print('REBUILD DONE: phone _6515 at', base, os.path.getsize(base), 'bytes md5', md5_of(base), flush=True)

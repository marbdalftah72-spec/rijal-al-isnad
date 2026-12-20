#!/usr/bin/env python3
"""Batch 207 merge (quota-safe): pdfunite old _3376 + new32 appendix -> _3392.
Output written directly to goal files (quota disk); /var/tmp tmpfs cannot
hold a 2.1 GB PDF. Verifies page counts with pypdf and prints md5.
Usage: python3 merge_207_pdfunite.py
"""
import os, subprocess, hashlib
from pypdf import PdfReader

gf = os.path.expanduser('~/workspace/goals/goal/files')
def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

for which, old, app, final in [
    ('cum', 'rijal_isnad_cumulative_3376.pdf', '/var/tmp/new32_cum_3392.pdf', 'rijal_isnad_cumulative_3392.pdf'),
    ('phone', 'rijal_isnad_phone_3376.pdf', '/var/tmp/new32_phone_3392.pdf', 'rijal_isnad_phone_3392.pdf'),
]:
    oldp = os.path.join(gf, old)
    outp = os.path.join(gf, final)
    assert os.path.exists(oldp), oldp
    assert len(PdfReader(oldp).pages) == 6592, which
    assert len(PdfReader(app).pages) == 32, which
    r = subprocess.run(['pdfunite', oldp, app, outp], capture_output=True, text=True)
    print(which, 'pdfunite rc:', r.returncode, r.stdout, r.stderr, flush=True)
    assert r.returncode == 0
    got = len(PdfReader(outp).pages)
    print(which, 'merged pages:', got, flush=True)
    assert got == 6624, (which, got)
    print(which, 'size:', os.path.getsize(outp), 'md5:', md5(outp), flush=True)
print('DONE merge_207')

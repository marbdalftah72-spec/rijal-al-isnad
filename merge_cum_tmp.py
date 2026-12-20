"""Merge already-built cumulative chunk part-files into the final PDF via /var/tmp.
Quota workaround (2026-11-24): home quota leaves ~2.18 GB headroom without the
chunks, but chunks (1.1 GB) + final (1.17 GB) = 2.27 GB peak on home, so a
direct merge dies at ~1.08 GB with Errno 122. Merging to /var/tmp (2.0 GB tmpfs,
fits one PDF at a time), verifying, deleting the home chunks, then moving the
final into pdf/ keeps the home peak at chunks-only, then final-only.
Usage: python3 merge_cum_tmp.py
"""
import os, sys, json, glob, shutil
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
data = []
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f):
        continue
    _d = json.load(open(f))
    if isinstance(_d, list):
        data.extend(_d)
n = len({r['n'] for r in data})
total = 4 + 2 * n
src_pdf = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf')
tmp_pdf = '/var/tmp/rijal_isnad_cumulative.pdf'
CH = 40
nchunks = (total + CH - 1) // CH
parts = []
for i in range(nchunks):
    part = src_pdf + f'.part{i}.pdf'
    assert os.path.exists(part), f'missing chunk {i}: {part}'
    expected = min(CH, total - i * CH)
    got = len(PdfReader(part).pages)
    assert got == expected, f'chunk {i}: {got} != {expected}'
    parts.append(part)
print('all', nchunks, 'chunks verified, total pages', total, flush=True)
w = PdfWriter()
for part in parts:
    r = PdfReader(part)
    for pg in r.pages:
        w.add_page(pg)
with open(tmp_pdf, 'wb') as fh:
    w.write(fh)
got = len(PdfReader(tmp_pdf).pages)
print('merged pages:', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
for part in parts:
    os.remove(part)
print('DONE cum via tmp, parts cleaned', flush=True)

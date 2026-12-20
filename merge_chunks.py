"""Merge already-built chunk part-files into the final PDF and verify the page count.
Usage: merge_chunks.py cum|phone
Verifies every part exists and has the expected page count before merging;
deletes parts only after the merged PDF verifies at the full page count.
"""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
from pypdf import PdfReader, PdfWriter

which = sys.argv[1]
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
out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf' if which == 'cum' else 'rijal_isnad_phone.pdf')
CH = 40
nchunks = (total + CH - 1) // CH
parts = []
for i in range(nchunks):
    part = out_pdf + f'.part{i}.pdf'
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
with open(out_pdf, 'wb') as fh:
    w.write(fh)
got = len(PdfReader(out_pdf).pages)
print('merged pages:', got, flush=True)
assert got == total, f'page mismatch {got} != {total}'
for part in parts:
    os.remove(part)
print('DONE', which, 'parts cleaned', flush=True)

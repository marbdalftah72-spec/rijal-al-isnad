#!/usr/bin/env python3
"""Split the delivered _2703 PDFs into 40-page chunk part-files (0-134)
so only the last two chunks need rebuilding from pages/ for batch 170.
Chunks 0-134 are byte-identical pages (same PNGs, same order, same
grouping) to what a fresh full chunk build would produce.
Usage: python3 split_prev_chunks170.py cum|phone
"""
import sys, os
from pypdf import PdfReader, PdfWriter

which = sys.argv[1]
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
if which == 'cum':
    src = os.path.join(gf, 'rijal_isnad_cumulative_2703.pdf')
    out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_cumulative.pdf')
else:
    src = os.path.join(gf, 'rijal_isnad_phone_2703.pdf')
    out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
r = PdfReader(src)
total = len(r.pages)
print(f'{which}: source pages {total}', flush=True)
assert total == 5410, total
CH = 40
nchunks = 135  # pages 0..5400 -> chunks 0..134
for i in range(nchunks):
    w = PdfWriter()
    for pg in r.pages[i * CH:(i + 1) * CH]:
        w.add_page(pg)
    part = out_pdf + f'.part{i}.pdf'
    with open(part, 'wb') as fh:
        w.write(fh)
    if i % 25 == 0 or i == nchunks - 1:
        print(f'{which}: chunk {i} written', flush=True)
print(f'DONE {which} split: {nchunks} chunks (0-134)', flush=True)

#!/usr/bin/env python3
"""Split a _3553 PDF into 40-page parts only (low-memory; no PIL phase).
Generalized from split_3409.py. Run this, then rebuild_part_3553.py
<cum|phone> <part_no>, then merge_3553_fix_pdfunite.py <cum|phone>.
Usage: python3 split_3553.py cum|phone
"""
import os, sys
from pypdf import PdfReader, PdfWriter

which = sys.argv[1]
assert which in ('cum', 'phone'), which
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL = 6946
NCH = (TOTAL + CH - 1) // CH
src_name = 'rijal_isnad_cumulative_3553.pdf' if which == 'cum' else 'rijal_isnad_phone_3553.pdf'
base = 'rijal_isnad_cumulative.pdf' if which == 'cum' else 'rijal_isnad_phone.pdf'
src = os.path.join(gf, src_name)
out_pdf = os.path.join(root, 'pdf', base)
r = PdfReader(src)
total = len(r.pages)
print(f'{which}: source pages {total}', flush=True)
assert total == TOTAL, total
for i in range(NCH):
    w = PdfWriter()
    for pg in r.pages[i * CH:(i + 1) * CH]:
        w.add_page(pg)
    part = out_pdf + f'.part{i}.pdf'
    with open(part, 'wb') as fh:
        w.write(fh)
print(f'{which}: split DONE ({NCH} parts)', flush=True)

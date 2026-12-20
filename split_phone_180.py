#!/usr/bin/env python3
"""Batch 180 resume (step 2 of 3): split ONLY the delivered _2863 phone PDF
into 40-page parts (0-143) in a fresh process. Step 1 (cum split, 144 parts)
already succeeded; the combined script was OOM-killed because the cum
PdfReader stayed alive during the phone split.
Usage: venv python split_phone_180.py
"""
import os
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL_OLD = 5730
NCH_OLD = (TOTAL_OLD + CH - 1) // CH  # 144 parts, 0..143 (part 143 has 10 pages)

src = os.path.join(gf, 'rijal_isnad_phone_2863.pdf')
out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
r = PdfReader(src)
total = len(r.pages)
print('phone: source pages', total, flush=True)
assert total == TOTAL_OLD, total
for i in range(NCH_OLD):
    w = PdfWriter()
    for pg in r.pages[i * CH:(i + 1) * CH]:
        w.add_page(pg)
    part = out_pdf + f'.part{i}.pdf'
    with open(part, 'wb') as fh:
        w.write(fh)
    del w
print('phone: split DONE (144 parts)', flush=True)

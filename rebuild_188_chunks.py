#!/usr/bin/env python3
"""Batch 188 build: split delivered _3070 PDFs into 40-page parts (0-149)
and rebuild ONLY parts 149 (pages 5961-6000: old 5961-5986 + new 5987-6000)
and 150 (pages 6001-6018: all new), from pages/, for both cum and phone.
New total 6018 pages (3086 last number; no new vacancies; 16 new narrators).
Then run merge_188_pdfunite.py cum|phone to re-merge, verify 6018 pages
with pdfinfo and move the _3086 finals into the goal files.
Usage: ~/workspace/sahaba_300/venv/bin/python rebuild_188_chunks.py
"""
import os, json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL_OLD = 5986
TOTAL_NEW = 6018
NCH_OLD = (TOTAL_OLD + CH - 1) // CH  # 150 parts, 0..149 (part 149 has 26 pages)

# 1) split current _3070 into parts
for which, src_name, base in [
    ('cum', 'rijal_isnad_cumulative_3070.pdf', 'rijal_isnad_cumulative.pdf'),
    ('phone', 'rijal_isnad_phone_3070.pdf', 'rijal_isnad_phone.pdf'),
]:
    src = os.path.join(gf, src_name)
    out_pdf = os.path.join(root, 'pdf', base)
    r = PdfReader(src)
    total = len(r.pages)
    print(f'{which}: source pages {total}', flush=True)
    assert total == TOTAL_OLD, total
    for i in range(NCH_OLD):
        w = PdfWriter()
        for pg in r.pages[i * CH:(i + 1) * CH]:
            w.add_page(pg)
        part = out_pdf + f'.part{i}.pdf'
        with open(part, 'wb') as fh:
            w.write(fh)
    print(f'{which}: split DONE ({NCH_OLD} parts)', flush=True)

# 2) rebuild parts 149 and 150 from pages/
data = []
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f):
        continue
    _d = json.load(open(f))
    if isinstance(_d, list):
        data.extend(_d)
seen = set(); uniq = []
for r in sorted(data, key=lambda x: x['n']):
    if r['n'] in seen: continue
    seen.add(r['n']); uniq.append(r)
outdir = os.path.join(root, 'pages')
fronts = [os.path.join(outdir, n) for n in ['000_cover.png', '000_guide.png', '000_tabaqat.png', '000_chains.png']]
pages = []
missing = []
for r in uniq:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{r['n']:03d}{suf}.png")
        if not os.path.exists(p): missing.append(p)
        pages.append(p)
print('narrators:', len(uniq), 'missing:', missing, flush=True)
assert not missing, 'missing pages, aborting'
allp = fronts + pages
print('total pages:', len(allp), flush=True)
assert len(allp) == TOTAL_NEW, len(allp)

for part_idx, expected in [(149, 40), (150, 18)]:
    s = part_idx * CH
    chunk_pages = allp[s:s + CH]
    assert len(chunk_pages) == expected, (part_idx, len(chunk_pages))
    print(f'chunk {part_idx} pages:', chunk_pages[0], '...', chunk_pages[-1], flush=True)
    for which, base, phone in [
        ('cum', 'rijal_isnad_cumulative.pdf', False),
        ('phone', 'rijal_isnad_phone.pdf', True),
    ]:
        ims = []
        for p in chunk_pages:
            im = Image.open(p).convert('RGB')
            if phone:
                im.thumbnail((900, 1273))
            ims.append(im)
        part = os.path.join(root, 'pdf', base) + f'.part{part_idx}.pdf'
        if phone:
            ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
        else:
            ims[0].save(part, save_all=True, append_images=ims[1:], resolution=150.0)
        for im in ims:
            im.close()
        got = len(PdfReader(part).pages)
        assert got == expected, (part_idx, which, got)
        print(f'{which}: chunk {part_idx} rebuilt ({got} pages)', flush=True)
print('DONE rebuild — now run merge_188_pdfunite.py cum|phone', flush=True)

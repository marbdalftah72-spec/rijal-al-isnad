#!/usr/bin/env python3
"""Batch 202 chunk build: split delivered _3296 cum+phone into 40-page
chunks (0-159 full = 6400 pp, chunk 160 = 32 pp), then REBUILD chunk 160
(40 pp: old pages 6401-6432 = narrators 3281-3296, plus new pages
6433-6440 = narrators 3297-3300) and BUILD new chunk 161 (24 pp:
pages 6441-6464 = narrators 3301-3312) from pages/ for both cum and
phone. Every chunk is re-read and its page count verified immediately
after writing (batch-199 lesson: a chunk cut off mid-write must be
caught here, not at merge time).
Usage: python3 rebuild_202_chunks.py
"""
import os, json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL_OLD = 6432
TOTAL_NEW = 6464

def split(which, src_name, base_name):
    src = os.path.join(gf, src_name)
    out_pdf = os.path.join(root, 'pdf', base_name)
    r = PdfReader(src)
    total = len(r.pages)
    print(f'{which}: source pages {total}', flush=True)
    assert total == TOTAL_OLD, total
    nchunks = (total + CH - 1) // CH
    for i in range(nchunks):
        w = PdfWriter()
        for pg in r.pages[i * CH:(i + 1) * CH]:
            w.add_page(pg)
        part = out_pdf + f'.part{i}.pdf'
        with open(part, 'wb') as fh:
            w.write(fh)
        got = len(PdfReader(part).pages)
        expected = min(CH, total - i * CH)
        assert got == expected, f'{which} chunk {i}: {got} != {expected}'
        if i % 40 == 0 or i == nchunks - 1:
            print(f'{which}: chunk {i} written+verified ({got} pp)', flush=True)
    print(f'{which}: split DONE ({nchunks} chunks)', flush=True)

split('cum', 'rijal_isnad_cumulative_3296.pdf', 'rijal_isnad_cumulative.pdf')
split('phone', 'rijal_isnad_phone_3296.pdf', 'rijal_isnad_phone.pdf')

# Build chunk pages from pages/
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

for part_idx, expected in [(160, 40), (161, 24)]:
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
        print(f'{which}: chunk {part_idx} built ({got} pages)', flush=True)
print('DONE rebuild_202_chunks — now run merge_202_pdfunite.py cum|phone', flush=True)

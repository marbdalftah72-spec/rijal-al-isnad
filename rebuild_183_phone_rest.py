#!/usr/bin/env python3
"""Batch 183 phone completion: the previous run split phone _2986 into
40-page parts 0..82 (3320 pages) and stopped; finish chunks 83..146.
- chunks 83..144: split from delivered phone _2986 (pages 3321..5800, unchanged)
- chunk 145 (pages 5801..5840: old 5801..5826 + new 5827..5840) rebuilt from pages/
- chunk 146 (pages 5841..5858: all new, 18 pages) rebuilt from pages/
Then run merge_183_pdfunite.py phone to re-merge, verify 5858 pages
and move the _3004 phone final into the goal files.
"""
import os, json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL_OLD = 5826
TOTAL_NEW = 5858

# 1) split phone _2986 chunks 83..144 (skip 0..82 already on disk)
src = os.path.join(gf, 'rijal_isnad_phone_2986.pdf')
r = PdfReader(src)
assert len(r.pages) == TOTAL_OLD, len(r.pages)
base = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
for i in range(83, 145):
    part = base + f'.part{i}.pdf'
    if os.path.exists(part):
        assert len(PdfReader(part).pages) == CH, (i, 'exists but wrong pages')
        print(f'chunk {i} already present', flush=True)
        continue
    w = PdfWriter()
    for pg in r.pages[i * CH:(i + 1) * CH]:
        w.add_page(pg)
    with open(part, 'wb') as fh:
        w.write(fh)
    print(f'chunk {i} split DONE', flush=True)

# 2) rebuild chunks 145 and 146 from pages/
data = []
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f):
        continue
    _d = json.load(open(f))
    if isinstance(_d, list):
        data.extend(_d)
seen = set(); uniq = []
for rec in sorted(data, key=lambda x: x['n']):
    if rec['n'] in seen: continue
    seen.add(rec['n']); uniq.append(rec)
outdir = os.path.join(root, 'pages')
fronts = [os.path.join(outdir, n) for n in ['000_cover.png', '000_guide.png', '000_tabaqat.png', '000_chains.png']]
pages = []
missing = []
for rec in uniq:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{rec['n']:03d}{suf}.png")
        if not os.path.exists(p): missing.append(p)
        pages.append(p)
print('narrators:', len(uniq), 'missing:', missing, flush=True)
assert not missing, 'missing pages, aborting'
allp = fronts + pages
print('total pages:', len(allp), flush=True)
assert len(allp) == TOTAL_NEW, len(allp)

for part_idx, expected in [(145, 40), (146, 18)]:
    s = part_idx * CH
    chunk_pages = allp[s:s + CH]
    assert len(chunk_pages) == expected, (part_idx, len(chunk_pages))
    print(f'chunk {part_idx} pages:', chunk_pages[0], '...', chunk_pages[-1], flush=True)
    ims = []
    for p in chunk_pages:
        im = Image.open(p).convert('RGB')
        im.thumbnail((900, 1273))
        ims.append(im)
    part = base + f'.part{part_idx}.pdf'
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
    for im in ims:
        im.close()
    got = len(PdfReader(part).pages)
    assert got == expected, (part_idx, got)
    print(f'phone: chunk {part_idx} rebuilt ({got} pages)', flush=True)

# 3) verify all 147 chunks
for i in range(147):
    part = base + f'.part{i}.pdf'
    assert os.path.exists(part), f'missing chunk {i}'
    expected = min(CH, TOTAL_NEW - i * CH)
    got = len(PdfReader(part).pages)
    assert got == expected, f'chunk {i}: {got} != {expected}'
print('ALL 147 phone chunks verified, total pages', TOTAL_NEW, flush=True)
print('DONE — now run merge_183_pdfunite.py phone', flush=True)

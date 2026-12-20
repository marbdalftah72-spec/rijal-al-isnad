#!/usr/bin/env python3
"""Fix rebuild for batch 184 (coordinator correction at review):
3005's mukhtalaf talmid Abd Allah ibn Salama al-Muradi was dropped by
trim, violating the hard trim rule (no mukhtalaf/mursal relation is ever
dropped by trim). The data fix restored him (batch184.json) and dropped
Abd al-Aziz ibn Umar ibn Abd al-Aziz (thabit) instead. This script splits
the delivered _3022 PDFs into 40-page parts (0-147) and rebuilds ONLY
part 146 (pages 5841-5880, containing 3005's pages 5859-5860) from
pages/, for both cum and phone. Then run merge_184_pdfunite.py cum|phone
to re-merge, verify 5890 pages and move the fixed _3022 into the goal files.
Usage: python3 rebuild_184_fix.py
"""
import os, json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL = 5890
NCH = (TOTAL + CH - 1) // CH  # 148 parts, 0..147

# 1) split current _3022 into parts
for which, src_name, base in [
    ('cum', 'rijal_isnad_cumulative_3022.pdf', 'rijal_isnad_cumulative.pdf'),
    ('phone', 'rijal_isnad_phone_3022.pdf', 'rijal_isnad_phone.pdf'),
]:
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

# 2) rebuild only part 146 from pages/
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
for r in uniq:
    for suf in ('', 'b'):
        pages.append(os.path.join(outdir, f"{r['n']:03d}{suf}.png"))
allp = fronts + pages
print('narrators:', len(uniq), 'total pages:', len(allp), flush=True)
assert len(allp) == TOTAL, len(allp)
s = 146 * CH
chunk_pages = allp[s:s + CH]
assert len(chunk_pages) == 40, len(chunk_pages)
assert any('3005' in p for p in chunk_pages), '3005 pages not in chunk 146'
print('chunk 146 pages:', chunk_pages[0], '...', chunk_pages[-1], flush=True)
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
    part = os.path.join(root, 'pdf', base) + '.part146.pdf'
    if phone:
        ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
    else:
        ims[0].save(part, save_all=True, append_images=ims[1:], resolution=150.0)
    for im in ims:
        im.close()
    got = len(PdfReader(part).pages)
    assert got == 40, got
    print(f'{which}: chunk 146 rebuilt ({got} pages)', flush=True)
print('DONE fix rebuild — now run merge_184_pdfunite.py cum|phone', flush=True)

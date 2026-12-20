#!/usr/bin/env python3
"""Resume of rebuild_199_chunks.py after the service restart killed it
mid-split: cum split is complete (159 parts), phone split stopped at
part 100. This script finishes the phone split (parts 101-158), then
rebuilds parts 158 (40 pp) and 159 (8 pp) from pages/ for both cum
and phone — identical to the original script's step 2.
"""
import os, json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL_OLD = 6336
TOTAL_NEW = 6368

# 1) finish phone split (parts 101-158)
src = os.path.join(gf, 'rijal_isnad_phone_3248.pdf')
out_pdf = os.path.join(root, 'pdf', 'rijal_isnad_phone.pdf')
r = PdfReader(src)
total = len(r.pages)
print('phone source pages', total, flush=True)
assert total == TOTAL_OLD, total
for i in range(101, 159):
    w = PdfWriter()
    for pg in r.pages[i * CH:(i + 1) * CH]:
        w.add_page(pg)
    part = out_pdf + f'.part{i}.pdf'
    with open(part, 'wb') as fh:
        w.write(fh)
    if i % 10 == 0 or i >= 157:
        print('phone part', i, 'written', flush=True)
print('phone split DONE (parts 0-158)', flush=True)

# 2) rebuild parts 158 and 159 from pages/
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

for part_idx, expected in [(158, 40), (159, 8)]:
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
print('DONE resume rebuild — now run merge_199_pdfunite.py cum|phone', flush=True)

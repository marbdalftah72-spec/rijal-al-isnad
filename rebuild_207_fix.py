#!/usr/bin/env python3
"""Fix rebuild for batch 207 (coordinator correction at review):
validate_batch.py failed (14 errors: ':' '(' ')' in visible hadith/alert
fields) and 3382's trim alert contained Latin '_full', which renders as
5 tofu boxes on his details page (6604). Data fixed in batch207.json +
part B/D + full archive; the 6 affected narrators re-rendered.
This script splits the delivered _3392 PDF (one base at a time: cum|phone)
into 40-page parts (0-165) and rebuilds ONLY part 165 (pages 6601-6624,
24 pages: narrators 3381-3392, holding ALL affected pages) from pages/.
Then run merge_207_pdfunite.py <which> to re-merge, verify 6624 pages
and move the fixed _3392 into the goal files.
Sequential by design (quota): run cum fully (split+rebuild+merge+clean)
before phone. Usage: python3 rebuild_207_fix.py cum|phone
"""
import os, sys, json, glob
from PIL import Image
from pypdf import PdfReader, PdfWriter

which = sys.argv[1]
assert which in ('cum', 'phone'), which
root = os.path.expanduser('~/workspace/rijal_isnad')
gf = os.path.expanduser('~/workspace/goals/goal/files')
CH = 40
TOTAL = 6624
NCH = (TOTAL + CH - 1) // CH  # 166 parts, 0..165; part 165 has 24 pages
PART = 165

if which == 'cum':
    src_name, base = 'rijal_isnad_cumulative_3392.pdf', 'rijal_isnad_cumulative.pdf'
    phone = False
else:
    src_name, base = 'rijal_isnad_phone_3392.pdf', 'rijal_isnad_phone.pdf'
    phone = True

# 1) split current _3392 (this base only) into parts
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

# 2) rebuild only part 165 from pages/
data = []
for f in sorted(glob.glob(os.path.join(root, 'data', 'batch*.json'))):
    if '_part' in os.path.basename(f):
        continue
    _d = json.load(open(f))
    if isinstance(_d, list):
        data.extend(_d)
seen = set(); uniq = []
for rec in sorted(data, key=lambda x: x['n']):
    if rec['n'] > 3392:
        continue  # batch 208+ JSONs may exist (parallel run); _3392 holds only n<=3392
    if rec['n'] in seen: continue
    seen.add(rec['n']); uniq.append(rec)
outdir = os.path.join(root, 'pages')
fronts = [os.path.join(outdir, n) for n in ['000_cover.png', '000_guide.png', '000_tabaqat.png', '000_chains.png']]
pages = []
for rec in uniq:
    for suf in ('', 'b'):
        pages.append(os.path.join(outdir, f"{rec['n']:03d}{suf}.png"))
allp = fronts + pages
print('narrators:', len(uniq), 'total pages:', len(allp), flush=True)
assert len(allp) == TOTAL, len(allp)
s = PART * CH
chunk_pages = allp[s:s + CH]
assert len(chunk_pages) == 24, len(chunk_pages)
assert any('3382' in p for p in chunk_pages), '3382 pages not in chunk 165'
assert any('3392' in p for p in chunk_pages), '3392 pages not in chunk 165'
print('chunk 165 pages:', chunk_pages[0], '...', chunk_pages[-1], flush=True)
ims = []
for p in chunk_pages:
    im = Image.open(p).convert('RGB')
    if phone:
        im.thumbnail((900, 1273))
    ims.append(im)
part = os.path.join(root, 'pdf', base) + '.part165.pdf'
if phone:
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=110.0, quality=82)
else:
    ims[0].save(part, save_all=True, append_images=ims[1:], resolution=150.0)
for im in ims:
    im.close()
got = len(PdfReader(part).pages)
assert got == 24, got
print(f'{which}: chunk 165 rebuilt ({got} pages)', flush=True)
print('DONE fix rebuild — now run merge_207_pdfunite.py', which, flush=True)

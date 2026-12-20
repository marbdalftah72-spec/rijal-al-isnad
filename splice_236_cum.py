"""Splice the fixed 3843/3850 pages into the cumulative _3857 PDF.
Replaces PDF pages 7525, 7526 (3843 map/details) and 7539, 7540 (3850
map/details) with the re-rendered PNGs (1500x2121 @ 150 DPI = 720x1018.08pt).
Writes to a .tmp file on the home disk, verifies, then the caller renames.
Coordinator merge fix for batch 236 (Prophet removed from Companion boxes)."""
import os
from PIL import Image
from pypdf import PdfReader, PdfWriter

root = os.path.expanduser('~/workspace/rijal_isnad')
goal = os.path.expanduser('~/workspace/goals/goal/files')
src = os.path.join(goal, 'rijal_isnad_cumulative_3857.pdf')
tmp = src + '.tmp'
# (pdf page 1-indexed, png)
repl = [(7525, 'pages/3843.png'), (7526, 'pages/3843b.png'),
        (7539, 'pages/3850.png'), (7540, 'pages/3850b.png')]
# Build 1-page PDFs from the PNGs at 150 DPI (720 x 1018.08 pt).
new_pages = {}
for pg, png in repl:
    im = Image.open(os.path.join(root, png))
    assert im.size == (1500, 2121), (png, im.size)
    one = os.path.join('/var/tmp', f'splice236_{pg}.pdf')
    im.save(one, 'PDF', resolution=150.0)
    r = PdfReader(one)
    assert len(r.pages) == 1
    w, h = float(r.pages[0].mediabox.width), float(r.pages[0].mediabox.height)
    assert abs(w - 720.0) < 0.5 and abs(h - 1018.08) < 0.5, (pg, w, h)
    new_pages[pg] = r.pages[0]
    print('built replacement page', pg, 'from', png, f'{w:.2f}x{h:.2f}', flush=True)
r = PdfReader(src)
total = len(r.pages)
assert total == 7554, total
w = PdfWriter()
for i, pg in enumerate(r.pages, start=1):
    if i in new_pages:
        w.add_page(new_pages[i])
        print('replaced page', i, flush=True)
    else:
        w.add_page(pg)
with open(tmp, 'wb') as fh:
    w.write(fh)
got = len(PdfReader(tmp).pages)
assert got == 7554, got
print('DONE splice cum ->', tmp, 'pages', got, flush=True)

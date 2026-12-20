"""Splice the fixed 3843/3850 pages into the phone _3857 PDF with pikepdf.
Phone pages are 589.09x833.24pt with 900x1273px images (110 DPI): downsample
the 1500x2121 PNGs to 900x1273, save at 110 DPI, replace PDF pages
7525, 7526, 7539, 7540. Writes .tmp to /var/tmp, caller moves into place."""
import os
from PIL import Image
import pikepdf
root = os.path.expanduser('~/workspace/rijal_isnad')
goal = os.path.expanduser('~/workspace/goals/goal/files')
src = os.path.join(goal, 'rijal_isnad_phone_3857.pdf')
tmp = '/var/tmp/rijal_isnad_phone_3857.pdf'
repl = {7525: 'pages/3843.png', 7526: 'pages/3843b.png',
        7539: 'pages/3850.png', 7540: 'pages/3850b.png'}
new_pages = {}
for pg, png in repl.items():
    im = Image.open(os.path.join(root, png)).resize((900, 1273), Image.LANCZOS)
    assert im.size == (900, 1273)
    one = f'/var/tmp/splice236p_{pg}.pdf'
    im.save(one, 'PDF', resolution=110.0)
    r = pikepdf.open(one)
    assert len(r.pages) == 1
    w, h = float(r.pages[0].MediaBox[2]), float(r.pages[0].MediaBox[3])
    assert abs(w - 589.09) < 0.5 and abs(h - 833.24) < 0.5, (pg, w, h)
    new_pages[pg] = r.pages[0]
    print('built phone replacement page', pg, f'{w:.2f}x{h:.2f}', flush=True)
pdf = pikepdf.open(src)
print('pages:', len(pdf.pages), flush=True)
assert len(pdf.pages) == 7554
for pg, p in new_pages.items():
    pdf.pages[pg - 1] = p
    print('replaced page', pg, flush=True)
pdf.save(tmp)
pdf.close()
chk = pikepdf.open(tmp)
print('spliced pages:', len(chk.pages), flush=True)
assert len(chk.pages) == 7554
chk.close()
print('DONE splice phone ->', tmp, flush=True)

#!/usr/bin/env python3
"""Batch 347 appendix build (quota-safe): build the 32 new pages
(narrators 5620-5635) as small standalone PDFs in /var/tmp (tmpfs),
so the final books can be made with streaming pdfunite
(old _5587 PDF + new32) without writing ~3.4 GB of chunk files
onto the quota-capped home disk.
Usage: python3 build_new32_347.py
LIST CHECKED against batch composition 2026-12-05: [5620-5635] = the 16 new
narrators of batch 347 (entries 5067, 5068, 5069, 5072, 5073, 5074, 5075, 5076, 5078, 5079, 5080, 5082, 5084, 5085, 5086, 5087; entries 5070<-395, 5071<-834, 5077<-609, 5081<-127, 5083<-838 covered; 0 deferred by name; 0 new breaks). Batch-331 lesson: always match
the list against the batch composition BEFORE running.
narrators of batch 346 (entries 5014, 5017, 5018, 5019, 5021, 5023, 5027,
5029, 5030, 5033, 5035, 5037, 5038, 5039, 5040, 5044; entries 5020<-1337,
5024<-38, 5025<-784, 5028<-1452, 5031<-436, 5032<-1460, 5034<-501,
5041<-520, 5042<-519, 5043<-1291 covered; 5015/5016/5022/5026/5036 deferred
by name 181-185; breaks 310/311/312/313). Batch-331 lesson: always match
the list against the batch composition BEFORE running.
Appendix files are named by the NEW batch's own last number (batch-336
lesson): new32_cum_5635.pdf / new32_phone_5635.pdf - never overwrite a
previous batch's appendix names.
"""
import os, re, subprocess
from PIL import Image

def _page_count(path):
    info = subprocess.run(['pdfinfo', path], capture_output=True, text=True)
    return int(re.search(r'^Pages:\s+(\d+)', info.stdout, re.M).group(1))

root = os.path.expanduser('~/workspace/rijal_isnad')
outdir = os.path.join(root, 'pages')
pages = []
for n in [5620, 5621, 5622, 5623, 5624, 5625, 5626, 5627, 5628, 5629, 5630, 5631, 5632, 5633, 5634, 5635]:
    for suf in ('', 'b'):
        p = os.path.join(outdir, f"{n:03d}{suf}.png")
        assert os.path.exists(p), f'missing {p}'
        pages.append(p)
assert len(pages) == 32, len(pages)
print('pages:', pages[0], '...', pages[-1], flush=True)

for which, out, phone in [
    ('cum', '/var/tmp/new32_cum_5635.pdf', False),
    ('phone', '/var/tmp/new32_phone_5635.pdf', True),
]:
    ims = []
    for p in pages:
        im = Image.open(p).convert('RGB')
        if phone:
            im.thumbnail((900, 1273))
        ims.append(im)
    if phone:
        ims[0].save(out, save_all=True, append_images=ims[1:],
                    resolution=110.0, quality=82)
    else:
        ims[0].save(out, save_all=True, append_images=ims[1:],
                    resolution=150.0)
    for im in ims:
        im.close()
    got = _page_count(out)
    assert got == 32, (which, got)
    print(f'{which}: {out} ({got} pages, {os.path.getsize(out)} bytes)', flush=True)
print('DONE build_new32_347')

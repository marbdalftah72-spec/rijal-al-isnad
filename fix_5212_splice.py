#!/usr/bin/env python3
"""Batch 321 post-merge fix: narrator 5212's shaykh al-Qasim was flipped
mursal->thabit in data/batch321.json (audit decision (h): sama' from
al-Qasim is thabit; the irsal is in al-Qasim's narration from the
Prophet, not in Uthman's hearing). Splice the 2 re-rendered pages
(map p.10259, details p.10260) into both merged PDFs with pikepdf.
Usage: python3 fix_5212_splice.py   (run in background; ~minutes)
"""
import os, hashlib
import pikepdf
from PIL import Image

root = os.path.expanduser('~/workspace/rijal_isnad')
goal = os.path.expanduser('~/workspace/goals/goal/files')

def build_replacement(which):
    out = f'/var/tmp/fix5212_{which}.pdf'
    ims = []
    for suf in ('', 'b'):
        im = Image.open(os.path.join(root, 'pages', f'5212{suf}.png')).convert('RGB')
        if which == 'phone':
            im.thumbnail((900, 1273))
        ims.append(im)
    if which == 'phone':
        ims[0].save(out, save_all=True, append_images=ims[1:],
                    resolution=110.0, quality=82)
    else:
        ims[0].save(out, save_all=True, append_images=ims[1:],
                    resolution=150.0)
    for im in ims:
        im.close()
    print(which, 'replacement built:', out, os.path.getsize(out), 'bytes', flush=True)
    return out

def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

for which, fname in [('cum', 'rijal_isnad_cumulative_5219.pdf'),
                     ('phone', 'rijal_isnad_phone_5219.pdf')]:
    rep = build_replacement(which)
    path = os.path.join(goal, fname)
    tmp = path + '.fixtmp'
    with pikepdf.open(path) as pdf, pikepdf.open(rep) as new:
        assert len(pdf.pages) == 10274, (which, len(pdf.pages))
        assert len(new.pages) == 2
        for idx in (10258, 10259):
            old = pdf.pages[idx]
            print(which, 'old page', idx + 1, 'rect', old.MediaBox, flush=True)
        pdf.pages[10258] = new.pages[0]
        pdf.pages[10259] = new.pages[1]
        pdf.save(tmp)
    assert len(pikepdf.open(tmp).pages) == 10274
    os.replace(tmp, path)
    print(which, 'spliced OK:', fname, os.path.getsize(path),
          'md5', md5(path), flush=True)

print('DONE fix_5212_splice')

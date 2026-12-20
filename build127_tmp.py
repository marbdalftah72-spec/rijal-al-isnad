#!/usr/bin/env python3
"""Build batch-127 cumulative/phone PDFs using /var/tmp (2.0 GB tmpfs) only.

Home quota headroom is ~0.5-0.7 GB, far below the ~2.1 GB a home build needs,
so no chunk or final ever touches home until the verified final is moved to
the goal files by the coordinator (after the one-pair rolling prune).

Modes (run from ~/workspace/rijal_isnad):
  cum_chunks START END    build cum chunk part-files in /var/tmp (40 pp each)
  phone_chunks START END  build phone chunk part-files in /var/tmp
  merge_cum               streaming-merge cum parts -> /var/tmp/..._2027.pdf
                          (each part is deleted right after its pages append)
  merge_phone             same for phone
Chunk part-files: /var/tmp/cum.part{i}.pdf / /var/tmp/phone.part{i}.pdf
Finals: /var/tmp/rijal_isnad_cumulative_2027.pdf (4058 pp),
        /var/tmp/rijal_isnad_phone_2027.pdf (4058 pp).
"""
import os, sys, json, glob
sys.path.insert(0, os.path.expanduser('~/workspace/rijal_isnad/src'))
import render as R
from PIL import Image
from pypdf import PdfReader, PdfWriter

ROOT = os.path.expanduser('~/workspace/rijal_isnad')
TMP = '/var/tmp'
CH = 40

def load_pages():
    data = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'batch*.json'))):
        if '_part' in os.path.basename(f):
            continue
        _d = json.load(open(f))
        if isinstance(_d, list):
            data.extend(_d)
    seen = set(); uniq = []
    for r in sorted(data, key=lambda x: x['n']):
        if r['n'] in seen:
            continue
        seen.add(r['n']); uniq.append(r)
    outdir = os.path.join(ROOT, 'pages')
    fronts = [os.path.join(outdir, n) for n in
              ['000_cover.png', '000_guide.png', '000_tabaqat.png', '000_chains.png']]
    pages = []
    missing = []
    for r in uniq:
        for suf in ('', 'b'):
            p = os.path.join(outdir, f"{r['n']:03d}{suf}.png")
            if not os.path.exists(p):
                missing.append(p)
            pages.append(p)
    allp = fronts + pages
    print('narrators:', len(uniq), 'total pages:', len(allp),
          'missing:', missing, flush=True)
    assert not missing, f'missing pages: {missing}'
    return allp

def build_chunks(which, start, end):
    allp = load_pages()
    nchunks = (len(allp) + CH - 1) // CH
    print('chunks:', nchunks, flush=True)
    if which == 'cum':
        prefix, thumb, resolution, quality = 'cum', None, 150.0, None
    else:
        prefix, thumb, resolution, quality = 'phone', (900, 1273), 110.0, 82
    for i in range(start, min(end, nchunks)):
        ims = []
        for p in allp[i * CH:(i + 1) * CH]:
            im = Image.open(p).convert('RGB')
            if thumb:
                im.thumbnail(thumb)
            ims.append(im)
        part = os.path.join(TMP, f'{prefix}.part{i}.pdf')
        kw = dict(save_all=True, append_images=ims[1:], resolution=resolution)
        if quality:
            kw['quality'] = quality
        ims[0].save(part, **kw)
        for im in ims:
            im.close()
        print(f'chunk {i}: built ({min(CH, len(allp) - i * CH)} pages)', flush=True)
    print('DONE', which, 'chunks', start, min(end, nchunks), flush=True)

def merge(which):
    allp = load_pages()
    total = len(allp)
    nchunks = (total + CH - 1) // CH
    prefix = 'cum' if which == 'cum' else 'phone'
    final = os.path.join(TMP, f'rijal_isnad_{"cumulative" if which == "cum" else "phone"}_2027.pdf')
    w = PdfWriter()
    for i in range(nchunks):
        part = os.path.join(TMP, f'{prefix}.part{i}.pdf')
        assert os.path.exists(part), f'missing chunk {i}: {part}'
        expected = min(CH, total - i * CH)
        r = PdfReader(part)
        got = len(r.pages)
        assert got == expected, f'chunk {i}: {got} != {expected}'
        for pg in r.pages:
            w.add_page(pg)
        os.remove(part)
        print(f'merged chunk {i} ({got} pp), parts cleaned', flush=True)
    with open(final, 'wb') as fh:
        w.write(fh)
    got = len(PdfReader(final).pages)
    print('merged pages:', got, 'size:', os.path.getsize(final), flush=True)
    assert got == total, f'page mismatch {got} != {total}'
    print('DONE merge', which, '->', final, flush=True)

def merge_range(which, start, end, out_name):
    """Streaming-merge chunk parts [start, end) into /var/tmp/<out_name>,
    deleting each part after its pages append. Used for the phone build so
    /var/tmp never holds the cum final + all phone chunks at once."""
    allp = load_pages()
    total = len(allp)
    prefix = 'cum' if which == 'cum' else 'phone'
    out = os.path.join(TMP, out_name)
    w = PdfWriter()
    n = 0
    for i in range(start, end):
        part = os.path.join(TMP, f'{prefix}.part{i}.pdf')
        assert os.path.exists(part), f'missing chunk {i}: {part}'
        expected = min(CH, total - i * CH)
        r = PdfReader(part)
        got = len(r.pages)
        assert got == expected, f'chunk {i}: {got} != {expected}'
        for pg in r.pages:
            w.add_page(pg)
        n += got
        os.remove(part)
        print(f'merged chunk {i} ({got} pp), part cleaned', flush=True)
    with open(out, 'wb') as fh:
        w.write(fh)
    got = len(PdfReader(out).pages)
    print('partial pages:', got, 'size:', os.path.getsize(out), flush=True)
    assert got == n, f'page mismatch {got} != {n}'
    print('DONE partial', which, start, end, '->', out, flush=True)

def merge_pdfs(out_name, *ins):
    """Streaming-merge whole PDFs in /var/tmp into /var/tmp/<out_name>,
    deleting each input after its pages append."""
    out = os.path.join(TMP, out_name)
    w = PdfWriter()
    n = 0
    for name in ins:
        p = os.path.join(TMP, name)
        r = PdfReader(p)
        for pg in r.pages:
            w.add_page(pg)
        n += len(r.pages)
        os.remove(p)
        print(f'merged {name} ({len(r.pages)} pp), cleaned', flush=True)
    with open(out, 'wb') as fh:
        w.write(fh)
    got = len(PdfReader(out).pages)
    print('merged pages:', got, 'size:', os.path.getsize(out), flush=True)
    assert got == n, f'page mismatch {got} != {n}'
    print('DONE merge_pdfs ->', out, flush=True)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode in ('cum_chunks', 'phone_chunks'):
        build_chunks('cum' if mode == 'cum_chunks' else 'phone',
                     int(sys.argv[2]), int(sys.argv[3]))
    elif mode in ('merge_cum', 'merge_phone'):
        merge('cum' if mode == 'merge_cum' else 'phone')
    elif mode == 'merge_range':
        merge_range(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif mode == 'merge_pdfs':
        merge_pdfs(sys.argv[2], *sys.argv[3:])
    else:
        raise SystemExit('unknown mode: ' + mode)

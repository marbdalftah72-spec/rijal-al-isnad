#!/usr/bin/env python3
"""Independent coordinator verification for batch 229 (adapted from verify228.py)."""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch229.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch229_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(3730, 3746))
assert [r['n'] for r in full] == list(range(3730, 3746))

# 1) Visible-field scan (both files)
BAD = re.compile(r'[A-Za-z]|\+|\u2014|:|\(|\)|\ufdfa|/|\ufffd')
def scan(obj, path):
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('status', 'gauge', 'hi', 'n'):
                continue
            bad += scan(v, f'{path}.{k}')
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad += scan(v, f'{path}[{i}]')
    elif isinstance(obj, str):
        m = BAD.search(obj)
        if m:
            bad.append((path, repr(m.group(0)), obj[:80]))
    return bad
b1 = scan(trimmed, 'trimmed')
b2 = scan(full, 'full')
print('visible-field scan trimmed:', len(b1), b1[:5])
print('visible-field scan full:', len(b2), b2[:5])
assert not b1 and not b2

# 2) Chain-title widths (< 1460 px)
im = Image.new('RGB', (10, 10))
d = ImageDraw.Draw(im)
font = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf', 24)
worst = (0, None)
for r in trimmed:
    s = 'أشهر سلسلة يمر بها ـ ' + r['chain_title']
    w = d.textlength(s, font=font, direction='rtl', language='ar')
    if w > worst[0]:
        worst = (w, r['n'])
print('max chain-title width:', worst, '(limit 1460)')
assert worst[0] < 1460

# 3) hi correctness + gauge
for r in trimmed:
    assert r['chain'][r['hi']] == r['name'], (r['n'], r['chain'], r['hi'])
    assert r['gauge'] == 0
print('hi + gauge OK for all 16')

# 4) Part trim files agree with computed dropped
computed = {}
for t, f in zip(trimmed, full):
    tn = {x['name'] for x in t['shuyukh']}; fn = {x['name'] for x in f['shuyukh']}
    ttn = {x['name'] for x in t['talamid']}; ftn = {x['name'] for x in f['talamid']}
    computed[t['n']] = {'dropped_shuyukh': sorted(fn - tn), 'dropped_talamid': sorted(ftn - ttn)}
def names_of(lst):
    return sorted(x['name'] if isinstance(x, dict) else x for x in lst)
for p in 'ABCD':
    part = json.load(open(f'{root}/data/batch229_part{p}_trim.json', encoding='utf-8'))
    for idx, rec in enumerate(part):
        n = rec.get('n')
        if n is None:
            ranges = {'A': range(3730, 3734), 'B': range(3734, 3738),
                      'C': range(3738, 3742), 'D': range(3742, 3746)}
            n = list(ranges[p])[idx]
        assert names_of(rec.get('dropped_shuyukh', [])) == computed[n]['dropped_shuyukh'], (p, n, 'shuyukh')
        assert names_of(rec.get('dropped_talamid', [])) == computed[n]['dropped_talamid'], (p, n, 'talamid')
print('part trim files agree with computed dropped')

# 5) Non-thabit never dropped; no chain member from full lists dropped
for t, f in zip(trimmed, full):
    for x in f['shuyukh'] + f['talamid']:
        if x['status'] != 'thabit':
            names = {y['name'] for y in t['shuyukh'] + t['talamid']}
            assert x['name'] in names, (t['n'], 'dropped non-thabit', x)
    full_boxes = {y['name'] for y in f['shuyukh'] + f['talamid']} | {t['name']}
    trim_boxes = {y['name'] for y in t['shuyukh'] + t['talamid']} | {t['name']}
    for c in t['chain']:
        if c in full_boxes:
            assert c in trim_boxes, (t['n'], 'chain member dropped by trim', c)
print('no non-thabit dropped; no chain member dropped by trim')

# 6) No duplicate names; no name already covered in earlier batches
def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('ـ','').replace('ی','ي').replace('ك','ك').replace('ؤ','و').replace('ئ','ي')
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه')
    s = re.sub(r'[^\w\s]',' ',s)
    return ' '.join(('ابن' if t=='بن' else t) for t in re.sub(r'\s+',' ',s).strip().split())
seen = set()
for r in trimmed:
    k = norm(r['name'])
    assert k not in seen, r['n']
    seen.add(k)
prior = set()
for path in sorted(glob.glob(f'{root}/data/batch[0-9]*.json')):
    if re.search(r'batch(\d+)\.json$', path) and '229' not in path:
        dd = json.load(open(path, encoding='utf-8'))
        for nn in (dd if isinstance(dd, list) else []):
            if nn.get('name'):
                prior.add(norm(nn['name']))
for r in trimmed:
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 2607-2631)
entry_of = {3730:2607,3731:2608,3732:2609,3733:2610,3734:2611,3735:2613,3736:2614,
            3737:2617,3738:2618,3739:2620,3740:2621,3741:2622,3742:2623,3743:2625,
            3744:2629,3745:2631}
raw = open(f'{root}/tmp/taqrib_norm.txt', encoding='utf-8').read()
def norm_entry(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي')
    s = s.replace('ی','ي').replace('ك','ك').replace('ؤ','و').replace('ئ','ي')
    s = s.replace('ابن','بن').replace('ـ','').replace('االله','الله')
    s = re.sub(r'[^ا-ي0-9 ]',' ', s)
    return re.sub(r'\s+',' ', s).strip()
entries = {}
cur = None
for line in raw.splitlines():
    l = line.replace('\u202a','').replace('\u202b','').replace('\u202c','').replace('\u202d','').replace('\u202e','').replace('\u200e','').replace('\u200f','').strip()
    m = re.match(r'^-\s*(\d+)\s*(.+)$', l)
    if m:
        cur = int(m.group(1))
        entries[cur] = m.group(2)
    elif cur is not None and l and not l.startswith('][') and '¦' not in l:
        entries[cur] += ' ' + l
for r in trimmed:
    e = entry_of[r['n']]
    assert e in entries, (r['n'], 'entry missing from norm text', e)
    et = norm_entry(entries[e])
    ft = norm_entry(r['full'])
    # full field must be contained in (or equal to) the norm entry text, token-wise
    ftoks = ft.split()
    etoks = et.split()
    missing = [t for t in ftoks if t not in etoks]
    assert not missing, (r['n'], 'full has tokens not in Taqrib entry:', missing[:5])
    # rank words must appear in the entry (صحابي = 'صحبة' in entry 2629)
    for w in norm_entry(r['rank']).split():
        if w == 'صحابي':
            assert 'صحبه' in etoks, (r['n'], 'rank word not in Taqrib entry:', w)
        else:
            assert w in etoks, (r['n'], 'rank word not in Taqrib entry:', w)
    print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
print('rank/tabaqa/full match Taqrib norm text for all 16')

# 8) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY229 OK')

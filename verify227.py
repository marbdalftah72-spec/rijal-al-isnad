#!/usr/bin/env python3
"""Independent coordinator verification for batch 227."""
import json, re, sys
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch227.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch227_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(3698, 3714))
assert [r['n'] for r in full] == list(range(3698, 3714))

# 1) Visible-field scan (both files). Machine-only fields excluded: status, gauge, hi, n.
BAD = re.compile(r'[A-Za-z]|\+|\u2014|:|\(|\)|\ufdfa|/|\ufffd')
VISIBLE_KEYS = {'name','full','kunya','rank','tabaqa','death','birth','age','city',
                'places','chain_title','chain','shuyukh','talamid','aqran','jarh',
                'hadith','alerts'}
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

# 2) Chain-title widths (< 1460 px, KUFI_B 24, prefix as rendered)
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

# 3) hi correctness + chain membership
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
    out = []
    for x in lst:
        out.append(x['name'] if isinstance(x, dict) else x)
    return sorted(out)
for p in 'ABCD':
    part = json.load(open(f'{root}/data/batch227_part{p}_trim.json', encoding='utf-8'))
    for idx, rec in enumerate(part):
        n = rec.get('n')
        if n is None:
            # records without n are in part order; resolve by position within the part's range
            ranges = {'A': range(3698, 3702), 'B': range(3702, 3706),
                      'C': range(3706, 3710), 'D': range(3710, 3714)}
            n = list(ranges[p])[idx]
        assert names_of(rec.get('dropped_shuyukh', [])) == computed[n]['dropped_shuyukh'], (p, n, 'shuyukh')
        assert names_of(rec.get('dropped_talamid', [])) == computed[n]['dropped_talamid'], (p, n, 'talamid')
print('part trim files agree with computed dropped')

# 5) Non-thabit never dropped; no chain member FROM THE FULL LISTS dropped by trim
# (chain may legitimately extend above the direct shaykh via the hadith isnad,
# e.g. the Prophet, or a Companion above the shaykh — those are not list members)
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

# 6) No duplicate narrator names inside batch; no name already covered in earlier batches
import glob
def norm(s):
    import unicodedata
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
    if re.search(r'batch(\d+)\.json$', path) and '227' not in path:
        dd = json.load(open(path, encoding='utf-8'))
        for nn in (dd if isinstance(dd, list) else []):
            if nn.get('name'):
                prior.add(norm(nn['name']))
for r in trimmed:
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')

# 7) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY227 OK')

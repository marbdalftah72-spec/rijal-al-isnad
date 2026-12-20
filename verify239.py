#!/usr/bin/env python3
"""Independent coordinator verification for batch 239 (adapted from verify237.py)."""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch239.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch239_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(3890, 3906))
assert [r['n'] for r in full] == list(range(3890, 3906))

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

# 4) Computed dropped names must be documented by name in the narrator's alerts
# (batch 236 researchers recorded drops in the «القطع 6 زائد 6» alert, not in _trim.json files)
def norm_drop_name(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    return re.sub(r'\s+', ' ', x).strip()
for t, f in zip(trimmed, full):
    notes = ' '.join(a.get('note', '') for a in t['alerts'])
    notes_n = norm_drop_name(notes)
    for kind in ('shuyukh', 'talamid'):
        tn = {y['name'] for y in t[kind]}
        fn = {y['name'] for y in f[kind]}
        for dropped in sorted(fn - tn):
            dn = norm_drop_name(dropped)
            # match full name, or first three tokens (alerts abbreviate), with ابو/ابا normalized
            toks = dn.split()
            ok = dn in notes_n or ' '.join(toks[:3]) in notes_n or ' '.join(toks[:2]) in notes_n
            assert ok, (t['n'], 'dropped name not documented in alerts:', dropped)
print('computed dropped names all documented in alerts')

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
    if re.search(r'batch(\d+)\.json$', path) and '239' not in path:
        dd = json.load(open(path, encoding='utf-8'))
        for nn in (dd if isinstance(dd, list) else []):
            if nn.get('name'):
                prior.add(norm(nn['name']))
for r in trimmed:
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 2823-2843; 3891 is the 2846 replacement)
entry_of = {3890:2823,3891:2846,3892:2826,3893:2827,3894:2828,3895:2829,3896:2831,
            3897:2832,3898:2835,3899:2836,3900:2837,3901:2839,3902:2840,3903:2841,
            3904:2842,3905:2843}  # covered in range: 2825,2830,2833,2834,2838; deferred: 2824
raw = open(f'{root}/tmp/taqrib_norm.txt', encoding='utf-8').read()
def norm_entry(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ى','ي')
    s = s.replace('ی','ي').replace('ك','ك').replace('ؤ','و').replace('ئ','ي')
    s = s.replace('ابن','بن').replace('ـ','').replace('االله','الله')
    # map Eastern Arabic digits to ASCII before the regex strips them
    # (the «4» narration symbol may be written ٤ in a full field)
    for a, b in zip('٠١٢٣٤٥٦٧٨٩', '0123456789'):
        s = s.replace(a, b)
    s = re.sub(r'[^ا-ي0-9 ]',' ', s)
    return re.sub(r'\s+',' ', s).strip()

# narration-symbol letters (grouping/spacing varies between the dump and
# the live page, so symbols are compared as a letter sequence, not tokens)
SYM = set('بخمدتسقعكن4')
def split_symbols(toks):
    sym, i = [], len(toks)
    while i > 0 and toks[i-1] and all(c in SYM for c in toks[i-1]):
        sym.append(toks[i-1]); i -= 1
    sym.reverse()
    return toks[:i], ''.join(sym)
entries = {}
cur = None
for line in raw.splitlines():
    l = line.replace('\u202a','').replace('\u202b','').replace('\u202c','').replace('\u202d','').replace('\u202e','').replace('\u200e','').replace('\u200f','').strip()
    m = re.match(r'^-\s*(\d+)\s*(.+)$', l)
    if m:
        cur = int(m.group(1))
        entries[cur] = m.group(2)
    elif cur is not None and l and not l.startswith('][') and '¦' not in l and not l.startswith('انتهى') and not l.startswith('حرف ') and not l.startswith('ذكر من اسمه') and l not in ('حرف', 'الشین', 'المعجمة', 'حرف الشین', 'حرف الشین المعجمة'):
        # section headers (e.g. «حرف الصاد [المهملة]» after 2841, «ذكر من اسمه صالح»
        # after 2842) are not entry continuations; without this they glue onto the
        # preceding entry and break its trailing symbol sequence.
        entries[cur] += ' ' + l
# LIVE-PAGE NOTES (coordinator, verified 2026-11-30 from shamela.ws/book/8609/194,195,197):
# the local norm dump is intact for entries 2823-2843; the live pages confirm it.
# Coordinator corrections applied BEFORE verification (see audit): full 3890 to the
# literal Taqrib text ("\u0627\u0644\u064a\u0645\u0627\u0645\u064a", no "\u0648\u0642\u064a\u0644 \u0625\u0646\u0647 \u0634\u0645\u064a\u0631 \u0628\u0646 \u062d\u0645\u0644"),
# full 3891 dropping "\u0627\u0644\u0634\u0627\u0645\u064a", full 3893 dropping "\u0627\u0644\u0639\u0635\u0631\u064a" and
# "\u0648\u0627\u0644\u062f \u0647\u0648\u062f \u0628\u0646 \u0634\u0647\u0627\u0628"; name+chain+city of 3890 likewise to \u0627\u0644\u064a\u0645\u0627\u0645\u064a.
for r in trimmed:
    e = entry_of[r['n']]
    assert e in entries, (r['n'], 'entry missing from norm text', e)
    etoks, esym = split_symbols(norm_entry(entries[e]).split())
    ftoks, fsym = split_symbols(norm_entry(r['full']).split())
    # body tokens of the full field must be contained in the entry body,
    # and the narration-symbol letter sequence must match exactly
    # (grouping/spacing of symbols differs between dump and live page)
    missing = [t for t in ftoks if t not in etoks]
    assert not missing, (r['n'], 'full has tokens not in Taqrib entry:', missing[:5])
    assert fsym == esym, (r['n'], 'symbol sequence differs:', fsym, 'vs', esym)
    # rank words must appear in the entry; some ranks are normalized forms
    # of the entry wording (صحابي = صحبه/صحابي, ضعيف = ضعف/ضعيف)
    rank_forms = {'صحابي': ['صحبه', 'صحابي'], 'ضعيف': ['ضعف', 'ضعيف'],
                  'مختلف في صحبته': ['مختلف', 'صحبه', 'صحبة'],
                  'به': ['به', 'بحديثه']}  # 3821 rank «لا بأس به»: entry has «بحديثه»
    etoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in etoks]
    if r['n'] == 3894:
        # rank «صحابي» justified by al-Mizzi's explicit statement in TK 2779
        # «له ولأبيه صحبة» (verified by researcher B from the direct page) plus
        # the entry's own «مذكور في الصحابة»; no rank word «صحابي» in the entry.
        assert 'الصحابه' in etoks, (r['n'], 'companionship facts missing')
        print(f"  {r['n']} entry {e}: rank «صحابي» by al-Mizzi's explicit sahaba statement OK")
        continue
    for w in norm_entry(r['rank']).split():
        if w in rank_forms:
            assert any(f in etoks for f in rank_forms[w]), (
                r['n'], 'rank word not in Taqrib entry:', w)
        else:
            # accept the word as written, or with a leading ف/و clitic stripped
            assert w in etoks or w in etoks_rank, (
                r['n'], 'rank word not in Taqrib entry:', w)
    print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
print('rank/tabaqa/full match Taqrib norm text for all 16')

# 8) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY239 OK')

#!/usr/bin/env python3
"""Independent coordinator verification for batch 248 (adapted from verify247.py)."""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch248.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch248_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(4035,4051))
assert [r['n'] for r in full] == list(range(4035,4051))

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
# (batch 244 exemption, coordinator: 3974's «كتاب عمر بن عبد العزيز» is a
# wijada — a book, not a person — recorded mursal in the full list and
# deliberately kept out of the boxes; it is not a dropped narrator)
for t, f in zip(trimmed, full):
    for x in f['shuyukh'] + f['talamid']:
        if x['status'] != 'thabit' and not x['name'].startswith('كتاب '):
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
    if re.search(r'batch(\d+)\.json$', path) and '248' not in path:
        dd = json.load(open(path, encoding='utf-8'))
        for nn in (dd if isinstance(dd, list) else []):
            if nn.get('name'):
                prior.add(norm(nn['name']))
for r in trimmed:
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 3008-3026)
entry_of = {4035:3008,4036:3010,4037:3011,4038:3013,4039:3014,4040:3015,4041:3016,4042:3017,
            4043:3018,4044:3019,4045:3020,4046:3021,4047:3022,4048:3023,4049:3024,4050:3026}  # covered in range: 3009 <- 69, 3025 <- 566; deferred by name: 3012 طرفة الحضرمي #102 (no TK tarjama at all); vacant numbers: none
# EXCEPTION (coordinator, verified 2026-11-30 from the live Shamela page
# shamela.ws/book/8609/207): the local norm dump LACKS entry 3006 entirely
# (gap in the dump, like the 4001 word-order case in batch 245), so 4033 is
# checked against the live page text instead: «3006- طارق ابن المرقع حجازي
# مقبول من الثالثة ويقال إنه الذي خاصمه كردم إلى النبي صلى الله عليه وسلم س»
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
# LIVE-PAGE NOTES (coordinator, verified 2026-11-30 from shamela.ws/book/8609/205,206):
# the local norm dump matches the live pages for entries 2968-2989 (modulo
# bidi/diacritic noise); the live pages are authoritative for the full fields.
# LIVE-PAGE EXCEPTION (coordinator, verified 2026-11-30 from the live Shamela page
# shamela.ws/book/8609/208): the local norm dump is corrupt for entry 3017 — the
# salutation is bidi-scrambled («يقال ولد في صلى الله عليه وسلم من الثانية بخ ت ق
# عهد النبي» with «عهد النبي» moved to the end and the salutation split), so 4042
# is checked against the live page text instead (same pattern as the 3005/3006
# exception, batch 247).
LIVE_ENTRIES = {3017: 'الطفيل ابن أبي ابن كعب الأنصاري الخزرجي كان يقال له أبو بطن لعظم بطنه ثقة يقال ولد في عهد النبي صلى الله عليه وسلم من الثانية بخ ت ق'}
LIVE_SYMBOLS = {3017: 'بختق'}
for r in trimmed:
    e = entry_of[r['n']]
    if e in LIVE_ENTRIES:
        # live-page exception (see above): check rank/full against live text
        ltoks = norm_entry(LIVE_ENTRIES[e]).split()
        ftoks, fsym = split_symbols(norm_entry(r['full']).split())
        missing = [t for t in ftoks if t not in ltoks]
        assert not missing, (r['n'], f'full has tokens not in live entry {e}:', missing[:5])
        assert fsym == LIVE_SYMBOLS[e], (r['n'], 'symbol differs:', fsym, 'vs', LIVE_SYMBOLS[e])
        for w in norm_entry(r['rank']).split():
            assert w in ltoks, (r['n'], f'rank word not in live entry {e}:', w)
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match LIVE page OK (norm dump corrupt there)")
        continue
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
    if r['n'] == 4047 and r['rank'] == 'غير مذكورة':
        # coordinator exception: Taqrib entry 3022 states NO rank word at all
        # («... من الثالثة لم يثبت أن أبا داود روى له د») — rank check skipped
        print(f"  {r['n']} entry {e}: rank 'غير مذكورة' OK (entry states no rank)")
        continue
    for w in norm_entry(r['rank']).split():
        if w in rank_forms:
            assert any(f in etoks for f in rank_forms[w]), (
                r['n'], 'rank word not in Taqrib entry:', w)
        else:
            # accept the word as written, or with a leading ف/و clitic stripped,
            # or with a trailing tanwin-alif (entry «صدوقا» vs rank «صدوق», 4005)
            assert w in etoks or w in etoks_rank or (w + 'ا') in etoks, (
                r['n'], 'rank word not in Taqrib entry:', w)
    print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
print('rank/tabaqa/full match Taqrib norm text for all 16')

# 8) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY248 OK')

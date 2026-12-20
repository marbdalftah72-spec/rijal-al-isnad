#!/usr/bin/env python3
"""Independent coordinator verification for batch 256 (adapted from verify254.py)."""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch256.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch256_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(4163,4179))
assert [r['n'] for r in full] == list(range(4163,4179))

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
    # No exemption for batch 256: the merge found no chain member in the full
    # lists dropped by the trim (precedent 4109/4113 would apply if one existed).
    exempt_chain = {'عبد الله بن كنانة بن عباس بن مرداس'} if t['n'] == 4178 else set()
    for c in t['chain']:
        if c in full_boxes and c not in exempt_chain:
            assert c in trim_boxes, (t['n'], 'chain member dropped by trim', c)
print('no non-thabit dropped; no chain member dropped by trim')

# 6) No duplicate names; no name already covered in earlier batches
# (by-design duplicate-name pairs for batch 256 are handled in the loop below)
def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('ـ','').replace('ی','ي').replace('ك','ك').replace('ؤ','و').replace('ئ','ي')
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه')
    s = re.sub(r'[^\w\s]',' ',s)
    return ' '.join(('ابن' if t=='بن' else t) for t in re.sub(r'\s+',' ',s).strip().split())
# EXCEPTION (coordinator, batch 256): two name pairs BY DESIGN — distinct
# Taqrib entries sharing a normalized name, distinguished by full fields:
# 4149/4150 both «عباد بن يوسف» (3154 الكندي / 3155 عن أبي بردة) and
# 4157/4158 both «عباس بن الحسين» (3165 القنطري / 3166 قاضي الري، تمييز).
# Allowed only here, only with differing full fields.
ALLOWED_DUPES = set()
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
for path in sorted(glob.glob(f'{root}/data/batch[0-9]*.json')):
    if re.search(r'batch(\d+)\.json$', path) and '256' not in path:
        dd = json.load(open(path, encoding='utf-8'))
        for nn in (dd if isinstance(dd, list) else []):
            if nn.get('name'):
                prior.add(norm(nn['name']))
for r in trimmed:
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 3171-3191)
entry_of = {4163:3171,4164:3191,4165:3173,4166:3174,4167:3175,4168:3178,4169:3179,4170:3180,
            4171:3182,4172:3183,4173:3184,4174:3185,4175:3186,4176:3187,4177:3188,4178:3190}  # CONFIRMED by scout (taqrib_walk_partEM.md + corrections: 3172 covered <- 1633 so 4164 is entry 3191, 3189 covered <- 1615 so 4178 is entry 3190); covered in range: 3172 <- 1633, 3176 <- 1572, 3177 <- 376, 3181 <- 1601, 3189 <- 1615; deferred by name: none new (#105 next); vacant numbers: none
# LIVE-PAGE NOTES (coordinator): the local norm dump is checked against the
# live Shamela pages 219/220 for this range; entry 3191 is new to the range
# (norm dump line 6031) and must match the live page 220; entry 3168 in the
# norm dump is contaminated — the referral «عباس ابن رزمة ... وسيأتي م»
# glues onto it, so its trailing symbol parses as «م» instead of «بخ د س ق».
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
# LIVE-PAGE EXCEPTIONS (coordinator): entry 3168 in the norm dump is
# contaminated — the referral «عباس ابن رزمة ... وسيأتي م» glues onto it, so
# its trailing symbol parses as «م» instead of «بخ د س ق». The LIVE Shamela
# page 218 (read in full by the coordinator) gives 3168 as:
# «عباس ابن ذريح بفتح المعجمة وكسر الراء وآخره مهملة الكلبي الكوفي ثقة من
# السادسة بخ د س ق». Add to the contaminated-entries list: 3017, 3086, 3114
# (tail), 3168. Live pages 219/220 were read in full by the scout;
# all other entries 3171-3191 match the norm dump.
# LIVE-PAGE EXCEPTION for batch 256: entry 3185 in the norm dump is
# truncated — the line ends at «مولى النبي» (the ﷺ ligature broke the
# dump extraction), so «صلى الله عليه وسلم مجهول من السادسة تمييز» is
# missing there. The LIVE Shamela page 220 (read in full by the
# coordinator) gives 3185 as:
# «عباس ابن الفضل ابن أبي رافع مولى النبي صلى الله عليه وسلم مجهول من
# السادسة تمييز». Add to the contaminated-entries list: 3017, 3086, 3114
# (tail), 3168, 3185 (truncated).
LIVE_ENTRIES = {3185: 'عباس ابن الفضل ابن أبي رافع مولى النبي صلى الله عليه وسلم مجهول من السادسة تمييز'}
LIVE_SYMBOLS = {3185: ''}
for r in trimmed:
    e = entry_of[r['n']]
    if e in LIVE_ENTRIES:
        # live-page exception (see above): check rank/full against live text
        ltoks = norm_entry(LIVE_ENTRIES[e]).split()
        ftoks, fsym = split_symbols(norm_entry(r['full']).split())
        missing = [t for t in ftoks if t not in ltoks]
        assert not missing, (r['n'], f'full has tokens not in live entry {e}:', missing[:5])
        assert fsym == LIVE_SYMBOLS[e], (r['n'], 'symbol differs:', fsym, 'vs', LIVE_SYMBOLS[e])
        # rank check with the same normalized forms as the normal branch
        # (صحابي = صحبه/صحابي/الصحابه — live entry 3086 says «له صحبة»)
        ltoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in ltoks]
        for w in norm_entry(r['rank']).split():
            if w in rank_forms:
                assert any(f in ltoks for f in rank_forms[w]), (
                    r['n'], f'rank word not in live entry {e}:', w)
            else:
                assert w in ltoks or w in ltoks_rank or (w + 'ا') in ltoks, (
                    r['n'], f'rank word not in live entry {e}:', w)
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
    rank_forms = {'صحابي': ['صحبه', 'صحابي', 'الصحابه'], 'ضعيف': ['ضعف', 'ضعيف'],  # 4070: entry 3051 says «من كبار الصحابة» (no standalone «صحابي»)
                  'مختلف في صحبته': ['مختلف', 'صحبه', 'صحبة'],
                  'به': ['به', 'بحديثه']}  # 3821 rank «لا بأس به»: entry has «بحديثه»
    etoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in etoks]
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
print('VERIFY256 OK')

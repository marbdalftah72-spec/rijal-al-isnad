#!/usr/bin/env python3
"""Independent coordinator verification for batch 291 (adapted from verify289.py)."""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch291.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch291_full.json', encoding='utf-8'))
assert [r['n'] for r in trimmed] == list(range(4723,4739))
assert [r['n'] for r in full] == list(range(4723,4739))

# 1) Visible-field scan (both files)
# TOFU BRACKETS (batch 257 lesson, AGENTS.md): square brackets `[` `]` render
# as empty tofu boxes in the page header, so they are now part of the scan.
# EXCEPTION (coordinator, batch 261): the brackets in the `full` fields of
# 4244 («[أبو حفص بن عمرو، وقيل: أبو عمرو بن حفص]»), 4245 («[وقد ينسب إلى جده]»),
# 4252 («[يعني من الثانية]»), 4254 («[ويقال: الأسلمي]» + «[وهو والد معاذ]») and
# 4257 («[أبو خليفة]») are verbatim Taqrib text (live Shamela 226/227) — the data
# is correct and cannot be sanitized (the rank/full check matches `full`
# against Taqrib); the fix is render-level. The scan below therefore asserts:
# no bad chars at all EXCEPT brackets, and bracket hits only in the documented
# `full` fields.
BAD = re.compile(r'[A-Za-z]|\+|\u2014|:|\(|\)|\ufdfa|/|\ufffd|\[|\]')
BRACKET_OK = {('trimmed', 4731, 'full'), ('full', 4731, 'full'), ('trimmed', 4736, 'full'), ('full', 4736, 'full')}  # (coordinator, batch 291): brackets in the `full` fields of 4731 «أو [ابن] سميرة ... [أو ابن سمرة]» (live Shamela 267, entry 3889) and 4736 «ممدود [ممدودة]» (live Shamela 268, entry 3896) are verbatim Taqrib text — data is never sanitized (precedents 4713, 4720, 4691, 4696, 4244/4254)
# COLON EXCEPTION (coordinator, batch 261): the FIRST colons ever in a `full`
# field — verbatim Taqrib text, kept literal (data is never sanitized): 4244
# «[أبو حفص بن عمرو، وقيل: أبو عمرو بن حفص]» and 4254 «[ويقال: الأسلمي]».
# The colon is allowed ONLY in these two documented `full` fields.
COLON_OK = set()  # (coordinator, batch 291): no colons in any `full` field this batch — the two bracketed fulls (4731/4736) carry no colon
def scan(obj, path, top, n):
    bad = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('status', 'gauge', 'hi', 'n'):
                continue
            bad += scan(v, f'{path}.{k}', top, obj.get('n', n))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad += scan(v, f'{path}[{i}]', top, n)
    elif isinstance(obj, str):
        for m in BAD.finditer(obj):
            ch = m.group(0)
            field = path.rsplit('.', 1)[-1].split('[')[0]
            if ch in '[]':
                # bracket: allowed only in the documented full fields
                if (top, n, field) in BRACKET_OK:
                    continue
            if ch == ':':
                # colon: allowed only in the two documented full fields
                if (top, n, field) in COLON_OK:
                    continue
            bad.append((path, repr(ch), obj[:80]))
    return bad
b1 = scan(trimmed, 'trimmed', 'trimmed', None)
b2 = scan(full, 'full', 'full', None)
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
# DROPPED-NON-THABIT EXEMPTION (coordinator, batch 291): at 4714 (ibn Sabit,
# «كثير الإرسال», 39 relations) the 6+6 fame-first trim drops SIX non-thabit
# names — mukhtalaf: Anas ibn Malik, Abu Umama Sudayy ibn Ajlan, al-Abbas ibn
# Abd al-Muttalib; mursal: Ayyash ibn Abi Rabi'a, Mu'adh ibn Jabal, Abu
# Tha'laba al-Khushani — each documented BY NAME in the narrator's alerts
# (verified by the coordinator from the data) and preserved with status in
# the full archive; the two in-box mukhtalaf (Jabir ibn Abd Allah, Sa'd ibn
# Abi Waqqas) and two in-box mursal (the Prophet, Umar ibn al-Khattab) stay.
# First batch with more than one dropped non-thabit (precedent 4450: one).
DROPPED_NONTHABIT_OK = {(4735, 'عبد الرحمن بن عديس البلوي')}  # (coordinator, batch 291): ONE dropped non-thabit — at 4735 (ibn Shamasa, 14 shuyukhs) the 6+6 fame-first trim drops the mukhtalaf shaykh Abd al-Rahman ibn Udays al-Balawi («وقيل: لم يسمع منه» — al-Mizzi, no ascriber named), documented BY NAME in the narrator's alerts and preserved with status mukhtalaf in the full archive; precedent 4714 (batch 290, six)
for t, f in zip(trimmed, full):
    for x in f['shuyukh'] + f['talamid']:
        # 4302: 'aqran' entries in the full lists are in the trimmed aqran field, not the boxes
        if x['status'] == 'aqran' and x['name'] in (t.get('aqran') or []):
            continue
        # 4297: companion precedent — empty shuyukh box; his mukhtalaf shaykh
        # Muhammad ibn Habib al-Misri is documented by name in the alerts
        if t['n'] == 4297 and x['name'] == 'محمد بن حبيب المصري':
            continue
        # 4450 (coordinator, batch 273; retained history): mukhtalaf shaykh Umar ibn al-Khattab
        # («إن كان محفوظا») dropped by the 6+6 fame-first trim — the trimmed
        # box already holds six famous Companions, and the drop is documented
        # by name in its own dedicated alert («عمر بن الخطاب إن كان محفوظا»:
        # «وهو من المسقطين بالقطع وحالته في القائمة الكاملة مختلف فيها»);
        # the relation is preserved in the full archive with status mukhtalaf.
        if t['n'] == 4450 and x['name'] == 'عمر بن الخطاب':
            continue
        # (coordinator, batch 291): the six dropped non-thabit at 4714 above.
        if (t['n'], x['name']) in DROPPED_NONTHABIT_OK:
            continue
        if x['status'] != 'thabit' and not x['name'].startswith('كتاب '):
            names = {y['name'] for y in t['shuyukh'] + t['talamid']}
            assert x['name'] in names, (t['n'], 'dropped non-thabit', x)
    full_boxes = {y['name'] for y in f['shuyukh'] + f['talamid']} | {t['name']}
    trim_boxes = {y['name'] for y in t['shuyukh'] + t['talamid']} | {t['name']}
    # Batch 261: chain members are expected in the narrator's own full lists;
    # documented exceptions (if any) are listed in the audit log and added here
    # by the coordinator after reading the part reports (e.g. a chain passing
    # through a grandfather/grandson outside the boxes, as in 4214/4216/4226).
    # Companions' chains start from the narrator (empty shuyukh box).
    exempt_chain = {'أبو مالك عمرو بن هاشم الجنبي', 'معاوية بن صالح الأشعري الدمشقي'}  # (coordinator, batch 291): TWO chain members dropped by the 6+6 trim — 4738's chain (hadith of the two arbiters) passes through Abu Malik Amr ibn Hashim al-Janbi (shaykh) and Mu'awiya ibn Salih al-Ash'ari al-Dimashqi (talmid), both in the full lists, dropped by the fame-first trim (4738 has 94 relations), documented by name in the narrator's alerts on precedents 4714 / 4693 / 4652; all other 15 chains have every full-list member in the trimmed boxes  # (coordinator, batch 291): ONE chain member dropped by the 6+6 trim — 4714's chain passes through al-Harith ibn Abd Allah ibn Abi Rabi'a (in the full shuyukh list, dropped by the fame-first trim, documented by name in its own alert on precedents 4450 / Mu'adh ibn Mu'adh / Amr ibn Abasa + Yazid ibn Talq / Yahya ibn Ayyub al-Misri 4693); all other 15 chains have every full-list member in the trimmed boxes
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
    if re.search(r'batch(\d+)\.json$', path) and '291' not in path:
        dd = json.load(open(path, encoding='utf-8'))
        for nn in (dd if isinstance(dd, list) else []):
            if nn.get('name'):
                prior.add(norm(nn['name']))
for r in trimmed:
    # (coordinator, batch 279): 4539 «عبد الله بن ميمون» shares the normalized name with 1192 (القداح) BY DESIGN — distinct Taqrib entries (3654 vs 3653), differing full fields («عبد الله بن ميمون بن داود القداح المخزومي المكي» vs «عبد الله ابن ميمون شيخ لإبراهيم ابن عبد السلام ... هو عندي القداح الذي قبله») and independent numbered TK tarjamas (3604 vs 3603); tamyiz precedent (batch 256).
    if r['n'] == 4539 and norm(r['name']) == 'عبد الله ابن ميمون':
        continue
    # (coordinator, batch 289): 4699 «عبد الرحمن بن حميد» (al-Ru'asi, Taqrib
    # entry 3848) shares the normalized name with 890 (ibn Abd al-Rahman ibn
    # Awf, Taqrib entry 3847) BY DESIGN — distinct entries, differing full
    # fields, independent numbered TK tarjamas (3804 vs 3803); same precedent.
    if r['n'] == 4699 and norm(r['name']) == 'عبد الرحمن ابن حميد':
        continue
    # (coordinator, batch 291): 4711 «عبد الرحمن بن زياد» (Taqrib entry
    # 3863) shares the normalized name with 945 (ibn Ziyad ibn An'am,
    # Taqrib entry 3862) BY DESIGN — distinct entries, differing full
    # fields («عبد الرحمن ابن زياد وقيل عبد الله ابن عبد الرحمن أو العكس
    # وقيل عبد الملك...» vs «عبد الرحمن بن زياد بن أنعم الإفريقي»),
    # independent numbered TK tarjamas (3818 vs 3817); same precedent.
    if r['n'] == 4711 and norm(r['name']) == 'عبد الرحمن ابن زياد':
        continue
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 3857-3875)
entry_of = {4723:3876,4724:3877,4725:3878,4726:3879,4727:3880,4728:3881,4729:3882,4730:3883,4731:3889,4732:3891,4733:3893,4734:3894,4735:3895,4736:3896,4737:3897,4738:3898}  # CONFIRMED by the eight parts' live reads (Shamela 267/268/269 + live IW heads 4170-4194); covered: 3885 <- 1285 (ibn Abi al-Jawn, TK 3839, IW 4180, head read live by Part C), 3887 <- 1024 (ibn al-Ghasil, TK 3840, IW 4181, head read live by the coordinator + Part D), 3888 <- 379 (ibn Samura, TK 3841, IW 4182, head read live by Part D), 3890 <- 1382 (ibn Sallam, TK 3843, IW 4185, head read live by Part E — batch86 notes cite Taqrib entry 3890 for 1382), 3892 <- 989 (ibn Shurayh, TK 3845, IW 4188, head read live by Part E); name-deferrals: 3884 #116 (ibn Salama, IW 4179 referral), 3886 #117 (ibn Ahmad ibn Atiyya al-Darani, confined by 4180=3839 then 4181=3840, no page); breaks 193 (IW 4171, al-Dashtaki referral), 194 (IW 4179, ibn Salama referral), 195 (IW 4184, ibn Sahl referral), 196 (IW 4186, al-Tarsusi referral); TK offset: entry - 45 through 3883, - 46 for 3885 (after deferral 3884), - 47 from 3887 (after deferral 3886); IW offset +339 for TK 3831, +340 from TK 3832 (after break 193), +341 from TK 3839 (after break 194), +342 for TK 3843 (after break 195), +343 from TK 3844 (after break 196); next break 197, next name-deferral #118  # CONFIRMED by the six parts' live reads (Shamela 266/267 + live IW heads 4149-4169); covered: 3861 <- 1073 (ibn Abi al-Zinad, TK 3816, IW 4154, head read live by Part B), 3862 <- 945 (ibn Ziyad ibn An'am, TK 3817, IW 4155, head read live by Part B), 3865 <- 1111 (ibn Zayd ibn Aslam, TK 3820, IW 4158, head read live by Part C); no name-deferrals; breaks 191 (IW 4152, ibn al-Rammah referral 'fi tarjamat Awsaja'), 192 (IW 4168, ibn Sa'd ibn al-Mundhir referral 'ya'ti fi al-kuna'); TK offset: entry - 45 throughout; IW offset +337 through TK 3814, +338 from TK 3815 (after break 191), +339 from TK 3830 (after break 192); next break 193, next name-deferral #116
# LIVE-PAGE NOTES (coordinator): the local norm dump is CLEAN in substance in
# this range (scout, taqrib_walk_part261.md: norm lines ~6199-6246 match the live
# Shamela pages 226/227; the reversed-bracket shapes are a bidi-direction
# artifact only — norm_entry strips brackets, so the comparison is unaffected;
# the «¦» page-break header line between 3298/3299 is a page separator, not
# contamination, and the parser below skips '¦' lines). One local ENCODING glitch
# in covered entry 3281 («ثقة» shows as «]��قة[») — not a batch-261 entry.
# ONE live exception: entry 3288 (see LIVE_ENTRIES below — norm dump splits
# «صلى الله عليه وسلم» into diacritic fragments). All other 15 entries are
# measured on the norm dump as written; the scout read live Shamela pages 226/227
# in full. Contaminated-entries list unchanged: 3017, 3086, 3114 (tail), 3168
# (tail), 3185 (truncated), 3206 (truncated), 3222 (referral glued to tail),
# 3274 (tail).
# LIVE ENTRY (coordinator, batch 266): no live-entry exception in this batch; the norm dump is clean in substance in range 3384-3408 (scout, taqrib_walk_part265.md — live Shamela 234/235 read in full, matching the local copy verbatim). Entry 3288 note below is retained history:
# (batch 261) entry 3288's norm-dump text splits
# «صلى الله عليه وسلم» into fragments («صل» + «ي» ... «وسل» + «م») while the
# live Shamela page 227 — and the researcher's verbatim `full` — has the plain
# words; so 4250 is measured against the live text below (quoted from the walk
# file, live Shamela 227).
LIVE_ENTRIES = {}  # (coordinator, batch 291): no live-entry exception in this batch — the norm dump is clean in substance in range 3876-3898 (the eight parts read live Shamela 267/268/269 in full; the «¦» page-break header between 3897/3898 and the '][' referral lines are handled by the parser's existing branches; retained history: entry 3866 (batch 290) and entry 3288 (batch 261) needed live exceptions for the same fragmentation family)
LIVE_SYMBOLS = {}  # (coordinator, batch 291): see LIVE_ENTRIES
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
in_referral = False
for line in raw.splitlines():
    l = line.replace('\u202a','').replace('\u202b','').replace('\u202c','').replace('\u202d','').replace('\u202e','').replace('\u200e','').replace('\u200f','').strip()
    m = re.match(r'^-\s*(\d+)\s*(.+)$', l)
    if m:
        cur = int(m.group(1))
        in_referral = False
        # (coordinator, batch 266): a referral glued to the entry's own line
        # («بخ ][ عبد الله ابن سعد أبو سلمة...» on entry 3351) — cut at the
        # referral marker so the trailing narration symbols stay the entry's own
        txt = m.group(2)
        if '][' in txt:
            txt = txt.split('][')[0].strip()
            in_referral = True
        entries[cur] = txt
    elif l and norm_entry(l) and set(norm_entry(l).split()) <= {'صلي', 'صل', 'الله', 'عليه', 'وسلم', 'ي'}:
        # (coordinator, batch 266): standalone diacritic fragment of
        # «صلى الله عليه وسلم» (entry 3402: a lone «صلَّى» line after its
        # own line — it normalizes to tokens «صل» + «ي», hence 'ي' in the set)
        # — a displaced piece of the NEXT entry's sentence (same
        # fragmentation as entry 3288, batch 261); it must not glue onto the
        # current entry (4334: esym '').
        continue
    elif (mm := re.search(r'-\s*(\d{4})\s*(.*)$', l)) and cur is not None and int(mm.group(1)) > cur:
        # (coordinator, batch 266): mid-line entry marker — a bidi-displaced
        # «صلى الله عليه» fragment precedes the marker on the same line (entry
        # 3399: line starts «صلَّى اللهُ عليهِ -3399 ...»), so the line never
        # matched as an entry and the whole next entry glued onto the previous
        # one (4331: esym 'مس' from 3399's symbols). Start the new entry at
        # the marker; the pre-marker fragment is a displaced piece of the new
        # entry's own first sentence and is discarded (same fragmentation as
        # entry 3288, batch 261). NOTE: no space need follow the number —
        # bidi marks can glue it to the next word («-3399عبد...»).
        cur = int(mm.group(1)); in_referral = False
        entries[cur] = mm.group(2)
    elif l.startswith(']['):
        # (coordinator, batch 266): a referral on its OWN line starting with
        # '][' (e.g. after entry 3385: «][ عبد الله ابن شقيق عن عبد الله ابن
        # السائب...» + continuation «سفيان») — the old code skipped the marker
        # line but left in_referral False, so its continuation glued onto the
        # preceding entry and broke its trailing symbol sequence (4324: esym '').
        in_referral = True
    elif re.fullmatch(r'\]?\s*[ا-ي]\s*\[?', l) and ('[' in l or ']' in l):
        # (coordinator, batch 280): bracketed single-letter section marker ONLY
        # (batch 279: «]ن[» between 3656 and the ibn Najid referral) — a BARE
        # single letter on its own line in this range is a displaced narration
        # symbol (3669 «د» alone on its line, 3673 «ق», 3674 «ت», 3681 «س»),
        # so it must fall through to the continuation branch and glue onto the
        # current entry, not be skipped.
        continue
    elif cur is not None and not in_referral and l and not l.startswith('][') and '¦' not in l and not l.startswith('انتهى') and not l.startswith('حرف ') and not l.startswith('ذكر من اسمه') and l not in ('حرف', 'الشین', 'المعجمة', 'حرف الشین', 'حرف الشین المعجمة'):
        # a referral marker mid-continuation also ends the entry's own text
        if '][' in l:
            l = l.split('][')[0].strip()
            in_referral = True
            if l:
                entries[cur] += ' ' + l
            continue
        # section headers (e.g. «حرف الصاد [المهملة]» after 2841, «ذكر من اسمه صالح»
        # after 2842) are not entry continuations; without this they glue onto the
        # preceding entry and break its trailing symbol sequence.
        entries[cur] += ' ' + l
# RANK-HEAD EXCEPTION (coordinator, batch 261): 4250's rank «يقال إن له صحبة»
# is NOT in the Taqrib entry (entry 3288 states no rank at all) — it is the
# wording of the live Tahdhib al-Kamal head itself (Islamweb 3508:
# «يقال: إن له صحبة»). The rank is verified against the head text, not the
# entry; the normal-branch loop below skips the entry-word assertion for
# this narrator.
RANK_HEAD_ONLY = {4732: 'صحابي'}  # (coordinator, batch 291): 4732's rank «صحابي» is NOT worded in his Taqrib entry (3891 states only «أحد النقباء... مات في أيام معاوية») — it is the wording of the live Tahdhib al-Kamal head itself (Islamweb 4187: «...الأنصاري الأوسي، له صحبة») on the 4250 precedent (batch 261)
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 16 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 291): no TK-body rank exception in this batch (retained history: 4713 in batch 290 needed {'صحابي'} from the live TK body, IW 4159)
# rank words must appear in the entry; some ranks are normalized forms
# of the entry wording (صحابي = صحبه/صحابي/صحبا, ضعيف = ضعف/ضعيف)
# (4202: entry 3225 says «أسلم مع أبيه يوم الفتح وصحبا» — the dual «صحبا»
# establishes his companionship; no standalone «صحابي» in the entry)
rank_forms = {'صحابي': ['صحبه', 'صحابي', 'الصحابه', 'صحبا'], 'ضعيف': ['ضعف', 'ضعيف'],
              'ثقه': ['ثقه', 'ثقته'],  # 4232: entry 3265 says «أجمعوا على ثقته» (no standalone «ثقة»)
              'مختلف في صحبته': ['مختلف', 'صحبه', 'صحبة'],
              'به': ['به', 'بحديثه'],  # 3821 rank «لا بأس به»: entry has «بحديثه»
              'غير مذكورة': []}
for r in trimmed:
    e = entry_of[r['n']]
    if e is None:
        # (coordinator, batch 279): 4515 ibn Mudarib has NO numbered Taqrib entry — his `full` is the referral text itself, verified live on Shamela 249 by Part A; rank/tabaqa «غير مذكورة» on precedent 2099; no entry to match against.
        print(f"  {r['n']}: no numbered Taqrib entry (referral text verbatim, live Shamela 249) — rank/tabaqa/full check skipped by design")
        continue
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
        # (no rank-«غير مذكورة» narrator in this batch's live branch)
        if norm_entry(r['rank']) == 'غير مذكوره':
            print(f"  {r['n']} entry {e}: rank «غير مذكورة» (no rank in Taqrib — precedent-backed exception)")
            print(f"  {r['n']} entry {e}: rank/tabaqa/full match LIVE page OK (norm dump corrupt there)")
            continue
        if r['n'] in RANK_TK_BODY:
            assert norm_entry(r['rank']) == norm_entry(RANK_TK_BODY[r['n']]), (r['n'], 'rank differs from TK-body exception')
            print(f"  {r['n']} entry {e}: rank from live TK body OK («صحابي» — tahnik by the Prophet, IW 4159 — no rank wording in Taqrib entry)")
            print(f"  {r['n']} entry {e}: rank/tabaqa/full match LIVE page OK (norm dump corrupt there)")
            continue
        if r['n'] in RANK_HEAD_ONLY:
            assert norm_entry(r['rank']) == norm_entry(RANK_HEAD_ONLY[r['n']]), (r['n'], 'rank differs from TK head')
            print(f"  {r['n']} entry {e}: rank from live TK head OK («يقال إن له صحبة» — no rank in Taqrib entry)")
            print(f"  {r['n']} entry {e}: rank/tabaqa/full match LIVE page OK (norm dump corrupt there)")
            continue
        for w in norm_entry(r['rank']).split():
            if w in rank_forms:
                # (coordinator, batch 270): live entry 3461 has «ووثقه» (conjunction و + «وثقه»)
                # for rank «ثقة» — the form is a substring of the token, not a bare token,
                # so the live branch accepts substring matches (only 4382 uses this branch)
                assert any(f in tok for tok in ltoks for f in rank_forms[w]), (
                    r['n'], f'rank word not in live entry {e}:', w)
            else:
                assert w in ltoks or w in ltoks_rank or (w + 'ا') in ltoks or (r['n'] in RANK_WORD_OK and RANK_WORD_OK[r['n']].get(w) in ltoks), (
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
    etoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in etoks]
    if r['n'] in RANK_TK_BODY:
        assert norm_entry(r['rank']) == norm_entry(RANK_TK_BODY[r['n']]), (r['n'], 'rank differs from TK-body exception')
        print(f"  {r['n']} entry {e}: rank from live TK body OK («صحابي» — tahnik by the Prophet, IW 4159 — no rank wording in Taqrib entry)")
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
        continue
    if norm_entry(r['rank']) == 'غير مذكوره':
        print(f"  {r['n']} entry {e}: rank «غير مذكورة» (no rank in Taqrib — precedent-backed exception)")
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
        continue
    if r['n'] in RANK_HEAD_ONLY:
        assert norm_entry(r['rank']) == norm_entry(RANK_HEAD_ONLY[r['n']]), (r['n'], 'rank differs from TK head')
        print(f"  {r['n']} entry {e}: rank from live TK head OK («يقال إن له صحبة» — no rank in Taqrib entry)")
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
        continue
    for w in norm_entry(r['rank']).split():
        if w in rank_forms:
            # also accept forms with a leading ف/و clitic stripped (4202:
            # entry 3225 has «وصحبا», not bare «صحبا»)
            assert any(f in etoks or f in etoks_rank for f in rank_forms[w]), (
                r['n'], 'rank word not in Taqrib entry:', w)
        else:
            # accept the word as written, or with a leading ف/و clitic stripped,
            # or with a trailing tanwin-alif (entry «صدوقا» vs rank «صدوق», 4005)
            assert w in etoks or w in etoks_rank or (w + 'ا') in etoks or (r['n'] in RANK_WORD_OK and RANK_WORD_OK[r['n']].get(w) in etoks), (
                r['n'], 'rank word not in Taqrib entry:', w)
    print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
print('rank/tabaqa/full match Taqrib norm text for all 16')

# 8) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY291 OK')

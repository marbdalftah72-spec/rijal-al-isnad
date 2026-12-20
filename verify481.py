#!/usr/bin/env python3
"""Independent coordinator verification for batch 481 (adapted from verify480.py).

Composition (survey481.md; audit_batch480 boundary confirmed verbatim):
entries 7811-7836 (26) = 16 new 7766-7781 + 10 covered (7811<-1244,
7812<-128, 7813<-1282, 7815<-1445, 7817<-1652, 7819<-799, 7821<-879,
7822<-1101, 7825<-843, 7829<-1487) + 0 deferred by name; deferred
271 (entry 7669), 272 (7689), 273 (7777), 274 (7779), 275 (7792)
all remaining, 262/270 closed in 474; 272 active, next 276; breaks
778-878 recorded here, positions in 492-495 range (423 total 456-878),
breaks 601/602 inside the range recorded earlier. Offsets TK entry-729
and IW TK+1361 (all 16); Shamela 533 (7766), 534 (7767-7779), 535
(7780-7781). Break tails (deferred entry between their entries)
preserved: 615, 643, 651, 720-730, 739, 740, 743, 744, 756, 848-852.
Expected counts: jarh 11/3/2, hadith 8/1/7, deaths 6/1/9,
relations full 109/153, displayed 60/66, dropped 49/87;
non-thabit 3 (mursal 7768; mukhtalaf 7772, 7776), none dropped.
Steps 1-7 adapted from verify480 (step 6 universe parts-first
mains-overwrite, 384 lesson; step 6c distinctive-word check, 7864 lesson,
keys widened to this batch's name head يعقوب); step 8 numbering-alert
arithmetic (5921 lesson; part B cites breaks 601/602 again after the
span, so the span scan is restricted to the span), step 9 covered/
deferred/break triangulation vs main records + audit lines + live
bodies + live Taqrib, step 10 every record vs its live body and live
Taqrib entry, step 11 counts, step 12 summary.
"""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch481.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch481_full.json', encoding='utf-8'))
EXPECTED_481 = list(range(7766, 7782))  # batch 481: 16 new 7766-7781 sequential, no vacancy  [SELF-EXCLUSION SITE 1 of 2, 324 lesson]
assert [r['n'] for r in trimmed] == EXPECTED_481
assert [r['n'] for r in full] == EXPECTED_481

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
BAD = re.compile(r'[A-Za-z]|\+|\u2014|:|\(|\)|\ufdfa|/|\ufffd|\[|\]|=|#')  # (coordinator, batch 323): `=` added — it renders as a tofu box in alert notes (batch 320 lesson, AGENTS.md); new numbering notes write «يساوي» instead; (coordinator, batch 344): `#` added — it renders as a tofu box in alert notes (batch 343 lesson, AGENTS.md); new numbering notes write deferral numbers without `#`
BRACKET_OK = set()  # (coordinator, batch 481): no brackets in any visible field (all 16 full fields clean, live Shamela 533/534/535).
COLON_OK = set()  # (coordinator, batch 481): no colon in any visible field.
PAREN_OK = set()  # (coordinator, batch 481): no parens in any visible field (scan_batch 481 paren 0).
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
            if ch in '()':
                # parens: allowed only in the one documented full field
                if (top, n, field) in PAREN_OK:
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
widths = []
for r in trimmed:
    s = 'أشهر سلسلة يمر بها ـ ' + r['chain_title']
    w = d.textlength(s, font=font, direction='rtl', language='ar')
    widths.append((w, r['n']))
worst = max(widths)
print('max chain-title width:', worst, '(limit 1460)')
# (coordinator, batch 457): DISCOVERY RUN — widest title measured below; WIDTH_OK filled after.
WIDTH_OK = set()  # (coordinator, batch 481): widest chain title 1309.34px at 7778, under the 1460 limit (see audit).
over = [(w, n) for w, n in widths if w >= 1460 and n not in WIDTH_OK]
assert not over, ('unexpected chain-title overflow:', over)

# 3) hi correctness + gauge
for r in trimmed:
    assert r['chain'][r['hi']] == r['name'], (r['n'], r['chain'], r['hi'])
    assert r['gauge'] == 0
print('hi + gauge OK for all 16')

# 4) Computed dropped names must be documented by name in the narrator's alerts
# (batch 236 researchers recorded drops in the «القطع 6 زائد 6» alert, not in _trim.json files)
# SAME-PERSON MATCHER (coordinator, batch 301): the Part researchers abbreviated
# some box names (kunya dropped, middle link dropped, trailing nisba dropped —
# 7 forms: 4868 «أحمد بن عبد الله بن عبد الرزاق» / «أبو زرعة عبد الرحمن بن
# عمرو» / «أبو حاتم محمد بن إدريس»; 4875 «عبد الله بن أحمد بن أبي مسرة» /
# «محمد بن أيوب بن الضريس الرازي»; 4878 «عبد الأعلى بن مسهر» / «أحمد بن عمير
# بن يوسف بن جوصى» / «عبد الله بن أبي داود»; full forms preserved in the
# archive). A trimmed name therefore matches a full name when one's tokens
# are a subsequence of the other's; dropped = full names with no trimmed match.
def norm_drop_name(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    # (assembler, batch 342): map بن -> ابن as step 6's norm() does, so
    # 5553's chain head «نافع مولى ابن عمر» matches its box name «نافع مولى
    # جده عبد الله بن عمر» (same person, fuller box form)
    x = ' '.join(('ابن' if t == 'بن' else t) for t in x.split())
    return re.sub(r'\s+', ' ', x).strip()
def _subseq(short, long_):
    it = iter(long_)
    return all(any(t == s for t in it) for s in short)
def same_person(a, b):
    ta, tb = norm_drop_name(a).split(), norm_drop_name(b).split()
    return ta == tb or _subseq(ta, tb) or _subseq(tb, ta)
def find_match(name, names):
    for n in names:
        if same_person(name, n):
            return n
    return None
for t, f in zip(trimmed, full):
    notes = ' '.join(a.get('note', '') for a in t['alerts'])
    notes_n = norm_drop_name(notes)
    for kind in ('shuyukh', 'talamid'):
        tn = [y['name'] for y in t[kind]]
        fn = [y['name'] for y in f[kind]]
        for dropped in sorted(n for n in fn if not find_match(n, tn)):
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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 481): non-thabit 3 (mursal 7768 father; mukhtalaf 7772, 7776) all displayed, none dropped.
for t, f in zip(trimmed, full):
    for x in f['shuyukh'] + f['talamid']:
        # 'aqran' entries in the full lists live in the trimmed aqran field, not the boxes (no aqran relations in batch 312)
        if x['status'] == 'aqran' and x['name'] in (t.get('aqran') or []):
            continue
        # retained precedent — empty shuyukh box; his mukhtalaf shaykh
        # Muhammad ibn Habib al-Misri is documented by name in the alerts
        if t['n'] == 4298 and x['name'] == 'محمد بن حبيب المصري':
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
            # same-person match (batch 301): box names may be abbreviated forms
            names = [y['name'] for y in t['shuyukh'] + t['talamid']]
            assert find_match(x['name'], names), (t['n'], 'dropped non-thabit', x)
    full_boxes = {y['name'] for y in f['shuyukh'] + f['talamid']} | {t['name']}
    trim_boxes = {y['name'] for y in t['shuyukh'] + t['talamid']} | {t['name']}
    # Batch 261: chain members are expected in the narrator's own full lists;
    # documented exceptions (if any) are listed in the audit log and added here
    # by the coordinator after reading the part reports (e.g. a chain passing
    # through a grandfather/grandson outside the boxes, as in 4214/4216/4226).
    # Companions' chains start from the narrator (empty shuyukh box).
    exempt_chain = set()  # (coordinator, batch 457): DISCOVERY RUN — filled only if a chain head outside the boxes needs an exception after reading the part reports.
    for c in t['chain']:
        if find_match(c, full_boxes) and not find_match(c, exempt_chain):
            assert find_match(c, trim_boxes), (t['n'], 'chain member dropped by trim', c)
print(f'non-thabit dropped (all documented by name in alerts): {sorted(DROPPED_NONTHABIT_OK)}; no chain member dropped by trim')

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
ALLOWED_DUPES = set()  # (coordinator, batch 481): no duplicate-name pair.
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
# (coordinator, batch 481; 384 lesson): universe built parts-first,
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch481.json and any batch481_part*.json). SELF-EXCLUSION SITE 2 of 2 in code
# (324 lesson): this prior list feeds exact-name, token-subsequence and
# distinctive-word checks; header/EXPECTED_481 above is the first site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) == 481:
            continue
        _is_part = '_part' in path
        if (_pass == 'part') != _is_part:
            continue
        dd = json.load(open(path, encoding='utf-8'))
        items = dd.items() if isinstance(dd, dict) else [(r.get('n'), r) for r in dd if isinstance(r, dict)]
        for n, nn in items:
            try:
                nn_n = int(n)
            except Exception:
                continue
            if isinstance(nn, dict) and nn.get('name'):
                _universe[nn_n] = nn
for nn_n, nn in sorted(_universe.items()):
    prior.add(norm(nn['name']))
    prior_records.append((nn_n, norm(nn['name']).split(), norm(nn.get('full', '')).split()))
print('coverage universe records (parts-first mains-overwrite):', len(prior_records))
for r in trimmed:
    # (coordinator, batch 279): 4539 «عبد الله بن ميمون» shares the normalized name with 1192 (القداح) BY DESIGN — distinct Taqrib entries (3654 vs 3653), differing full fields («عبد الله بن ميمون بن داود القداح المخزومي المكي» vs «عبد الله ابن ميمون شيخ لإبراهيم ابن عبد السلام ... هو عندي القداح الذي قبله») and independent numbered TK tarjamas (3604 vs 3603); tamyiz precedent (batch 256).
    if r['n'] == 4539 and norm(r['name']) == 'عبد الله ابن ميمون':
        continue
    # (coordinator, batch 289): 4699 «عبد الرحمن بن حميد» (al-Ru'asi, Taqrib
    # entry 3858) shares the normalized name with 890 (ibn Abd al-Rahman ibn
    # Awf, Taqrib entry 3857) BY DESIGN — distinct entries, differing full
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
    # (coordinator, batch 303): 4925 «عبد الغفار بن داود» shares the exact name
    # with 1342 (ibn Dawud ibn Mihran, Taqrib entry 4136) BY DESIGN — distinct
    # entries (4137 تمييز vs 4136), differing full fields, independent numbered
    # TK tarjamas (3487 vs 3486, live IW 4470 vs 4469); tamyiz precedent (batch 256).
    if r['n'] == 4925 and norm(r['name']) == 'عبد الغفار بن داود':
        continue
    # (rebuild, batch 359): the stale-358 exception for 5812 that stood here
    # is REMOVED — the 358 rebuild has landed (5314 no longer in
    # data/batch358.json; it is 5812 here only), so no exception is needed.
    # (coordinator, batch 373): 6042 «قيس بن مسلم» المذحجي shares the
    # normalized name with 723 «قيس بن مسلم» الجدلي BY DESIGN — distinct
    # Taqrib entries 5592/5591, differing full fields («قيس ابن مسلم المذحجي»
    # vs «قيس بن مسلم الجدلي العدواني أبو عمرو الكوفي»), independent numbered
    # TK tarjamas 4922/4921 (live IW 6045/6044); 723's own alert «التمييز عن
    # قيس بن مسلم المذحجي» states the distinction; tamyiz precedent (batch 256).
    if r['n'] == 6042 and norm(r['name']) == 'قيس ابن مسلم':
        continue
    # (coordinator, batch 395): 6381 «محمد بن عبد الله بن الزبير» (Taqrib entry 6018) shares the normalized name with 1260 (ibn Umar ibn Dirham, Taqrib entry 6017) BY DESIGN — distinct entries, differing full fields («محمد ابن عبد الله ابن الزبير زعم ابن حنزابه أن أبا داود روى عنه فلعله من الحادية عشرة د» vs «محمد ابن عبد الله ابن الزبير ابن عمر ابن درهم الأسدي أبو أحمد الزبيري الكوفي ثقة ثبت إلا أنه قد يخطىء في حديث الثوري من التاسعة مات سنة ثلاث ومائتين ع»), independent numbered TK tarjamas (5344 vs 5343, live IW 6505 vs 6504); tamyiz precedent (batch 256).
    if r['n'] == 6381 and norm(r['name']) == 'محمد ابن عبد الله ابن الزبير':
        continue
    # (coordinator, batch 453): 7318 «هارون بن سعد» (Taqrib entry 7228) and
    # 7319 «هارون بن سعد» (Taqrib entry 7229) share the normalized name with
    # 7317 (batch452, entry 7227) BY DESIGN — three distinct men, three
    # consecutive Taqrib entries, three independent numbered TK tarjamas
    # (6512 vs 6513 vs 6514, live IW 7798 vs 7799 vs 7800), differing full
    # fields («هارون بن سعد العجلي أو الجعفي الكوفي الأعور صدوق رمي بالرفض»
    # vs «هارون بن سعد صاحب راية علي كوفي مجهول من الثالثة تمييز» vs
    # «هارون بن سعد المدني مولى قريش مقبول من السابعة تمييز»), each marked
    # تمييز in Taqrib itself; mutual tamyiz alerts in 7318/7319 (survey453.md
    # §82/§83/§98); tamyiz precedent (batch 256). Adjudicated by DIRECT READ
    # of record 7317 in data/batch452.json + audit_batch452.md line 26.
    if r['n'] in (7318, 7319) and norm(r['name']) == 'هارون ابن سعد':
        continue
    # (coordinator, batch 456): 7380 «هشام بن يوسف» السلمي الحمصي نزيل واسط
    # shares the normalized name with 1270 «هشام بن يوسف» الصنعاني أبي عبد
    # الرحمن القاضي BY DESIGN — distinct Taqrib entries (7310 vs 7309),
    # differing full fields («هشام بن يوسف السلمي الحمصي نزيل واسط القاضي
    # مقبول من الخامسة س» vs «هشام بن يوسف الصنعاني أبو عبد الرحمن القاضي»),
    # independent numbered TK tarjamas (6593 vs 6592, live IW 7887 vs 7886);
    # 7380's own alert «تمييز عن هشام بن يوسف الصنعاني» states the
    # distinction; tamyiz precedent (batch 256). Adjudicated by DIRECT READ
    # of record 1270 in data/batch79.json (also in validate_batch.py's
    # NAME_DUPE_OK).
    if r['n'] == 7380 and norm(r['name']) == 'هشام ابن يوسف':
        continue
    assert norm(r['name']) not in prior, ('ALREADY COVERED', r['n'], r['name'])
print('no duplicates; no narrator already covered in earlier batches')
# 6b) Token-subsequence coverage check (coordinator, batch 379/380/382): exact-name
# matching misses duplicates whose old record is abbreviated (1678), named by a
# laqab alone (102 «بندار»), or differs by a suffix (1425 vs «الهاشمي» 6183).
# Flag any prior record whose normalized name tokens form a subsequence of a new
# record's name or full tokens; every flagged pair below was reviewed by the
# coordinator and is a DIFFERENT person (not a duplicate). Any NEW flag stops
# the script for human review.
def subseq(short, long_):
    it = iter(long_)
    return all(any(t == s for t in it) for s in short)
SUBSEQ_ALLOW = {(7771, 524), (7779, 598), (7781, 1135), (7781, 7580), (7770, 508), (7773, 363), (7777, 6728), (7781, 273), (7779, 263), (7772, 31), (7771, 4373), (7777, 6730), (7778, 6350), (7779, 185), (7777, 7678), (7781, 262), (7779, 1145), (7781, 580)}  # (coordinator, batch 481): 18 flags, ALL DIFFERENT by direct read of prior MAIN records (395 rule): (7770,508) Abd Allah ibn Abi Talha, his brother/relative (batch32); (7771,524) Abd al-Rahman ibn Abd al-Qari, great-uncle (batch33); (7771,4373) Abd Allah ibn Abd al-Qari, grandfather (batch269); (7772,31) Ata ibn Abi Rabah, his father (batch2); (7773,363) Amr ibn Umayya al-Damri, great-grandfather (batch23); (7777,6728) Mujammi ibn Jariya, great-uncle (batch416); (7777,6730) Mujammi ibn Yazid, his father (batch416); (7777,7678) Yazid ibn Jariya, relative (batch475); (7778,6350) Muhammad ibn Tahla, his father (batch392); (7779,185) Abd ibn Humayd, another man via Humayd tokens in full (batch12); (7779,263) Abd al-Rahman ibn Awf, ancestor (batch17); (7779,598) Humayd ibn Abd al-Rahman ibn Awf, relative (batch37); (7779,1145) Muhammad ibn Humayd, another man (batch71); (7781,262) al-Zubayr ibn al-Awwam, ancestor (batch17); (7781,273) Abd Allah ibn al-Zubayr, ancestor (batch18); (7781,580) Abbad ibn Abd Allah ibn al-Zubayr, grandfather (batch36); (7781,1135) Abbad ibn al-Awwam, another man (batch70); (7781,7580) Yahya ibn Abbad, his father (batch469).
found_subseq = set()
for r in trimmed:
    nt = norm(r['name']).split()
    ft = norm(r['full']).split()
    for pn, pt, _ in prior_records:
        if len(pt) >= 2 and (subseq(pt, nt) or subseq(pt, ft)):
            found_subseq.add((r['n'], pn))
        elif len(pt) == 1 and pt[0] in nt:
            found_subseq.add((r['n'], pn))
assert found_subseq <= SUBSEQ_ALLOW, ('NEW SUBSEQUENCE COVERAGE CANDIDATE — review before writing', sorted(found_subseq - SUBSEQ_ALLOW))
print('token-subsequence coverage check OK (candidates reviewed:', sorted(found_subseq), ')')

# 6c) Distinctive-word coverage check (coordinator, batch 481; 7864<-413
# lesson): a prior record sharing a RARE name token (document frequency
# <= 5 in universe names) with a new record's name AND containing one of
# this batch's name head (يعقوب)
# is flagged for direct-read adjudication; relatives (son/father) are
# the expected hits, a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = set()  # (coordinator, batch 481): 0 flags — rare tokens القعقاع/ماهان/القاص/طحلاء occur in no prior يعقوب record.
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('يعقوب', 'ابن', 'ابو', 'ابي') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if 'يعقوب' in _pt and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7814-7836 new of 7811-7836; 10 covered; 0 deferred in range; breaks 778-878 in 492-495 range)
entry_of = {7766: 7814, 7767: 7816, 7768: 7818, 7769: 7820, 7770: 7823, 7771: 7824, 7772: 7826, 7773: 7827, 7774: 7828, 7775: 7830, 7776: 7831, 7777: 7832, 7778: 7833, 7779: 7834, 7780: 7835, 7781: 7836}  # batch 481: entries 7811-7836 = 16 new + 10 covered + 0 deferred; Shamela 533 (7766), 534 (7767-7779), 535 (7780-7781); deferrals 272 active, next 276.
LIVE_ENTRIES = {}  # (coordinator, batch 481): norm dump parses all 16 entries cleanly (discovery-checked); live sh_533/sh_534/sh_535 checked again in step 10.
LIVE_SYMBOLS = {}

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
# (assembler, batch 360): 'ف' added - it is a Taqrib narration-symbol
# letter («فق» = Ibn Maja in al-Tafsir, as in entry 5347 «مد فق» vs the
# dump's glued «مدفق»); without it the trailing «فق» was not stripped
# and step 7 failed 5839 with a false «tokens not in entry» error.
SYM = set('بخمدتسقعكن4ف')
def split_symbols(toks):
    sym, i = [], len(toks)
    while i > 0 and toks[i-1] and all(c in SYM for c in toks[i-1]):
        sym.append(toks[i-1]); i -= 1
    sym.reverse()
    return toks[:i], ''.join(sym)
entries = {}  # (coordinator, batch 420): dict of LISTS — no duplicated Taqrib entry number in this batch (6508's duplication was a 417/418 matter); step 7 selects the candidate by token overlap.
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
        entries.setdefault(cur, []).append(txt)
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
        entries.setdefault(cur, []).append(mm.group(2))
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
    elif cur is not None and not in_referral and l and not l.startswith('][') and '¦' not in l and not l.startswith('انتهى') and not l.startswith('حرف ') and not l.startswith('باب ') and not l.startswith('ذكر من اسمه') and l not in ('حرف', 'الشین', 'المعجمة', 'حرف الشین', 'حرف الشین المعجمة'):
        # a referral marker mid-continuation also ends the entry's own text
        if '][' in l:
            l = l.split('][')[0].strip()
            in_referral = True
            if l:
                entries[cur][-1] += ' ' + l
            continue
        # section headers (e.g. «حرف الصاد [المهملة]» after 2841, «ذكر من اسمه صالح»
        # after 2842) are not entry continuations; without this they glue onto the
        # preceding entry and break its trailing symbol sequence.
        # (assembler, batch 360): «باب الغين المعجمة ]كذا في الأصل[» between
        # entries 5343 and 5344 glued onto 5343 and broke its esym ('' instead
        # of 'بخ4') - «باب » headers are excluded the same way as «حرف ».
        # preceding entry and break its trailing symbol sequence.
        entries[cur][-1] += ' ' + l
# RANK-HEAD EXCEPTION (coordinator, batch 261): 4250's rank «يقال إن له صحبة»
# is NOT in the Taqrib entry (entry 3288 states no rank at all) — it is the
# wording of the live Tahdhib al-Kamal head itself (Islamweb 3508:
# «يقال: إن له صحبة»). The rank is verified against the head text, not the
# entry; the normal-branch loop below skips the entry-word assertion for
# this narrator.
RANK_HEAD_ONLY = {}  # (coordinator, batch 481): no occurrence / every rank worded in its Taqrib entry (live sh_533/sh_534/sh_535).
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 481): no occurrence / every rank worded in its Taqrib entry (live sh_533/sh_534/sh_535).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 481): no occurrence / every rank worded in its Taqrib entry (live sh_533/sh_534/sh_535).
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 481): no occurrence / every rank worded in its Taqrib entry (live sh_533/sh_534/sh_535).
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
            print(f"  {r['n']} entry {e}: rank from live TK body OK («{RANK_TK_BODY[r['n']]}» — no rank wording in Taqrib entry)")
            print(f"  {r['n']} entry {e}: rank/tabaqa/full match LIVE page OK (norm dump corrupt there)")
            continue
        if r['n'] in RANK_HEAD_ONLY:
            assert norm_entry(r['rank']) == norm_entry(RANK_HEAD_ONLY[r['n']]), (r['n'], 'rank differs from TK head')
            print(f"  {r['n']} entry {e}: rank from live TK head OK («له صحبة» IW 8311 — no rank in Taqrib entry)")
            print(f"  {r['n']} entry {e}: rank/tabaqa/full match LIVE page OK (norm dump corrupt there)")
            continue
        if r['n'] in RANK_DIFF_COMPANIONSHIP:
            assert norm_entry(r['rank']) == norm_entry(RANK_DIFF_COMPANIONSHIP[r['n']]), (r['n'], 'rank differs from disputed-companionship exception')
            print(f"  {r['n']} entry {e}: rank EXCEPTION «مختلف في صحبته» OK (disputed companionship — 11-narrator precedent)")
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
    ftoks, fsym = split_symbols(norm_entry(r['full']).split())
    # (coordinator, batch 420): no duplicated Taqrib entry number in this
    # batch — every entry maps to a single norm-dump text; the min() below
    # simply selects that one candidate (retained from the 418 structure).
    def _score(txt):
        et, es = split_symbols(norm_entry(txt).split())
        miss = [t for t in ftoks if t not in et]
        return (len(miss), 0 if es == fsym else 1)
    best_txt = min(entries[e], key=_score)
    etoks, esym = split_symbols(norm_entry(best_txt).split())
    # body tokens of the full field must be contained in the entry body,
    # and the narration-symbol letter sequence must match exactly
    # (grouping/spacing of symbols differs between dump and live page)
    missing = [t for t in ftoks if t not in etoks]
    assert not missing, (r['n'], 'full has tokens not in Taqrib entry:', missing[:5])
    assert fsym == esym, (r['n'], 'symbol sequence differs:', fsym, 'vs', esym)
    etoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in etoks]
    if r['n'] in RANK_TK_BODY:
        assert norm_entry(r['rank']) == norm_entry(RANK_TK_BODY[r['n']]), (r['n'], 'rank differs from TK-body exception')
        print(f"  {r['n']} entry {e}: rank from live TK body OK («{RANK_TK_BODY[r['n']]}» — no rank wording in Taqrib entry)")
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
        continue
    if norm_entry(r['rank']) == 'غير مذكوره':
        print(f"  {r['n']} entry {e}: rank «غير مذكورة» (no rank in Taqrib — precedent-backed exception)")
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
        continue
    if r['n'] in RANK_HEAD_ONLY:
        assert norm_entry(r['rank']) == norm_entry(RANK_HEAD_ONLY[r['n']]), (r['n'], 'rank differs from TK head')
        print(f"  {r['n']} entry {e}: rank from live TK head OK («له صحبة» IW 8311 — no rank in Taqrib entry)")
        print(f"  {r['n']} entry {e}: rank/tabaqa/full match Taqrib text OK")
        continue
    if r['n'] in RANK_DIFF_COMPANIONSHIP:
        assert norm_entry(r['rank']) == norm_entry(RANK_DIFF_COMPANIONSHIP[r['n']]), (r['n'], 'rank differs from disputed-companionship exception')
        print(f"  {r['n']} entry {e}: rank EXCEPTION «مختلف في صحبته» OK (disputed companionship — entry says «يقال له صحبة», Ibn Hibban in al-Thiqat al-Tabi'in — 11-narrator precedent)")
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


# 8) Numbering-alert arithmetic (5921 lesson): TK/IW inside every numbering
# alert = entry minus/plus the live offset; head numbers, prev/next entry,
# covered + deferred citations, and all 423 break phrases (456-878) checked
# arithmetically. MAP from survey481.md table (live heads + live Taqrib
# sh_533/sh_534/sh_535). Part B cites breaks 601/602 again after the span,
# so the break scan below is restricted to the span itself.
MAP = {7766: (7814, 7085, 8446, 533, 729, 1361), 7767: (7816, 7087, 8448, 534, 729, 1361), 7768: (7818, 7089, 8450, 534, 729, 1361), 7769: (7820, 7091, 8452, 534, 729, 1361), 7770: (7823, 7094, 8455, 534, 729, 1361), 7771: (7824, 7095, 8456, 534, 729, 1361), 7772: (7826, 7097, 8458, 534, 729, 1361), 7773: (7827, 7098, 8459, 534, 729, 1361), 7774: (7828, 7099, 8460, 534, 729, 1361), 7775: (7830, 7101, 8462, 534, 729, 1361), 7776: (7831, 7102, 8463, 534, 729, 1361), 7777: (7832, 7103, 8464, 534, 729, 1361), 7778: (7833, 7104, 8465, 534, 729, 1361), 7779: (7834, 7105, 8466, 534, 729, 1361), 7780: (7835, 7106, 8467, 535, 729, 1361), 7781: (7836, 7107, 8468, 535, 729, 1361)}  # n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert (_tko is None or _e - _tko == _tk) and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {7811: 1244, 7812: 128, 7813: 1282, 7815: 1445, 7817: 1652, 7819: 799, 7821: 879, 7822: 1101, 7825: 843, 7829: 1487}  # batch 481: 10 covered entries in range
DEFERRED_CLOSED = {7502: 262, 7627: 270}  # 262 closed covered by 7657; 270 closed new as 7663 (both in 474)
DEFERRED_BOUNDARY = {7669: 271, 7689: 272, 7777: 273, 7779: 274, 7792: 275}  # 271/272/273/274/275 all remaining (273-275 cited in part D notes only); 272 active, next 276
BREAKS = {
          456: (6938, 6421, 6422),
          457: (6940, 6422, 6423),
          458: (6948, 6428, 6429),
          459: (6953, 6432, 6433),
          460: (6964, 6442, 6443),
          461: (6967, 6444, 6445),
          462: (6981, 6457, 6458),
          463: (6992, 6467, 6468),
          464: (7018, 6493, 6494),
          465: (7019, 6493, 6494),
          466: (7031, 6504, 6505),
          467: (7042, 6513, 6514),
          468: (7055, 6525, 6526),
          469: (7093, 6562, 6563),
          470: (7094, 6562, 6563),
          471: (7096, 6562, 6563),
          472: (7110, 6577, 6578),
          473: (7122, 6589, 6590),
          474: (7163, 6631, 6632),
          475: (7168, 6635, 6636),
          476: (7169, 6635, 6636),
          477: (7170, 6636, 6637),
          478: (7172, 6637, 6638),
          479: (7186, 6650, 6651),
          480: (7194, 6657, 6658),
          481: (7195, 6657, 6658),
          482: (7196, 6657, 6658),
          483: (7197, 6657, 6658),
          484: (7198, 6657, 6658),
          485: (7224, 6684, 6685),
          486: (7238, 6698, 6699),
          487: (7249, 6708, 6709),
          488: (7279, 6737, 6738),
          489: (7280, 6737, 6738),
          490: (7286, 6742, 6743),
          491: (7313, 6768, 6769),
          492: (7314, 6768, 6769),
          493: (7315, 6768, 6769),
          494: (7321, 6773, 6774),
          495: (7331, 6784, 6785),
          496: (7364, 6816, 6817),
          497: (7365, 6816, 6817),
          498: (7402, 6853, 6854),
          499: (7403, 6853, 6854),
          500: (7428, 6877, 6878),
          501: (7454, 6902, 6903),
          502: (7470, 6918, 6919),
          503: (7473, 6920, 6921),
          504: (7490, 6934, 6935),
          505: (7495, 6938, 6939),
          506: (7503, 6945, 6946),
          507: (7514, 6955, 6956),
          508: (7516, 6956, 6957),
          509: (7525, 6964, 6965),
          510: (7586, 7027, 7028),
          511: (7587, 7027, 7028),
          512: (7588, 7027, 7028),
          513: (7589, 7027, 7028),
          514: (7590, 7027, 7028),
          515: (7591, 7027, 7028),
          516: (7596, 7030, 7031),
          517: (7624, 7058, 7059),
          518: (7636, 7071, 7072),
          519: (7638, 7072, 7073),
          520: (7654, 7088, 7089),
          521: (7675, 7108, 7109),
          522: (7688, 7120, 7121),
          523: (7694, 7125, 7126),
          524: (7781, 7212, 7213),
          525: (7789, 7219, 7220),
          526: (7795, 7224, 7225),
          527: (7803, 7231, 7232),
          528: (7835, 7263, 7264),
          529: (7846, 7272, 7273),
          530: (7847, 7272, 7273),
          531: (7850, 7275, 7276),
          532: (7871, 7296, 7297),
          533: (7874, 7298, 7299),
          534: (7885, 7307, 7309),
          535: (7890, 7312, 7313),
          536: (7894, 7315, 7316),
          537: (7907, 7327, 7329),
          538: (7927, 7346, 7347),
          539: (7928, 7346, 7347),
          540: (7929, 7346, 7347),
          541: (7931, 7347, 7348),
          542: (7936, 7352, 7353),
          543: (7937, 7352, 7353),
          544: (7976, 7391, 7392),
          545: (7980, 7394, 7395),
          546: (8005, 7418, 7419),
          547: (8006, 7418, 7419),
          548: (8011, 7422, 7423),
          549: (8013, 7423, 7424),
          550: (8014, 7423, 7424),
          551: (8018, 7426, 7427),
          552: (8045, 7452, 7453),
          553: (8060, 7466, 7467),
          554: (8061, 7466, 7467),
          555: (8062, 7466, 7467),
          556: (8072, 7475, 7476),
          557: (8075, 7477, 7478),
          558: (8076, 7477, 7478),
          559: (8083, 7482, 7483),
          560: (8094, 7492, 7493),
          561: (8104, 7501, 7502),
          562: (8118, 7515, 7516),
          563: (8131, 7528, 7529),
          564: (8144, 7540, 7541),
          565: (8146, 7542, 7543),
          566: (8164, 7561, 7562),
          567: (8165, 7561, 7562),
          568: (8168, 7563, 7564),
          569: (8170, 7564, 7565),
          570: (8180, 7573, 7574),
          571: (8185, 7577, 7578),
          572: (8192, 7584, 7585),
          573: (8199, 7590, 7591),
          574: (8240, 7632, 7633),
          575: (8243, 7634, 7635),
          576: (8247, 7637, 7638),
          577: (8252, 7641, 7642),
          578: (8292, 7681, 7682),
          579: (8293, 7681, 7682),
          580: (8296, 7682, 7683),
          581: (8325, 7711, 7712),
          582: (8335, 7720, 7721),
          583: (8343, 7727, 7728),
          584: (8357, 7740, 7741),
          585: (8363, 7745, 7746),
          586: (8365, 7746, 7747),
          587: (8377, 7757, 7758),
          588: (8378, 7757, 7758),
          589: (8386, 7764, 7765),
          590: (8391, 7768, 7769),
          591: (8396, 7772, 7773),
          592: (8400, 7775, 7776),
          593: (8406, 7782, 7783),
          594: (8413, 7788, 7789),
          595: (8420, 7795, 7796),
          596: (8421, 7795, 7796),
          597: (8422, 7795, 7796),
          598: (8424, 7796, 7797),
          599: (8425, 7796, 7797),
          600: (8430, 7800, 7801),
          601: (8443, 7812, 7813),
          602: (8445, 7813, 7814),
          603: (8471, 7838, 7839),
          604: (8472, 7838, 7839),
          605: (8476, 7841, 7842),
          606: (8479, 7843, 7844),
          607: (8487, 7850, 7851),
          608: (8489, 7851, 7852),
          609: (8493, 7854, 7855),
          610: (8498, 7858, 7859),
          611: (8499, 7858, 7859),
          612: (8512, 7870, 7871),
          613: (8520, 7877, 7878),
          614: (8541, 7898, 7899),
          615: (8557, 7914, 7916),
          616: (8561, 7918, 7919),
          617: (8565, 7921, 7922),
          618: (8567, 7922, 7923),
          619: (8568, 7922, 7923),
          620: (8572, 7925, 7926),
          621: (8573, 7925, 7926),
          622: (8574, 7925, 7926),
          623: (8575, 7925, 7926),
          624: (8576, 7925, 7926),
          625: (8577, 7925, 7926),
          626: (8578, 7925, 7926),
          627: (8580, 7926, 7927),
          628: (8581, 7926, 7927),
          629: (8587, 7931, 7932),
          630: (8588, 7931, 7932),
          631: (8589, 7931, 7932),
          632: (8591, 7932, 7933),
          633: (8592, 7932, 7933),
          634: (8593, 7932, 7933),
          635: (8594, 7932, 7933),
          636: (8596, 7933, 7934),
          637: (8598, 7934, 7935),
          638: (8599, 7934, 7935),
          639: (8600, 7934, 7935),
          640: (8601, 7934, 7935),
          641: (8602, 7934, 7935),
          642: (8605, 7936, 7937),
          643: (8606, 7936, 7938),
          644: (8608, 7938, 7939),
          645: (8609, 7938, 7939),
          646: (8611, 7939, 7940),
          647: (8612, 7939, 7940),
          648: (8613, 7939, 7940),
          649: (8614, 7939, 7940),
          650: (8615, 7939, 7940),
          651: (8617, 7940, 7942),
          652: (8619, 7942, 7943),
          653: (8620, 7942, 7943),
          654: (8621, 7942, 7943),
          655: (8623, 7943, 7944),
          656: (8624, 7943, 7944),
          657: (8625, 7943, 7944),
          658: (8626, 7943, 7944),
          659: (8627, 7943, 7944),
          660: (8628, 7943, 7944),
          661: (8629, 7943, 7944),
          662: (8631, 7944, 7945),
          663: (8632, 7944, 7945),
          664: (8636, 7947, 7948),
          665: (8637, 7947, 7948),
          666: (8638, 7947, 7948),
          667: (8640, 7948, 7949),
          668: (8641, 7948, 7949),
          669: (8642, 7948, 7949),
          670: (8643, 7948, 7949),
          671: (8644, 7948, 7949),
          672: (8645, 7948, 7949),
          673: (8646, 7948, 7949),
          674: (8647, 7948, 7949),
          675: (8649, 7949, 7950),
          676: (8650, 7949, 7950),
          677: (8652, 7950, 7951),
          678: (8653, 7950, 7951),
          679: (8654, 7950, 7951),
          680: (8656, 7951, 7952),
          681: (8657, 7951, 7952),
          682: (8660, 7953, 7954),
          683: (8661, 7953, 7954),
          684: (8662, 7953, 7954),
          685: (8665, 7955, 7956),
          686: (8666, 7955, 7956),
          687: (8667, 7955, 7956),
          688: (8668, 7955, 7956),
          689: (8673, 7960, 7961),
          690: (8675, 7961, 7962),
          691: (8676, 7961, 7962),
          692: (8678, 7962, 7963),
          693: (8679, 7962, 7963),
          694: (8680, 7962, 7963),
          695: (8682, 7963, 7964),
          696: (8683, 7963, 7964),
          697: (8684, 7963, 7964),
          698: (8685, 7963, 7964),
          699: (8686, 7963, 7964),
          700: (8687, 7963, 7964),
          701: (8691, 7966, 7967),
          702: (8694, 7968, 7969),
          703: (8695, 7968, 7969),
          704: (8704, 7976, 7977),
          705: (8710, 7981, 7982),
          706: (8717, 7988, 7989),
          707: (8718, 7988, 7989),
          708: (8720, 7989, 7990),
          709: (8724, 7992, 7993),
          710: (8729, 7996, 7997),
          711: (8730, 7996, 7997),
          712: (8732, 7997, 7998),
          713: (8733, 7997, 7998),
          714: (8734, 7997, 7998),
          715: (8735, 7997, 7998),
          716: (8738, 7999, 8000),
          717: (8742, 8002, 8003),
          718: (8743, 8002, 8003),
          719: (8744, 8002, 8003),
          720: (8747, 8004, 8006),
          721: (8748, 8004, 8006),
          722: (8749, 8004, 8006),
          723: (8750, 8004, 8006),
          724: (8751, 8004, 8006),
          725: (8752, 8004, 8006),
          726: (8753, 8004, 8006),
          727: (8754, 8004, 8006),
          728: (8755, 8004, 8006),
          729: (8756, 8004, 8006),
          730: (8757, 8004, 8006),
          731: (8759, 8006, 8007),
          732: (8762, 8008, 8009),
          733: (8763, 8008, 8009),
          734: (8764, 8008, 8009),
          735: (8768, 8011, 8012),
          736: (8769, 8011, 8012),
          737: (8773, 8014, 8015),
          738: (8775, 8015, 8016),
          739: (8778, 8017, 8019),
          740: (8779, 8017, 8019),
          741: (8781, 8019, 8020),
          742: (8784, 8021, 8022),
          743: (8786, 8022, 8024),
          744: (8787, 8022, 8024),
          745: (8789, 8024, 8025),
          746: (8790, 8024, 8025),
          747: (8791, 8024, 8025),
          748: (8792, 8024, 8025),
          749: (8793, 8024, 8025),
          750: (8794, 8024, 8025),
          751: (8795, 8024, 8025),
          752: (8796, 8024, 8025),
          753: (8798, 8025, 8026),
          754: (8800, 8026, 8027),
          755: (8801, 8026, 8027),
          756: (8803, 8027, 8029),
          757: (8805, 8029, 8030),
          758: (8807, 8030, 8031),
          759: (8810, 8032, 8033),
          760: (8811, 8032, 8033),
          761: (8815, 8035, 8036),
          762: (8816, 8035, 8036),
          763: (8822, 8040, 8041),
          764: (8823, 8040, 8041),
          765: (8827, 8043, 8044),
          766: (8828, 8043, 8044),
          767: (8830, 8044, 8045),
          768: (8831, 8044, 8045),
          769: (8832, 8044, 8045),
          770: (8834, 8045, 8046),
          771: (8835, 8045, 8046),
          772: (8836, 8045, 8046),
          773: (8839, 8047, 8048),
          774: (8840, 8047, 8048),
          775: (8841, 8047, 8048),
          776: (8844, 8049, 8050),
          777: (8845, 8049, 8050),
          778: (8829, 8043, 8044),
          779: (8851, 8053, 8054),
          780: (8852, 8053, 8054),
          781: (8854, 8054, 8055),
          782: (8855, 8054, 8055),
          783: (8857, 8055, 8056),
          784: (8858, 8055, 8056),
          785: (8859, 8055, 8056),
          786: (8862, 8057, 8058),
          787: (8864, 8058, 8059),
          788: (8865, 8058, 8059),
          789: (8867, 8059, 8060),
          790: (8868, 8059, 8060),
          791: (8869, 8059, 8060),
          792: (8871, 8060, 8061),
          793: (8874, 8062, 8063),
          794: (8876, 8063, 8064),
          795: (8877, 8063, 8064),
          796: (8878, 8063, 8064),
          797: (8879, 8063, 8064),
          798: (8880, 8063, 8064),
          799: (8881, 8063, 8064),
          800: (8882, 8063, 8064),
          801: (8883, 8063, 8064),
          802: (8884, 8063, 8064),
          803: (8885, 8063, 8064),
          804: (8886, 8063, 8064),
          805: (8889, 8065, 8066),
          806: (8890, 8065, 8066),
          807: (8893, 8067, 8068),
          808: (8894, 8067, 8068),
          809: (8895, 8067, 8068),
          810: (8897, 8068, 8069),
          811: (8899, 8069, 8070),
          812: (8900, 8069, 8070),
          813: (8902, 8070, 8071),
          814: (8903, 8070, 8071),
          815: (8904, 8070, 8071),
          816: (8907, 8072, 8073),
          817: (8911, 8075, 8076),
          818: (8912, 8075, 8076),
          819: (8914, 8076, 8077),
          820: (8917, 8078, 8079),
          821: (8918, 8078, 8079),
          822: (8919, 8078, 8079),
          823: (8920, 8078, 8079),
          824: (8924, 8081, 8082),
          825: (8926, 8082, 8083),
          826: (8928, 8083, 8084),
          827: (8930, 8084, 8085),
          828: (8931, 8084, 8085),
          829: (8932, 8084, 8085),
          830: (8934, 8085, 8086),
          831: (8935, 8085, 8086),
          832: (8936, 8085, 8086),
          833: (8937, 8085, 8086),
          834: (8938, 8085, 8086),
          835: (8939, 8085, 8086),
          836: (8940, 8085, 8086),
          837: (8941, 8085, 8086),
          838: (8942, 8085, 8086),
          839: (8943, 8085, 8086),
          840: (8945, 8086, 8087),
          841: (8946, 8086, 8087),
          842: (8950, 8089, 8090),
          843: (8952, 8090, 8091),
          844: (8954, 8091, 8092),
          845: (8955, 8091, 8092),
          846: (8956, 8091, 8092),
          847: (8958, 8092, 8093),
          848: (8960, 8093, 8095),
          849: (8961, 8093, 8095),
          850: (8962, 8093, 8095),
          851: (8963, 8093, 8095),
          852: (8964, 8093, 8095),
          853: (8966, 8095, 8096),
          854: (8969, 8097, 8098),
          855: (8971, 8098, 8099),
          856: (8972, 8098, 8099),
          857: (8973, 8098, 8099),
          858: (8974, 8098, 8099),
          859: (8976, 8099, 8100),
          860: (8980, 8102, 8103),
          861: (8981, 8102, 8103),
          862: (8982, 8102, 8103),
          863: (8983, 8102, 8103),
          864: (8984, 8102, 8103),
          865: (8985, 8102, 8103),
          866: (8986, 8102, 8103),
          867: (8987, 8102, 8103),
          868: (8988, 8102, 8103),
          869: (8989, 8102, 8103),
          870: (8990, 8102, 8103),
          871: (8991, 8102, 8103),
          872: (8992, 8102, 8103),
          873: (8993, 8102, 8103),
          874: (8994, 8102, 8103),
          875: (8996, 8103, 8104),
          876: (8997, 8103, 8104),
          877: (8998, 8103, 8104),
          878: (9000, 8104, 8105)}
UNITS = {'واحد': 1, 'واحدة': 1, 'اثنان': 2, 'اثنين': 2, 'اثنتان': 2, 'اثنتين': 2,
         'ثلاثة': 3, 'ثلاث': 3, 'أربعة': 4, 'أربع': 4, 'خمسة': 5, 'خمس': 5,
         'ستة': 6, 'ست': 6, 'سبعة': 7, 'سبع': 7, 'ثمانية': 8, 'ثمان': 8,
         'تسعة': 9, 'تسع': 9, 'عشرة': 10, 'عشر': 10,
         'أحد': 1, 'إحدى': 1, 'إحدا': 1}
TEENS = {'عشر': 10, 'أحد عشر': 11, 'اثنا عشر': 12, 'اثني عشر': 12, 'ثلاثة عشر': 13,
         'أربعة عشر': 14, 'خمسة عشر': 15, 'ستة عشر': 16, 'سبعة عشر': 17,
         'ثمانية عشر': 18, 'تسعة عشر': 19}
TENS = {'عشرون': 20, 'ثلاثون': 30, 'أربعون': 40, 'خمسون': 50, 'ستون': 60,
        'سبعون': 70, 'ثمانون': 80, 'تسعون': 90,
        'عشرين': 20, 'ثلاثين': 30, 'أربعين': 40, 'خمسين': 50, 'ستين': 60,
        'سبعين': 70, 'ثمانين': 80, 'تسعين': 90}
def arnum(words):
    words = words.strip()
    # (coordinator, batch 462): 1000-1007 — break 456 distance crosses
    # the thousand first time («ألف», «ألف وواحد», «ألف واثنان»,
    # «ألف وثلاثة» ... «ألف وسبعة» from numbering462.py arwords).
    if words == 'ألف':
        return 1000
    m = re.match(r'^ألف و(.+)$', words)
    if m:
        return 1000 + arnum(m.group(1))
    # (coordinator, batch 426): 200-299 — break 456 is now 200-262 entries
    # before the 426 narrators, so numbering.py writes «مئتين»/«مائتين».
    if words in ('مئتين', 'مائتين'):
        return 200
    m = re.match(r'^(?:مئتين|مائتين) و(.+)$', words)
    if m:
        return 200 + arnum(m.group(1))
    m = re.match(r'^(.+) وم(?:ئتين|ائتين)$', words)
    if m:
        return 200 + arnum(m.group(1))
    # (coordinator, batch 443): 600-699 — break 456 is now 605-619 entries
    # before the 443 narrators, so numbering442.py writes «ستمئة»/«ستمئة وX»
    # (the 442 extension of the 426/434/439 hundred-branches).
    if words in ('ستمئة', 'ست مئة'):
        return 600
    m = re.match(r'^(?:ستمئة|ست مئة) و(.+)$', words)
    if m:
        return 600 + arnum(m.group(1))
    m = re.match(r'^(.+) و(?:ستمئة|ست مئة)$', words)
    if m:
        return 600 + arnum(m.group(1))
    # (coordinator, batch 455): 700-999 — numbering455.py's dist_phrase covers
    # to 999 («سبعمئة»/«ثمانمئة»/«تسعمئة»); max distance in this batch is 951
    # (break 456 before entry 7373), so the 900 branch is LIVE.
    for _base, _forms in ((700, ('سبعمئة', 'سبع مئة')), (800, ('ثمانمئة', 'ثمان مئة')), (900, ('تسعمئة', 'تسع مئة'))):
        if words in _forms:
            return _base
        m = re.match(r'^(?:' + '|'.join(_forms) + r') و(.+)$', words)
        if m:
            return _base + arnum(m.group(1))
        m = re.match(r'^(.+) و(?:' + '|'.join(_forms) + r')$', words)
        if m:
            return _base + arnum(m.group(1))
    # (coordinator, batch 439): 300-500 — break 456 is now 540-560 entries
    # before the 439 narrators, so numbering.py writes «خمسمئة»/«خمسمئة وX»;
    # the 400 form is also in the arwords 3-560 self-test range (max 439
    # distance is 560; «خمسمئة» branch is live — distances 501-560 occur).
    if words in ('خمسمئة', 'خمس مئة'):
        return 500
    m = re.match(r'^(?:خمسمئة|خمس مئة) و(.+)$', words)
    if m:
        return 500 + arnum(m.group(1))
    m = re.match(r'^(.+) و(?:خمسمئة|خمس مئة)$', words)
    if m:
        return 500 + arnum(m.group(1))
    if words in ('أربعمئة', 'أربع مئة'):
        return 400
    m = re.match(r'^(?:أربعمئة|أربع مئة) و(.+)$', words)
    if m:
        return 400 + arnum(m.group(1))
    m = re.match(r'^(.+) و(?:أربعمئة|أربع مئة)$', words)
    if m:
        return 400 + arnum(m.group(1))
    if words in ('ثلاثمئة', 'ثلاث مئة'):
        return 300
    m = re.match(r'^(?:ثلاثمئة|ثلاث مئة) و(.+)$', words)
    if m:
        return 300 + arnum(m.group(1))
    m = re.match(r'^(.+) و(?:ثلاثمئة|ثلاث مئة)$', words)
    if m:
        return 300 + arnum(m.group(1))
    m = re.match(r'^(?:مئة|مائة) و(.+)$', words)
    if m:
        return 100 + arnum(m.group(1))
    m = re.match(r'^(.+) وم(?:ئة|ائة)$', words)
    if m:
        return 100 + arnum(m.group(1))
    if words in ('مئة', 'مائة'):
        return 100
    if words in TEENS:
        return TEENS[words]
    if words in TENS:
        return TENS[words]
    if words in UNITS:
        return UNITS[words]
    m = re.match(r'^(\S+) و?(\S+)$', words)
    if m:
        u, t = m.group(1), m.group(2).lstrip('و')
        if u in UNITS and t in TENS:
            return TENS[t] + UNITS[u]
        t2 = t.rstrip('ين').rstrip('ون')
        tens = {'عشر': 10, 'ثلاث': 30, 'أربع': 40, 'خمس': 50, 'ست': 60, 'سبع': 70, 'ثمان': 80, 'تسع': 90}
        if u in UNITS and t2 in tens:
            return tens[t2] + UNITS[u]
    raise ValueError('cannot parse Arabic number: ' + words)
errors = []
nphrases = 0
for r in trimmed:
    n = r['n']
    entry, tk, iw, sh, tkoff_exp, iwoff_exp = MAP[n]
    note = r['alerts'][0]['note']
    assert r['alerts'][0]['name'] == 'ترقيم تراجم المزي والتقريب', n
    m = re.search(r'رقم ترجمته في تهذيب الكمال (\d+) ومدخله في التقريب (\d+) وصفحة إسلام ويب (\d+) وصفحة الشاملة (\d+)', note)
    if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))) != (tk, entry, iw, sh):
        errors.append((n, 'head numbers', m.groups() if m else None, (tk, entry, iw, sh)))
    if True:
        m2 = re.search(r'الترجمة تساوي المدخل ناقص (\d+) وإسلام ويب تساوي الترجمة زائد (\d+)', note)
        if not m2:
            errors.append((n, 'offset phrase missing'))
        else:
            tkoff, iwoff = int(m2.group(1)), int(m2.group(2))
            if entry - tkoff != tk or tk + iwoff != iw or (tkoff, iwoff) != (tkoff_exp, iwoff_exp):
                errors.append((n, 'offset arithmetic', tkoff, iwoff, 'expected', tkoff_exp, iwoff_exp))
    # neighbours by entry order (adjacent Taqrib entries, covered or new)
    NEIGHBOURS = {n: (MAP[n][0] - 1, MAP[n][0] + 1) for n in MAP}
    mn = re.search(r'المدخل قبله (\d+)', note)
    mp = re.search(r'المدخل بعده (\d+)', note)
    if not mn or int(mn.group(1)) != NEIGHBOURS[n][0]:
        errors.append((n, 'prev entry', mn.group(1) if mn else None, NEIGHBOURS[n][0]))
    if not mp or int(mp.group(1)) != NEIGHBOURS[n][1]:
        errors.append((n, 'next entry', mp.group(1) if mp else None, NEIGHBOURS[n][1]))
    cidx = note.find('والمداخل المغطاة في الدفعة')  # part A phrasing
    if cidx < 0:
        cidx = note.find('والمغطاة في الدفعة عشرة')  # part B phrasing
    if cidx < 0:
        cidx = note.find('والمغطاة في مدى الدفعة')  # parts C/D phrasing
    if cidx < 0:
        errors.append((n, 'covered clause missing'))
    for ce, cn in COVERED.items():
        if f'مغطى بالراوي {cn}' not in note:
            errors.append((n, 'covered citation', ce, cn))
    # Individual deferred citations: part A (7766-7769) cites 262/270
    # closures + 271/272 remaining; part D (7778-7781) cites those plus
    # 273/274/275; parts B/C cite the active/next counts only (checked below).
    _def_check = {}
    if n <= 7769 or n >= 7778:
        _def_check = dict(DEFERRED_CLOSED); _def_check.update({7669: 271, 7689: 272})
    if n >= 7778:
        _def_check.update({7777: 273, 7779: 274, 7792: 275})
    for de, dn in _def_check.items():
        if str(de) not in note or not re.search(rf'(?:مؤجل بالاسم|المؤجل) {dn}\b', note):
            errors.append((n, 'deferred citation', de, dn))
    if not any(x in note for x in ('ولا مؤجل جديد في المدى', 'ولا مؤجل بالاسم في مدى الدفعة', 'ولا مؤجل بالاسم في المدى')):
        errors.append((n, 'no-new-deferral clause missing'))
    if not re.search(r'(?:الفعّ?الون|النشطون) 272', note) or not re.search(r'التالي 276', note):  # part C shadda; part B المؤجل التالي/النشطون
        errors.append((n, 'active/next deferral count (272/276)'))
    seen_breaks = []
    _span_s = note.find('والكسر 456')
    _span_t = note.find('والمدخل قبله', _span_s)
    assert _span_s >= 0 and _span_t > _span_s, (n, 'break span not found')
    _span = note[_span_s:_span_t]
    for bm in re.finditer(r'الكسر (\d+) صفحة إسلام ويب (\d+)', _span):
        bn, bp = int(bm.group(1)), int(bm.group(2))
        seen_breaks.append(bn)
        if bn not in BREAKS:
            errors.append((n, 'unknown break', bn)); continue
        bip, ba, bb = BREAKS[bn]
        if bp != bip:
            errors.append((n, 'break IW page', bn, bp, bip))
        tail_full = _span[bm.end():]
        nxt = tail_full.find('الكسر ', 1)
        tail = tail_full[:nxt] if nxt > 0 else tail_full[:400]
        dm = re.search(r'يقع (قبل|بعد) ([^ ]+(?: [^ ]+){0,3}) مد(اخل|خلا?)|يقع (قبل|بعد) مدخل واحد|يقع (قبل|بعد) مدخلين|يقع (قبل|بعد) هذا المدخل مباشرة', tail)
        if not dm:
            errors.append((n, 'break distance phrase missing', bn)); continue
        if dm.group(6):
            dist, direction = 0, dm.group(6)
        elif dm.group(4):
            dist, direction = 1, dm.group(4)
        elif dm.group(5):
            dist, direction = 2, dm.group(5)
        else:
            direction, words = dm.group(1), dm.group(2)
            try:
                dist = arnum(words)
            except ValueError:
                errors.append((n, 'break distance parse', bn, words)); continue
        nphrases += 1
        expect = entry - bb if direction == 'قبل' else ba - entry
        if dist != expect:
            errors.append((n, 'break distance', bn, direction, dist, expect))
        pm = re.search(r'بين المدخلين (\d+) و(\d+)', tail)
        if not pm or (int(pm.group(1)), int(pm.group(2))) != (ba, bb):
            errors.append((n, 'break position', bn, pm.groups() if pm else None, (ba, bb)))
    if seen_breaks != list(range(456, 879)):
        errors.append((n, 'break span not 456-878 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(423 x 16 = 6768 expected)')
assert nphrases == 6768, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]


# 9) Triangulation: 10 covered in range + deferred 262/270 closures (474) +
# deferred 271/272/273/274/275 remaining + breaks 601/602 in range + 101 new
# breaks 778-878 + future deferred discovery 8094, each by main record +
# audit line + live body head + live Taqrib text.
bodies = json.load(open(f'{root}/tmp/481/bodies_8119_9000.json', encoding='utf-8'))  # IW 8119-9000 live (surveys 474-481)
def _arab_digits(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
live_sh = {}
for _p in ('tmp/474/sh_524.txt', 'tmp/476/sh_525.txt') + tuple(f'tmp/481/sh_{ _i }.txt' for _i in range(528, 567)):
    _t = _arab_digits(open(f'{root}/{_p}', encoding='utf-8').read())
    for _m in re.finditer(r'(\d{4})- (.+?)(?= \d{4}- |$)', _t, re.S):
        live_sh[int(_m.group(1))] = _m.group(2).strip()
assert all(e in live_sh for e in range(7811, 7837)), sorted(live_sh)
assert all(e in live_sh for e in (7669, 7673, 7689, 7777, 7779, 7792, 7859, 8043, 8094, 8102)), sorted(live_sh)
def _main_record(path, n):
    dd = json.load(open(f'{root}/{path}', encoding='utf-8'))
    items = dd.values() if isinstance(dd, dict) else dd
    for rec in items:
        if isinstance(rec, dict) and rec.get('n') == n:
            return rec
    raise AssertionError((path, n, 'main record missing'))
# 10 covered entries in the 481 range: main record + audit line + live head
# (TK entry-729, IW TK+1359/+1360/+1361 by position) + live Taqrib entry.
_COVERED_ROWS = [(7811, 1244, 'data/batch77.json', 'يعقوب بن إبراهيم بن سعد', 'data/audit_batch77.md', '7811'), (7812, 128, 'data/batch8.json', 'يعقوب بن إبراهيم الدورقي', 'data/audit_batch8.md', None), (7813, 1282, 'data/batch80.json', 'يعقوب بن إسحاق الحضرمي', 'data/audit_batch80.md', '7813'), (7815, 1445, 'data/batch90.json', 'يعقوب بن حميد بن كاسب', 'data/audit_batch90.md', '7815'), (7817, 1652, 'data/batch103.json', 'يعقوب بن سفيان بن جوان الفارسي الفسوي', 'data/audit_batch103.md', '7817'), (7819, 799, 'data/batch49.json', 'يعقوب بن أبي سلمة الماجشون', 'data/audit_batch49.md', '7819'), (7821, 879, 'data/batch54.json', 'يعقوب بن عبد الله بن الأشج', 'data/audit_batch54.md', '7821'), (7822, 1101, 'data/batch68.json', 'يعقوب بن عبد الله القمي', 'data/audit_batch68.md', '7822'), (7825, 843, 'data/batch52.json', 'يعقوب بن عتبة', 'data/audit_batch52.md', '7825'), (7829, 1487, 'data/batch92.json', 'يعقوب بن كعب بن حامد الحلبي', 'data/audit_batch92.md', '7829')]  # (entry, covered-by, main path, main name, audit path, audit entry string or None)
_COVERED_HEADS = {7811: (7082, '8441'), 7812: (7083, '8442'), 7813: (7084, '8444'), 7815: (7086, '8447'), 7817: (7088, '8449'), 7819: (7090, '8451'), 7821: (7092, '8453'), 7822: (7093, '8454'), 7825: (7096, '8457'), 7829: (7100, '8461')}
for _e, _cn, _path, _name, _audit, _astr in _COVERED_ROWS:
    _rec = _main_record(_path, _cn)
    assert _rec['name'] == _name, (_e, _cn, _rec['name'])
    if _astr is not None:
        assert _astr in open(f'{root}/{_audit}', encoding='utf-8').read(), (_e, _audit)
    _tk, _iw = _COVERED_HEADS[_e]
    assert _e - 729 == _tk, (_e, _tk)
    assert re.search(rf'(?<!\d){_tk} -', bodies[_iw]), (_e, _iw, bodies[_iw][:160])
    assert 'يعقوب' in live_sh[_e], (_e, live_sh[_e][:160])
print('  covered in range: 10 entries (7811/7812/7813/7815/7817/7819/7821/7822/7825/7829) main record + audit + live head + live Taqrib OK')
# deferred 262 CLOSED covered by 7657 (474) + 270 CLOSED new as 7663 (474):
# re-asserted here because part A/D numbering notes cite both closures.
# (7669/7673 live entries are on sh_524 in tmp/474; 7689 on sh_525 in tmp/476.)
assert 'ويقال هو ابن أبي إسحاق المتقدم' in live_sh[7673], live_sh[7673][:200]
assert re.search(r'(?<!\d)6947 -', bodies['8283']) and 'يحيى بن يزيد الهنائي' in bodies['8283']
_wahm = json.load(open(f'{root}/tmp/466/bodies_8090_8112.json', encoding='utf-8'))['8104']
assert 'والمعروف أن الهنائي' in _wahm and 'يحيى بن يزيد' in _wahm
assert re.search(r'(?<!\d)6956 -', bodies['8294']) and 'يحيى بن قيس الكندي' in bodies['8294']
print('  deferred 262:7502 CLOSED covered by 7657 + 270:7627 CLOSED new as 7663 (474 closures re-asserted) OK')
# deferred 271 remaining: no numbered TK between IW 8279 TK 6943 / 8280 TK 6944.
assert re.search(r'(?<!\d)6943 -', bodies['8279']) and re.search(r'(?<!\d)6944 -', bodies['8280'])
assert 'يحيى ابن يحيى ابن كثير الليثي' in live_sh[7669], live_sh[7669][:200]
print('  deferred 271:7669 remaining: live neighbour heads + live Taqrib OK')
# deferred 272 remaining: entry 7689, no numbered TK between IW 8302 TK 6963 /
# 8303 TK 6964; tail of 7688 body «فلا أدري هو هذا أو غيره».
assert re.search(r'(?<!\d)6963 -', bodies['8302']) and re.search(r'(?<!\d)6964 -', bodies['8303'])
assert 'فلا أدري هو هذا أو غيره' in bodies['8302']
assert 'يزيد ابن أمية' in live_sh[7689], live_sh[7689][:200]
print('  deferred 272:7689 remaining: live neighbour heads + 7688 tail + live Taqrib OK')
# deferred 273/274/275 remaining: no numbered TK tarjama
# (consecutive neighbour heads), live Taqrib entries present.
assert re.search(r'(?<!\d)7050 -', bodies['8401']) and re.search(r'(?<!\d)7051 -', bodies['8402'])
assert 'يزيد ابن معاوية ابن أبي سفيان' in live_sh[7777], live_sh[7777][:200]
assert re.search(r'(?<!\d)7052 -', bodies['8403'])
assert 'يزيد ابن معاوية البكائي' in live_sh[7779], live_sh[7779][:200]
assert re.search(r'(?<!\d)7063 -', bodies['8416']) and re.search(r'(?<!\d)7064 -', bodies['8417'])
assert 'يزيد ابن يزيد ابن جابر الرقي' in live_sh[7792], live_sh[7792][:200]
assert 'شيخ من أهل الرقة' in bodies['8416']
print('  deferred 273:7777 / 274:7779 / 275:7792 remaining: consecutive live neighbour heads (7050/7051, 7051/7052, 7063/7064) + live Taqrib OK (272 active, next 276)')
# breaks 601/602 inside the range (recorded earlier, not renumbered):
# unnumbered bodies IW 8443/8445; brackets after 7812/7813 in live Taqrib.
for _iw, _needle in (('8443', 'يعقوب بن إبراهيم'), ('8445', 'يعقوب بن أوس السدوسي')):
    assert _needle in bodies[_iw] and not re.search(r'(?<!\d)70\d\d -', bodies[_iw]), (_iw, bodies[_iw][:160])
assert 'يعقوب ابن إبراهيم عن أبي هريرة' in live_sh[7812], live_sh[7812][:300]
assert 'يعقوب ابن أوس' in live_sh[7813], live_sh[7813][:300]
print('  breaks 601/602 in range: live bodies IW 8443/8445 unnumbered + brackets after 7812/7813 OK')
# new breaks 778-878: live bodies (unnumbered except 778 TK 7307, 853 TK 7359,
# 857 TK 7363, 869 TK 7368, 871 TK 7369 — numbered tarjamas with no Taqrib
# entry) + Shamela bracket after the preceding entry where present +
# targets by main record / future entry / deferred-by-name 96.
_NEW_BREAKS = [(778, '8829', 'أبو حرملة الشيباني', 8043, True, ('data/batch159.json', 2564, 'حرملة بن إياس الشيباني')), (779, '8851', 'أبو الحسين العكلي', 8053, True, ('data/batch75.json', 1206, 'زيد بن الحباب العكلي')), (780, '8852', 'أبو حصين بن أحمد بن عبد الله بن يونس', 8053, True, ('data/batch257.json', 4185, 'عبد الله بن أحمد بن عبد الله بن يونس اليربوعي')), (781, '8854', 'أبو حصين الأسدي', 8054, True, ('data/batch50.json', 806, 'أبو حصين')), (782, '8855', 'أبو الحصين الحجري', 8054, True, ('data/batch460.json', 7431, 'الهيثم بن شفي')), (783, '8857', 'أبو حفص بن عمر', 8055, True, ('data/batch261.json', 4244, 'عبد الله بن حفص')), (784, '8858', 'أبو حفص بن العلاء المازني', 8055, True, ('data/batch342.json', 5542, 'عمر بن العلاء بن عمار المازني أبو حفص البصري')), (785, '8859', 'أبو حفص الأبار', 8055, True, ('data/batch341.json', 5529, 'عمر بن عبد الرحمن بن قيس الأبار الكوفي نزيل بغداد')), (786, '8862', 'أبو حفص الصيرفي الفلاس', 8057, True, ('data/batch8.json', 127, 'عمرو بن علي الفلاس')), (787, '8864', 'أبو حفصة', 8058, True, ('data/batch156.json', 2524, 'حبيش بن شريح الحبشي')), (788, '8865', 'أبو الحكم البجلي', 8058, True, ('data/batch43.json', 697, 'عبد الرحمن بن أبي نعم')), (789, '8867', 'أبو الحكم السلمي', 8059, True, ('data/batch351.json', 5686, 'عمران بن الحارث السلمي أبو الحكم الكوفي')), (790, '8868', 'أبو الحكم العنزي البصري', 8059, True, ('data/batch206.json', 3369, 'زيد بن أبي الشعثاء العنزي')), (791, '8869', 'أبو الحكم العنزي الواسطي', 8059, True, ('data/batch50.json', 805, 'سيار أبو الحكم')), (792, '8871', 'أبو الحكم يوسف', 8060, False, None), (793, '8874', 'أبو حمان', 8062, True, ('data/batch176.json', 2873, 'حمان')), (794, '8876', 'أبو حمزة بن سليم الرستني', 8063, True, ('data/batch357.json', 5795, 'عيسى بن سليم العنسي الحمصي الرستني')), (795, '8877', 'أبو حمزة الأعور القصاب', 8063, True, ('data/batch443.json', 7172, 'ميمون أبو حمزة الأعور القصاب الكوفي')), (796, '8878', 'أبو حمزة البصري', 8063, True, ('data/batch259.json', 4215, 'عبد الله بن جابر البصري')), (797, '8879', 'أبو حمزة الثمالي', 8063, True, ('data/batch142.json', 2276, 'ثابت بن أبي صفية')), (798, '8880', 'أبو حمزة السكري', 8063, True, ('data/batch65.json', 1045, 'محمد بن ميمون')), (799, '8881', 'أبو حمزة الصيرفي', 8063, True, ('data/batch232_full.json', 3785, 'سوار بن داود المزني البصري أبو حمزة الصيرفي صاحب الحلي')), (800, '8882', 'أبو حمزة العطار', 8063, True, ('data/batch119.json', 1910, 'إسحاق بن الربيع البصري')), (801, '8883', 'أبو حمزة القصاب', 8063, True, ('data/batch50.json', 803, 'عمران بن أبي عطاء')), (802, '8884', 'أبو حمزة', 8063, True, ('data/batch249.json', 4059, 'طلحة بن يزيد الأيلي')), (803, '8885', 'أبو حمزة', 8063, True, ('data/batch293.json', 4767, 'عبد الرحمن بن عبد الله أو ابن أبي عبد الله المازني')), (804, '8886', 'أبو حمزة', 8063, True, ('data/batch234_full.json', 3811, 'سيار أبو حمزة الكوفي')), (805, '8889', 'أبو حميد العوهي', 8065, True, ('data/batch107.json', 1720, 'أحمد بن محمد بن المغيرة بن سنان الأزدي')), (806, '8890', 'أبو حميد المصيصي', 8065, True, ('data/batch275.json', 4479, 'عبد الله بن محمد بن تميم المصيصي')), (807, '8893', 'أبو حنيفة الكوفي الفقيه', 8067, True, ('data/batch3.json', 44, 'أبو حنيفة النعمان')), (808, '8894', 'أبو الحواري العمي', 8067, True, ('data/batch206.json', 3363, 'زيد بن الحواري العمي')), (809, '8895', 'أبو الحوراء السعدي', 8067, True, ('data/batch195.json', 3187, 'ربيعة بن شيبان السعدي')), (810, '8897', 'أبو الحويرث الزرقي', 8068, True, ('data/batch297.json', 4830, 'عبد الرحمن بن معاوية بن الحويرث')), (811, '8899', 'أبو حي المؤذن', 8069, True, ('data/batch235_full.json', 3836, 'شداد بن حي أبو حي الحمصي')), (812, '8900', 'أبو حيان التيمي', 8069, True, ('data/batch468.json', 7566, 'يحيى بن سعيد بن حيان أبو حيان التيمي')), (813, '8902', 'أبو حية الكلبي', 8070, True, ('data/batch180.json', 2948, 'حي أبو حية')), (814, '8903', 'أبو حيوة الحضرمي', 8070, True, None), (815, '8904', 'أبو خالد الأحمر', 8070, True, ('data/batch11.json', 171, 'أبو خالد الأحمر')), (816, '8907', 'أبو خالد الواسطي', 8072, False, ('data/batch345.json', 5592, 'عمرو بن خالد القرشي أبو خالد الواسطي')), (817, '8911', 'أبو خالد', 8075, True, ('data/batch437.json', 7064, 'مهاجر بن مخلد أبو مخلد مولى البكرات')), (818, '8912', 'أبو خداش الشرعبي', 8075, True, ('data/batch154.json', 2483, 'حبان بن زيد الشرعبي')), (819, '8914', 'أبو خراش السلمي', 8076, True, ('data/batch158.json', 2548, 'حدرد بن أبي حدرد الأسلمي أبو خراش')), (820, '8917', 'أبو خزيمة المزني', 8078, True, ('data/batch345.json', 5593, 'عمرو بن خزيمة أبو خزيمة المزني')), (821, '8918', 'أبو خشينة الثقفي', 8078, True, ('data/batch151.json', 2422, 'حاجب بن عمر الثقفي')), (822, '8919', 'أبو الخصيب القيسي', 8078, True, ('data/batch204.json', 3330, 'زياد بن عبد الرحمن القيسي')), (823, '8920', 'أبو الخطاب زياد بن يحيى الحساني', 8078, True, ('data/batch204.json', 3333, 'زياد بن يحيى بن حسان الحساني')), (824, '8924', 'أبو الخطاب حميد بن يزيد', 8081, True, ('data/batch178.json', 2915, 'حميد بن يزيد')), (825, '8926', 'أبو خلدة السعدي', 8082, True, ('data/batch181.json', 2965, 'خالد بن دينار التميمي')), (826, '8928', 'أبو خلف العمي', 8083, True, ('data/batch438.json', 7092, 'موسى بن خلف العمي أبو خلف البصري')), (827, '8930', 'أبو الخليل الحضرمي', 8084, True, ('data/batch261.json', 4258, 'عبد الله بن الخليل الحضرمي')), (828, '8931', 'أبو الخليل الضبعي', 8084, True, ('data/batch40.json', 637, 'صالح بن أبي مريم')), (829, '8932', 'أبو الخليل', 8084, True, ('data/batch261.json', 4258, 'عبد الله بن الخليل الحضرمي')), (830, '8934', 'أبو خيثمة زهير بن معاوية', 8085, True, ('data/batch8.json', 119, 'زهير بن معاوية الجعفي')), (831, '8935', 'أبو خيثمة زهير بن حرب', 8085, True, ('data/batch12.json', 178, 'زهير بن حرب')), (832, '8936', 'أبو الخير مرثد بن عبد الله اليزني', 8085, True, ('data/batch37.json', 594, 'مرثد بن عبد الله اليزني')), (833, '8937', 'أبو داود الأعمى', 8085, True, ('data/batch450.json', 7274, 'نفيع بن الحارث')), (834, '8938', 'أبو داود الحراني', 8085, True, ('data/batch102.json', 1645, 'سليمان بن سيف بن يحيى بن درهم')), (835, '8939', 'أبو داود الحفري', 8085, True, ('data/batch75.json', 1215, 'عمر بن سعد الحفري')), (836, '8940', 'أبو داود الطيالسي', 8085, True, ('data/batch7.json', 97, 'أبو داود الطيالسي')), (837, '8941', 'أبو داود', 8085, True, ('data/batch190.json', 3112, 'داود السراج')), (838, '8942', 'أبو الدرداء', 8085, True, ('data/batch17.json', 270, 'أبو الدرداء')), (839, '8943', 'أبو الدهماء العدوي', 8085, True, ('data/batch370.json', 5994, 'قرفة بن بهيس العدوي أبو الدهماء')), (840, '8945', 'أبو دوس اليحصبي', 8086, True, ('data/batch321.json', 5215, 'عثمان بن عبيد اليحصبي أبو دوس')), (841, '8946', 'أبو ذبيان التميمي', 8086, True, ('data/batch186.json', 3052, 'خليفة بن كعب التميمي')), (842, '8950', 'أبو رافع الصائغ', 8089, True, ('data/batch39.json', 629, 'أبو رافع الصائغ')), (843, '8952', 'أبو رافع المدني القاص', 8090, False, ('data/batch123.json', 1978, 'إسماعيل بن رافع')), (844, '8954', 'أبو رافع', 8091, True, ('data/batch312.json', 5067, 'عبيد الله بن عبد الرحمن بن رافع')), (845, '8955', 'أبو الربيع الزهراني', 8091, True, ('data/batch87.json', 1395, 'سليمان بن داود العتكي')), (846, '8956', 'أبو الربيع السمان', 8091, True, ('data/batch127.json', 2043, 'أشعث بن سعيد السمان')), (847, '8958', 'أبو الربيع المهري', 8092, False, ('data/batch226_full.json', 3685, 'سليمان بن داود بن حماد المهري')), (848, '8960', 'أبو رجاء', 8093, False, ('data/batch391.json', 6327, 'محمد بن سيف الأزدي الحداني')), (849, '8961', 'أبو رجاء الجزري', 8093, False, ('data/batch417.json', 6742, 'محرز بن عبد الله')), (850, '8962', 'أبو رجاء الخراساني الهروي', 8093, False, ('data/batch281.json', 4563, 'عبد الله بن واقد بن الحارث بن عبد الله الحنفي أبو رجاء الهروي الخراساني')), (851, '8963', 'أبو رجاء العطاردي', 8093, False, ('data/batch36.json', 584, 'أبو رجاء العطاردي')), (852, '8964', 'أبو رجاء', 8093, False, ('data/batch223_full.json', 3634, 'سلمان أبو رجاء مولى أبي قلابة الجرمي البصري')), (853, '8966', 'أبو الرجال الأنصاري', 8095, True, ('data/batch396.json', 6419, 'محمد بن عبد الرحمن ابن حارثة الأنصاري أبو الرجال')), (854, '8969', 'أبو الرداد الليثي', 8097, True, ('data/batch196.json', 3205, 'رداد الليثي')), (855, '8971', 'أبو رزين الأسدي', 8098, True, ('data/batch422.json', 6830, 'مسعود بن مالك أبو رزين')), (856, '8972', 'أبو رزين العقيلي', 8098, True, ('data/batch378.json', 6121, 'لقيط بن صبرة')), (857, '8973', 'أبو رزين', 8098, True, ('data/batch262.json', 4272, 'عبد الله بن زرير الغافقي المصري')), (858, '8974', 'أبو رشدين كريب', 8098, True, ('data/batch40.json', 638, 'كريب بن أبي مسلم')), (859, '8976', 'أبو رفاعة', 8099, True, ('data/batch197.json', 3225, 'رفاعة بن عوف الأنصاري')), (860, '8980', 'أبو رملة', 8102, True, ('data/batch253.json', 4119, 'عامر أبو رملة')), (861, '8981', 'أبو رهم السماعي', 8102, True, ('data/batch115.json', 1854, 'أحزاب بن أسيد السمعي')), (862, '8982', 'أبو رهم الغفاري', 8102, True, ('data/batch376.json', 6098, 'كلثوم بن الحصين')), (863, '8983', 'أبو رواحة الشامي', 8102, True, ('data/batch475.json', 7672, 'يزيد بن أيهم')), (864, '8984', 'أبو روح الشامي', 8102, True, ('data/batch235_full.json', 3829, 'شبيب بن نعيم أبو روح الشامي')), (865, '8985', 'أبو روح العتكي', 8102, True, ('data/batch296.json', 4809, 'عبد الرحمن بن قيس العتكي')), (866, '8986', 'أبو روق الهمداني', 8102, True, ('data/batch327.json', 5304, 'عطية بن الحارث أبو روق الهمداني')), (867, '8987', 'أبو ريحانة الأزدي', 8102, True, ('data/batch238.json', 3889, 'شمعون بن زيد أبو ريحانة الأزدي')), (868, '8988', 'أبو ريحانة السعدي', 8102, True, ('data/batch278.json', 4516, 'عبد الله بن مطر السعدي أبو ريحانة البصري')), (869, '8989', 'أبو ريمة', 8102, True, None), (870, '8990', 'أبو الزاهرية الحمصي', 8102, True, ('data/batch158.json', 2550, 'حدير بن كريب الحضرمي أبو الزاهرية')), (871, '8991', 'أبو زايد', 8102, True, None), (872, '8992', 'أبو زبيد عبثر بن القاسم', 8102, True, ('data/batch68.json', 1090, 'عبثر بن القاسم')), (873, '8993', 'أبو الزبير المكي', 8102, True, ('data/batch5.json', 71, 'أبو الزبير المكي')), (874, '8994', 'أبو زرارة المصري', 8102, True, ('data/batch378.json', 6125, 'الليث بن عاصم بن كليب')), (875, '8996', 'أبو زرعة', 8103, True, ('data/batch12.json', 186, 'أبو زرعة الدمشقي')), (876, '8997', 'أبو زرعة الرازي', 8103, True, ('data/batch4.json', 64, 'أبو زرعة الرازي')), (877, '8998', 'أبو زرعة', 8103, True, ('data/batch471.json', 7614, 'يحيى بن أبي عمرو السيباني')), (878, '9000', 'أبو الزعراء الأزدي', 8104, True, ('data/batch280.json', 4558, 'عبد الله بن هانئ أبو الزعراء الأكبر الأزدي الكوفي'))]
_NUMBERED_BREAKS = {778: 7307, 853: 7359, 857: 7363, 869: 7368, 871: 7369}
for _bn, _iw, _needle, _prev_e, _bracket, _target in _NEW_BREAKS:
    assert _needle in bodies[_iw], (_bn, _iw, bodies[_iw][:160])
    if _bn in _NUMBERED_BREAKS:
        assert re.search(rf'(?<!\d){_NUMBERED_BREAKS[_bn]} -', bodies[_iw]), (_bn, _iw, bodies[_iw][:160])
    else:
        assert not re.search(r'(?<!\d)7[0-9]\d\d -', bodies[_iw]), (_bn, _iw, bodies[_iw][:120])
    if _bracket:
        assert '[]' in live_sh[_prev_e], (_bn, _prev_e, live_sh[_prev_e][:300])
    if _target is not None:
        _tp, _tn, _tname = _target
        _trec = _main_record(_tp, _tn)
        assert _trec['name'] == _tname, (_bn, _trec['name'])
assert 'يوسف ابن الحكم' in live_sh[7859]  # 792 target entry, future new in 483
assert 'أبو رجاء مولى أبي بكر الصديق' in live_sh[8094]  # 848-852 deferred entry between them, future deferred 287 in 495
assert 'أبو رمثة' in live_sh[8102]  # 869 target entry, future new in 495
print('  breaks 778-878: live bodies + brackets + targets OK')
# future deferred-by-name discovery in the fetched range: 8094 Abu Raja
# mawla Abi Bakr (numbered 287 in survey 495) has no numbered TK tarjama
# of its own — the neighbouring numbered heads are TK 7358 (IW 8965,
# entry 8093) and TK 7359 (IW 8966, break 853, no Taqrib entry).
assert re.search(r'(?<!\d)7358 -', bodies['8965']) and re.search(r'(?<!\d)7359 -', bodies['8966'])
print('  future deferred discovery 8094: live neighbour heads + live Taqrib OK')

# 10) Every record vs its live body (head/full/rank/tabaqa/kunya/death/
# relations/jarh/hadith) and its live Taqrib entry (sh_533/sh_534/sh_535).
def norm_txt(s):
    s = re.sub(r'nindex\.php\?page=[^ ]*', ' ', s)
    s = re.sub(r'\[ ص: \d+ \]', ' ', s)
    s = re.sub(r'\(سي\)|\(فق\)', ' ', s)
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ة', 'ه')
    s = s.replace('ى', 'ي').replace('ـ', '').replace('ی', 'ي')
    s = re.sub(r'[^\w\s]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
# n: (name, rank, tabaqa, kunya, death, full shuyukh/talamid, box shuyukh/talamid) — survey481 + part notes
EXPECTED_FIELDS = {7766: ('يعقوب بن جعفر بن أبي كثير', 'مقبول', 'التاسعة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)), 7767: ('يعقوب بن زيد بن طلحة', 'صدوق', 'الخامسة', 'أبو يوسف', 'في ولاية أبي جعفر', (4, 9), (4, 6)), 7768: ('يعقوب بن سلمة الليثي', 'مجهول الحال', 'السابعة', 'غير مذكورة', 'غير مذكورة', (1, 2), (1, 2)), 7769: ('يعقوب بن عاصم بن عروة', 'مقبول', 'الثالثة', 'غير مذكورة', 'غير مذكورة', (4, 5), (4, 5)), 7770: ('يعقوب بن عبد الله بن أبي طلحة', 'ثقة', 'الرابعة', 'غير مذكورة', 'غير مذكورة', (2, 2), (2, 2)), 7771: ('يعقوب بن عبد الرحمن القاري', 'ثقة', 'الثامنة', 'غير مذكورة', '181 هـ', (9, 18), (6, 6)), 7772: ('يعقوب بن عطاء بن أبي رباح', 'ضعيف', 'الخامسة', 'غير مذكورة', '155 هـ', (10, 22), (6, 6)), 7773: ('يعقوب بن عمرو الضمري', 'مقبول', 'السابعة', 'غير مذكورة', 'غير مذكورة', (2, 2), (2, 2)), 7774: ('يعقوب بن القعقاع الأزدي', 'ثقة', 'السادسة', 'أبو الحسن', 'غير مذكورة', (5, 2), (5, 2)), 7775: ('يعقوب بن ماهان البغدادي', 'صدوق', 'العاشرة', 'أبو يوسف', '244 هـ', (2, 10), (2, 6)), 7776: ('يعقوب بن مجاهد القاص', 'صدوق', 'السادسة', 'أبو حزرة', '149 أو 150 هـ', (9, 15), (6, 6)), 7777: ('يعقوب بن مجمع بن يزيد', 'مقبول', 'الرابعة', 'غير مذكورة', 'غير مذكورة', (2, 3), (2, 3)), 7778: ('يعقوب بن محمد بن طحلاء المدني', 'ما به بأس', 'كبار السابعة', 'أبو يوسف', '162 هـ', (5, 13), (5, 6)), 7779: ('يعقوب بن محمد بن عيسى الزهري', 'صدوق كثير الوهم والرواية عن الضعفاء', 'كبار العاشرة', 'أبو يوسف', '213 هـ', (41, 35), (6, 6)), 7780: ('يعقوب بن الوليد بن عبد الله الأزدي', 'كذبه أحمد وغيره', 'الثامنة', 'أبو يوسف وقيل أبو هلال', 'غير مذكورة', (10, 13), (6, 6)), 7781: ('يعقوب بن يحيى بن عباد الأسدي', 'مجهول الحال', 'السادسة', 'غير مذكورة', 'غير مذكورة', (2, 1), (2, 1))}
# 7769/7773/7777 jarh formulated: Ibn Hibban alone;
# 7766/7781 jarh unmentioned (7781: al-Zubayr ibn Bakkar description only).
mismatch = []
for r, f in zip(trimmed, full):
    n = r['n']
    entry, tk, iw, sh, _tko, _iwo = MAP[n]
    name, rank, tab, kunya, death, full_counts, box_counts = EXPECTED_FIELDS[n]
    assert (r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death']) == (name, rank, tab, kunya, death), (n, r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death'])
    assert (len(f['shuyukh']), len(f['talamid'])) == full_counts, (n, 'full counts', len(f['shuyukh']), len(f['talamid']), full_counts)
    assert (len(r['shuyukh']), len(r['talamid'])) == box_counts, (n, 'box counts', len(r['shuyukh']), len(r['talamid']), box_counts)
    body_raw = bodies[str(iw)]
    _head_tk = tk  # all live heads numbered TK 7085-7107 in 481 range
    assert re.search(rf'(?<!\d){_head_tk} -', body_raw), (n, 'live head TK', _head_tk, body_raw[:160])
    # full/rank/tabaqa tokens contained in the live Taqrib entry
    ltoks = norm_entry(live_sh[entry]).split()
    ftoks, _fsym = split_symbols(norm_entry(r['full']).split())
    missing = [t for t in ftoks if t not in ltoks]
    assert not missing, (n, 'full tokens not in live Taqrib entry', entry, missing[:5])
    _ltoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in ltoks]  # glued rank prefixes
    for w in norm_entry(rank).split():
        assert w in ltoks or w in _ltoks_rank or (w + 'ا') in ltoks, (n, 'rank word not in live entry', entry, w)
    for w in norm_entry(tab).split():
        assert w in ltoks, (n, 'tabaqa word not in live entry', entry, w)
    # jarh/hadith clauses vs live body (audit_checks467 logic); the standard
    # no-text formula and the expanded unknown-jarh formula are the only
    # sanctioned non-verbatim clauses (447 lesson).
    body = norm_txt(body_raw)
    for field in ('jarh', 'hadith'):
        for c in [c.strip() for c in re.split(r'[،.]', r[field]) if c.strip()]:
            if c.startswith('لم يرد في ترجمته عند المزي حديث') or c.startswith('غير مذكور'):
                continue
            cn = norm_txt(c)
            toks = cn.split()
            if len(toks) <= 2 or cn in body:
                continue
            ok = any(' '.join(toks[i:i+4]) in body for i in range(len(toks) - 3)) if len(toks) >= 4 else False
            if not ok:
                mismatch.append((n, field, c[:90]))
    print(f"  {n} entry {entry} TK {tk} IW {iw} sh {sh}: fields/full/rank/tabaqa/death/relations vs live body + live Taqrib OK")
print('jarh/hadith clause mismatches vs live bodies:', mismatch if mismatch else 'NONE')
assert not mismatch, mismatch[:10]

# 11) Expected counts (survey481 + part notes): jarh 11/3/2, hadith 8/1/7,
# deaths 6/1/9, relations full 109/153 displayed 60/66 dropped 49/87.
JARH_LITERAL = {7767, 7768, 7770, 7771, 7772, 7774, 7775, 7776, 7778, 7779, 7780}
JARH_FORMULATED = {7769, 7773, 7777}
JARH_UNKNOWN = {7766, 7781}
HADITH_TEXT = {7767, 7769, 7770, 7772, 7777, 7778, 7779, 7781}
HADITH_TOPIC = {7766}
HADITH_NONE = {7768, 7771, 7773, 7774, 7775, 7776, 7780}
DEATH_NUMERIC = {7771, 7772, 7775, 7776, 7778, 7779}
DEATH_TEXTUAL = {7767}
DEATH_UNKNOWN = {7766, 7768, 7769, 7770, 7773, 7774, 7777, 7780, 7781}
assert JARH_LITERAL | JARH_FORMULATED | JARH_UNKNOWN == set(EXPECTED_481)
assert HADITH_TEXT | HADITH_TOPIC | HADITH_NONE == set(EXPECTED_481)
assert DEATH_NUMERIC | DEATH_TEXTUAL | DEATH_UNKNOWN == set(EXPECTED_481)
for r in trimmed:
    n = r['n']
    if n in JARH_UNKNOWN:
        assert r['jarh'].startswith('غير مذكور'), (n, r['jarh'][:80])
    elif n in JARH_FORMULATED:
        assert 'ابن حبان' in r['jarh'] and not r['jarh'].startswith('غير مذكور'), (n, r['jarh'][:80])
    else:
        assert not r['jarh'].startswith('غير مذكور'), (n, r['jarh'][:80])
    if n in HADITH_NONE:
        assert r['hadith'].startswith('لم يرد في ترجمته عند المزي حديث'), (n, r['hadith'][:80])
    else:
        assert not r['hadith'].startswith('لم يرد'), (n, r['hadith'][:80])
    if n in DEATH_NUMERIC:
        assert re.search(r'\d', r['death']), (n, r['death'])
    elif n in DEATH_UNKNOWN:
        assert r['death'] == 'غير مذكورة', (n, r['death'])
    else:
        assert r['death'] != 'غير مذكورة' and not re.search(r'\d', r['death']), (n, r['death'])
print(f'jarh {len(JARH_LITERAL)}/{len(JARH_FORMULATED)}/{len(JARH_UNKNOWN)}; hadith {len(HADITH_TEXT)}/{len(HADITH_TOPIC)}/{len(HADITH_NONE)}; deaths {len(DEATH_NUMERIC)}/{len(DEATH_TEXTUAL)}/{len(DEATH_UNKNOWN)}')
assert (len(JARH_LITERAL), len(JARH_FORMULATED), len(JARH_UNKNOWN)) == (11, 3, 2)
assert (len(HADITH_TEXT), len(HADITH_TOPIC), len(HADITH_NONE)) == (8, 1, 7)
assert (len(DEATH_NUMERIC), len(DEATH_TEXTUAL), len(DEATH_UNKNOWN)) == (6, 1, 9)
_full_sh = sum(len(r['shuyukh']) for r in full); _full_ta = sum(len(r['talamid']) for r in full)
_box_sh = sum(len(r['shuyukh']) for r in trimmed); _box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {_full_sh}/{_full_ta}; displayed {_box_sh}/{_box_ta}; dropped {_full_sh-_box_sh}/{_full_ta-_box_ta}')
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (109, 153, 60, 66)
assert (_full_sh - _box_sh, _full_ta - _box_ta) == (49, 87)

# 12) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY481 OK')

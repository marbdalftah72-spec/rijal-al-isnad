#!/usr/bin/env python3
"""Independent coordinator verification for batch 485 (adapted from verify481.py).

Composition (survey485.md; PROGRESS.md survey/parts sections):
entries 7899-7923 (25) = 16 new 7830-7845 + 7 covered (7899<-951,
7900<-1174, 7907<-188, 7909<-156, 7914<-1238, 7916<-755, 7919<-108)
+ 2 deferred by name (7911 no.277, 7915 no.278); deferred 271/272/273/
274/275/276 remaining, 262/270 closed in 474; 275 active, next 279;
breaks 1170-1281 recorded here, positions in 507-512 range (826 total
456-1281), break 614 before the range and 615-619 inside it recorded
earlier. Offsets TK entry-729 to 7910, -730 from 7912, -731 from 7916;
IW TK+1372 then 1373/1374/1375/1377; Shamela 539 (7830-7837), 540
(7838-7843), 542 (7844-7845). Break tails (deferred/covered entry
between their entries, incl. dual 8388/8389) preserved verbatim.
Expected counts: jarh 13/3/0, hadith 10/0/6, deaths 4/1/11,
relations full 110/120, displayed 70/64, dropped 40/56;
non-thabit 2 (mukhtalaf 7831; mursal 7832), none dropped; hikaya 7830.
Steps 1-7 adapted from verify481 (step 6 universe parts-first
mains-overwrite, 384 lesson; step 6b/6c coverage flags adjudicated by
direct read, 395/7864 lessons, distinctive head يونس/أبو); step 8
numbering-alert arithmetic (5921 lesson; part B cites breaks 615-619
again after the span, so the span scan is restricted to the span),
step 9 covered/deferred/break triangulation vs main records + audit
lines + live bodies + live Taqrib, step 10 every record vs its live
body and live Taqrib entry, step 11 counts, step 12 summary.
Live bodies: tmp/485/bodies_8119_9680.json (IW 8119-9680 fetched live
in surveys 484/485, range bodies re-fetched and matched in 485);
live Taqrib: sh_539/sh_540/sh_542 (live485) + sh_597-606 + earlier
pages for deferred/future entries.
"""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch485.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch485_full.json', encoding='utf-8'))
EXPECTED_485 = list(range(7830, 7846))  # batch 485: 16 new 7830-7845 sequential, no vacancy  [SELF-EXCLUSION SITE 1 of 2, 324 lesson]
assert [r['n'] for r in trimmed] == EXPECTED_485
assert [r['n'] for r in full] == EXPECTED_485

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
BRACKET_OK = {('trimmed', 7830, 'full'), ('full', 7830, 'full'), ('trimmed', 7840, 'full'), ('full', 7840, 'full'), ('trimmed', 7843, 'full'), ('full', 7843, 'full')}  # (coordinator, batch 485): verbatim Taqrib brackets in full of 7830 [قبل المائة], 7840 [المروزي], 7843 [الليثي] (live Shamela 539/540); render-level tofu, data correct.
COLON_OK = set()  # (coordinator, batch 485): no colon in any visible field.
PAREN_OK = set()  # (coordinator, batch 485): no parens in any visible field (scan_batch 485 paren 0).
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
WIDTH_OK = set()  # (coordinator, batch 485): widest chain title 1338.09px at 7839, under the 1460 limit (see audit).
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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 485): non-thabit 2 (mukhtalaf 7831 grandfather/grandmother; mursal 7832 Ya'la ibn Murra) all displayed, none dropped.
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
ALLOWED_DUPES = set()  # (coordinator, batch 485): no duplicate-name pair.
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
# (coordinator, batch 485; 384 lesson): universe built parts-first,
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch485.json and any batch481_part*.json). SELF-EXCLUSION SITE 2 of 2 in code
# (324 lesson): this prior list feeds exact-name, token-subsequence and
# distinctive-word checks; header/EXPECTED_485 above is the first site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) == 485:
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
SUBSEQ_ALLOW = {(7830, 4), (7830, 81)}  # (coordinator, batch 485): 2 flags, ALL DIFFERENT by direct read of prior MAIN records (395 rule): (7830,4) Anas ibn Malik (batch1, audit_batch1 line 31) — named in 7830 full only as the man he willed to pray over him; (7830,81) Ibn Ulayya Isma'il ibn Ibrahim (batch6) — token subsequence via «ابن ... عليه» in 7830 full, another man.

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

# 6c) Distinctive-word coverage check (coordinator, batch 485; 7864<-413
# lesson): a prior record sharing a RARE name token (document frequency
# <= 5 in universe names) with a new record's name AND containing one of
# this batch's name heads (يونس / أبو)
# is flagged for direct-read adjudication; relatives (son/father) are
# the expected hits, a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = {(7842, 745), (7844, 6294)}  # (coordinator, batch 485): 2 flags, ALL DIFFERENT by direct read of prior MAIN records: (7842,745) Waqdan Abu Ya'fur (batch46) — 7842's father (rare token يعفور); (7844,6294) Muhammad ibn Sa'd al-Ansari al-Ashhali (batch389) — another Ashhali, centuries later (rare token الأشهلي).
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('يونس', 'ابن', 'ابو', 'ابي') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if ('يونس' in _pt or 'ابو' in _pt) and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7901-7923 new of 7899-7923; 7 covered; 2 deferred in range; breaks 1170-1281 in 507-512 range)
entry_of = {7830: 7901, 7831: 7902, 7832: 7903, 7833: 7904, 7834: 7905, 7835: 7906, 7836: 7908, 7837: 7910, 7838: 7912, 7839: 7913, 7840: 7917, 7841: 7918, 7842: 7920, 7843: 7921, 7844: 7922, 7845: 7923}  # batch 485: entries 7899-7923 = 16 new + 7 covered + 2 deferred; Shamela 539 (7830-7837), 540 (7838-7843), 542 (7844-7845); deferrals 275 active, next 279.
LIVE_ENTRIES = {7921: 'يونس ابن يوسف ابن حماس بكسر المهملة وتخفيف الميم وآخره مهملة [الليثي] ثقة عابد من السادسة وقال ابن حبان هو يوسف ابن يونس وهم من قلبه والله أعلم م س ق'}  # (coordinator, batch 485): norm dump glues the «آخر الأسماء» colophon onto entry 7921 so its symbols are not trailing (esym ''); live Shamela 540 text used instead (447 precedent), checked again in step 10.
LIVE_SYMBOLS = {7921: 'مسق'}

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
RANK_HEAD_ONLY = {}  # (coordinator, batch 485): no occurrence / every rank worded in its Taqrib entry (live sh_539/sh_540/sh_542).
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 485): no occurrence / every rank worded in its Taqrib entry (live sh_539/sh_540/sh_542).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 485): no occurrence / every rank worded in its Taqrib entry (live sh_539/sh_540/sh_542).
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 485): no occurrence / every rank worded in its Taqrib entry (live sh_539/sh_540/sh_542).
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
# covered + deferred citations, and all 826 break phrases (456-1281) checked
# arithmetically. MAP from survey485.md table (live heads + live Taqrib
# sh_539/sh_540/sh_542). Part B cites breaks 615-619 again after the span,
# so the break scan below is restricted to the span itself.
MAP = {7830: (7901, 7172, 8544, 539, 729, 1372), 7831: (7902, 7173, 8545, 539, 729, 1372), 7832: (7903, 7174, 8546, 539, 729, 1372), 7833: (7904, 7175, 8547, 539, 729, 1372), 7834: (7905, 7176, 8548, 539, 729, 1372), 7835: (7906, 7177, 8549, 539, 729, 1372), 7836: (7908, 7179, 8551, 539, 729, 1372), 7837: (7910, 7181, 8553, 539, 729, 1372), 7838: (7912, 7182, 8554, 540, 730, 1372), 7839: (7913, 7183, 8555, 540, 730, 1372), 7840: (7917, 7186, 8559, 540, 731, 1373), 7841: (7918, 7187, 8560, 540, 731, 1373), 7842: (7920, 7189, 8563, 540, 731, 1374), 7843: (7921, 7190, 8564, 540, 731, 1374), 7844: (7922, 7191, 8566, 542, 731, 1375), 7845: (7923, 7192, 8569, 542, 731, 1377)}  # n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert (_tko is None or _e - _tko == _tk) and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {7899: 951, 7900: 1174, 7907: 188, 7909: 156, 7914: 1238, 7916: 755, 7919: 108}  # batch 485: 7 covered entries in range
DEFERRED_CLOSED = {7502: 262, 7627: 270}  # 262 closed covered by 7657; 270 closed new as 7663 (both in 474)
DEFERRED_BOUNDARY = {7669: 271, 7689: 272, 7777: 273, 7779: 274, 7792: 275, 7890: 276, 7911: 277, 7915: 278}  # 271-278 all remaining (277/278 in range); 275 active, next 279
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
          878: (9000, 8104, 8105),
          879: (9001, 8104, 8105),
          880: (9002, 8104, 8105),
          881: (9003, 8104, 8105),
          882: (9004, 8104, 8105),
          883: (9005, 8104, 8105),
          884: (9007, 8105, 8106),
          885: (9008, 8105, 8106),
          886: (9009, 8105, 8106),
          887: (9010, 8105, 8106),
          888: (9013, 8107, 8108),
          889: (9014, 8107, 8108),
          890: (9015, 8107, 8108),
          891: (9017, 8108, 8109),
          892: (9022, 8112, 8113),
          893: (9023, 8112, 8113),
          894: (9025, 8113, 8114),
          895: (9026, 8113, 8114),
          896: (9029, 8115, 8116),
          897: (9030, 8115, 8116),
          898: (9033, 8117, 8118),
          899: (9034, 8117, 8118),
          900: (9035, 8117, 8118),
          901: (9038, 8119, 8120),
          902: (9039, 8119, 8120),
          903: (9041, 8120, 8121),
          904: (9045, 8123, 8124),
          905: (9047, 8124, 8125),
          906: (9049, 8125, 8126),
          907: (9052, 8128, 8129),
          908: (9053, 8128, 8129),
          909: (9057, 8131, 8132),
          910: (9058, 8131, 8132),
          911: (9062, 8134, 8135),
          912: (9063, 8134, 8135),
          913: (9065, 8135, 8136),
          914: (9066, 8135, 8136),
          915: (9067, 8135, 8136),
          916: (9068, 8135, 8136),
          917: (9069, 8135, 8136),
          918: (9070, 8135, 8136),
          919: (9071, 8135, 8136),
          920: (9074, 8137, 8138),
          921: (9079, 8141, 8142),
          922: (9080, 8141, 8142),
          923: (9083, 8143, 8144),
          924: (9084, 8143, 8144),
          925: (9085, 8143, 8144),
          926: (9087, 8144, 8145),
          927: (9088, 8144, 8145),
          928: (9089, 8144, 8145),
          929: (9092, 8146, 8147),
          930: (9093, 8146, 8147),
          931: (9094, 8146, 8147),
          932: (9095, 8146, 8147),
          933: (9096, 8146, 8147),
          934: (9100, 8149, 8150),
          935: (9101, 8149, 8150),
          936: (9102, 8149, 8150),
          937: (9103, 8149, 8150),
          938: (9104, 8149, 8150),
          939: (9106, 8150, 8151),
          940: (9107, 8150, 8151),
          941: (9109, 8151, 8152),
          942: (9110, 8151, 8152),
          943: (9112, 8152, 8153),
          944: (9113, 8152, 8153),
          945: (9115, 8153, 8154),
          946: (9117, 8154, 8156),
          947: (9118, 8154, 8156),
          948: (9119, 8154, 8156),
          949: (9121, 8156, 8157),
          950: (9123, 8157, 8158),
          951: (9124, 8157, 8158),
          952: (9126, 8158, 8159),
          953: (9129, 8160, 8161),
          954: (9130, 8160, 8161),
          955: (9131, 8160, 8161),
          956: (9132, 8160, 8161),
          957: (9136, 8163, 8164),
          958: (9137, 8163, 8164),
          959: (9139, 8164, 8165),
          960: (9140, 8164, 8165),
          961: (9141, 8164, 8165),
          962: (9142, 8164, 8165),
          963: (9143, 8164, 8165),
          964: (9144, 8164, 8165),
          965: (9145, 8164, 8165),
          966: (9146, 8164, 8165),
          967: (9152, 8169, 8170),
          968: (9154, 8170, 8171),
          969: (9155, 8170, 8171),
          970: (9158, 8172, 8173),
          971: (9159, 8172, 8173),
          972: (9160, 8172, 8173),
          973: (9161, 8172, 8173),
          974: (9164, 8174, 8175),
          975: (9166, 8175, 8176),
          976: (9167, 8175, 8176),
          977: (9168, 8175, 8176),
          978: (9169, 8175, 8176),
          979: (9170, 8175, 8176),
          980: (9171, 8175, 8176),
          981: (9172, 8175, 8176),
          982: (9173, 8175, 8176),
          983: (9174, 8175, 8176),
          984: (9175, 8175, 8176),
          985: (9176, 8175, 8176),
          986: (9178, 8176, 8177),
          987: (9179, 8176, 8177),
          988: (9180, 8176, 8177),
          989: (9181, 8176, 8177),
          990: (9184, 8178, 8179),
          991: (9186, 8179, 8180),
          992: (9188, 8180, 8181),
          993: (9189, 8180, 8181),
          994: (9191, 8181, 8182),
          995: (9193, 8182, 8183),
          996: (9195, 8183, 8184),
          997: (9196, 8183, 8184),
          998: (9200, 8187, 8188),
          999: (9202, 8188, 8189),
          1000: (9203, 8188, 8189),
          1001: (9206, 8190, 8191),
          1002: (9207, 8190, 8191),
          1003: (9208, 8190, 8191),
          1004: (9209, 8190, 8191),
          1005: (9210, 8190, 8191),
          1006: (9211, 8190, 8191),
          1007: (9214, 8192, 8193),
          1008: (9215, 8192, 8193),
          1009: (9218, 8194, 8195),
          1010: (9219, 8194, 8195),
          1011: (9222, 8196, 8197),
          1012: (9223, 8196, 8197),
          1013: (9225, 8197, 8198),
          1014: (9227, 8198, 8200),
          1015: (9228, 8198, 8200),
          1016: (9230, 8200, 8201),
          1017: (9231, 8200, 8201),
          1018: (9232, 8200, 8201),
          1019: (9235, 8202, 8203),
          1020: (9236, 8202, 8203),
          1021: (9238, 8203, 8204),
          1022: (9241, 8205, 8206),
          1023: (9242, 8205, 8206),
          1024: (9243, 8205, 8206),
          1025: (9244, 8205, 8206),
          1026: (9247, 8207, 8208),
          1027: (9249, 8208, 8209),
          1028: (9251, 8209, 8210),
          1029: (9252, 8209, 8210),
          1030: (9253, 8209, 8210),
          1031: (9258, 8214, 8215),
          1032: (9264, 8219, 8220),
          1033: (9267, 8221, 8222),
          1034: (9268, 8221, 8222),
          1035: (9269, 8221, 8222),
          1036: (9270, 8221, 8222),
          1037: (9272, 8222, 8223),
          1038: (9274, 8223, 8224),
          1039: (9275, 8223, 8224),
          1040: (9276, 8223, 8224),
          1041: (9277, 8223, 8224),
          1042: (9281, 8226, 8227),
          1043: (9282, 8226, 8227),
          1044: (9283, 8226, 8227),
          1045: (9284, 8226, 8227),
          1046: (9285, 8226, 8227),
          1047: (9286, 8226, 8227),
          1048: (9287, 8226, 8227),
          1049: (9288, 8226, 8227),
          1050: (9289, 8226, 8227),
          1051: (9292, 8228, 8229),
          1052: (9293, 8228, 8229),
          1053: (9295, 8229, 8230),
          1054: (9297, 8230, 8232),
          1055: (9301, 8234, 8235),
          1056: (9303, 8235, 8236),
          1057: (9304, 8235, 8236),
          1058: (9305, 8235, 8236),
          1059: (9306, 8235, 8236),
          1060: (9307, 8235, 8236),
          1061: (9308, 8235, 8236),
          1062: (9311, 8237, 8238),
          1063: (9314, 8239, 8242),
          1064: (9317, 8241, 8240),
          1065: (9318, 8241, 8240),
          1066: (9319, 8241, 8240),
          1067: (9322, 8243, 8244),
          1068: (9324, 8244, 8246),
          1069: (9327, 8247, 8249),
          1070: (9330, 8250, 8251),
          1071: (9331, 8250, 8251),
          1072: (9332, 8250, 8251),
          1073: (9335, 8252, 8253),
          1074: (9338, 8255, 8257),
          1075: (9342, 8258, 8259),
          1076: (9343, 8258, 8259),
          1077: (9344, 8258, 8259),
          1078: (9345, 8258, 8259),
          1079: (9346, 8258, 8259),
          1080: (9347, 8258, 8259),
          1081: (9350, 8260, 8261),
          1082: (9353, 8262, 8263),
          1083: (9356, 8264, 8265),
          1084: (9357, 8264, 8265),
          1085: (9358, 8264, 8265),
          1086: (9359, 8264, 8265),
          1087: (9360, 8264, 8265),
          1088: (9361, 8264, 8265),
          1089: (9362, 8264, 8265),
          1090: (9363, 8264, 8265),
          1091: (9364, 8264, 8265),
          1092: (9365, 8264, 8265),
          1093: (9366, 8264, 8265),
          1094: (9367, 8264, 8265),
          1095: (9369, 8265, 8266),
          1096: (9370, 8265, 8266),
          1097: (9372, 8266, 8268),
          1098: (9373, 8266, 8268),
          1099: (9375, 8268, 8267),
          1100: (9377, 8267, 8269),
          1101: (9379, 8269, 8270),
          1102: (9383, 8272, 8273),
          1103: (9386, 8274, 8275),
          1104: (9387, 8274, 8275),
          1105: (9389, 8275, 8276),
          1106: (9390, 8275, 8276),
          1107: (9391, 8275, 8276),
          1108: (9392, 8275, 8276),
          1109: (9394, 8276, 8277),
          1110: (9397, 8278, 8279),
          1111: (9401, 8281, 8282),
          1112: (9402, 8281, 8282),
          1113: (9403, 8281, 8282),
          1114: (9407, 8284, 8285),
          1115: (9410, 8286, 8287),
          1116: (9411, 8286, 8287),
          1117: (9412, 8286, 8287),
          1118: (9413, 8286, 8287),
          1119: (9415, 8287, 8288),
          1120: (9416, 8287, 8288),
          1121: (9417, 8287, 8288),
          1122: (9418, 8287, 8288),
          1123: (9419, 8287, 8288),
          1124: (9420, 8287, 8288),
          1125: (9421, 8287, 8288),
          1126: (9423, 8288, 8289),
          1127: (9424, 8288, 8289),
          1128: (9425, 8288, 8289),
          1129: (9428, 8291, 8292),
          1130: (9429, 8291, 8292),
          1131: (9431, 8292, 8293),
          1132: (9436, 8297, 8298),
          1133: (9440, 8300, 8301),
          1134: (9441, 8300, 8301),
          1135: (9442, 8300, 8301),
          1136: (9443, 8300, 8301),
          1137: (9444, 8300, 8301),
          1138: (9445, 8300, 8301),
          1139: (9446, 8300, 8301),
          1140: (9447, 8300, 8301),
          1141: (9448, 8300, 8301),
          1142: (9449, 8300, 8301),
          1143: (9450, 8300, 8301),
          1144: (9454, 8303, 8304),
          1145: (9456, 8304, 8305),
          1146: (9457, 8304, 8305),
          1147: (9458, 8304, 8305),
          1148: (9459, 8304, 8305),
          1149: (9462, 8306, 8307),
          1150: (9463, 8306, 8307),
          1151: (9464, 8306, 8307),
          1152: (9465, 8306, 8307),
          1153: (9466, 8306, 8307),
          1154: (9467, 8306, 8307),
          1155: (9468, 8306, 8307),
          1156: (9471, 8308, 8309),
          1157: (9472, 8308, 8309),
          1158: (9475, 8310, 8311),
          1159: (9476, 8310, 8311),
          1160: (9478, 8311, 8312),
          1161: (9480, 8312, 8313),
          1162: (9482, 8313, 8315),
          1163: (9483, 8313, 8315),
          1164: (9484, 8313, 8315),
          1165: (9485, 8313, 8315),
          1166: (9487, 8315, 8316),
          1167: (9488, 8315, 8316),
          1168: (9489, 8315, 8316),
          1169: (9490, 8315, 8316),
          1170: (9491, 8315, 8316),
          1171: (9492, 8315, 8316),
          1172: (9493, 8315, 8316),
          1173: (9494, 8315, 8316),
          1174: (9495, 8315, 8316),
          1175: (9496, 8315, 8316),
          1176: (9498, 8316, 8317),
          1177: (9499, 8316, 8317),
          1178: (9508, 8325, 8326),
          1179: (9509, 8325, 8326),
          1180: (9510, 8325, 8326),
          1181: (9512, 8326, 8327),
          1182: (9513, 8326, 8327),
          1183: (9514, 8326, 8327),
          1184: (9515, 8326, 8327),
          1185: (9516, 8326, 8327),
          1186: (9520, 8329, 8330),
          1187: (9521, 8329, 8330),
          1188: (9522, 8329, 8330),
          1189: (9528, 8334, 8336),
          1190: (9529, 8334, 8336),
          1191: (9530, 8334, 8336),
          1192: (9532, 8336, 8337),
          1193: (9533, 8336, 8337),
          1194: (9535, 8337, 8338),
          1195: (9537, 8338, 8339),
          1196: (9538, 8338, 8339),
          1197: (9541, 8340, 8341),
          1198: (9542, 8340, 8341),
          1199: (9543, 8340, 8341),
          1200: (9544, 8340, 8341),
          1201: (9546, 8341, 8342),
          1202: (9549, 8343, 8345),
          1203: (9551, 8345, 8344),
          1204: (9553, 8344, 8347),
          1205: (9554, 8344, 8347),
          1206: (9557, 8348, 8349),
          1207: (9558, 8348, 8349),
          1208: (9562, 8351, 8352),
          1209: (9563, 8351, 8352),
          1210: (9564, 8351, 8352),
          1211: (9568, 8354, 8355),
          1212: (9569, 8354, 8355),
          1213: (9571, 8355, 8356),
          1214: (9573, 8356, 8357),
          1215: (9577, 8361, 8362),
          1216: (9578, 8361, 8362),
          1217: (9581, 8363, 8364),
          1218: (9582, 8363, 8364),
          1219: (9584, 8364, 8365),
          1220: (9585, 8364, 8365),
          1221: (9586, 8364, 8365),
          1222: (9587, 8364, 8365),
          1223: (9588, 8364, 8365),
          1224: (9591, 8366, 8367),
          1225: (9594, 8368, 8369),
          1226: (9595, 8368, 8369),
          1227: (9598, 8370, 8371),
          1228: (9599, 8370, 8371),
          1229: (9603, 8373, 8374),
          1230: (9604, 8373, 8374),
          1231: (9606, 8374, 8375),
          1232: (9607, 8374, 8375),
          1233: (9608, 8374, 8375),
          1234: (9611, 8376, 8378),
          1235: (9612, 8376, 8378),
          1236: (9613, 8376, 8378),
          1237: (9614, 8376, 8378),
          1238: (9615, 8376, 8378),
          1239: (9617, 8378, 8379),
          1240: (9618, 8378, 8379),
          1241: (9620, 8379, 8380),
          1242: (9621, 8379, 8380),
          1243: (9622, 8379, 8380),
          1244: (9623, 8379, 8380),
          1245: (9627, 8382, 8383),
          1246: (9628, 8382, 8383),
          1247: (9629, 8382, 8383),
          1248: (9630, 8382, 8383),
          1249: (9631, 8382, 8383),
          1250: (9634, 8385, 8386),
          1251: (9635, 8385, 8386),
          1252: (9636, 8385, 8386),
          1253: (9637, 8385, 8386),
          1254: (9639, 8386, 8387),
          1255: (9641, 8387, 8390),
          1256: (9642, 8387, 8390),
          1257: (9643, 8387, 8390),
          1258: (9644, 8387, 8390),
          1259: (9646, 8390, 8391),
          1260: (9648, 8391, 8392),
          1261: (9649, 8391, 8392),
          1262: (9650, 8391, 8392),
          1263: (9653, 8393, 8394),
          1264: (9654, 8393, 8394),
          1265: (9656, 8394, 8395),
          1266: (9657, 8394, 8395),
          1267: (9658, 8394, 8395),
          1268: (9660, 8395, 8397),
          1269: (9661, 8395, 8397),
          1270: (9662, 8395, 8397),
          1271: (9663, 8395, 8397),
          1272: (9666, 8398, 8399),
          1273: (9667, 8398, 8399),
          1274: (9668, 8398, 8399),
          1275: (9669, 8398, 8399),
          1276: (9671, 8399, 8400),
          1277: (9672, 8399, 8400),
          1278: (9673, 8399, 8400),
          1279: (9675, 8400, 8401),
          1280: (9676, 8400, 8401),
          1281: (9677, 8400, 8401),
}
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
        cidx = note.find('والمغطاة في الدفعة سبعة')  # part B phrasing
    if cidx < 0:
        cidx = note.find('والمغطاة في مدى الدفعة')  # parts C/D phrasing
    if cidx < 0:
        errors.append((n, 'covered clause missing'))
    for ce, cn in COVERED.items():
        if f'مغطى بالراوي {cn}' not in note:
            errors.append((n, 'covered citation', ce, cn))
    # Individual deferred citations: all parts cite 277/278 in range;
    # part A (7830-7833) also cites 271/272/276 remaining; part D
    # (7842-7845) cites 271-276 remaining + 262/270 closures; parts B/C
    # cite the active/next counts only (checked below).
    _def_check = {7911: 277, 7915: 278}
    if n <= 7833:
        _def_check.update({7669: 271, 7689: 272, 7890: 276})
    if n >= 7842:
        _def_check.update(DEFERRED_CLOSED)
        _def_check.update({7669: 271, 7689: 272, 7777: 273, 7779: 274, 7792: 275, 7890: 276})
    for de, dn in _def_check.items():
        if str(de) not in note or not re.search(rf'(?:مؤجل بالاسم|مؤجلة بالاسم|المؤجل) {dn}\b', note):
            errors.append((n, 'deferred citation', de, dn))
    if not re.search(r'(?:الفعّ?الون|النشطون) 275', note) or not re.search(r'التالي 279', note):  # part C shadda; part B المؤجل التالي/النشطون
        errors.append((n, 'active/next deferral count (275/279)'))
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
    if seen_breaks != list(range(456, 1282)):
        errors.append((n, 'break span not 456-1281 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(826 x 16 = 13216 expected)')
assert nphrases == 13216, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]


# 9) Triangulation: 7 covered in range + 2 deferred in range (277/278) +
# deferred 271-276 remaining + 262/270 closures (474) + break 614 before
# the range + breaks 615-619 in range + 112 new breaks 1170-1281, each by
# main record + audit line + live body head + live Taqrib text.
bodies = json.load(open(f'{root}/tmp/485/bodies_8119_9680.json', encoding='utf-8'))  # IW 8119-9680 live (surveys 484/485)
def _arab_digits(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
live_sh = {}
for _p in ('tmp/474/sh_524.txt', 'tmp/476/sh_525.txt') + tuple(f'tmp/481/sh_{_i}.txt' for _i in range(528, 536)) + tuple(f'tmp/484/sh_{_i}.txt' for _i in range(535, 597)) + tuple(f'tmp/485/sh_{_i}.txt' for _i in range(597, 607)) + ('tmp/485/live485/sh_539.txt', 'tmp/485/live485/sh_540.txt', 'tmp/485/live485/sh_542.txt'):
    _t = _arab_digits(open(f'{root}/{_p}', encoding='utf-8').read())
    for _m in re.finditer(r'(\d{4})- (.+?)(?= \d{4}- |$)', _t, re.S):
        live_sh[int(_m.group(1))] = _m.group(2).strip()
assert all(e in live_sh for e in range(7899, 7924)), sorted(live_sh)
assert all(e in live_sh for e in (7669, 7673, 7689, 7777, 7779, 7792, 7890, 8307, 8344, 8355)), sorted(live_sh)
def _main_record(path, n):
    dd = json.load(open(f'{root}/{path}', encoding='utf-8'))
    items = dd.values() if isinstance(dd, dict) else dd
    for rec in items:
        if isinstance(rec, dict) and rec.get('n') == n:
            return rec
    raise AssertionError((path, n, 'main record missing'))
# 7 covered entries in the 485 range: main record + audit line + live head
# (TK entry-729/-730/-731 by position) + live Taqrib entry.
_COVERED_ROWS = [(7899, 951, 'data/batch59.json', 'يونس بن أبي إسحاق', 'data/audit_batch59.md', '7899'), (7900, 1174, 'data/batch73.json', 'يونس بن بكير', 'data/audit_batch73.md', '7900'), (7907, 188, 'data/batch12.json', 'يونس بن عبد الأعلى', 'data/audit_batch12.md', None), (7909, 156, 'data/batch10.json', 'يونس بن عبيد بن دينار', 'data/audit_batch10.md', None), (7914, 1238, 'data/batch77.json', 'يونس بن محمد المؤدب', 'data/audit_batch77.md', '7914'), (7916, 755, 'data/batch47.json', 'يونس بن ميسرة بن حلبس', 'data/audit_batch47.md', '7916'), (7919, 108, 'data/batch7.json', 'يونس بن يزيد الأيلي', 'data/audit_batch7.md', None)]  # (entry, covered-by, main path, main name, audit path, audit entry string or None; audit lines of 188/156/108 print no entry number)
_COVERED_HEADS = {7899: (7170, '8542'), 7900: (7171, '8543'), 7907: (7178, '8550'), 7909: (7180, '8552'), 7914: (7184, '8556'), 7916: (7185, '8558'), 7919: (7188, '8562')}
for _e, _cn, _path, _name, _audit, _astr in _COVERED_ROWS:
    _rec = _main_record(_path, _cn)
    assert _rec['name'] == _name, (_e, _cn, _rec['name'])
    if _astr is not None:
        assert _astr in open(f'{root}/{_audit}', encoding='utf-8').read(), (_e, _audit)
    _tk, _iw = _COVERED_HEADS[_e]
    assert re.search(rf'(?<!\d){_tk} -', bodies[_iw]), (_e, _iw, bodies[_iw][:160])
    assert 'يونس' in live_sh[_e], (_e, live_sh[_e][:160])
print('  covered in range: 7 entries (7899/7900/7907/7909/7914/7916/7919) main record + audit + live head + live Taqrib OK')
# deferred 277/278 in range: no numbered TK tarjama of their own
# (consecutive neighbour heads; 278's neighbours straddle break 615).
assert re.search(r'(?<!\d)7181 -', bodies['8553']) and re.search(r'(?<!\d)7182 -', bodies['8554'])
assert 'يونس ابن عبيد الثقفي' in live_sh[7911] and 'تمييز' in live_sh[7911], live_sh[7911][:200]
assert re.search(r'(?<!\d)7184 -', bodies['8556']) and re.search(r'(?<!\d)7185 -', bodies['8558'])
assert 'يونس ابن محمد الصدوق' in live_sh[7915] and 'تمييز' in live_sh[7915], live_sh[7915][:200]
print('  deferred in range: 7911 no.277 + 7915 no.278 live neighbour heads + live Taqrib OK')
# deferred 262 CLOSED covered by 7657 (474) + 270 CLOSED new as 7663 (474):
# re-asserted here because part D numbering notes cite both closures.
assert 'ويقال هو ابن أبي إسحاق المتقدم' in live_sh[7673], live_sh[7673][:200]
assert re.search(r'(?<!\d)6947 -', bodies['8283']) and 'يحيى بن يزيد الهنائي' in bodies['8283']
_wahm = json.load(open(f'{root}/tmp/466/bodies_8090_8112.json', encoding='utf-8'))['8104']
assert 'والمعروف أن الهنائي' in _wahm and 'يحيى بن يزيد' in _wahm
assert re.search(r'(?<!\d)6956 -', bodies['8294']) and 'يحيى بن قيس الكندي' in bodies['8294']
print('  deferred 262:7502 CLOSED covered by 7657 + 270:7627 CLOSED new as 7663 (474 closures re-asserted) OK')
# deferred 271/272 remaining (cited in parts A/D).
assert re.search(r'(?<!\d)6943 -', bodies['8279']) and re.search(r'(?<!\d)6944 -', bodies['8280'])
assert 'يحيى ابن يحيى ابن كثير الليثي' in live_sh[7669], live_sh[7669][:200]
assert re.search(r'(?<!\d)6963 -', bodies['8302']) and re.search(r'(?<!\d)6964 -', bodies['8303'])
assert 'فلا أدري هو هذا أو غيره' in bodies['8302']
assert 'يزيد ابن أمية' in live_sh[7689], live_sh[7689][:200]
print('  deferred 271:7669 / 272:7689 remaining: live neighbour heads + live Taqrib OK')
# deferred 273/274/275 remaining (cited in part D).
assert re.search(r'(?<!\d)7050 -', bodies['8401']) and re.search(r'(?<!\d)7051 -', bodies['8402'])
assert 'يزيد ابن معاوية ابن أبي سفيان' in live_sh[7777], live_sh[7777][:200]
assert re.search(r'(?<!\d)7052 -', bodies['8403'])
assert 'يزيد ابن معاوية البكائي' in live_sh[7779], live_sh[7779][:200]
assert re.search(r'(?<!\d)7063 -', bodies['8416']) and re.search(r'(?<!\d)7064 -', bodies['8417'])
assert 'يزيد ابن يزيد ابن جابر الرقي' in live_sh[7792], live_sh[7792][:200]
print('  deferred 273:7777 / 274:7779 / 275:7792 remaining: consecutive live neighbour heads + live Taqrib OK')
# deferred 276 remaining (cited in parts A/D): entry 7890, no numbered TK
# between IW 8532 TK 7161 / 8533 TK 7162.
assert re.search(r'(?<!\d)7161 -', bodies['8532']) and re.search(r'(?<!\d)7162 -', bodies['8533'])
assert 'يوسف ابن ميمون الكوفي' in live_sh[7890] and 'تمييز' in live_sh[7890], live_sh[7890][:200]
print('  deferred 276:7890 remaining: live neighbour heads + live Taqrib OK (275 active, next 279)')
# break 614 before the range + breaks 615-619 inside it (recorded earlier,
# not renumbered): unnumbered bodies + brackets in live Taqrib.
for _iw, _needle in (('8541', 'يوسف ، أبو الحكم'), ('8557', 'يونس بن مسلم بن أبي صغيرة'), ('8561', 'يونس بن يزيد بن سنان'), ('8565', 'يونس الإسكاف'), ('8567', 'أبو إبراهيم الترجماني'), ('8568', 'أبو الأبرد')):
    assert _needle in bodies[_iw] and not re.search(r'(?<!\d)7\d\d\d -', bodies[_iw]), (_iw, bodies[_iw][:160])
assert 'يونس ابن مسلم' in live_sh[7915], live_sh[7915][:300]
assert 'يونس ابن يزيد ابن سنان' in live_sh[7918], live_sh[7918][:300]
assert 'أبو إبراهيم الترجماني' in live_sh[7922] and 'أبو الأبرد' in live_sh[7922], live_sh[7922][:400]
print('  break 614 before range + breaks 615-619 in range: live bodies unnumbered + live Taqrib brackets OK')
# new breaks 1170-1281: live bodies (unnumbered except six numbered TK
# tarjamas with no Taqrib entry: 7587/7597/7604/7635/7645/7654) +
# targets by main record where one exists (7826 in unassembled 484 and
# four no-record/future targets documented in the audit, target None).
_NEW_BREAKS = [(1170, '9491', 'أبو القموص زيد', 8315, ('data/batch207.json', 3379, 'زيد بن علي أبو القموص')), (1171, '9492', 'أبو قلابة عبد', 8315, ('data/batch11.json', 162, 'أبو قلابة عبد الله بن زيد الجرمي')), (1172, '9493', 'أبو قلابة عبد', 8315, ('data/batch103.json', 1651, 'عبد الملك بن محمد بن عبد الله بن محمد بن عبد الملك الرقاشي')), (1173, '9494', 'أبو قيس بن', 8315, ('data/batch203.json', 3320, 'زياد بن رياح')), (1174, '9495', 'أبو قيس الأودي', 8315, ('data/batch288.json', 4677, 'عبد الرحمن بن ثروان')), (1175, '9496', 'أبو قيس الدمشقي', 8315, ('data/batch389.json', 6295, 'محمد بن سعيد بن حسان بن قيس الأسدي الشامي المصلوب')), (1176, '9498', 'أبو كامل مظفر', 8316, ('data/batch14.json', 224, 'مظفر بن مدرك')), (1177, '9499', 'أبو كامل فضيل', 8316, ('data/batch88.json', 1422, 'فضيل بن حسين الجحدري')), (1178, '9508', 'أبو كثير الجلاح', 8325, ('data/batch151.json', 2417, 'الجلاح أبو كثير المصري')), (1179, '9509', 'أبو كثير مولى', 8325, None), (1180, '9510', 'أبو كدينة يحيى', 8325, ('data/batch473.json', 7642, 'يحيى بن المهلب')), (1181, '9512', 'أبو كريب محمد', 8326, ('data/batch7.json', 101, 'أبو كريب')), (1182, '9513', 'أبو كريمة المقدام', 8326, ('data/batch31.json', 494, 'المقدام بن معدي كرب')), (1183, '9514', 'أبو كعب السعدي', 8326, ('data/batch132.json', 2125, 'أيوب بن موسى البلقاوي')), (1184, '9515', 'أبو كعب صاحب', 8326, ('data/batch286.json', 4652, 'عبد ربه بن عبيد الأزدي أبو كعب صاحب الحرير')), (1185, '9516', 'أبو كلثم سلامة', 8326, ('data/batch233.json', 3805, 'سلامة بن بشر بن بديل العذري الدمشقي أبو كلثم')), (1186, '9520', 'أبو لبابة عثمان', 8329, ('data/batch322.json', 5223, 'عثمان بن فائد القرشي')), (1187, '9521', 'أبو لبابة مروان', 8329, ('data/batch420.json', 6800, 'مروان أبو لبابة')), (1188, '9522', 'أبو لبيد الجهضمي', 8329, ('data/batch378.json', 6122, 'لمازة بن زباد')), (1189, '9528', 'أبو ماجدة السهمي', 8334, ('data/batch334.json', 5412, 'علي بن ماجدة السهمي')), (1190, '9529', 'أبو مالك بن', 8334, ('data/batch413.json', 6680, 'مالك بن ثعلبة بن أبي مالك القرظي')), (1191, '9530', 'أبو مالك الأشجعي', 8334, ('data/batch55.json', 882, 'سعد بن طارق')), (1192, '9532', 'أبو مالك الجنبي', 8336, ('data/batch349.json', 5665, 'عمرو بن هاشم أبو مالك الجنبي الكوفي')), (1193, '9533', 'أبو مالك الغفاري', 8336, ('data/batch361.json', 5846, 'غزوان أبو مالك الغفاري الكوفي')), (1194, '9535', 'أبو مالك هو', 8337, ('data/batch310.json', 5035, 'عبيد الله بن الأخنس النخعي')), (1195, '9537', 'أبو المتوكل الناجي', 8338, ('data/batch42.json', 685, 'أبو المتوكل الناجي')), (1196, '9538', 'أبو المثنى الأملوكي', 8338, ('data/batch247.json', 4022, 'ضمضم أبو المثنى الأملوكي الحمصي')), (1197, '9541', 'أبو المثنى المؤذن', 8340, ('data/batch423.json', 6853, 'مسلم بن المثنى')), (1198, '9542', 'أبو مجاهد الطائي', 8340, ('data/batch212.json', 3466, 'سعد أبو مجاهد الطائي')), (1199, '9543', 'أبو مجلز لاحق', 8340, ('data/batch11.json', 163, 'أبو مجلز لاحق بن حميد')), (1200, '9544', 'أبو مجيبة الباهلي', 8340, ('data/batch416.json', 6732, 'مجيبة الباهلي')), (1201, '9546', 'أبو محمد بن', 8341, None), (1202, '9549', 'أبو محمد الزبيدي', 8343, ('data/batch344.json', 5585, 'عمرو بن حريش أبو محمد الزبيدي')), (1203, '9551', 'أبو محمد مولى', 8345, ('data/batch444.json', 7188, 'نافع بن عباس الأقرع')), (1204, '9553', 'أبو المحياة التيمي', 8344, ('data/batch474.json', 7660, 'يحيى بن يعلى التيمي')), (1205, '9554', 'أبو المخارق عن', 8344, None), (1206, '9557', 'أبو مخلد مهاجر', 8348, ('data/batch437.json', 7064, 'مهاجر بن مخلد أبو مخلد مولى البكرات')), (1207, '9558', 'أبو مخلد عن', 8348, ('data/batch11.json', 163, 'أبو مجلز لاحق بن حميد')), (1208, '9562', 'أبو مرثد الغنوي', 8351, ('data/batch377.json', 6108, 'كناز بن الحصين')), (1209, '9563', 'أبو مرحب أو', 8351, ('data/batch419.json', 6782, 'مرحب أو أبو مرحب')), (1210, '9564', 'أبو مرحوم عبد', 8351, ('data/batch299.json', 4866, 'عبد الرحيم بن ميمون')), (1211, '9568', 'أبو مرة مولى', 8354, ('data/batch480.json', 7752, 'يزيد أبو مرة مولى عقيل')), (1212, '9569', 'أبو مروان بن', 8354, ('data/batch98.json', 1578, 'مرار بن حمويه الهمذاني')), (1213, '9571', 'أبو مروان محمد', 8355, ('data/batch91.json', 1464, 'محمد بن عثمان بن خالد الأموي العثماني')), (1214, '9573', 'أبو مريم عبد', 8356, ('data/batch263.json', 4278, 'عبد الله بن زياد أبو مريم الأسدي')), (1215, '9577', 'أبو مريم السلولي', 8361, ('data/batch413.json', 6686, 'مالك بن ربيعة أبو مريم السلولي')), (1216, '9578', 'أبو مزاحم السمرقندي', 8361, ('data/batch209.json', 3424, 'سباع بن النضر')), (1217, '9581', 'أبو المساور الفضل', 8363, ('data/batch364.json', 5901, 'الفضل بن مساور أبو مساور البصري')), (1218, '9582', 'أبو مسعود الأنصاري', 8363, ('data/batch29.json', 461, 'أبو مسعود البدري')), (1219, '9584', 'أبو مسعود عبد', 8364, ('data/batch283.json', 4608, 'عبد الأعلى بن أبي المساور الزهري أبو مسعود الجرار الكوفي')), (1220, '9585', 'أبو مسعود سعيد', 8364, ('data/batch54.json', 871, 'سعيد بن إياس الجريري')), (1221, '9586', 'أبو مسعود أحمد', 8364, ('data/batch100.json', 1611, 'أحمد بن الفرات بن خالد')), (1222, '9587', 'أبو مسكين حر', 8364, ('data/batch158.json', 2557, 'الحر بن مسكين أبو مسكين')), (1223, '9588', 'أبو مسلم الأغر', 8364, ('data/batch128.json', 2058, 'الأغر أبو مسلم المديني')), (1224, '9591', 'أبو مسلم الجعفي', 8366, ('data/batch311.json', 5052, 'عبيد الله بن سعيد الجعفي')), (1225, '9594', 'أبو مسلمة سعيد', 8368, ('data/batch220.json', 3588, 'سعيد بن يزيد بن مسلمة الأزدي الطاحي أبو مسلمة البصري القصير')), (1226, '9595', 'أبو مسهر عبد', 8368, ('data/batch81.json', 1298, 'عبد الأعلى بن مسهر')), (1227, '9598', 'أبو مصعب أحمد', 8370, ('data/batch12.json', 192, 'أبو مصعب الزهري')), (1228, '9599', 'أبو مصعب عبد', 8370, ('data/batch300.json', 4873, 'عبد السلام بن حفص')), (1229, '9603', 'أبو مطرف بن', 8373, ('data/batch402.json', 6500, 'محمد بن عمر بن مطرف أبو المطرف ابن أبي الوزير البصري')), (1230, '9604', 'أبو مطرف عبيد', 8373, ('data/batch311.json', 5058, 'عبيد الله بن طلحة بن عبيد الله بن كريز')), (1231, '9606', 'أبو مطيع بن', 8374, ('data/batch197.json', 3225, 'رفاعة بن عوف الأنصاري')), (1232, '9607', 'أبو معاذ فضيل', 8374, ('data/batch365.json', 5918, 'فضيل بن ميسرة الأزدي العقيلي أبو معاذ البصري')), (1233, '9608', 'أبو معاذ سليمان', 8374, ('data/batch225.json', 3676, 'سليمان بن أرقم أبو معاذ البصري')), (1234, '9611', 'أبو معاوية محمد', 8376, ('data/batch6.json', 95, 'أبو معاوية الضرير')), (1235, '9612', 'أبو معاوية شيبان', 8376, ('data/batch65.json', 1051, 'شيبان بن عبد الرحمن')), (1236, '9613', 'أبو معاوية عمرو', 8376, ('data/batch347.json', 5620, 'عمرو بن عبد الله بن وهب النخعي')), (1237, '9614', 'أبو معبد مولى', 8376, ('data/batch444.json', 7186, 'نافذ أبو معبد مولى ابن عباس')), (1238, '9615', 'أبو معبد مجالد', 8376, ('data/batch415.json', 6724, 'مجالد بن مسعود')), (1239, '9617', 'أبو المعتمر يزيد', 8378, ('data/batch477.json', 7705, 'يزيد بن طهمان الرقاشي')), (1240, '9618', 'أبو المعتمر حنش', 8378, ('data/batch179.json', 2925, 'حنش بن المعتمر')), (1241, '9620', 'أبو معدان صوابه', 8379, ('data/batch430.json', 6959, 'معدان بن أبي طلحة')), (1242, '9621', 'أبو معشر البراء', 8379, ('data/batch484.json', 7826, 'يوسف بن يزيد البصري أبو معشر البراء')), (1243, '9622', 'أبو معشر التميمي', 8379, ('data/batch204.json', 3337, 'زياد بن كليب الحنظلي')), (1244, '9623', 'أبو معشر نجيح', 8379, ('data/batch66.json', 1064, 'أبو معشر نجيح بن عبد الرحمن السندي')), (1245, '9627', 'أبو المعلى العطار', 8382, ('data/batch473.json', 7646, 'يحيى بن ميمون الضبي')), (1246, '9628', 'أبو معمر عبد', 8382, ('data/batch34.json', 550, 'أبو معمر عبد الله بن سخبرة')), (1247, '9629', 'أبو معمر عبد', 8382, ('data/batch85.json', 1368, 'عبد الله بن عمرو بن أبي الحجاج')), (1248, '9630', 'أبو معمر إسماعيل', 8382, ('data/batch88.json', 1418, 'إسماعيل بن إبراهيم بن معمر')), (1249, '9631', 'أبو معن الرقاشي', 8382, ('data/batch207.json', 3387, 'زيد بن يزيد الثقفي')), (1250, '9634', 'أبو معيد حفص', 8385, ('data/batch171.json', 2807, 'حفص بن غيلان')), (1251, '9635', 'أبو المغلس ميمون', 8385, ('data/batch443.json', 7169, 'ميمون المكي')), (1252, '9636', 'أبو المغلس عبد', 8385, ('data/batch286.json', 4650, 'عبد ربه بن خالد بن عبد الملك بن قدامة النميري أبو المغلس البصري')), (1253, '9637', 'أبو مغيث بن', 8385, None), (1254, '9639', 'أبو المغيرة عبد', 8386, ('data/batch81.json', 1297, 'عبد القدوس بن الحجاج')), (1255, '9641', 'أبو المفضل في', 8387, None), (1256, '9642', 'أبو المقدام ثابت', 8387, ('data/batch142.json', 2288, 'ثابت بن هرمز')), (1257, '9643', 'أبو المقدام هشام', 8387, ('data/batch456.json', 7371, 'هشام بن زياد أبو المقدام')), (1258, '9644', 'أبو مكين نوح', 8387, ('data/batch451.json', 7299, 'نوح بن ربيعة')), (1259, '9646', 'أبو المليح الحسن', 8390, ('data/batch67.json', 1082, 'الحسن بن عمر')), (1260, '9648', 'أبو مليكة زهير', 8391, ('data/batch201.json', 3291, 'زهير بن عبد الله بن جدعان')), (1261, '9649', 'أبو المنذر محمد', 8391, ('data/batch397.json', 6431, 'محمد بن عبد الرحمن الطفاوي أبو المنذر البصري')), (1262, '9650', 'أبو المنذر إسماعيل', 8391, ('data/batch124.json', 1998, 'إسماعيل بن عمر الواسطي')), (1263, '9653', 'أبو المنذر عن', 8393, ('data/batch51.json', 823, 'سالم بن أبي أمية')), (1264, '9654', 'أبو منصور الحارث', 8393, ('data/batch153.json', 2460, 'الحارث بن منصور الواسطي')), (1265, '9656', 'أبو المنهال سيار', 8394, ('data/batch233.json', 3808, 'سيار بن سلامة الرياحي البصري')), (1266, '9657', 'أبو المنهال المكي', 8394, ('data/batch297.json', 4826, 'عبد الرحمن بن مطعم البناني')), (1267, '9658', 'أبو المنهال في', 8394, ('data/batch306.json', 4971, 'عبد الملك بن قتادة بن ملحان')), (1268, '9660', 'أبو المنيب عبيد', 8395, ('data/batch312.json', 5066, 'عبيد الله بن عبد الله أبو المنيب العتكي')), (1269, '9661', 'أبو المهاجر مرقمة', 8395, ('data/batch44.json', 708, 'أبو المليح بن أسامة')), (1270, '9662', 'أبو المهاجر سالم', 8395, ('data/batch208.json', 3400, 'سالم بن عبد الله الجزري')), (1271, '9663', 'أبو مهدي سعيد', 8395, ('data/batch215.json', 3518, 'سعيد بن سنان الحنفي')), (1272, '9666', 'أبو المهلب مطرح', 8398, ('data/batch427.json', 6902, 'مطرح بن يزيد')), (1273, '9667', 'أبو مودود البصري', 8398, ('data/batch365.json', 5908, 'فضة أبو مودود البصري')), (1274, '9668', 'أبو مودود البصري', 8398, None), (1275, '9669', 'أبو مودود الهذلي', 8398, ('data/batch301.json', 4896, 'عبد العزيز بن أبي سليمان')), (1276, '9671', 'أبو المورع عن', 8399, None), (1277, '9672', 'أبو موسى الأشعري', 8399, ('data/batch2.json', 21, 'أبو موسى الأشعري')), (1278, '9673', 'أبو موسى إسرائيل', 8399, ('data/batch121.json', 1945, 'إسرائيل بن موسى')), (1279, '9675', 'أبو موسى الحذاء', 8400, ('data/batch245.json', 3991, 'صهيب الحذاء')), (1280, '9676', 'أبو موسى محمد', 8400, ('data/batch7.json', 103, 'أبو موسى')), (1281, '9677', 'أبو موسى مالك', 8400, ('data/batch413.json', 6682, 'مالك بن الحارث الهمداني'))]
_NUMBERED_BREAKS = {1179: 7587, 1189: 7597, 1201: 7604, 1231: 7635, 1253: 7645, 1269: 7654}
for _bn, _iw, _needle, _prev_e, _target in _NEW_BREAKS:
    if _bn in _NUMBERED_BREAKS:
        assert re.search(rf'(?<!\d){_NUMBERED_BREAKS[_bn]} -', bodies[_iw]), (_bn, _iw, bodies[_iw][:160])
    else:
        assert not re.search(r'(?<!\d)7[0-9]\d\d -', bodies[_iw]), (_bn, _iw, bodies[_iw][:120])
    if _target is not None:
        _tp, _tn, _tname = _target
        _trec = _main_record(_tp, _tn)
        assert _trec['name'] == _tname, (_bn, _trec['name'])
assert 'أبو الفضل ابن خلف' in live_sh[8307]  # 1255 target entry, future new in 507
assert 'أبو محمد الهذلي' in live_sh[8344]  # 1276 target entry, future new in 509
assert 'أبو مروان الأسلمي' in live_sh[8355]  # 1253 target entry, future new in 509
print('  breaks 1170-1281: live bodies + targets OK')

# 10) Every record vs its live body (head/full/rank/tabaqa/kunya/death/
# relations/jarh/hadith) and its live Taqrib entry (sh_539/sh_540/sh_542).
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
# n: (name, rank, tabaqa, kunya, death, full shuyukh/talamid, box shuyukh/talamid) — survey485 + part notes
EXPECTED_FIELDS = {7830: ('يونس بن جبير الباهلي', 'ثقة', 'الثالثة', 'أبو غلاب', 'بعد التسعين قبل المائة', (7, 4), (6, 4)), 7831: ('يونس بن الحارث الثقفي', 'ضعيف', 'السادسة', 'غير مذكورة', 'غير مذكورة', (9, 16), (6, 6)), 7832: ('يونس بن خباب الأسيدي', 'صدوق يخطىء ورمي بالرفض', 'السادسة', 'أبو حمزة', 'غير مذكورة', (23, 26), (6, 6)), 7833: ('يونس بن راشد الحراني', 'صدوق رمي بالإرجاء', 'الثامنة', 'أبو إسحاق', 'غير مذكورة', (9, 3), (6, 3)), 7834: ('يونس بن سليم الصنعاني', 'مجهول', 'التاسعة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)), 7835: ('يونس بن سيف الكلاعي', 'مقبول', 'الرابعة', 'غير مذكورة', '120 هـ', (7, 4), (6, 4)), 7836: ('يونس بن عبيد الله العميري', 'صدوق', 'كبار العاشرة', 'أبو عبد الرحمن', 'غير مذكورة', (4, 14), (4, 6)), 7837: ('يونس بن عبيد مولى محمد بن القاسم الثقفي', 'مقبول', 'الرابعة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)), 7838: ('يونس بن أبي الفرات', 'ثقة', 'السادسة', 'أبو الفرات', 'غير مذكورة', (4, 3), (4, 3)), 7839: ('يونس بن القاسم الحنفي', 'ثقة', 'الثامنة', 'أبو عمر', 'غير مذكورة', (4, 4), (4, 4)), 7840: ('يونس بن نافع الخراساني', 'صدوق يخطىء', 'الثامنة', 'أبو غانم', 'مات سنة 159 هـ', (6, 5), (6, 5)), 7841: ('يونس بن يحيى بن نباتة', 'صدوق', 'التاسعة', 'أبو نباتة', 'مات سنة 207 هـ أو قبلها بقليل أو بعدها بقليل', (15, 11), (6, 6)), 7842: ('يونس بن أبي يعفور', 'صدوق يخطىء كثيرا', 'الثامنة', 'غير مذكورة', 'غير مذكورة', (12, 19), (6, 6)), 7843: ('يونس بن يوسف بن حماس', 'ثقة عابد', 'السادسة', 'غير مذكورة', 'غير مذكورة', (4, 5), (4, 5)), 7844: ('أبو إبراهيم الأشهلي', 'مقبول', 'الثالثة', 'أبو إبراهيم', 'غير مذكورة', (2, 1), (2, 1)), 7845: ('أبو الأبيض العنسي', 'ثقة', 'الثانية', 'أبو الأبيض', '88 هـ', (2, 3), (2, 3))}
# 7835/7837/7840 jarh formulated: Ibn Hibban alone (7840 «يخطئ» bare description);
# no jarh-unmentioned narrator in 485.
mismatch = []
for r, f in zip(trimmed, full):
    n = r['n']
    entry, tk, iw, sh, _tko, _iwo = MAP[n]
    name, rank, tab, kunya, death, full_counts, box_counts = EXPECTED_FIELDS[n]
    assert (r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death']) == (name, rank, tab, kunya, death), (n, r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death'])
    assert (len(f['shuyukh']), len(f['talamid'])) == full_counts, (n, 'full counts', len(f['shuyukh']), len(f['talamid']), full_counts)
    assert (len(r['shuyukh']), len(r['talamid'])) == box_counts, (n, 'box counts', len(r['shuyukh']), len(r['talamid']), box_counts)
    body_raw = bodies[str(iw)]
    _head_tk = tk  # all live heads numbered TK 7172-7192 in 485 range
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

# 11) Expected counts (survey485 + part notes): jarh 13/3/0, hadith 10/0/6,
# deaths 4/1/11, relations full 110/120 displayed 70/64 dropped 40/56.
JARH_LITERAL = {7830, 7831, 7832, 7833, 7834, 7836, 7838, 7839, 7841, 7842, 7843, 7844, 7845}
JARH_FORMULATED = {7835, 7837, 7840}
JARH_UNKNOWN = set()
HADITH_TEXT = {7830, 7831, 7834, 7835, 7836, 7837, 7838, 7839, 7844, 7845}
HADITH_TOPIC = set()
HADITH_NONE = {7832, 7833, 7840, 7841, 7842, 7843}
DEATH_NUMERIC = {7835, 7840, 7841, 7845}
DEATH_TEXTUAL = {7830}
DEATH_UNKNOWN = {7831, 7832, 7833, 7834, 7836, 7837, 7838, 7839, 7842, 7843, 7844}
assert JARH_LITERAL | JARH_FORMULATED | JARH_UNKNOWN == set(EXPECTED_485)
assert HADITH_TEXT | HADITH_TOPIC | HADITH_NONE == set(EXPECTED_485)
assert DEATH_NUMERIC | DEATH_TEXTUAL | DEATH_UNKNOWN == set(EXPECTED_485)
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
assert (len(JARH_LITERAL), len(JARH_FORMULATED), len(JARH_UNKNOWN)) == (13, 3, 0)
assert (len(HADITH_TEXT), len(HADITH_TOPIC), len(HADITH_NONE)) == (10, 0, 6)
assert (len(DEATH_NUMERIC), len(DEATH_TEXTUAL), len(DEATH_UNKNOWN)) == (4, 1, 11)
_full_sh = sum(len(r['shuyukh']) for r in full); _full_ta = sum(len(r['talamid']) for r in full)
_box_sh = sum(len(r['shuyukh']) for r in trimmed); _box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {_full_sh}/{_full_ta}; displayed {_box_sh}/{_box_ta}; dropped {_full_sh-_box_sh}/{_full_ta-_box_ta}')
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (110, 120, 70, 64)
assert (_full_sh - _box_sh, _full_ta - _box_ta) == (40, 56)

# 12) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY485 OK')

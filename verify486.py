#!/usr/bin/env python3
"""Independent coordinator verification for batch 486 (adapted from verify481.py).

Composition (survey486.md; audit_batch485 boundary confirmed verbatim):
entries 7924-7942 (19) = 16 new 7846-7861 + 1 covered (7940<-541)
+ 2 deferred by name (7937 #279, 7941 #280 wahm whose sawab 464 was read
directly, so deferred not covered); deferred 271/272/273/274/275/276/277/278
all remaining, 262/270 closed in 474; 277 active, next 281; breaks
1282-1453 recorded here, positions in 512-515 range (998 total 456-1453),
breaks 620-651 inside the range recorded earlier. Offsets TK entry-731
then -730 then -731 then -732; IW TK+1377 rising to TK+1408;
Shamela 542 (7846-7850), 543 (7851-7859), 544 (7860-7861). 68 break tails
(deferred/covered entry between their entries) preserved.
Expected counts: jarh 5/1/10, hadith 9/2/5, deaths 0/1/15,
relations full 24/26, displayed 24/26, dropped 0/0;
non-thabit 0 (all 50 relations thabit).
Steps 1-7 adapted from verify481 (step 6 universe parts-first
mains-overwrite, 384 lesson; step 6c distinctive-word check, 7864 lesson,
keys widened to this batch's name head أبو); step 8 numbering-alert
arithmetic (5921 lesson; part B cites breaks 620-651 again after the
span, so the span scan is restricted to the span), step 9 covered/
deferred/break triangulation vs main records + audit lines + live
bodies + live Taqrib, step 10 every record vs its live body and live
Taqrib entry, step 11 counts, step 12 summary.
"""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch486.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch486_full.json', encoding='utf-8'))
EXPECTED_486 = list(range(7846, 7862))  # batch 486: 16 new 7846-7861 sequential, no vacancy  [SELF-EXCLUSION SITE 1 of 2, 324 lesson]
assert [r['n'] for r in trimmed] == EXPECTED_486
assert [r['n'] for r in full] == EXPECTED_486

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
BRACKET_OK = {('trimmed', 7854, 'full'), ('full', 7854, 'full'), ('trimmed', 7856, 'full'), ('full', 7856, 'full')}  # (coordinator, batch 486): brackets verbatim Taqrib in 7854 «[المصري]» and 7856 «[وثقه بن معين من السادسة]» (live Shamela 543); data correct, fix render-level.
COLON_OK = set()  # (coordinator, batch 486): no colon in any visible field.
PAREN_OK = set()  # (coordinator, batch 486): no parens in any visible field (scan_batch 486 paren 0).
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
WIDTH_OK = set()  # (coordinator, batch 486): widest chain title 1107.22px at 7855, under the 1460 limit (see audit).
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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 486): non-thabit 0, all 50 relations thabit and displayed, none dropped.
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
ALLOWED_DUPES = set()  # (coordinator, batch 486): no duplicate-name pair.
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
# (coordinator, batch 486; 384 lesson): universe built parts-first,
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch486.json and any batch486_part*.json). SELF-EXCLUSION SITE 2 of 2 in code
# (324 lesson): this prior list feeds exact-name, token-subsequence and
# distinctive-word checks; header/EXPECTED_486 above is the first site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) == 486:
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
SUBSEQ_ALLOW = {(7846, 24), (7856, 77), (7856, 7316), (7861, 491)}  # (coordinator, batch 486; 395 lesson — each adjudicated by DIRECT READ of the prior main record: (7846,24) أبي بن كعب batch2, different man (token أبيّ); (7856,77) حماد بن زيد batch5, his talmid named in full; (7856,7316) هارون بن زيد batch452, different Harun; (7861,491) عمرو بن حريث batch31, his mawla/shaykh named in full. No duplicate, no already-covered narrator among the 16.)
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

# 6c) Distinctive-word coverage check (coordinator, batch 486; 7864<-413
# lesson): a prior record sharing a RARE name token (document frequency
# <= 5 in universe names) with a new record's name AND containing one of
# this batch's name head (أبو)
# is flagged for direct-read adjudication; relatives (son/father) are
# the expected hits, a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = {(7848, 3886), (7853, 367), (7853, 3585), (7854, 3585)}  # (coordinator, batch 486; 395 lesson — DIRECT READ: (7848,3886) شقيق أبو ليث batch238 shares rare ليث only; (7853,367) أبو كبشة الأنماري batch23 shares الأنماري, different Companion; (7853/7854,3585) سعيد بن يحيى بن الأزهر batch219 shares الأزهر as grandfather. All different men.)
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('ابو', 'ابن', 'ابي') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if 'ابو' in _pt and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7924-7942; 1 covered; 2 deferred in range; breaks 1282-1453 in 512-515 range)
entry_of = {7846: 7924, 7847: 7925, 7848: 7926, 7849: 7927, 7850: 7928, 7851: 7929, 7852: 7930, 7853: 7931, 7854: 7932, 7855: 7933, 7856: 7934, 7857: 7935, 7858: 7936, 7859: 7938, 7860: 7939, 7861: 7942}  # batch 486: entries 7924-7942 = 16 new + 1 covered (7940) + 2 deferred (7937, 7941); Shamela 542/543/544
LIVE_ENTRIES = {}  # (coordinator, batch 486): norm dump parses all 16 entries cleanly (discovery-checked); live sh_542/sh_543/sh_544 checked again in step 10.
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
RANK_HEAD_ONLY = {}  # (coordinator, batch 486): no occurrence / every rank worded in its Taqrib entry (live sh_542/sh_543/sh_544), except 7856 rank wording checked in step 10 (ابن/بن) and sahabi tabaqa الأولى by convention (7846, 7853).
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 486): no occurrence / every rank worded in its Taqrib entry (live sh_542/sh_543/sh_544), except 7856 rank wording checked in step 10 (ابن/بن) and sahabi tabaqa الأولى by convention (7846, 7853).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 486): no occurrence / every rank worded in its Taqrib entry (live sh_542/sh_543/sh_544), except 7856 rank wording checked in step 10 (ابن/بن) and sahabi tabaqa الأولى by convention (7846, 7853).
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 486): no occurrence / every rank worded in its Taqrib entry (live sh_542/sh_543/sh_544), except 7856 rank wording checked in step 10 (ابن/بن) and sahabi tabaqa الأولى by convention (7846, 7853).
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
# covered + deferred citations, and all 998 break phrases (456-1453) checked
# arithmetically. MAP from survey486.md table (live heads + live Taqrib
# sh_542/sh_543/sh_544). Part B cites breaks 620-651 again after the span,
# so the break scan below is restricted to the span itself.
MAP = {7846: (7924, 7193, 8570, 542, 731, 1377), 7847: (7925, 7194, 8571, 542, 731, 1377), 7848: (7926, 7196, 8579, 542, 730, 1383), 7849: (7927, 7197, 8582, 542, 730, 1385), 7850: (7928, 7198, 8583, 542, 730, 1385), 7851: (7929, 7199, 8584, 543, 730, 1385), 7852: (7930, 7200, 8585, 543, 730, 1385), 7853: (7931, 7201, 8586, 543, 730, 1385), 7854: (7932, 7202, 8590, 543, 730, 1388), 7855: (7933, 7203, 8595, 543, 730, 1392), 7856: (7934, 7204, 8597, 543, 730, 1393), 7857: (7935, 7205, 8603, 543, 730, 1398), 7858: (7936, 7206, 8604, 543, 730, 1398), 7859: (7938, 7207, 8607, 543, 731, 1400), 7860: (7939, 7208, 8610, 544, 731, 1402), 7861: (7942, 7210, 8618, 544, 732, 1408)}
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert (_tko is None or _e - _tko == _tk) and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {7940: 541}  # batch 486: 1 covered entry in range
DEFERRED_IN_RANGE = {7937: 279, 7941: 280}  # batch 486: 2 deferred by name in range
DEFERRED_CLOSED = {7502: 262, 7627: 270}  # 262 closed covered by 7657; 270 closed new as 7663 (both in 474)
DEFERRED_BOUNDARY = {7669: 271, 7689: 272, 7777: 273, 7779: 274, 7792: 275, 7890: 276, 7911: 277, 7915: 278}  # 271-278 all remaining; 277 active, next 281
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
          1282: (9683, 8406, 8408),
          1283: (9684, 8406, 8408),
          1284: (9686, 8408, 8409),
          1285: (9687, 8408, 8409),
          1286: (9689, 8409, 8410),
          1287: (9690, 8409, 8410),
          1288: (9693, 8411, 8412),
          1289: (9694, 8411, 8412),
          1290: (9697, 8413, 8414),
          1291: (9698, 8413, 8414),
          1292: (9700, 8414, 8415),
          1293: (9701, 8414, 8415),
          1294: (9702, 8414, 8415),
          1295: (9703, 8414, 8415),
          1296: (9704, 8414, 8415),
          1297: (9706, 8415, 8416),
          1298: (9707, 8415, 8416),
          1299: (9709, 8416, 8417),
          1300: (9710, 8416, 8417),
          1301: (9712, 8417, 8418),
          1302: (9713, 8417, 8418),
          1303: (9715, 8418, 8419),
          1304: (9718, 8420, 8421),
          1305: (9720, 8421, 8423),
          1306: (9721, 8421, 8423),
          1307: (9725, 8425, 8426),
          1308: (9726, 8425, 8426),
          1309: (9727, 8425, 8426),
          1310: (9728, 8425, 8426),
          1311: (9729, 8425, 8426),
          1312: (9730, 8425, 8426),
          1313: (9731, 8425, 8426),
          1314: (9733, 8426, 8427),
          1315: (9734, 8426, 8427),
          1316: (9735, 8426, 8427),
          1317: (9736, 8426, 8427),
          1318: (9737, 8426, 8427),
          1319: (9738, 8426, 8427),
          1320: (9739, 8426, 8427),
          1321: (9743, 8429, 8430),
          1322: (9744, 8429, 8430),
          1323: (9745, 8429, 8430),
          1324: (9747, 8430, 8431),
          1325: (9750, 8432, 8433),
          1326: (9752, 8433, 8434),
          1327: (9753, 8433, 8434),
          1328: (9754, 8433, 8434),
          1329: (9755, 8433, 8434),
          1330: (9756, 8433, 8434),
          1331: (9759, 8435, 8437),
          1332: (9760, 8435, 8437),
          1333: (9762, 8437, 8438),
          1334: (9763, 8437, 8438),
          1335: (9764, 8437, 8438),
          1336: (9765, 8437, 8438),
          1337: (9766, 8437, 8438),
          1338: (9767, 8437, 8438),
          1339: (9768, 8437, 8438),
          1340: (9771, 8439, 8440),
          1341: (9772, 8439, 8440),
          1342: (9775, 8441, 8442),
          1343: (9777, 8442, 8443),
          1344: (9778, 8442, 8443),
          1345: (9779, 8442, 8443),
          1346: (9780, 8442, 8443),
          1347: (9781, 8442, 8443),
          1348: (9782, 8442, 8443),
          1349: (9783, 8442, 8443),
          1350: (9785, 8443, 8444),
          1351: (9786, 8443, 8444),
          1352: (9788, 8444, 8445),
          1353: (9792, 8447, 8449),
          1354: (9793, 8447, 8449),
          1355: (9799, 8453, 8454),
          1356: (9800, 8453, 8454),
          1357: (9802, 8454, 8455),
          1358: (9803, 8454, 8455),
          1359: (9804, 8454, 8455),
          1360: (9805, 8454, 8455),
          1361: (9806, 8454, 8455),
          1362: (9807, 8454, 8455),
          1363: (9808, 8454, 8455),
          1364: (9810, 8455, 8456),
          1365: (9811, 8455, 8456),
          1366: (9812, 8455, 8456),
          1367: (9813, 8455, 8456),
          1368: (9814, 8455, 8456),
          1369: (9815, 8455, 8456),
          1370: (9817, 8456, 8458),
          1371: (9818, 8456, 8458),
          1372: (9819, 8456, 8458),
          1373: (9820, 8456, 8458),
          1374: (9821, 8456, 8458),
          1375: (9822, 8456, 8458),
          1376: (9824, 8458, 8459),
          1377: (9825, 8458, 8459),
          1378: (9826, 8458, 8459),
          1379: (9827, 8458, 8459),
          1380: (9828, 8458, 8459),
          1381: (9829, 8458, 8459),
          1382: (9830, 8458, 8459),
          1383: (9831, 8458, 8459),
          1384: (9832, 8458, 8459),
          1385: (9833, 8458, 8459),
          1386: (9834, 8458, 8459),
          1387: (9835, 8458, 8459),
          1388: (9836, 8458, 8459),
          1389: (9837, 8458, 8459),
          1390: (9838, 8458, 8459),
          1391: (9839, 8458, 8459),
          1392: (9840, 8458, 8459),
          1393: (9841, 8458, 8459),
          1394: (9842, 8458, 8459),
          1395: (9843, 8458, 8459),
          1396: (9845, 8459, 8460),
          1397: (9846, 8459, 8460),
          1398: (9847, 8459, 8460),
          1399: (9848, 8459, 8460),
          1400: (9849, 8459, 8460),
          1401: (9850, 8459, 8460),
          1402: (9851, 8459, 8460),
          1403: (9852, 8459, 8460),
          1404: (9853, 8459, 8460),
          1405: (9854, 8459, 8460),
          1406: (9855, 8459, 8460),
          1407: (9856, 8459, 8460),
          1408: (9857, 8459, 8460),
          1409: (9858, 8459, 8460),
          1410: (9859, 8459, 8460),
          1411: (9860, 8459, 8460),
          1412: (9861, 8459, 8460),
          1413: (9862, 8459, 8460),
          1414: (9863, 8459, 8460),
          1415: (9864, 8459, 8460),
          1416: (9865, 8459, 8460),
          1417: (9866, 8459, 8460),
          1418: (9867, 8459, 8460),
          1419: (9868, 8459, 8460),
          1420: (9869, 8459, 8460),
          1421: (9870, 8459, 8460),
          1422: (9871, 8459, 8460),
          1423: (9872, 8459, 8460),
          1424: (9873, 8459, 8460),
          1425: (9874, 8459, 8460),
          1426: (9875, 8459, 8460),
          1427: (9876, 8459, 8460),
          1428: (9877, 8459, 8460),
          1429: (9878, 8459, 8460),
          1430: (9879, 8459, 8460),
          1431: (9880, 8459, 8460),
          1432: (9881, 8459, 8460),
          1433: (9882, 8459, 8460),
          1434: (9883, 8459, 8460),
          1435: (9884, 8459, 8460),
          1436: (9885, 8459, 8460),
          1437: (9886, 8459, 8460),
          1438: (9887, 8459, 8460),
          1439: (9888, 8459, 8460),
          1440: (9889, 8459, 8460),
          1441: (9890, 8459, 8460),
          1442: (9891, 8459, 8460),
          1443: (9892, 8459, 8460),
          1444: (9893, 8459, 8460),
          1445: (9894, 8459, 8460),
          1446: (9895, 8459, 8460),
          1447: (9896, 8459, 8460),
          1448: (9897, 8459, 8460),
          1449: (9898, 8459, 8460),
          1450: (9899, 8459, 8460),
          1451: (9901, 8460, 8461),
          1452: (9903, 8461, 8462),
          1453: (9904, 8461, 8462)}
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
    cidx = note.find('والمدخل المغطى في الدفعة')  # part A phrasing
    if cidx < 0:
        cidx = note.find('والمغطاة في الدفعة مدخل واحد')  # part B phrasing
    if cidx < 0:
        cidx = note.find('والمغطاة في مدى الدفعة')  # parts C/D phrasing
    if cidx < 0:
        errors.append((n, 'covered clause missing'))
    for ce, cn in COVERED.items():
        if f'مغطى بالراوي {cn}' not in note:
            errors.append((n, 'covered citation', ce, cn))
    # Individual deferred citations: part A (7846-7849) cites 271/272/276/277/278
    # remaining; part D (7858-7861) cites 262/270 closures + 271-278 remaining;
    # parts B/C cite the in-range deferred + active/next counts (checked below).
    _def_check = {}
    if n <= 7849:
        _def_check = {7669: 271, 7689: 272, 7890: 276, 7911: 277, 7915: 278}
    if n >= 7858:
        _def_check = dict(DEFERRED_CLOSED); _def_check.update(DEFERRED_BOUNDARY)
    for de, dn in _def_check.items():
        if str(de) not in note or not re.search(rf'(?:مؤجل بالاسم|المؤجل) {dn}\b', note):
            errors.append((n, 'deferred citation', de, dn))
    for de, dn in DEFERRED_IN_RANGE.items():
        if str(de) not in note or not re.search(rf'(?:مؤجل بالاسم|المؤجل|مؤجلة بالاسم) {dn}\b', note):
            errors.append((n, 'in-range deferred citation', de, dn))
    if not re.search(r'(?:الفعّ?الون|النشطون) 277', note) or not re.search(r'التالي 281', note):  # part C shadda; part B المؤجل التالي/النشطون
        errors.append((n, 'active/next deferral count (277/281)'))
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
    if seen_breaks != list(range(456, 1454)):
        errors.append((n, 'break span not 456-1453 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(998 x 16 = 15968 expected)')
assert nphrases == 15968, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]


# 9) Triangulation: 1 covered + 2 deferred in range + deferred 262/270
# closures (474) + deferred 271-278 remaining + breaks 620-651 in range +
# 172 new breaks 1282-1453, each by main record + audit line (covered) +
# live body head + live Taqrib text.
bodies = json.load(open(f'{root}/tmp/486/bodies_8119_9905.json', encoding='utf-8'))  # IW 8119-9905 live (surveys 474-486)
def _arab_digits(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
live_sh = {}
for _p in ('tmp/474/sh_524.txt', 'tmp/474/sh_525.txt', 'tmp/476/sh_525.txt') + tuple(f'tmp/481/sh_{_i}.txt' for _i in range(528, 535)) + tuple(f'tmp/484/sh_{_i}.txt' for _i in range(535, 597)) + tuple(f'tmp/485/sh_{_i}.txt' for _i in range(597, 607)) + tuple(f'tmp/486/sh_{_i}.txt' for _i in range(607, 617)) + tuple(f'tmp/486/live486/sh_{_i}.txt' for _i in range(542, 546)):
    _t = _arab_digits(open(f'{root}/{_p}', encoding='utf-8').read())
    for _m in re.finditer(r'(\d{4})- (.+?)(?= \d{4}- |$)', _t, re.S):
        live_sh[int(_m.group(1))] = _m.group(2).strip()
assert all(e in live_sh for e in range(7924, 7943)), sorted(live_sh)
assert all(e in live_sh for e in (7669, 7673, 7689, 7777, 7779, 7792, 7890, 7911, 7915, 8186, 8232, 8386, 8404, 8407, 8422, 8436, 8448, 8457, 8459)), sorted(live_sh)
def _main_record(path, n):
    dd = json.load(open(f'{root}/{path}', encoding='utf-8'))
    items = dd.values() if isinstance(dd, dict) else dd
    for rec in items:
        if isinstance(rec, dict) and rec.get('n') == n:
            return rec
    raise AssertionError((path, n, 'main record missing'))
# 1 covered entry in the 486 range: main record + audit line + live head + live Taqrib.
_rec = _main_record('data/batch34.json', 541)
assert _rec['name'] == 'أبو الأسود الدؤلي', _rec['name']
assert 'التقريب 7940' in open(f'{root}/data/audit_batch34.md', encoding='utf-8').read()
assert re.search(r'(?<!\d)7209 -', bodies['8616']) and 'أبو الأسود الديلي' in bodies['8616']
assert 'أبو الأسود الديلي' in live_sh[7940] and 'ظالم' in live_sh[7940]
print('  covered in range: 7940<-541 main record (batch34) + audit line 32 + live head IW 8616/TK 7209 + live Taqrib OK')
# 2 deferred by name in range: no numbered TK tarjama of their own.
assert 'في ترجمة أبي الحويرث' in bodies['8606'] and not re.search(r'(?<!\d)72\d\d -', bodies['8606'][:200])
assert re.search(r'(?<!\d)7206 -', bodies['8604']) and re.search(r'(?<!\d)7207 -', bodies['8607'])
assert 'أبو إسحاق عن أبي الحويرث مجهول' in live_sh[7937]
print('  deferred 279:7937 remaining: unnumbered body IW 8606 between TK 7206/7207 + live Taqrib OK')
assert 'أبو الأسود السلمي' in bodies['8617'] and 'أبي اليسر السلمي' in bodies['8617'] and 'وهو [ ص: 39 ] الصواب' in bodies['8617'] and not re.search(r'(?<!\d)72\d\d -', bodies['8617'][:200])
assert re.search(r'(?<!\d)7210 -', bodies['8618'])
_rec464 = _main_record('data/batch29.json', 464)
assert _rec464['name'] == 'أبو اليسر', _rec464['name']
assert 'وقيل الصواب أبو اليسر السلمي' in live_sh[7941]
print('  deferred 280:7941 remaining (wahm, sawab 464 read directly in batch29): unnumbered body IW 8617 between TK 7209/7210 + live Taqrib OK — deferred, not covered')
# deferred 262 CLOSED covered by 7657 (474) + 270 CLOSED new as 7663 (474):
# re-asserted here because part D numbering notes cite both closures.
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
# deferred 272 remaining: entry 7689, no numbered TK between IW 8302 TK 6963 / 8303 TK 6964.
assert re.search(r'(?<!\d)6963 -', bodies['8302']) and re.search(r'(?<!\d)6964 -', bodies['8303'])
assert 'فلا أدري هو هذا أو غيره' in bodies['8302']
assert 'يزيد ابن أمية' in live_sh[7689], live_sh[7689][:200]
print('  deferred 272:7689 remaining: live neighbour heads + 7688 tail + live Taqrib OK')
# deferred 273/274/275 remaining: consecutive neighbour heads, live Taqrib present.
assert re.search(r'(?<!\d)7050 -', bodies['8401']) and re.search(r'(?<!\d)7051 -', bodies['8402'])
assert 'يزيد ابن معاوية ابن أبي سفيان' in live_sh[7777], live_sh[7777][:200]
assert re.search(r'(?<!\d)7052 -', bodies['8403'])
assert 'يزيد ابن معاوية البكائي' in live_sh[7779], live_sh[7779][:200]
assert re.search(r'(?<!\d)7063 -', bodies['8416']) and re.search(r'(?<!\d)7064 -', bodies['8417'])
assert 'يزيد ابن يزيد ابن جابر الرقي' in live_sh[7792], live_sh[7792][:200]
assert 'شيخ من أهل الرقة' in bodies['8416']
print('  deferred 273:7777 / 274:7779 / 275:7792 remaining: consecutive live neighbour heads (7050/7051, 7051/7052, 7063/7064) + live Taqrib OK')
# deferred 276/277/278 remaining: consecutive neighbour heads, live Taqrib present.
assert re.search(r'(?<!\d)7161 -', bodies['8532']) and re.search(r'(?<!\d)7162 -', bodies['8533'])
assert 'يوسف ابن ميمون الكوفي' in live_sh[7890], live_sh[7890][:200]
assert re.search(r'(?<!\d)7180 -', bodies['8552']) and re.search(r'(?<!\d)7181 -', bodies['8553'])
assert 'يونس ابن عبيد الثقفي' in live_sh[7911], live_sh[7911][:200]
assert re.search(r'(?<!\d)7184 -', bodies['8556']) and re.search(r'(?<!\d)7185 -', bodies['8558'])
assert 'يونس ابن محمد الصدوق' in live_sh[7915], live_sh[7915][:200]
print('  deferred 276:7890 / 277:7911 / 278:7915 remaining: consecutive live neighbour heads (7161/7162, 7180/7181, 7184/7185) + live Taqrib OK (277 active, next 281)')
# breaks 620-651 inside the range (recorded earlier, not renumbered):
# unnumbered bodies except 621 (TK 7195, no Taqrib entry), 643 = deferred
# 7937 body, 651 = deferred 7941 body; targets by main record.
_RANGE_BREAKS = [(620, '8572', 'أبو أحمد الزبيري', 7925, True, (('data/batch78.json', 1260, 'محمد بن عبد الله بن الزبير'),)), (621, '8573', 'أبو أحمد', 7925, True, ()), (622, '8574', 'أبو الأحوص البغوي', 7925, True, (('data/batch385.json', 6241, 'محمد بن حيان أبو الأحوص البغوي'),)), (623, '8575', 'أبو الأحوص الجشمي', 7925, True, (('data/batch354.json', 5737, 'عوف بن مالك بن نضلة'),)), (624, '8576', 'أبو الأحوص الحنفي', 7925, True, (('data/batch9.json', 139, 'أبو الأحوص سلام بن سليم'),)), (625, '8577', 'أبو الأحوص الشامي', 7925, True, (('data/batch174.json', 2844, 'حكيم بن عمير بن الأحوص'),)), (626, '8578', 'أبو الأحوص قاضي عكبرا', 7925, True, (('data/batch103.json', 1649, 'محمد بن الهيثم بن حماد بن واقد الثقفي'),)), (627, '8580', 'أبو إدام المحاربي', 7926, True, (('data/batch226_full.json', 3693, 'سليمان بن زيد المحاربي أبو إدام الكوفي'),)), (628, '8581', 'أبو إدريس الخولاني', 7926, True, (('data/batch37.json', 587, 'عائذ الله بن عبد الله أبو إدريس الخولاني'),)), (629, '8587', 'أبو الأزهر الباهلي', 7931, True, (('data/batch240.json', 3913, 'صالح بن درهم الباهلي'),)), (630, '8588', 'أبو الأزهر النيسابوري', 7931, True, (('data/batch99.json', 1599, 'أحمد بن الأزهر بن منيع'),)), (631, '8589', 'أبو الأزهر الدمشقي', 7931, True, (('data/batch433.json', 7005, 'المغيرة بن فروة'),)), (632, '8591', 'أبو أسامة الحجام', 7932, True, (('data/batch207.json', 3388, 'زيد الحجام'),)), (633, '8592', 'أبو أسامة الرقي', 7932, True, (('data/batch207.json', 3378, 'زيد بن علي بن دينار'),)), (634, '8593', 'أبو أسامة القرشي الكوفي', 7932, True, (('data/batch7.json', 111, 'أبو أسامة'),)), (635, '8594', 'أبو الأسباط الحارثي', 7932, True, (('data/batch135.json', 2170, 'بشر بن رافع الحارثي'),)), (636, '8596', 'أبو إسحاق الكوفي', 7933, True, (('data/batch279.json', 4538, 'عبد الله بن ميسرة الحارثي أبو ليلى الكوفي أو الواسطي'),)), (637, '8598', 'أبو إسحاق الحميسي', 7934, True, (('data/batch181.json', 2955, 'خازم بن الحسين'),)), (638, '8599', 'أبو إسحاق السبيعي', 7934, True, (('data/batch5.json', 75, 'أبو إسحاق السبيعي'),)), (639, '8600', 'أبو إسحاق الشيباني', 7934, True, (('data/batch55.json', 887, 'سليمان بن أبي سليمان الشيباني'),)), (640, '8601', 'أبو إسحاق الطالقاني', 7934, True, (('data/batch109.json', 1747, 'إبراهيم بن إسحاق بن عيسى الطالقاني'),)), (641, '8602', 'أبو إسحاق الفزاري', 7934, True, (('data/batch71.json', 1139, 'إبراهيم بن محمد بن الحارث الفزاري'),)), (642, '8605', 'أبو إسحاق الهروي', 7936, True, (('data/batch92.json', 1478, 'إبراهيم بن عبد الله الهروي'),)), (643, '8606', 'أبو إسحاق', 7936, True, ()), (644, '8608', 'أبو إسرائيل الملائي', 7938, True, (('data/batch123.json', 1976, 'إسماعيل بن خليفة'),)), (645, '8609', 'أبو أسماء الرحبي', 7938, True, (('data/batch40.json', 647, 'عمرو بن مرثد'),)), (646, '8611', 'أبو أسماء', 7939, True, (('data/batch274.json', 4459, 'عبد الله بن كيسان التيمي'),)), (647, '8612', 'أبو إسماعيل الأسلمي', 7939, True, (('data/batch137.json', 2195, 'بشير بن سلمان الكندي'),)), (648, '8613', 'أبو إسماعيل', 7939, True, (('data/batch103.json', 1656, 'محمد بن إسماعيل بن يوسف السلمي الترمذي'),)), (649, '8614', 'أبو إسماعيل القناد', 7939, True, (('data/batch112.json', 1800, 'إبراهيم بن عبد الملك'),)), (650, '8615', 'أبو إسماعيل المؤدب', 7939, True, (('data/batch110.json', 1762, 'إبراهيم بن سليمان بن رزين'),)), (651, '8617', 'أبو الأسود السلمي', 7940, False, (('data/batch29.json', 464, 'أبو اليسر'),))]
_NUMBERED_RANGE_BREAKS = {621: 7195}
for _bn, _iw, _needle, _prev_e, _bracket, _targets in _RANGE_BREAKS:
    assert _needle in bodies[_iw], (_bn, _iw, bodies[_iw][:160])
    if _bn in _NUMBERED_RANGE_BREAKS:
        assert re.search(rf'(?<!\d){_NUMBERED_RANGE_BREAKS[_bn]} -', bodies[_iw]), (_bn, _iw, bodies[_iw][:160])
    else:
        assert not re.search(r'(?<!\d)7[0-9]\d\d -', bodies[_iw][:300]), (_bn, _iw, bodies[_iw][:120])
    if _bracket:
        assert '[]' in live_sh[_prev_e], (_bn, _prev_e, live_sh[_prev_e][:300])
    for _tp, _tn, _tname in _targets:
        assert _tp is not None, (_bn, _tn, 'range-break target without main record')
        _trec = _main_record(_tp, _tn)
        assert _trec['name'] == _tname, (_bn, _trec['name'])
print('  breaks 620-651 in range: live bodies + brackets + targets OK')
# new breaks 1282-1453: live bodies (unnumbered except six numbered tarjamas
# with no Taqrib entry: TK 7697/7709/7713/7715/7716/7717) + Shamela bracket
# after the preceding entry where present + targets by main record, except
# future-entry targets (8186/8232/8386/8459), deferred-entry targets
# (8407/8448) and two no-record targets (1430/1437, documented in survey).
_NEW_BREAKS = [(1282, '9683', 'أبو ميسرة عمرو بن شرحبيل الهمداني', 8406, True, (('data/batch34.json', 552, 'أبو ميسرة عمرو بن شرحبيل'),)), (1283, '9684', 'أبو ميمون', 8406, True, ()), (1284, '9686', 'أبو نباتة يونس بن يحيى بن نباتة المدني', 8408, False, (('data/batch485.json', 7841, 'يونس بن يحيى بن نباتة'),)), (1285, '9687', 'أبو النجاشي', 8408, False, (('data/batch326.json', 5288, 'عطاء بن صهيب الأنصاري أبو النجاشي'),)), (1286, '9689', 'أبو نجيح السلمي', 8409, True, (('data/batch25.json', 395, 'عمرو بن عبسة السلمي'), ('data/batch31.json', 492, 'العرباض بن سارية'))), (1287, '9690', 'أبو نجيح المكي', 8409, True, (('data/batch480.json', 7760, 'يسار المكي أبو نجيح'),)), (1288, '9693', 'أبو نصر عبد الملك بن عبد العزيز التمار', 8411, True, (('data/batch306.json', 4965, 'عبد الملك بن عبد العزيز القشيري'),)), (1289, '9694', 'أبو نصر عبد الله بن عبد الرحمن', 8411, True, (('data/batch268.json', 4363, 'عبد الله بن عبد الرحمن الضبي أبو نصر الكوفي'),)), (1290, '9697', 'أبو نصر', 8413, True, (('data/batch188.json', 3072, 'خيثمة بن أبي خيثمة'),)), (1291, '9698', 'أبو نصر', 8413, True, (('data/batch49.json', 786, 'حميد بن هلال'),)), (1292, '9700', 'أبو النضر هاشم بن القاسم البغدادي', 8414, True, (('data/batch79.json', 1266, 'هاشم بن القاسم'),)), (1293, '9701', 'أبو النضر إسحاق بن إبراهيم بن يزيد الدمشقي الفراديسي', 8414, True, (('data/batch118.json', 1894, 'إسحاق بن إبراهيم بن يزيد'),)), (1294, '9702', 'أبو النضر سالم بن أبي أمية المدني', 8414, True, (('data/batch51.json', 823, 'سالم بن أبي أمية'),)), (1295, '9703', 'أبو نضرة العبدي', 8414, True, (('data/batch41.json', 662, 'أبو نضرة'),)), (1296, '9704', 'نعامة الحنفي الزماني', 8414, True, (('data/batch372.json', 6034, 'قيس بن عباية'),)), (1297, '9706', 'أبو نعامة العدوي', 8415, True, (('data/batch348.json', 5636, 'عمرو بن عيسى بن سويد أبو نعامة العدوي'),)), (1298, '9707', 'أبو النعمان محمد بن الفضل السدوسي', 8415, True, (('data/batch81.json', 1303, 'محمد بن الفضل'),)), (1299, '9709', 'أبو نعيم الفضل بن دكين الكوفي الملائي', 8416, True, (('data/batch5.json', 80, 'أبو نعيم الفضل بن دكين'),)), (1300, '9710', 'أبو نعيم عبد الرحمن بن هانئ النخعي الكوفي الصغير', 8416, True, (('data/batch298.json', 4846, 'عبد الرحمن بن هانئ'),)), (1301, '9712', 'أبو نعيم ضرار بن صرد الكوفي الطحان', 8417, True, (('data/batch246.json', 4011, 'ضرار بن صرد التيمي'),)), (1302, '9713', 'أبو نعيم عبيد بن هشام الحلبي', 8417, True, (('data/batch316.json', 5134, 'عبيد بن هشام الحلبي'),)), (1303, '9715', 'أبو نهار عقبة بن عبد الغافر الأزدي البصري', 8418, False, (('data/batch328.json', 5326, 'عقبة بن عبد الغافر الأزدي العوذي'),)), (1304, '9718', 'أبو نوح قراد', 8420, True, (('data/batch78.json', 1258, 'عبد الرحمن بن غزوان'),)), (1305, '9720', 'أبو هارون العبدي', 8421, False, (('data/batch336.json', 5450, 'عمارة بن جوين أبو هارون العبدي'),)), (1306, '9721', 'أبو هارون المدني', 8421, False, (('data/batch440.json', 7125, 'موسى بن أبي عيسى الحناط الغفاري أبو هارون المدني'),)), (1307, '9725', 'أبو هاشم القاسم بن كثير الخارفي بياع السابري', 8425, True, (('data/batch368.json', 5956, 'القاسم بن كثير الخارفي الهمداني أبو هشام الكوفي'),)), (1308, '9726', 'أبو هاشم الزعفراني', 8425, True, (('data/batch335.json', 5443, 'عمار بن عمارة أبو هاشم الزعفراني'),)), (1309, '9727', 'أبو هاشم إسماعيل بن كثير المكي', 8425, True, (('data/batch125.json', 2004, 'إسماعيل بن كثير'),)), (1310, '9728', 'أبو هانئ حميد بن هانئ الخولاني', 8425, True, (('data/batch178.json', 2913, 'حميد بن هانئ'),)), (1311, '9729', 'أبو هبيرة يحيى بن عباد الأنصاري', 8425, True, (('data/batch469.json', 7579, 'يحيى بن عباد بن شيبان'),)), (1312, '9730', 'أبو هبيرة محمد بن الوليد بن هبيرة الدمشقي', 8425, True, (('data/batch410.json', 6644, 'محمد بن الوليد بن هبيرة'),)), (1313, '9731', 'أبو الهذيل غالب بن الهذيل الأودي', 8425, True, (('data/batch360.json', 5842, 'غالب بن الهذيل الأودي أبو الهذيل الكوفي'),)), (1314, '9733', 'أبو هريرة محمد بن فراس الصيرفي', 8426, False, (('data/batch404.json', 6536, 'محمد بن فراس الصيرفي'),)), (1315, '9734', 'أبو هشام محمد بن يزيد بن رفاعة الرفاعي', 8426, False, (('data/batch95.json', 1533, 'محمد بن يزيد بن محمد بن كثير الرفاعي'),)), (1316, '9735', 'أبو هشام المغيرة بن سلمة المخزومي', 8426, False, (('data/batch432.json', 6997, 'المغيرة بن سلمة'),)), (1317, '9736', 'أبو همام محمد بن الزبرقان الأهوازي', 8426, False, (('data/batch388.json', 6279, 'محمد بن الزبرقان الأهوازي'),)), (1318, '9737', 'أبو همام الدلال', 8426, False, (('data/batch406.json', 6567, 'محمد بن مجيب الثقفي'),)), (1319, '9738', 'أبو همام الوليد بن شجاع بن الوليد السكوني', 8426, False, (('data/batch93.json', 1504, 'الوليد بن شجاع'),)), (1320, '9739', 'أبو همام عبد الله بن يسار الكوفي', 8426, False, (('data/batch282.json', 4593, 'عبد الله بن يسار أبو همام الكوفي'),)), (1321, '9743', 'أبو هلال محمد بن سليم الراسبي', 8429, True, (('data/batch390.json', 6308, 'محمد بن سليم أبو هلال الراسبي'),)), (1322, '9744', 'أبو هلال', 8429, True, ()), (1323, '9745', 'أبو الهياج الأسدي', 8429, True, (('data/batch180.json', 2942, 'حيان بن حصين'),)), (1324, '9747', 'أبو الهيثم العتواري صاحب أبي سعيد الخدري', 8430, False, (('data/batch228_full.json', 3723, 'سليمان بن عمرو بن عبد الليثي العتواري'),)), (1325, '9750', 'أبو الوازع الراسبي', 8432, False, (('data/batch144.json', 2320, 'جابر بن عمرو أبو الوازع الراسبي'),)), (1326, '9752', 'أبو واقد الليثي الصغير', 8433, True, (('data/batch241.json', 3937, 'صالح بن محمد بن زائدة الليثي'),)), (1327, '9753', 'أبو وائل شقيق بن سلمة الأسدي', 8433, True, (('data/batch3.json', 37, 'أبو وائل شقيق بن سلمة'),)), (1328, '9754', 'أبو وائل القاص المرادي الصنعاني', 8433, True, (('data/batch258.json', 4199, 'عبد الله بن بحير بن ريسان'),)), (1329, '9755', 'أبو وجزة السعدي', 8433, True, (('data/batch477.json', 7717, 'يزيد بن عبيد أبو وجزة'),)), (1330, '9756', 'أبو الوداك جبر بن نوف الهمداني الكوفي', 8433, True, (('data/batch146.json', 2338, 'جبر بن نوف الهمداني'),)), (1331, '9759', 'أبو الورقاء فائد بن عبد الرحمن العطار', 8435, False, (('data/batch362.json', 5862, 'فائد بن عبد الرحمن الكوفي أبو الورقاء العطار'),)), (1332, '9760', 'أبو الوضيء القيسي', 8435, False, (('data/batch254.json', 4146, 'عباد بن نسيب القيسي'),)), (1333, '9762', 'أبو وكيع الجراح بن مليح الرؤاسي', 8437, True, (('data/batch72.json', 1161, 'الجراح بن مليح بن عدي الرؤاسي'),)), (1334, '9763', 'أبو وكيع عنترة بن عبد الرحمن الشيباني', 8437, True, (('data/batch354.json', 5732, 'عنترة بن عبد الرحمن الشيباني'),)), (1335, '9764', 'أبو الوليد بن أبي الجارود المكي', 8437, True, (('data/batch438.json', 7088, 'موسى بن أبي الجارود المكي'),)), (1336, '9765', 'أبو الوليد أحمد بن عبد الرحمن بن بكار الدمشقي', 8437, True, (('data/batch95.json', 1521, 'أحمد بن عبد الرحمن بن بكار البسري'),)), (1337, '9766', 'أبو الوليد هشام بن عبد الملك الطيالسي', 8437, True, (('data/batch6.json', 84, 'أبو الوليد الطيالسي'),)), (1338, '9767', 'أبو الوليد عبد الله بن الحارث البصري نسيب محمد بن سيرين', 8437, True, (('data/batch260.json', 4233, 'عبد الله بن الحارث الأنصاري البصري'),)), (1339, '9768', 'أبو الوليد بركة المجاشعي', 8437, True, (('data/batch134.json', 2152, 'بركة المجاشعي'),)), (1340, '9771', 'أبو الوليد المغيرة أو أبو المغيرة الوليد بالشك', 8439, True, ()), (1341, '9772', 'أبو الوليد عبيد سنوطا', 8439, True, (('data/batch316.json', 5139, 'عبيد سنوطا المدني'),)), (1342, '9775', 'أبو وهب الكلاعي', 8441, True, (('data/batch312.json', 5070, 'عبيد الله بن عبيد الكلاعي'),)), (1343, '9777', 'أبو وهب محمد بن مزاحم المروزي', 8442, True, (('data/batch407.json', 6585, 'محمد بن مزاحم بن مجاهد المروزي'),)), (1344, '9778', 'أبو لاس الخزاعي', 8442, True, (('data/batch272.json', 4427, 'عبد الله بن عنمة المزني'),)), (1345, '9779', 'أبو يحيى الأسلمي', 8442, True, (('data/batch230_full.json', 3747, 'سمعان أبو يحيى الأسلمي المدني'),)), (1346, '9780', 'أبو يحيى الأعرج', 8442, True, (('data/batch426.json', 6886, 'مصدع أبو يحيى'),)), (1347, '9781', 'أبو يحيى محمد بن عبد الرحيم البزاز', 8442, True, (('data/batch98.json', 1569, 'محمد بن عبد الرحيم صاعقة'),)), (1348, '9782', 'أبو يحيى التيمي الكوفي', 8442, True, (('data/batch122.json', 1961, 'إسماعيل بن إبراهيم الأحول'),)), (1349, '9783', 'أبو يحيى التيمي المدني', 8442, True, (('data/batch312.json', 5065, 'عبيد الله بن عبد الله بن موهب'),)), (1350, '9785', 'أبو يحيى عبد الحميد بن عبد الرحمن الحماني', 8443, True, (('data/batch84.json', 1359, 'عبد الحميد بن عبد الرحمن الحماني'),)), (1351, '9786', 'أبو يحيى الطويل الكوفي', 8443, True, (('data/batch351.json', 5690, 'عمران بن زيد التغلبي البصري'),)), (1352, '9788', 'أبو يحيى القرشي', 8444, True, (('data/batch205.json', 3351, 'زياد أبو يحيى المكي الأعرج'),)), (1353, '9792', 'أبو يحيى عبد الحي بن سويد', 8447, True, ()), (1354, '9793', 'أبو يزيد الأسدي الوالبي', 8447, True, (('data/batch462.json', 7462, 'وقاء بن إياس'),)), (1355, '9799', 'أبو يزيد يحيى بن يزيد الهنائي', 8453, True, (('data/batch474.json', 7657, 'يحيى بن يزيد الهنائي'),)), (1356, '9800', 'أبو يزيد', 8453, True, (('data/batch432.json', 6985, 'معن بن يزيد بن الأخنس'),)), (1357, '9802', 'أبو يسار', 8454, True, (('data/batch58.json', 942, 'سعيد بن سنان'),)), (1358, '9803', 'أبو اليسر الأنصاري السلمي', 8454, True, (('data/batch29.json', 464, 'أبو اليسر'),)), (1359, '9804', 'أبو يعفور الأكبر', 8454, True, (('data/batch46.json', 745, 'وقدان أبو يعفور'),)), (1360, '9805', 'أبو يعفور الأصغر', 8454, True, (('data/batch294.json', 4776, 'عبد الرحمن بن عبيد بن نسطاس'),)), (1361, '9806', 'أبو يعقوب البغدادي', 8454, True, (('data/batch92.json', 1477, 'إسحاق بن أبي إسرائيل'),)), (1362, '9807', 'أبو يعقوب البويطي', 8454, True, (('data/batch94.json', 1509, 'يوسف بن يحيى البويطي'),)), (1363, '9808', 'أبو يعقوب التوأم', 8454, True, (('data/batch281.json', 4576, 'عبد الله بن يحيى بن سلمان الثقفي أبو يعقوب التوأم'),)), (1364, '9810', 'أبو يعقوب الثقفي', 8455, True, (('data/batch118.json', 1896, 'إسحاق بن إبراهيم الثقفي'),)), (1365, '9811', 'أبو يعقوب الحنيني', 8455, True, (('data/batch118.json', 1897, 'إسحاق بن إبراهيم الحنيني'),)), (1366, '9812', 'أبو يعلى محمد بن الصلت التوزي', 8455, True, (('data/batch392.json', 6345, 'محمد بن الصلت البصري التوزي'),)), (1367, '9813', 'أبو يعلى منذر بن يعلى الثوري', 8455, True, (('data/batch435.json', 7039, 'المنذر بن يعلى'),)), (1368, '9814', 'أبو اليقظان عثمان بن عمير البجلي', 8455, True, (('data/batch322.json', 5221, 'عثمان بن عمير أبو اليقظان'),)), (1369, '9815', 'أبو اليمان الحكم بن نافع البهراني الحمصي', 8455, True, (('data/batch9.json', 144, 'الحكم بن نافع أبو اليمان'),)), (1370, '9817', 'أبو اليمان معلى بن راشد النبال البصري', 8456, True, (('data/batch431.json', 6970, 'معلى بن راشد'),)), (1371, '9818', 'أبو اليمان الهوزني', 8456, True, (('data/batch252.json', 4107, 'عامر بن عبد الله بن لحي الهوزني الحمصي'),)), (1372, '9819', 'أبو يوسف يعقوب بن سفيان الفارسي الفسوي', 8456, True, (('data/batch103.json', 1652, 'يعقوب بن سفيان بن جوان الفارسي الفسوي'),)), (1373, '9820', 'أبو يونس القشيري حاتم بن أبي صغيرة', 8456, True, (('data/batch56.json', 903, 'حاتم بن أبي صغيرة'),)), (1374, '9821', 'أبو يونس القوي', 8456, True, (('data/batch165.json', 2678, 'الحسن بن يزيد بن فروخ الضمري'),)), (1375, '9822', 'أبو يونس', 8456, True, (('data/batch48.json', 783, 'سليم بن جبير'),)), (1376, '9824', 'ابن أبجر', 8458, False, (('data/batch305.json', 4957, 'عبد الملك بن سعيد بن حيان بن أبجر'),)), (1377, '9825', 'ابن أبزى', 8458, False, (('data/batch25.json', 400, 'عبد الرحمن بن أبزى الخزاعي'), ('data/batch216.json', 3529, 'سعيد بن عبد الرحمن بن أبزى'), ('data/batch267.json', 4349, 'عبد الله بن عبد الرحمن بن أبزى الخزاعي الكوفي'))), (1378, '9826', 'ابن أبي بن كعب', 8458, False, (('data/batch379.json', 6142, 'محمد بن أبي بن كعب الأنصاري'),)), (1379, '9827', 'ابن الأجلح', 8458, False, (('data/batch257.json', 4183, 'عبد الله بن الأجلح الكندي'),)), (1380, '9828', 'ابن إدريس', 8458, False, (('data/batch8.json', 120, 'عبد الله بن إدريس الأودي'), ('data/batch1.json', 12, 'الشافعي'))), (1381, '9829', 'ابن أردك', 8458, False, (('data/batch288.json', 4689, 'عبد الرحمن بن حبيب بن أردك'),)), (1382, '9830', 'ابن أرقم', 8458, False, (('data/batch28.json', 457, 'عبد الله بن الأرقم'), ('data/batch225_full.json', 3676, 'سليمان بن أرقم أبو معاذ البصري'))), (1383, '9831', 'ابن إسحاق', 8458, False, (('data/batch11.json', 161, 'محمد بن إسحاق بن يسار'),)), (1384, '9832', 'ابن الأسقع', 8458, False, (('data/batch18.json', 284, 'واثلة بن الأسقع'),)), (1385, '9833', 'ابن أبي الأسود', 8458, False, (('data/batch86.json', 1380, 'عبد الله بن محمد بن أبي الأسود'),)), (1386, '9834', 'ابن الأشجعي', 8458, False, ()), (1387, '9835', 'ابن أشوع', 8458, False, (('data/batch217.json', 3549, 'سعيد بن عمرو بن أشوع الهمداني الكوفي القاضي'),)), (1388, '9836', 'ابن الأصبهاني', 8458, False, (('data/batch293.json', 4763, 'عبد الرحمن بن عبد الله بن الأصبهاني'), ('data/batch390.json', 6313, 'محمد بن سليمان بن عبد الله الكوفي أبو علي ابن الأصبهاني'), ('data/batch389.json', 6298, 'محمد بن سعيد بن سليمان الكوفي أبو جعفر ابن الأصبهاني يلقب حمدان'))), (1389, '9837', 'ابن أعبد', 8458, False, (('data/batch330.json', 5356, 'علي بن أعبد'),)), (1390, '9838', 'ابن أفلح', 8458, False, (('data/batch348.json', 5647, 'عمرو بن كثير بن أفلح المكي'),)), (1391, '9839', 'ابن أقرم', 8458, False, (('data/batch257.json', 4191, 'عبد الله بن أقرم بن زيد الخزاعي'),)), (1392, '9840', 'ابن أكيمة الليثي', 8458, False, (('data/batch336.json', 5447, 'عمارة بن أكيمة الليثي'), ('data/batch349.json', 5656, 'عمرو بن مسلم بن عمارة بن أكيمة الليثي المدني'))), (1393, '9841', 'ابن أبي أمية', 8458, False, (('data/batch251.json', 4097, 'عامر بن أبي أمية'),)), (1394, '9842', 'ابن أبي أنس', 8458, False, (('data/batch48.json', 777, 'نافع بن مالك'),)), (1395, '9843', 'ابن أنعم', 8458, False, (('data/batch59.json', 945, 'عبد الرحمن بن زياد'),)), (1396, '9845', 'ابن أبي أوس', 8459, False, ()), (1397, '9846', 'ابن أبي أوفى', 8459, False, (('data/batch20.json', 309, 'عبد الله بن أبي أوفى'),)), (1398, '9847', 'ابن أبي أويس', 8459, False, (('data/batch12.json', 191, 'إسماعيل بن أبي أويس'),)), (1399, '9848', 'ابن أبي أيوب', 8459, False, (('data/batch59.json', 949, 'سعيد بن أبي أيوب'),)), (1400, '9849', 'ابن باباه', 8459, False, (('data/batch258.json', 4197, 'عبد الله بن باباه'),)), (1401, '9850', 'ابن بجدان', 8459, False, (('data/batch344.json', 5572, 'عمرو بن بجدان العامري البصري'),)), (1402, '9851', 'ابن بجيد', 8459, False, (('data/batch287.json', 4665, 'عبد الرحمن بن بجيد الأنصاري الحارثي'),)), (1403, '9852', 'ابن بحينة', 8459, False, (('data/batch275.json', 4467, 'عبد الله بن مالك بن القشب المعروف بابن بحينة'),)), (1404, '9853', 'ابن بذيمة', 8459, False, (('data/batch330.json', 5358, 'علي بن بذيمة الجزري'),)), (1405, '9854', 'ابن البراء بن عازب', 8459, False, (('data/batch314.json', 5101, 'عبيد بن البراء بن عازب'),)), (1406, '9855', 'ابن براد', 8459, False, (('data/batch258.json', 4203, 'عبد الله بن براد بن يوسف'),)), (1407, '9856', 'ابن أبي بردة', 8459, False, (('data/batch212.json', 3473, 'سعيد بن أبي بردة'),)), (1408, '9857', 'ابن بريدة', 8459, False, (('data/batch43.json', 693, 'عبد الله بن بريدة'), ('data/batch43.json', 694, 'سليمان بن بريدة'))), (1409, '9858', 'ابني بسر السلميين', 8459, False, (('data/batch21.json', 339, 'عبد الله بن بسر المازني'), ('data/batch327.json', 5303, 'عطية بن بسر المازني'))), (1410, '9859', 'ابن بشار', 8459, False, (('data/batch7.json', 102, 'بندار'),)), (1411, '9860', 'ابن بشر', 8459, False, (('data/batch11.json', 173, 'محمد بن بشر العبدي'),)), (1412, '9861', 'ابن أبي بصير', 8459, False, (('data/batch258.json', 4207, 'عبد الله بن أبي بصير'),)), (1413, '9862', 'ابن بكر', 8459, False, (('data/batch76.json', 1218, 'محمد بن بكر'),)), (1414, '9863', 'ابن أبي بكر الصديق', 8459, False, (('data/batch267.json', 4351, 'عبد الله بن عبد الرحمن بن أبي بكر الصديق التيمي المدني'),)), (1415, '9864', 'ابن أبي بكرة', 8459, False, (('data/batch37.json', 601, 'عبد الرحمن بن أبي بكرة'),)), (1416, '9865', 'ابن بكير', 8459, False, (('data/batch9.json', 143, 'يحيى بن عبد الله بن بكير'),)), (1417, '9866', 'ابن أبي بكير', 8459, False, (('data/batch77.json', 1248, 'يحيى بن أبي بكير'),)), (1418, '9867', 'ابن أبي بلال', 8459, False, (('data/batch259.json', 4212, 'عبد الله بن أبي بلال الخزاعي الشامي'),)), (1419, '9868', 'ابن البيلماني', 8459, False, (('data/batch287.json', 4674, 'عبد الرحمن بن البيلماني'), ('data/batch396.json', 6416, 'محمد بن عبد الرحمن ابن البيلماني'))), (1420, '9869', 'ابن تعلى', 8459, False, (('data/batch314.json', 5102, 'عبيد بن تعلى'),)), (1421, '9870', 'ابن التلب', 8459, False, (('data/batch434.json', 7025, 'ملقام بن التلب'),)), (1422, '9871', 'ابن أبي ثابت', 8459, False, (('data/batch15.json', 227, 'حبيب بن أبي ثابت'), ('data/batch302.json', 4908, 'عبد العزيز بن عمران بن عبد العزيز'))), (1423, '9872', 'ابن أبي الثلج', 8459, False, (('data/batch393.json', 6366, 'محمد بن عبد الله بن إسماعيل بن أبي الثلج البغدادي'),)), (1424, '9873', 'ابن ثوبان', 8459, False, (('data/batch396.json', 6417, 'محمد بن عبد الرحمن ابن ثوبان العامري'), ('data/batch63.json', 1017, 'عبد الرحمن بن ثابت بن ثوبان'))), (1425, '9874', 'ابن أبي ثور', 8459, False, (('data/batch147.json', 2367, 'جعفر بن أبي ثور'), ('data/batch312.json', 5062, 'عبيد الله بن عبد الله بن أبي ثور'))), (1426, '9875', 'ابن جابر بن عبد الله', 8459, False, (('data/batch288.json', 4679, 'عبد الرحمن بن جابر بن عبد الله الأنصاري'), ('data/batch383.json', 6197, 'محمد بن جابر بن عبد الله الأنصاري'))), (1427, '9876', 'ابن جابر بن عتيك', 8459, False, (('data/batch288.json', 4680, 'عبد الرحمن بن جابر بن عتيك الأنصاري'),)), (1428, '9877', 'ابن جابر', 8459, False, (('data/batch61.json', 984, 'عبد الرحمن بن يزيد بن جابر'),)), (1429, '9878', 'فلان بن فلان بن الجارود', 8459, False, (('data/batch285.json', 4641, 'عبد الحميد بن المنذر بن الجارود العبدي'),)), (1430, '9879', 'ابن جبر', 8459, False, ()), (1431, '9880', 'ابن جبير بن مطعم', 8459, False, (('data/batch16.json', 248, 'نافع بن جبير بن مطعم'),)), (1432, '9881', 'ابن جدعان', 8459, False, (('data/batch46.json', 743, 'علي بن زيد بن جدعان'),)), (1433, '9882', 'ابن جرهد', 8459, False, (('data/batch146.json', 2350, 'جرهد بن رزاح الأسلمي'),)), (1434, '9883', 'ابن جريج', 8459, False, (('data/batch3.json', 43, 'عبد الملك بن جريج'),)), (1435, '9884', 'ابن جرير بن عبد الله البجلي', 8459, False, (('data/batch435.json', 7032, 'المنذر بن جرير بن عبد الله البجلي الكوفي'), ('data/batch310.json', 5039, 'عبيد الله بن جرير بن عبد الله البجلي'))), (1436, '9885', 'جرير بن عبد الله البجلي', 8459, False, (('data/batch310.json', 5039, 'عبيد الله بن جرير بن عبد الله البجلي'),)), (1437, '9886', 'ابن جرير الضبي', 8459, False, ()), (1438, '9887', 'ابن جزء', 8459, False, (('data/batch23.json', 365, 'عبد الله بن الحارث بن جزء الزبيدي'),)), (1439, '9888', 'ابن أبي الجعد', 8459, False, (('data/batch16.json', 246, 'سالم بن أبي الجعد'),)), (1440, '9889', 'ابن جعدبة', 8459, False, (('data/batch478.json', 7723, 'يزيد بن عياض بن جعدبة'),)), (1441, '9890', 'ابن أبي جعفر', 8459, False, (('data/batch51.json', 824, 'عبيد الله بن أبي جعفر'),)), (1442, '9891', 'ابن جودان وقيل', 8459, False, (('data/batch150.json', 2407, 'جودان'),)), (1443, '9892', 'ابن أبي الجون', 8459, False, (('data/batch80.json', 1285, 'عبد الرحمن بن سليمان'),)), (1444, '9893', 'ابن أبي حازم', 8459, False, (('data/batch69.json', 1119, 'عبد العزيز بن أبي حازم'),)), (1445, '9894', 'ابن حبان', 8459, False, (('data/batch45.json', 729, 'محمد بن يحيى بن حبان'),)), (1446, '9895', 'ابن حبتر', 8459, False, (('data/batch372.json', 6021, 'قيس بن حبتر'),)), (1447, '9896', 'ابن حبيب بن أبي ثابت', 8459, False, (('data/batch467.json', 7547, 'يحيى بن حبيب بن إسماعيل'),)), (1448, '9897', 'ابن أبي حبيب', 8459, False, (('data/batch15.json', 234, 'يزيد بن أبي حبيب'),)), (1449, '9898', 'ابن أبي حبيبة', 8459, False, (('data/batch109.json', 1748, 'إبراهيم بن إسماعيل بن أبي حبيبة الأنصاري'),)), (1450, '9899', 'ابن أبي حثمة', 8459, False, (('data/batch488.json', 7883, 'أبو بكر بن سليمان بن أبي حثمة العدوي'), ('data/batch390.json', 6309, 'محمد بن سليمان بن أبي حثمة الأنصاري المدني'))), (1451, '9901', 'ابن أبي الحجاج', 8460, False, (('data/batch467.json', 7548, 'يحيى بن أبي الحجاج الأهتمي'),)), (1452, '9903', 'ابن حجيرة الأكبر', 8461, True, (('data/batch289.json', 4691, 'عبد الرحمن بن حجيرة'), ('data/batch268.json', 4355, 'عبد الله بن عبد الرحمن بن حجيرة القاضي المصري'))), (1453, '9904', 'ابن أبي حدرد', 8461, True, (('data/batch289.json', 4692, 'عبد الرحمن بن أبي حدرد'),))]
_NUMBERED_BREAKS = {1344: 7697, 1361: 7709, 1384: 7713, 1396: 7715, 1409: 7716, 1427: 7717}
for _bn, _iw, _needle, _prev_e, _bracket, _targets in _NEW_BREAKS:
    assert _needle in bodies[_iw], (_bn, _iw, bodies[_iw][:160])
    if _bn in _NUMBERED_BREAKS:
        assert re.search(rf'(?<!\d){_NUMBERED_BREAKS[_bn]} -', bodies[_iw]), (_bn, _iw, bodies[_iw][:160])
    else:
        assert not re.search(r'(?<!\d)7[0-9]\d\d -', bodies[_iw][:300]), (_bn, _iw, bodies[_iw][:120])
    if _bracket:
        assert '[]' in live_sh[_prev_e], (_bn, _prev_e, live_sh[_prev_e][:300])
    for _tp, _tn, _tname in _targets:
        assert _tp is not None, (_bn, _tn, 'new-break target without main record')
        _trec = _main_record(_tp, _tn)
        assert _trec['name'] == _tname, (_bn, _trec['name'])
assert 'أبو ميمون عن رافع' in live_sh[8407]  # 1283 deferred-entry target
assert 'أبو طعمة' in live_sh[8186]  # 1322 future-entry target
assert 'أبو المغيرة البجلي' in live_sh[8386]  # 1340 future-entry target
assert 'عبد الحي' in live_sh[8448] or 'أبو يحيى' in live_sh[8448]  # 1353 deferred-entry target
assert 'أبو عبيدة' in live_sh[8232]  # 1386 future-entry target
assert 'ابن أبي أوس الثقفي' in live_sh[8459]  # 1396 future-entry target
# future deferred-by-name entries in the fetched range (8404/8407/8422/8436/
# 8448/8457) have live Taqrib entries and no numbered TK tarjama of their own
# is asserted via the break bodies around them above; entries present:
for _e, _needle in ((8404, 'أبو موسي عن وهب'), (8422, 'أبو هارون'), (8436, 'أبو الورد'), (8457, 'أبو اليمان')):
    assert _needle in live_sh[_e], (_e, live_sh[_e][:200])
print('  breaks 1282-1453: live bodies + brackets + targets OK (future/deferred/no-record targets documented)')

# 10) Every record vs its live body (head/full/rank/tabaqa/kunya/death/
# relations/jarh/hadith) and its live Taqrib entry (sh_542/sh_543/sh_544).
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
EXPECTED_FIELDS = {7846: ('أبو أبيّ بن أم حرام', 'صحابي', 'الأولى', 'أبو أبيّ', 'آخر من مات من الصحابة ببيت المقدس', (2, 2), (2, 2)), 7847: ('أبو أحمد بن علي الكلاعي', 'مجهول', 'السابعة', 'أبو أحمد', 'غير مذكورة', (3, 1), (3, 1)), 7848: ('أبو الأحوص مولى بني ليث', 'مقبول', 'الثالثة', 'أبو الأحوص', 'غير مذكورة', (2, 1), (2, 1)), 7849: ('أبو إدريس السكوني', 'مقبول', 'السادسة', 'أبو إدريس', 'غير مذكورة', (1, 1), (1, 1)), 7850: ('أبو إدريس المرهبي', 'صدوق يتشيع', 'الرابعة', 'أبو إدريس', 'غير مذكورة', (2, 5), (2, 5)), 7851: ('أبو إدريس البصري', 'مقبول', 'الخامسة', 'أبو إدريس', 'غير مذكورة', (1, 1), (1, 1)), 7852: ('أبو أرطاة الكوفي', 'مقبول', 'الرابعة', 'أبو أرطاة', 'غير مذكورة', (1, 1), (1, 1)), 7853: ('أبو الأزهر الأنماري', 'صحابي', 'الأولى', 'أبو الأزهر', 'غير مذكورة', (1, 3), (1, 3)), 7854: ('أبو الأزهر المصري', 'مقبول', 'الثانية', 'أبو الأزهر', 'غير مذكورة', (3, 2), (3, 2)), 7855: ('أبو إسحاق الأشجعي', 'مقبول', 'الثامنة', 'أبو إسحاق', 'غير مذكورة', (1, 1), (1, 1)), 7856: ('أبو إسحاق الكوفي هارون الهمداني', 'وثقه ابن معين', 'السادسة', 'أبو إسحاق', 'غير مذكورة', (1, 2), (1, 2)), 7857: ('أبو إسحاق القرشي', 'مقبول', 'الثالثة', 'أبو إسحاق', 'غير مذكورة', (1, 1), (1, 1)), 7858: ('أبو إسحاق الدوسي', 'مقبول', 'الثالثة', 'أبو إسحاق', 'غير مذكورة', (2, 1), (2, 1)), 7859: ('أبو إسرائيل الجشمي', 'مقبول', 'الثالثة', 'أبو إسرائيل', 'غير مذكورة', (1, 1), (1, 1)), 7860: ('أبو أسماء الصيقل', 'مجهول', 'الخامسة', 'أبو أسماء', 'غير مذكورة', (1, 1), (1, 1)), 7861: ('أبو الأسود المحاربي', 'مقبول', 'الخامسة', 'أبو الأسود', 'غير مذكورة', (1, 2), (1, 2))}
# 7859 jarh formulated: Ibn Hibban alone;
# 7856 jarh literal by Ibn Ma'in quoted in live Taqrib, body silent (basis stated);
# sahabi tabaqa الأولى (7846, 7853) by convention — live entry says صحابي, no tabaqa word.
mismatch = []
for r, f in zip(trimmed, full):
    n = r['n']
    entry, tk, iw, sh, _tko, _iwo = MAP[n]
    name, rank, tab, kunya, death, full_counts, box_counts = EXPECTED_FIELDS[n]
    assert (r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death']) == (name, rank, tab, kunya, death), (n, r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death'])
    assert (len(f['shuyukh']), len(f['talamid'])) == full_counts, (n, 'full counts', len(f['shuyukh']), len(f['talamid']), full_counts)
    assert (len(r['shuyukh']), len(r['talamid'])) == box_counts, (n, 'box counts', len(r['shuyukh']), len(r['talamid']), box_counts)
    body_raw = bodies[str(iw)]
    _head_tk = tk  # all live heads numbered TK 7193-7210 in 486 range (7195/7209 are break/covered)
    assert re.search(rf'(?<!\d){_head_tk} -', body_raw), (n, 'live head TK', _head_tk, body_raw[:160])
    # full/rank/tabaqa tokens contained in the live Taqrib entry
    ltoks = norm_entry(live_sh[entry]).split()
    ftoks, _fsym = split_symbols(norm_entry(r['full']).split())
    missing = [t for t in ftoks if t not in ltoks]
    assert not missing, (n, 'full tokens not in live Taqrib entry', entry, missing[:5])
    _ltoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in ltoks]  # glued rank prefixes
    for w in norm_entry(rank).split():
        # 7856 rank «وثقه ابن معين»: live entry writes «وثقه بن معين» (ابن/بن)
        assert w in ltoks or w in _ltoks_rank or (w + 'ا') in ltoks or (n == 7856 and w == 'ابن' and 'بن' in ltoks), (n, 'rank word not in live entry', entry, w)
    for w in norm_entry(tab).split():
        # sahabi tabaqa الأولى by convention (7846, 7853): live entry says صحابي
        assert w in ltoks or (n in (7846, 7853) and tab == 'الأولى' and 'صحابي' in ltoks), (n, 'tabaqa word not in live entry', entry, w)
    # jarh/hadith clauses vs live body (audit_checks467 logic); the standard
    # no-text formula and the expanded unknown-jarh formula are the only
    # sanctioned non-verbatim clauses (447 lesson), plus 7856 jarh below.
    body = norm_txt(body_raw)
    for field in ('jarh', 'hadith'):
        for c in [c.strip() for c in re.split(r'[،.]', r[field]) if c.strip()]:
            if c.startswith('لم يرد في ترجمته عند المزي حديث') or c.startswith('غير مذكور'):
                continue
            if n == 7856 and field == 'jarh' and c.startswith('قال ابن حجر في التقريب وثقه ابن معين'):
                # Basis statement, not a body quote: Ibn Ma'in's tawthiq is in
                # the live Taqrib entry (bracketed), the TK body is silent on
                # jarh («ذكرناه للتمييز بينهم») — both asserted directly here.
                assert 'وثقه ابن معين' in live_sh[entry], live_sh[entry][:200]
                assert 'ذكرناه للتمييز' in body_raw, body_raw[:300]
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

# 11) Expected counts (survey486 + part notes): jarh 5/1/10, hadith 9/2/5,
# deaths 0/1/15, relations full 24/26 displayed 24/26 dropped 0/0.
JARH_LITERAL = {7847, 7848, 7850, 7856, 7860}
JARH_FORMULATED = {7859}
JARH_UNKNOWN = {7846, 7849, 7851, 7852, 7853, 7854, 7855, 7857, 7858, 7861}
HADITH_TEXT = {7847, 7848, 7849, 7852, 7853, 7854, 7855, 7857, 7860}
HADITH_TOPIC = {7851, 7856}
HADITH_NONE = {7846, 7850, 7858, 7859, 7861}
DEATH_NUMERIC = set()
DEATH_TEXTUAL = {7846}
DEATH_UNKNOWN = {7847, 7848, 7849, 7850, 7851, 7852, 7853, 7854, 7855, 7856, 7857, 7858, 7859, 7860, 7861}
assert JARH_LITERAL | JARH_FORMULATED | JARH_UNKNOWN == set(EXPECTED_486)
assert HADITH_TEXT | HADITH_TOPIC | HADITH_NONE == set(EXPECTED_486)
assert DEATH_NUMERIC | DEATH_TEXTUAL | DEATH_UNKNOWN == set(EXPECTED_486)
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
    elif n == 7856:
        # topic: no-text formula + topic (فضل اثنتي عشرة ركعة), body-checked in step 10
        assert r['hadith'].startswith('لم يرد في ترجمته عند المزي حديث بنصه وإنما ذكر'), (n, r['hadith'][:80])
    else:
        assert not r['hadith'].startswith('لم يرد'), (n, r['hadith'][:80])
    if n in DEATH_NUMERIC:
        assert re.search(r'\d', r['death']), (n, r['death'])
    elif n in DEATH_UNKNOWN:
        assert r['death'] == 'غير مذكورة', (n, r['death'])
    else:
        assert r['death'] != 'غير مذكورة' and not re.search(r'\d', r['death']), (n, r['death'])
print(f'jarh {len(JARH_LITERAL)}/{len(JARH_FORMULATED)}/{len(JARH_UNKNOWN)}; hadith {len(HADITH_TEXT)}/{len(HADITH_TOPIC)}/{len(HADITH_NONE)}; deaths {len(DEATH_NUMERIC)}/{len(DEATH_TEXTUAL)}/{len(DEATH_UNKNOWN)}')
assert (len(JARH_LITERAL), len(JARH_FORMULATED), len(JARH_UNKNOWN)) == (5, 1, 10)
assert (len(HADITH_TEXT), len(HADITH_TOPIC), len(HADITH_NONE)) == (9, 2, 5)
assert (len(DEATH_NUMERIC), len(DEATH_TEXTUAL), len(DEATH_UNKNOWN)) == (0, 1, 15)
_full_sh = sum(len(r['shuyukh']) for r in full); _full_ta = sum(len(r['talamid']) for r in full)
_box_sh = sum(len(r['shuyukh']) for r in trimmed); _box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {_full_sh}/{_full_ta}; displayed {_box_sh}/{_box_ta}; dropped {_full_sh-_box_sh}/{_full_ta-_box_ta}')
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (24, 26, 24, 26)
assert (_full_sh - _box_sh, _full_ta - _box_ta) == (0, 0)

# 12) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY486 OK')

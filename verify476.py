#!/usr/bin/env python3
"""Independent coordinator verification for batch 476 (adapted from verify475.py).

Composition (survey476.md, corrected boundary governing): entries 7709-7730 (22) = 16 new
7686-7701 + 6 covered (7713<-91, 7717<-846, 7721<-434, 7722<-3662, 7725<-847,
7726<-1618) + 0 deferred by name; deferred 271 (entry 7669) and 272 (entry 7689)
both remaining, 262/270 closed in 474; 269 active, next 273; breaks 589-600
recorded here, positions in 478/479/480 range (145 total 456-600), and the
deferred-by-name discoveries 7777/7779/7792 in the fetched range (479 range,
numbered in its survey, not here). Offsets TK entry-726 for all 16; IW TK+1339
(7686-7688), +1340 (7689-7695), +1341 (7696-7698), +1342 (7699-7701);
Shamela 526 (7686-7687), 527 (7688-7697), 528 (7698-7701).
Expected counts: jarh 9/3/4, hadith 6/0/10, deaths 4/3/9,
relations full 91/113, displayed 64/74, dropped 27/39;
non-thabit 2 (7689/7698 mursal), none dropped.
Steps 1-7 adapted from verify475 (step 6 universe parts-first
mains-overwrite, 384 lesson; step 6c distinctive-word check, 7864 lesson);
step 8 numbering-alert arithmetic (5921 lesson), step 9 covered/deferred/
break triangulation vs main records + audit lines + live bodies + live
Taqrib (sh_525-sh_533), step 10 every record vs its live body and live
Taqrib entry, step 11 counts, step 12.
"""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch476.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch476_full.json', encoding='utf-8'))
EXPECTED_476 = list(range(7686, 7702))  # batch 476: 16 new 7686-7701 sequential, no vacancy
assert [r['n'] for r in trimmed] == EXPECTED_476
assert [r['n'] for r in full] == EXPECTED_476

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
BRACKET_OK = {('trimmed', 7688, 'full'), ('full', 7688, 'full'), ('trimmed', 7697, 'full'), ('full', 7697, 'full'), ('trimmed', 7698, 'full'), ('full', 7698, 'full')}  # (coordinator, batch 476): brackets verbatim in live Taqrib — 7688 entry 7711 «[لقبه مشفر]» (sh_527), 7697 entry 7724 «[ومائة]» (sh_527) and 7698 entry 7727 «[الجزري]» (sh_528); data correct, render-level tofu fix only (257/261 precedent).
COLON_OK = set()  # (coordinator, batch 476): no colon in any full field (scan_batch 476 colon 0).
PAREN_OK = set()  # (coordinator, batch 476): no parens in any visible field (scan_batch 476 paren 0).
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
WIDTH_OK = set()  # (coordinator, batch 476): widest chain title 1313.55px at 7701 (discovery-measured), under the 1460 limit.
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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 476): non-thabit 2 (7689/7698 mursal) both displayed, none dropped.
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
ALLOWED_DUPES = set()  # (coordinator, batch 476): no duplicate-name pair (يزيد بن خمير x2 and يزيد بن أبي سعيد x2 distinguished in name itself: الرحبي/اليزني, المدني/النحوي).
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
# (coordinator, batch 476; 384 lesson): universe built parts-first,
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch476.json and any batch475_part*.json). SELF-EXCLUSION SITE in code
# (324 lesson): this prior list feeds exact-name, token-subsequence and
# distinctive-word checks; header/EXPECTED_476 above is the second site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) == 476:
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
SUBSEQ_ALLOW = {(7689, 1), (7690, 3308), (7691, 817), (7692, 817), (7693, 7666), (7698, 3758), (7699, 7271)}  # (coordinator, batch 476): 7 flags, ALL DIFFERENT by direct read of prior MAIN records (395 rule): (7689,1) Abu Hurayra (batch1, sahabi) his mursal shaykh named in full; (7690,3308) Ziyad ibn Abi al-Ja'd (batch200, maqbul, 4th) his father; (7691,817) Ziyad ibn Abi Ziyad Maysara (batch51, thiqa abid, 5th, d.135) different man (Ziyad not Yazid); (7692,817) same 817 via full «أو ابن أبي زياد», different man; (7693,7666) Yazid ibn al-Aswad (batch474, sahabi) via ancestor al-Aswad in full, different sahabi; (7698,3758) Sinan ibn Yazid al-Tamimi al-Ruhawi (batch228, majhul, 3rd) his father; (7699,7271) Nu'aym ibn Hammar (batch446, sahabi) named in full «روايته عن نعيم بن همار مرسلة», not in al-Mizzi shaykh list.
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

# 6c) Distinctive-word coverage check (coordinator, batch 476; 7864<-413
# lesson): a prior record sharing a RARE name token (document frequency
# <= 5 in universe names) with a new record's name AND containing يحيى/يزيد
# is flagged for direct-read adjudication; relatives (son/father) are
# the expected hits, a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = set()  # (coordinator, batch 476): 0 flags — no prior record shares a rare name token (df<=5) with any of the 16 and contains يزيد/يحيى (discovery run).
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('يحيى', 'يزيد', 'ابن', 'ابو', 'ابي') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if ('يحيى' in _pt or 'يزيد' in _pt) and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7709-7730; 6 covered; 0 deferred in range; breaks 589-600 in 478/479/480 range)
entry_of = {7686: 7709, 7687: 7710, 7688: 7711, 7689: 7712, 7690: 7714, 7691: 7715, 7692: 7716, 7693: 7718, 7694: 7719, 7695: 7720, 7696: 7723, 7697: 7724, 7698: 7727, 7699: 7728, 7700: 7729, 7701: 7730}  # batch 476: entries 7709-7730 = 16 new + 6 covered + 0 deferred; Shamela 526 (7686-7687), 527 (7688-7697), 528 (7698-7701); deferrals 269 active, next 273.
LIVE_ENTRIES = {}  # (coordinator, batch 476): norm dump parses entries 7709-7730 (discovery run); live sh_526/sh_527/sh_528 checked again in step 10.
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
RANK_HEAD_ONLY = {}  # (coordinator, batch 476): rank صحابي is worded in both entries (7718 «صحابي شهد الفتح», 7730 «صحابي له حديث»); only tabaqa الأولى is inferred for 7693/7701 (step 10 exception).
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 476): every rank worded in its Taqrib entry (live sh_526/sh_527/sh_528).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 476): no occurrence.
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 476): no occurrence.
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
# covered + deferred citations, and all 145 break phrases (456-600) checked
# arithmetically. MAP from survey476.md table (live heads + live Taqrib
# sh_526/sh_527/sh_528).
MAP = {  # n: (entry, TK, IW, Shamela, TK-offset, IW-offset); all entry-726, IW +1339/+1340/+1341/+1342
    7686: (7709, 6983, 8322, 526, 726, 1339),
    7687: (7710, 6984, 8323, 526, 726, 1339),
    7688: (7711, 6985, 8324, 527, 726, 1339),
    7689: (7712, 6986, 8326, 527, 726, 1340),
    7690: (7714, 6988, 8328, 527, 726, 1340),
    7691: (7715, 6989, 8329, 527, 726, 1340),
    7692: (7716, 6990, 8330, 527, 726, 1340),
    7693: (7718, 6992, 8332, 527, 726, 1340),
    7694: (7719, 6993, 8333, 527, 726, 1340),
    7695: (7720, 6994, 8334, 527, 726, 1340),
    7696: (7723, 6997, 8338, 527, 726, 1341),
    7697: (7724, 6998, 8339, 527, 726, 1341),
    7698: (7727, 7001, 8342, 528, 726, 1341),
    7699: (7728, 7002, 8344, 528, 726, 1342),
    7700: (7729, 7003, 8345, 528, 726, 1342),
    7701: (7730, 7004, 8346, 528, 726, 1342),
}
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert (_tko is None or _e - _tko == _tk) and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {7713: 91, 7717: 846, 7721: 434, 7722: 3662, 7725: 847, 7726: 1618}
DEFERRED_CLOSED = {7502: 262, 7627: 270}  # 262 closed covered by 7657; 270 closed new as 7663 (both in 474)
DEFERRED_BOUNDARY = {7669: 271, 7689: 272}  # 271 and 272 both remaining; no new deferral in 476; 269 active, next 273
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
          600: (8430, 7800, 7801),}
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
    # neighbours by entry order (covered 7713/7717/7721/7722/7725/7726 straddle the new)
    NEIGHBOURS = {7686: (7708, 7710), 7687: (7709, 7711), 7688: (7710, 7712), 7689: (7711, 7713),
                  7690: (7713, 7715), 7691: (7714, 7716), 7692: (7715, 7717), 7693: (7717, 7719),
                  7694: (7718, 7720), 7695: (7719, 7721), 7696: (7722, 7724), 7697: (7723, 7725),
                  7698: (7726, 7728), 7699: (7727, 7729), 7700: (7728, 7730), 7701: (7729, 7731)}
    mn = re.search(r'المدخل قبله (\d+)', note)
    mp = re.search(r'المدخل بعده (\d+)', note)
    if not mn or int(mn.group(1)) != NEIGHBOURS[n][0]:
        errors.append((n, 'prev entry', mn.group(1) if mn else None, NEIGHBOURS[n][0]))
    if not mp or int(mp.group(1)) != NEIGHBOURS[n][1]:
        errors.append((n, 'next entry', mp.group(1) if mp else None, NEIGHBOURS[n][1]))
    cidx = note.find('والمداخل الستة المغطاة')  # parts A/B phrasing
    if cidx < 0:
        cidx = note.find('والمغطاة في مدى الدفعة')  # part C phrasing
    if cidx < 0:
        cidx = note.find('والمداخل المغطاة في الدفعة')  # part D phrasing
    if cidx < 0:
        errors.append((n, 'covered clause missing'))
    for ce, cn in COVERED.items():
        if f'مغطى بالراوي {cn}' not in note:
            errors.append((n, 'covered citation', ce, cn))
    for de, dn in {**DEFERRED_CLOSED, **DEFERRED_BOUNDARY}.items():
        if str(de) not in note or not re.search(rf'(?:مؤجل بالاسم|المؤجل) {dn}\b', note):
            errors.append((n, 'deferred citation', de, dn))
    if 'لا مؤجل جديد' not in note:
        errors.append((n, 'no-new-deferral clause missing'))
    if not re.search(r'الفعّ?الون 269', note) or not re.search(r'التالي 273', note):  # part C writes الفعّالون with shadda
        errors.append((n, 'active/next deferral count (269/273)'))
    seen_breaks = []
    for bm in re.finditer(r'الكسر (\d+) صفحة إسلام ويب (\d+)', note):
        bn, bp = int(bm.group(1)), int(bm.group(2))
        seen_breaks.append(bn)
        if bn not in BREAKS:
            errors.append((n, 'unknown break', bn)); continue
        bip, ba, bb = BREAKS[bn]
        if bp != bip:
            errors.append((n, 'break IW page', bn, bp, bip))
        tail_full = note[bm.end():]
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
    if seen_breaks != list(range(456, 601)):
        errors.append((n, 'break span not 456-600 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(145 x 16 = 2320 expected)')
assert nphrases == 2320, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]

# 9) Triangulation: the 6 covered + deferred 262/270 closures (474) +
# deferred 271/272 remaining + breaks 581-583 in range + 12 new breaks
# 589-600 + deferred discoveries 7777/7779/7792, each by main record +
# audit line + live body head + live Taqrib text.
bodies = json.load(open(f'{root}/tmp/476/bodies_8119_8435.json', encoding='utf-8'))  # IW 8119-8435 live (surveys 474+475+476)
def _arab_digits(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
live_sh = {}
for _p in ('tmp/474/sh_524.txt', 'tmp/476/sh_525.txt', 'tmp/476/sh_526.txt', 'tmp/476/sh_527.txt', 'tmp/476/sh_528.txt', 'tmp/476/sh_529.txt', 'tmp/476/sh_530.txt', 'tmp/476/sh_531.txt', 'tmp/476/sh_532.txt', 'tmp/476/sh_533.txt'):
    _t = _arab_digits(open(f'{root}/{_p}', encoding='utf-8').read())
    for _m in re.finditer(r'(7[5678]\d\d)- (.+?)(?= 7[5678]\d\d- |$)', _t, re.S):
        live_sh[int(_m.group(1))] = _m.group(2).strip()
assert all(e in live_sh for e in range(7709, 7731)), sorted(live_sh)
def _main_record(path, n):
    dd = json.load(open(f'{root}/{path}', encoding='utf-8'))
    items = dd.values() if isinstance(dd, dict) else dd
    for rec in items:
        if isinstance(rec, dict) and rec.get('n') == n:
            return rec
    raise AssertionError((path, n, 'main record missing'))
# entry: (covered n, main file, name, rank, tabaqa, death, audit file, audit line, audit needle, IW, TK, head needle, live-entry needle)
COVERED_TRI = {
 7713: (91, 'data/batch6.json', 'يزيد بن زريع', 'ثقة ثبت', 'الطبقة الثامنة', '182 هـ', 'data/audit_batch6.md', 15, '1001/8327', 8327, 6987, 'يزيد بن زريع', 'يزيد ابن زريع'),
 7717: (846, 'data/batch52.json', 'يزيد بن أبي زياد الهاشمي الكوفي', 'ضعيف', 'الطبقة الخامسة', 'ت 136 هـ', 'data/audit_batch52.md', 106, 'التقريب 7717', 8331, 6991, 'يزيد بن أبي زياد', 'يزيد ابن أبي زياد الهاشمي'),
 7721: (434, 'data/batch27.json', 'يزيد بن أبي سفيان', 'صحابي مشهور', 'الطبقة الأولى ـ الصحابة', '18 هـ', 'data/audit_batch27.md', 86, 'التقريب:** 7721', 8336, 6995, 'يزيد بن أبي سفيان', 'يزيد ابن أبي سفيان'),
 7722: (3662, 'data/batch224.json', 'سلمة بن يزيد الجعفي', 'صحابي', 'الأولى', 'غير مذكورة', 'data/audit_batch224.md', 51, 'يقال يزيد بن سلمة والأول أصح', 8337, 6996, 'يزيد بن سلمة بن يزيد', 'يزيد ابن سلمة ابن يزيد الجعفي'),
 7725: (847, 'data/batch52.json', 'يزيد بن أبي سمية', 'مقبول', 'الطبقة الرابعة', 'غير مذكورة', 'data/audit_batch52.md', 113, 'التقريب 7725', 8340, 6999, 'يزيد بن أبي سمية', 'يزيد ابن أبي سمية'),
 7726: (1618, 'data/batch101.json', 'يزيد بن سنان القزاز', 'ثقة', 'من الحادية عشرة', 'ت 264 هـ', 'data/audit_batch101.md', 23, 'المدخل 7726', 8341, 7000, 'يزيد بن سنان بن يزيد', 'يزيد ابن سنان ابن يزيد القزاز'),
}
for _e, (_cn, _path, _name, _rank, _tab, _death, _af, _al, _an, _iw, _tk, _hn, _ln) in COVERED_TRI.items():
    assert COVERED[_e] == _cn
    _rec = _main_record(_path, _cn)
    assert (_rec['name'], _rec['rank'], _rec['death']) == (_name, _rank, _death), (_e, _cn, _rec['name'], _rec['rank'], _rec['death'])
    if _tab is not None:
        assert _rec['tabaqa'] == _tab, (_e, _cn, _rec['tabaqa'])
    _line = open(f'{root}/{_af}', encoding='utf-8').read().splitlines()[_al - 1]
    assert _an in _line, (_e, _af, _al, _line[:120])
    _body = bodies[str(_iw)]
    assert re.search(rf'(?<!\d){_tk} -', _body) and _hn in _body, (_e, _iw, _tk, _body[:160])
    assert _ln in live_sh[_e], (_e, live_sh[_e][:200])
    print(f'  covered {_e} <- {_cn}: main record + {_af} L{_al} + live head IW {_iw} TK {_tk} + live Taqrib OK')
# 7722 identity: entries 2516 and 7722 are one man with the name inverted
# (survey476 correction of the 475 boundary flag); same hadith in the body.
assert 'الوائدة والموؤدة' in bodies['8337']
print('  covered 7722 <- 3662: inverted-name identity (2516/7722 one man) + hadith الوائدة والموؤدة OK')
# deferred 262 CLOSED covered by 7657 (474) + 270 CLOSED new as 7663 (474):
# re-asserted here because every 476 numbering note cites both closures.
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
print('  deferred 272:7689 remaining: live neighbour heads + 7688 tail + live Taqrib OK (269 active, next 273, no new deferral)')
# breaks 581-583 inside the range (recorded in 474, not renumbered):
# unnumbered bodies IW 8325/8335/8343; brackets after 7720/7727 match.
assert 'يزيد بن ركانة' in bodies['8325'] and not re.search(r'(?<!\d)69\d\d -', bodies['8325'])
assert 'يزيد بن سفيان' in bodies['8335'] and 'أبو المهزم' in bodies['8335'] and not re.search(r'(?<!\d)69\d\d -', bodies['8335'])
assert 'يزيد بن الشخير' in bodies['8343'] and not re.search(r'(?<!\d)70\d\d -', bodies['8343'])
assert 'يزيد ابن سفيان أبو المهزم في الكنى' in live_sh[7720], live_sh[7720][:300]
assert 'يزيد ابن الشخير هو ابن عبد الله يأتي' in live_sh[7727], live_sh[7727][:300]
print('  breaks 581-583 in range: live bodies IW 8325/8335/8343 unnumbered + brackets after 7720/7727 OK')
# new breaks 589-600: unnumbered live bodies + targets by main record /
# future entry / kunya-future; live brackets after the preceding entry.
_NEW_BREAKS = [
 (589, '8386', 'يزيد بن القعقاع', 7764, 'يزيد ابن القعقاع أبو جعفر في الكنى', ('data/batch48.json', 779, 'أبو جعفر القارئ')),
 (590, '8391', 'يزيد بن أبي مالك', 7768, 'يزيد ابن أبي مالك هو ابن عبد الرحمن', ('data/batch50.json', 812, 'يزيد بن أبي مالك')),
 (591, '8396', 'يزيد بن مربع', 7772, 'يزيد ابن مربع في زيد', ('data/batch207.json', 3384, 'زيد بن مربع')),
 (592, '8400', 'يزيد بن المطوس', 7775, 'يزيد ابن المطوس أبو المطوس في الكنى', ('data/batch427.json', 6907, 'المطوس')),
 (593, '8406', 'يزيد بن مكرز', 7782, 'يزيد ابن مكرز في أيوب ابن عبد الله', ('data/batch132.json', 2119, 'أيوب بن عبد الله بن مكرز')),
 (594, '8413', 'يزيد بن الهاد', 7788, 'يزيد ابن الهاد هو', ('data/batch55.json', 885, 'يزيد بن عبد الله بن الهاد')),
 (595, '8420', 'يزيد الأعور', 7795, 'يزيد الأعور هو ابن أبي أمية تقدم', ('data/batch474.json', 7669, 'يزيد بن أبي أمية الأعور')),
 (596, '8421', 'يزيد الرشك', 7795, 'يزيد الرشك هو ابن أبي يزيد تقدم', None),
 (597, '8422', 'يزيد الرقاشي', 7795, 'يزيد الرقاشي هو ابن أبان', ('data/batch474.json', 7665, 'يزيد بن أبان الرقاشي')),
 (598, '8424', 'يزيد الفقير', 7795, 'يزيد الفقير هو ابن صهيب', ('data/batch47.json', 753, 'يزيد بن صهيب الفقير')),  # Taqrib groups all five brackets before 7796; IW body position (between 7796/7797) governs the break
 (599, '8425', 'يزيد النحوي', 7795, 'يزيد النحوي هو ابن أبي سعيد', None),  # same bracket grouping as 598
 (600, '8430', 'يسار بن عبد الرحمن', 7800, 'يسار ابن عبد الرحمن أبو الوليد في الكنى', None),
]
for _bn, _iw, _needle, _prev_e, _bracket, _target in _NEW_BREAKS:
    assert _needle in bodies[_iw], (_bn, _iw, bodies[_iw][:160])
    assert not re.search(r'(?<!\d)70\d\d -', bodies[_iw]), (_bn, _iw, bodies[_iw][:120])
    assert _bracket in live_sh[_prev_e], (_bn, _prev_e, live_sh[_prev_e][:300])
    if _target is not None:
        _trec = _main_record(_target[0], _target[1])
        assert _trec['name'] == _target[2], (_bn, _trec['name'])
print('  breaks 589-600: live bodies IW 8386/8391/8396/8400/8406/8413/8420/8421/8422/8424/8425/8430 unnumbered + brackets + targets (779/812/3384/6907/2119/885/7669/7665/753; 596 future 7793; 599 this batch 7695; 600 kunya-future) OK')
# deferred-by-name discoveries in the fetched range (479 range; numbered
# in its survey, sentences already in HISTORY_476 — not renumbered here):
# 7777/7779/7792 have no numbered TK tarjama (consecutive neighbour heads).
assert re.search(r'(?<!\d)7050 -', bodies['8401']) and re.search(r'(?<!\d)7051 -', bodies['8402'])
assert 'يزيد ابن معاوية ابن أبي سفيان' in live_sh[7777], live_sh[7777][:200]
assert re.search(r'(?<!\d)7052 -', bodies['8403'])
assert 'يزيد ابن معاوية البكائي' in live_sh[7779], live_sh[7779][:200]
assert re.search(r'(?<!\d)7063 -', bodies['8416']) and re.search(r'(?<!\d)7064 -', bodies['8417'])
assert 'يزيد ابن يزيد ابن جابر الرقي' in live_sh[7792], live_sh[7792][:200]
print('  deferred discoveries 7777/7779/7792: consecutive live neighbour heads (7050/7051, 7051/7052, 7063/7064) + live Taqrib OK')

# 10) Every record vs its live body (head/full/rank/tabaqa/kunya/death/
# relations/jarh/hadith) and its live Taqrib entry (sh_526/sh_527/sh_528).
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
# n: (name, rank, tabaqa, kunya, death, full shuyukh/talamid, box shuyukh/talamid) — survey474 part notes
EXPECTED_FIELDS = {
 7686: ('يزيد بن خمير الرحبي', 'صدوق', 'الخامسة', 'أبو عمر', 'غير مذكورة', (13, 6), (6, 6)),
 7687: ('يزيد بن خمير اليزني', 'ثقة', 'الثالثة', 'غير مذكورة', 'مات في خلافة معاوية', (5, 8), (5, 6)),
 7688: ('يزيد بن رباح', 'ثقة', 'الثالثة', 'أبو فراس', '90 هـ', (4, 14), (4, 6)),
 7689: ('يزيد بن رومان', 'ثقة', 'الخامسة', 'أبو روح', '130 هـ', (8, 16), (6, 6)),
 7690: ('يزيد بن زياد بن أبي الجعد', 'صدوق', 'السابعة', 'غير مذكورة', 'غير مذكورة', (11, 11), (6, 6)),
 7691: ('يزيد بن زياد بن أبي زياد', 'ثقة', 'السادسة', 'غير مذكورة', 'غير مذكورة', (2, 2), (2, 2)),
 7692: ('يزيد بن زياد الدمشقي', 'متروك', 'السابعة', 'غير مذكورة', 'غير مذكورة', (3, 5), (3, 5)),
 7693: ('يزيد بن سعيد بن ثمامة', 'صحابي', 'الأولى', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)),
 7694: ('يزيد بن أبي سعيد المدني', 'مقبول', 'السادسة', 'غير مذكورة', 'غير مذكورة', (2, 2), (2, 2)),
 7695: ('يزيد بن أبي سعيد النحوي', 'ثقة عابد', 'السادسة', 'أبو الحسن', '131 هـ', (4, 7), (4, 6)),
 7696: ('يزيد بن أبي سليمان', 'مقبول', 'السادسة', 'غير مذكورة', 'غير مذكورة', (2, 4), (2, 4)),
 7697: ('يزيد بن السمط', 'ثقة أخطأ الحاكم في تضعيفه', 'كبار التاسعة', 'أبو السمط', 'مات بعد الستين ومائة', (6, 8), (6, 6)),
 7698: ('يزيد بن سنان التميمي أبو فروة', 'ضعيف', 'كبار السابعة', 'أبو فروة', '155 هـ', (18, 17), (6, 6)),
 7699: ('يزيد بن شريح الحضرمي', 'مقبول', 'الثالثة', 'غير مذكورة', 'غير مذكورة', (5, 6), (5, 6)),
 7700: ('يزيد بن شريك التيمي', 'ثقة', 'الثانية', 'غير مذكورة', 'مات في خلافة عبد الملك', (7, 5), (6, 5)),
 7701: ('يزيد بن شيبان الأزدي', 'صحابي', 'الأولى', 'غير مذكورة', 'غير مذكورة', (0, 1), (0, 1)),
}
# 7687/7694/7699 jarh formulated: Ibn Hibban alone (7699 + يعقوب بن سفيان description);
# 7688/7693/7696/7701 jarh «غير مذكور» (no critic statement, no Ibn Hibban).
mismatch = []
for r, f in zip(trimmed, full):
    n = r['n']
    entry, tk, iw, sh, _tko, _iwo = MAP[n]
    name, rank, tab, kunya, death, full_counts, box_counts = EXPECTED_FIELDS[n]
    assert (r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death']) == (name, rank, tab, kunya, death), (n, r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death'])
    assert (len(f['shuyukh']), len(f['talamid'])) == full_counts, (n, 'full counts', len(f['shuyukh']), len(f['talamid']), full_counts)
    assert (len(r['shuyukh']), len(r['talamid'])) == box_counts, (n, 'box counts', len(r['shuyukh']), len(r['talamid']), box_counts)
    body_raw = bodies[str(iw)]
    _head_tk = tk  # all live heads numbered TK 6983-7004, no typo head in 476 range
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
        # 7693/7701: tabaqa الأولى inferred from rank صحابي (entries
        # 7718/7730 state no tabaqa word) — documented in audit
        assert w in ltoks or n in (7693, 7701), (n, 'tabaqa word not in live entry', entry, w)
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

# 11) Expected counts (survey476 + part notes): jarh 9/3/4, hadith 6/0/10,
# deaths 4/3/9, relations full 91/113 displayed 64/74 dropped 27/39.
JARH_LITERAL = {7686, 7689, 7690, 7691, 7692, 7695, 7697, 7698, 7700}
JARH_FORMULATED = {7687, 7694, 7699}
JARH_UNKNOWN = {7688, 7693, 7696, 7701}
HADITH_TEXT = {7688, 7691, 7694, 7696, 7698, 7701}
HADITH_TOPIC = set()
HADITH_NONE = {7686, 7687, 7689, 7690, 7692, 7693, 7695, 7697, 7699, 7700}
DEATH_NUMERIC = {7688, 7689, 7695, 7698}
DEATH_TEXTUAL = {7687, 7697, 7700}
DEATH_UNKNOWN = {7686, 7690, 7691, 7692, 7693, 7694, 7696, 7699, 7701}
assert JARH_LITERAL | JARH_FORMULATED | JARH_UNKNOWN == set(EXPECTED_476)
assert HADITH_TEXT | HADITH_TOPIC | HADITH_NONE == set(EXPECTED_476)
assert DEATH_NUMERIC | DEATH_TEXTUAL | DEATH_UNKNOWN == set(EXPECTED_476)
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
assert (len(JARH_LITERAL), len(JARH_FORMULATED), len(JARH_UNKNOWN)) == (9, 3, 4)
assert (len(HADITH_TEXT), len(HADITH_TOPIC), len(HADITH_NONE)) == (6, 0, 10)
assert (len(DEATH_NUMERIC), len(DEATH_TEXTUAL), len(DEATH_UNKNOWN)) == (4, 3, 9)
_full_sh = sum(len(r['shuyukh']) for r in full); _full_ta = sum(len(r['talamid']) for r in full)
_box_sh = sum(len(r['shuyukh']) for r in trimmed); _box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {_full_sh}/{_full_ta}; displayed {_box_sh}/{_box_ta}; dropped {_full_sh-_box_sh}/{_full_ta-_box_ta}')
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (91, 113, 64, 74)
assert (_full_sh - _box_sh, _full_ta - _box_ta) == (27, 39)

# 12) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY476 OK')

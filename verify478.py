#!/usr/bin/env python3
"""Independent coordinator verification for batch 478 (adapted from verify477.py).

Composition (survey478.md; audit_batch477 boundary confirmed verbatim):
entries 7754-7773 (20) = 16 new 7718-7733 + 4 covered (7754<-895, 7755<-913,
7765<-635, 7770<-1647) + 0 deferred by name; deferred 271 (entry 7669) and
272 (entry 7689) both remaining, 262/270 closed in 474; 269 active, next 273;
breaks 612-639 recorded here, positions in 483-486 range (184 total 456-639),
breaks 587-591 inside the range recorded earlier. Offsets TK entry-726 for
all 16; IW TK+1345 (7718-7719), +1347 (7720-7726), +1348 (7727-7729),
+1349 (7730-7732), +1350 (7733); Shamela 529 (7718), 530 (7719-7732),
531 (7733). Break 615 tail (entry 7915 deferred between its entries) preserved.
Expected counts: jarh 8/4/4, hadith 2/4/10, deaths 1/1/14,
relations full 100/101, displayed 54/58, dropped 46/43;
non-thabit 7 (mukhtalaf 7722/7723/7733, mursal 7733 x4), none dropped.
Steps 1-7 adapted from verify477 (step 6 universe parts-first
mains-overwrite, 384 lesson; step 6c distinctive-word check, 7864 lesson);
step 8 numbering-alert arithmetic (5921 lesson), step 9 covered/deferred/
break triangulation vs main records + audit lines + live bodies + live
Taqrib, step 10 every record vs its live body and live Taqrib entry,
step 11 counts, step 12.
"""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch478.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch478_full.json', encoding='utf-8'))
EXPECTED_478 = list(range(7718, 7734))  # batch 478: 16 new 7718-7733 sequential, no vacancy  [SELF-EXCLUSION SITE 1 of 2, 324 lesson]
assert [r['n'] for r in trimmed] == EXPECTED_478
assert [r['n'] for r in full] == EXPECTED_478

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
BRACKET_OK = {('trimmed', 7728, 'full'), ('full', 7728, 'full')}  # (coordinator, batch 478): brackets verbatim in live Taqrib — 7728 entry 7767 (sh_530); data correct, render-level tofu fix only (257/261 precedent). The Eastern digit in the same full renders fine (257 lesson).
COLON_OK = set()  # (coordinator, batch 478): no colon in any full field (scan_batch 478 colon 0).
PAREN_OK = set()  # (coordinator, batch 478): no parens in any visible field (scan_batch 478 paren 0).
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
WIDTH_OK = set()  # (coordinator, batch 478): widest chain title 1267.19px at 7726 (discovery-measured), under the 1460 limit.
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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 478): non-thabit 7 (mukhtalaf 7722/7723/7733, mursal 7733 x4) all displayed, none dropped.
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
ALLOWED_DUPES = set()  # (coordinator, batch 478): no duplicate-name pair (two Yazid ibn Ata, two Yazid ibn Kaysan, three Yazid ibn Muhammad — all distinguished in name itself).
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
# (coordinator, batch 478; 384 lesson): universe built parts-first,
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch478.json and any batch478_part*.json). SELF-EXCLUSION SITE 2 of 2 in code
# (324 lesson): this prior list feeds exact-name, token-subsequence and
# distinctive-word checks; header/EXPECTED_478 above is the first site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) == 478:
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
SUBSEQ_ALLOW = {(7732, 6039), (7732, 6052), (7732, 6556)}  # (coordinator, batch 478): 3 flags, ALL DIFFERENT by direct read of prior MAIN records (395 rule): (7732,6039) Qays ibn Makhrama his grandfather (batch373); (7732,6052) Qays al-Madani different man via Qays+al-Madani tokens in full (batch374); (7732,6556) Muhammad ibn Qays ibn Makhrama his uncle (batch405).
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

# 6c) Distinctive-word coverage check (coordinator, batch 478; 7864<-413
# lesson): a prior record sharing a RARE name token (document frequency
# <= 5 in universe names) with a new record's name AND containing يحيى/يزيد
# is flagged for direct-read adjudication; relatives (son/father) are
# the expected hits, a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = {(7724, 5870)}  # (coordinator, batch 478): 1 flag, DIFFERENT by direct read — 5870 Firas ibn Yahya al-Hamdani (batch362) shares only the token Firas with 7724 Yazid ibn Firas al-Hijazi (entry 7762, TK 7036).
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('يحيى', 'يزيد', 'ابن', 'ابو', 'ابي') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if ('يحيى' in _pt or 'يزيد' in _pt) and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7754-7773; 4 covered; 0 deferred in range; breaks 612-639 in 483-486 range)
entry_of = {7718: 7756, 7719: 7757, 7720: 7758, 7721: 7759, 7722: 7760, 7723: 7761, 7724: 7762, 7725: 7763, 7726: 7764, 7727: 7766, 7728: 7767, 7729: 7768, 7730: 7769, 7731: 7771, 7732: 7772, 7733: 7773}  # batch 478: entries 7754-7773 = 16 new + 4 covered + 0 deferred; Shamela 529 (7718), 530 (7719-7732), 531 (7733); deferrals 269 active, next 273.
LIVE_ENTRIES = {}  # (coordinator, batch 478): norm dump parses entries 7756-7773 (discovery run); live sh_529/sh_530/sh_531 checked again in step 10.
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
RANK_HEAD_ONLY = {}  # (coordinator, batch 478): every rank worded in its Taqrib entry.
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 478): every rank worded in its Taqrib entry (live sh_529/sh_530/sh_531).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 478): no occurrence.
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 478): no occurrence.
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
# covered + deferred citations, and all 184 break phrases (456-639) checked
# arithmetically. MAP from survey478.md table (live heads + live Taqrib
# sh_529/sh_530/sh_531).
MAP = {  # n: (entry, TK, IW, Shamela, TK-offset, IW-offset); all entry-726, IW +1345/+1347/+1348/+1349/+1350
    7718: (7756, 7030, 8375, 529, 726, 1345),
    7719: (7757, 7031, 8376, 530, 726, 1345),
    7720: (7758, 7032, 8379, 530, 726, 1347),
    7721: (7759, 7033, 8380, 530, 726, 1347),
    7722: (7760, 7034, 8381, 530, 726, 1347),
    7723: (7761, 7035, 8382, 530, 726, 1347),
    7724: (7762, 7036, 8383, 530, 726, 1347),
    7725: (7763, 7037, 8384, 530, 726, 1347),
    7726: (7764, 7038, 8385, 530, 726, 1347),
    7727: (7766, 7040, 8388, 530, 726, 1348),
    7728: (7767, 7041, 8389, 530, 726, 1348),
    7729: (7768, 7042, 8390, 530, 726, 1348),
    7730: (7769, 7043, 8392, 530, 726, 1349),
    7731: (7771, 7045, 8394, 530, 726, 1349),
    7732: (7772, 7046, 8395, 530, 726, 1349),
    7733: (7773, 7047, 8397, 531, 726, 1350),
}
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert (_tko is None or _e - _tko == _tk) and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {7754: 895, 7755: 913, 7765: 635, 7770: 1647}
DEFERRED_CLOSED = {7502: 262, 7627: 270}  # 262 closed covered by 7657; 270 closed new as 7663 (both in 474)
DEFERRED_BOUNDARY = {7669: 271, 7689: 272}  # 271 and 272 both remaining; no new deferral in 478; 269 active, next 273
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
          639: (8600, 7934, 7935),}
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
    # neighbours by entry order (covered 7754/7755/7765/7770 straddle the new)
    NEIGHBOURS = {7718: (7755, 7757), 7719: (7756, 7758), 7720: (7757, 7759), 7721: (7758, 7760), 7722: (7759, 7761), 7723: (7760, 7762), 7724: (7761, 7763), 7725: (7762, 7764), 7726: (7763, 7765), 7727: (7765, 7767), 7728: (7766, 7768), 7729: (7767, 7769), 7730: (7768, 7770), 7731: (7770, 7772), 7732: (7771, 7773), 7733: (7772, 7774)}
    mn = re.search(r'المدخل قبله (\d+)', note)
    mp = re.search(r'المدخل بعده (\d+)', note)
    if not mn or int(mn.group(1)) != NEIGHBOURS[n][0]:
        errors.append((n, 'prev entry', mn.group(1) if mn else None, NEIGHBOURS[n][0]))
    if not mp or int(mp.group(1)) != NEIGHBOURS[n][1]:
        errors.append((n, 'next entry', mp.group(1) if mp else None, NEIGHBOURS[n][1]))
    cidx = note.find('والمداخل الأربعة المغطاة')  # parts A/B phrasing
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
    if seen_breaks != list(range(456, 640)):
        errors.append((n, 'break span not 456-639 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(184 x 16 = 2944 expected)')
assert nphrases == 2944, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]

# 9) Triangulation: the 4 covered + deferred 262/270 closures (474) +
# deferred 271/272 remaining + breaks 587-591 in range + 28 new breaks
# 612-639 + deferred discoveries 7777/7779/7792, each by main record +
# audit line + live body head + live Taqrib text.
bodies = json.load(open(f'{root}/tmp/478/bodies_8119_8600.json', encoding='utf-8'))  # IW 8119-8600 live (surveys 474-478)
def _arab_digits(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
live_sh = {}
for _p in ('tmp/474/sh_524.txt', 'tmp/476/sh_525.txt', 'tmp/478/sh_528.txt', 'tmp/478/sh_529.txt', 'tmp/478/sh_530.txt', 'tmp/478/sh_531.txt', 'tmp/478/sh_532.txt', 'tmp/478/sh_533.txt', 'tmp/478/sh_534.txt', 'tmp/478/sh_535.txt', 'tmp/478/sh_536.txt', 'tmp/478/sh_537.txt', 'tmp/478/sh_538.txt', 'tmp/478/sh_539.txt', 'tmp/478/sh_540.txt', 'tmp/478/sh_542.txt', 'tmp/478/sh_543.txt'):
    _t = _arab_digits(open(f'{root}/{_p}', encoding='utf-8').read())
    for _m in re.finditer(r'(7[5-9]\d\d)- (.+?)(?= 7[5-9]\d\d- |$)', _t, re.S):
        live_sh[int(_m.group(1))] = _m.group(2).strip()
assert all(e in live_sh for e in range(7754, 7774)), sorted(live_sh)
assert all(e in live_sh for e in (7870, 7897, 7915, 7925, 7934)), sorted(live_sh)
def _main_record(path, n):
    dd = json.load(open(f'{root}/{path}', encoding='utf-8'))
    items = dd.values() if isinstance(dd, dict) else dd
    for rec in items:
        if isinstance(rec, dict) and rec.get('n') == n:
            return rec
    raise AssertionError((path, n, 'main record missing'))
# entry: (covered n, main file, name, rank, tabaqa, death, audit file, audit line, audit needle, IW, TK-as-printed-in-head, head needle, live-entry needle)
COVERED_TRI = {
 7754: (895, 'data/batch55.json', 'يزيد بن أبي عبيد', 'ثقة', 'الطبقة الرابعة', 'ت 147 هـ', 'data/audit_batch55.md', 84, 'التقريب 7754', 8373, 7028, 'يزيد بن أبي عبيد', 'يزيد ابن أبي عبيد'),
 7755: (913, 'data/batch57.json', 'يزيد بن عبيدة', 'صدوق', 'الطبقة السابعة', 'غير مذكورة', 'data/audit_batch57.md', 14, 'التقريب 7755', 8374, 7029, 'يزيد بن عبيدة بن أبي المهاجر السكوني', 'يزيد ابن عبيدة'),
 7765: (635, 'data/batch39.json', 'يزيد بن أبي كبشة', 'مقبول', 'الطبقة الثالثة', 'مات قبل سنة 100 هـ', 'data/audit_batch39.md', 145, 'التقريب 7765', 8387, 7039, 'يزيد بن أبي كبشة السكسكي', 'يزيد ابن أبي كبشة السكسكي'),
 7770: (1647, 'data/batch102.json', 'يزيد بن محمد بن عبد الصمد', 'صدوق', 'الحادية عشرة', 'ت 276 هـ', 'data/audit_batch102.md', 32, '7770', 8393, 7044, 'يزيد بن محمد بن عبد الصمد', 'يزيد ابن محمد ابن عبد الصمد'),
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
# deferred 262 CLOSED covered by 7657 (474) + 270 CLOSED new as 7663 (474):
# re-asserted here because every 478 numbering note cites both closures.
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
# breaks 587-591 inside the range (recorded earlier, not renumbered):
# unnumbered bodies IW 8377/8378/8386/8391/8396; brackets after
# 7757/7764/7768/7772 match (587/588 both after 7757).
assert 'يزيد بن عطارد' in bodies['8377'] and 'أبو البزري' in bodies['8377'] and not re.search(r'(?<!\d)70\d\d -', bodies['8377'])
assert 'يزيد بن عمر' in bodies['8378'] and 'أبو عبد الله التميمي' in bodies['8378'] and not re.search(r'(?<!\d)70\d\d -', bodies['8378'])
assert 'يزيد بن القعقاع' in bodies['8386'] and 'أبو جعفر القارئ' in bodies['8386'] and not re.search(r'(?<!\d)70\d\d -', bodies['8386'])
assert 'يزيد بن أبي مالك' in bodies['8391'] and 'يزيد بن عبد الرحمن بن أبي مالك' in bodies['8391'] and not re.search(r'(?<!\d)70\d\d -', bodies['8391'])
assert 'يزيد بن مربع' in bodies['8396'] and not re.search(r'(?<!\d)70\d\d -', bodies['8396'])
assert 'يزيد ابن عطارد أبو البزري في الكنى' in live_sh[7757] and 'يزيد ابن عمر أبو عبد الله التميمي في الكنى' in live_sh[7757]
assert 'يزيد ابن القعقاع أبو جعفر في الكنى' in live_sh[7764]
assert 'يزيد ابن أبي مالك هو ابن عبد الرحمن' in live_sh[7768]
assert 'يزيد ابن مربع في زيد' in live_sh[7772]
print('  breaks 587-591 in range: live bodies IW 8377/8378/8386/8391/8396 unnumbered + brackets after 7757/7764/7768/7772 OK')
# new breaks 612-639 (621 is a numbered TK tarjama with no Taqrib entry,
# handled separately below): unnumbered live bodies + targets by main
# record / future entry; live brackets after the preceding entry
# (614 bracket after 7897, body after 7898; 615 after 7915; 626 after
# 7926, body between 7925/7926 — order differs; 617 no bracket).
_NEW_BREAKS = [
 (612, '8512', 'يوسف بن عبد الله بن نجيد', 7870, 'يوسف ابن عبد الله ابن نجيد في عبد الله ابن نجيد', ('data/batch279.json', 4546, 'عبد الله بن نجيد بن عمران بن حصين الخزاعي البصري')),
 (613, '8520', 'يوسف بن مازن', 7877, 'يوسف ابن مازن في يوسف ابن سعد', None),
 (614, '8541', 'يوسف', 7897, None, ('data/batch351.json', 5686, 'عمران بن الحارث السلمي أبو الحكم الكوفي')),
 (615, '8557', 'يونس بن مسلم بن أبي صغيرة', 7915, None, ('data/batch56.json', 903, 'حاتم بن أبي صغيرة')),
 (616, '8561', 'يونس بن يزيد بن سنان', 7918, 'يونس ابن يزيد ابن سنان', ('data/batch452.json', 7304, 'نوح بن يزيد بن سيار')),
 (617, '8565', 'يونس الإسكاف', 7921, None, None),
 (618, '8567', 'أبو إبراهيم الترجماني', 7922, 'أبو إبراهيم الترجماني هو إسماعيل ابن إبراهيم ابن بسام', ('data/batch122.json', 1954, 'إسماعيل بن إبراهيم بن بسام الترجماني')),
 (619, '8568', 'أبو الأبرد', 7922, 'أبو الأبرد مولى بني خطمة هو زياد', None),
 (620, '8572', 'أبو أحمد الزبيري', 7925, None, ('data/batch78.json', 1260, 'محمد بن عبد الله بن الزبير')),
 (622, '8574', 'أبو الأحوص البغوي', 7925, 'أبو الأحوص البغوي محمد ابن حيان', ('data/batch385.json', 6241, 'محمد بن حيان أبو الأحوص البغوي')),
 (623, '8575', 'أبو الأحوص الجشمي', 7925, 'أبو الأحوص الجشمي عوف ابن مالك', ('data/batch354.json', 5737, 'عوف بن مالك بن نضلة')),
 (624, '8576', 'أبو الأحوص الحنفي', 7925, 'أبو الأحوص الحنفي سلام ابن سليم', ('data/batch9.json', 139, 'أبو الأحوص سلام بن سليم')),
 (625, '8577', 'أبو الأحوص الشامي', 7925, 'أبو الأحوص الشامي حكيم ابن عمير', ('data/batch174.json', 2844, 'حكيم بن عمير بن الأحوص')),
 (626, '8578', 'أبو الأحوص قاضي عكبرا', 7926, 'أبو الأحوص قاضي عكبرا محمد ابن الهيثم', ('data/batch103.json', 1649, 'محمد بن الهيثم بن حماد بن واقد الثقفي')),
 (627, '8580', 'أبو إدام المحاربي', 7926, 'أبو إدام بكسر أوله المحاربي الكوفي سليمان ابن زيد', ('data/batch226.json', 3693, 'سليمان بن زيد المحاربي أبو إدام الكوفي')),
 (628, '8581', 'أبو إدريس الخولاني', 7926, 'أبو إدريس الخولاني عائذ الله ابن عبد الله', ('data/batch37.json', 587, 'عائذ الله بن عبد الله أبو إدريس الخولاني')),
 (629, '8587', 'أبو الأزهر الباهلي', 7931, 'أبو الأزهر الباهلي البصري صالح ابن درهم', ('data/batch240.json', 3913, 'صالح بن درهم الباهلي')),
 (630, '8588', 'أبو الأزهر النيسابوري', 7931, 'أبو الأزهر النيسابوري أحمد ابن الأزهر', ('data/batch99.json', 1599, 'أحمد بن الأزهر بن منيع')),
 (631, '8589', 'أبو الأزهر الدمشقي', 7931, 'أبو الأزهر الدمشقي المغيرة ابن فروة', ('data/batch433.json', 7005, 'المغيرة بن فروة')),
 (632, '8591', 'أبو أسامة الحجام', 7932, 'أبو أسامة الحجام هو زيد', ('data/batch207.json', 3388, 'زيد الحجام')),
 (633, '8592', 'أبو أسامة الرقي', 7932, 'أبو أسامة الرقي زيد ابن علي', ('data/batch207.json', 3378, 'زيد بن علي بن دينار')),
 (634, '8593', 'أبو أسامة القرشي', 7932, 'أبو أسامة الكوفي حماد ابن أسامة', ('data/batch7.json', 111, 'أبو أسامة')),
 (635, '8594', 'أبو الأسباط الحارثي', 7932, 'أبو الأسباط الحارثي بشر ابن رافع', ('data/batch135.json', 2170, 'بشر بن رافع الحارثي')),
 (636, '8596', 'أبو إسحاق الكوفي', 7933, 'أبو إسحاق الكوفي عبد الله ابن ميسرة', ('data/batch279.json', 4538, 'عبد الله بن ميسرة الحارثي أبو ليلى الكوفي أو الواسطي')),
 (637, '8598', 'أبو إسحاق الحميسي', 7934, 'أبو إسحاق الحميسي خازم ابن الحسين', ('data/batch181.json', 2955, 'خازم بن الحسين')),
 (638, '8599', 'أبو إسحاق السبيعي', 7934, 'أبو إسحاق السبيعي عمرو ابن عبد الله', ('data/batch5.json', 75, 'أبو إسحاق السبيعي')),
 (639, '8600', 'أبو إسحاق الشيباني', 7934, 'أبو إسحاق الشيباني سليمان ابن أبي سليمان', ('data/batch55.json', 887, 'سليمان بن أبي سليمان الشيباني')),
]
for _bn, _iw, _needle, _prev_e, _bracket, _target in _NEW_BREAKS:
    assert _needle in bodies[_iw], (_bn, _iw, bodies[_iw][:160])
    assert not re.search(r'(?<!\d)7[12]\d\d -', bodies[_iw]), (_bn, _iw, bodies[_iw][:120])
    if _bracket is not None:
        assert _bracket in live_sh[_prev_e], (_bn, _prev_e, live_sh[_prev_e][:300])
    if _target is not None:
        _trec = _main_record(_target[0], _target[1])
        assert _trec['name'] == _target[2], (_bn, _trec['name'])
# 614/615 brackets sit after 7897/7915 in Taqrib (survey478)
assert 'يوسف أبو الحكم' in live_sh[7897], live_sh[7897][:300]
assert 'يونس ابن مسلم' in live_sh[7915], live_sh[7915][:300]
assert 'يوسف ابن سعد' in live_sh[7865]  # 613 target, future entry 7865
assert 'يونس ابن أبي الفرات' in live_sh[7912]  # 617 target, future entry 7912
print('  breaks 612-620,622-639: live bodies unnumbered + brackets + targets OK')
# break 621: numbered TK 7195 tarjama with NO Taqrib entry (Abu Ahmad,
# between entries 7925/7926; entry 7926 is Abu al-Ahwas TK 7196) — not
# numbered here (611 precedent).
assert re.search(r'(?<!\d)7195 -', bodies['8573']) and 'أبو أحمد' in bodies['8573'] and 'محمد بن يحيى بن علي الكناني' in bodies['8573']
assert re.search(r'(?<!\d)7196 -', bodies['8579']) and 'أبو الأحوص' in bodies['8579']
assert 'أبو أحمد في البخاري عن محمد ابن يحيى' in live_sh[7925], live_sh[7925][:300]
print('  break 621: TK 7195 Abu Ahmad with no Taqrib entry (7926 TK 7196 different man) OK')
# deferred-by-name discoveries in the fetched range (479 range; numbered
# in its survey, sentences already in HISTORY_477 — not renumbered here):
# 7777/7779/7792 have no numbered TK tarjama (consecutive neighbour heads).
assert re.search(r'(?<!\d)7050 -', bodies['8401']) and re.search(r'(?<!\d)7051 -', bodies['8402'])
assert 'يزيد ابن معاوية ابن أبي سفيان' in live_sh[7777], live_sh[7777][:200]
assert re.search(r'(?<!\d)7052 -', bodies['8403'])
assert 'يزيد ابن معاوية البكائي' in live_sh[7779], live_sh[7779][:200]
assert re.search(r'(?<!\d)7063 -', bodies['8416']) and re.search(r'(?<!\d)7064 -', bodies['8417'])
assert 'يزيد ابن يزيد ابن جابر الرقي' in live_sh[7792], live_sh[7792][:200]
print('  deferred discoveries 7777/7779/7792: consecutive live neighbour heads (7050/7051, 7051/7052, 7063/7064) + live Taqrib OK')

# 10) Every record vs its live body (head/full/rank/tabaqa/kunya/death/
# relations/jarh/hadith) and its live Taqrib entry (sh_529/sh_530/sh_531).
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
# n: (name, rank, tabaqa, kunya, death, full shuyukh/talamid, box shuyukh/talamid) — survey477 + part notes
EXPECTED_FIELDS = {
 7718: ('يزيد بن عطاء اليشكري', 'لين الحديث', 'السابعة', 'أبو خالد', 'ت 177 هـ', (16, 20), (6, 6)),
 7719: ('يزيد بن عطاء السكسكي', 'مقبول', 'السادسة', 'أبو عطاء', 'غير مذكورة', (2, 2), (2, 2)),
 7720: ('يزيد بن عمرو المعافري', 'صدوق', 'الرابعة', 'غير مذكورة', 'غير مذكورة', (10, 4), (6, 4)),
 7721: ('يزيد بن عميرة الزبيدي', 'ثقة', 'الثانية', 'غير مذكورة', 'غير مذكورة', (5, 6), (5, 6)),
 7722: ('يزيد بن عوف الشامي', 'مجهول', 'السابعة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)),
 7723: ('يزيد بن عياض بن جعدبة', 'كذبه مالك وغيره', 'السادسة', 'أبو الحكم', 'مات بالبصرة في زمن المهدي', (25, 21), (6, 6)),
 7724: ('يزيد بن فراس الحجازي', 'مجهول', 'السابعة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)),
 7725: ('يزيد بن قبيس الشامي', 'ثقة', 'العاشرة', 'أبو سهل', 'غير مذكورة', (11, 10), (6, 6)),
 7726: ('يزيد بن قطيب السكوني', 'مقبول', 'السادسة', 'غير مذكورة', 'غير مذكورة', (1, 3), (1, 3)),
 7727: ('يزيد بن كعب العوذي', 'مجهول', 'السادسة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)),
 7728: ('يزيد بن كيسان اليشكري', 'صدوق يخطىء', 'السادسة', 'أبو إسماعيل ويقال أبو منين', 'غير مذكورة', (2, 15), (2, 6)),
 7729: ('يزيد بن كيسان أبو حفص', 'مقبول', 'السادسة', 'أبو حفص', 'غير مذكورة', (1, 1), (1, 1)),
 7730: ('يزيد بن محمد بن خثيم', 'مقبول', 'السادسة', 'غير مذكورة', 'غير مذكورة', (1, 1), (1, 1)),
 7731: ('يزيد بن محمد بن فضيل الرسعني', 'مقبول', 'الحادية عشرة', 'غير مذكورة', 'غير مذكورة', (3, 5), (3, 5)),
 7732: ('يزيد بن محمد بن قيس المطلبي', 'ثقة', 'السادسة', 'غير مذكورة', 'غير مذكورة', (7, 7), (6, 6)),
 7733: ('يزيد بن مرثد', 'ثقة', 'الثالثة', 'أبو عثمان', 'غير مذكورة', (13, 3), (6, 3)),
}
# 7726/7727/7732/7733 jarh formulated: Ibn Hibban alone
# (7733 + Abu Hatim irsal judgement, a description not a rank judgement);
# 7719/7722/7729/7731 jarh unmentioned (no critic statement, no Ibn Hibban).
mismatch = []
for r, f in zip(trimmed, full):
    n = r['n']
    entry, tk, iw, sh, _tko, _iwo = MAP[n]
    name, rank, tab, kunya, death, full_counts, box_counts = EXPECTED_FIELDS[n]
    assert (r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death']) == (name, rank, tab, kunya, death), (n, r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death'])
    assert (len(f['shuyukh']), len(f['talamid'])) == full_counts, (n, 'full counts', len(f['shuyukh']), len(f['talamid']), full_counts)
    assert (len(r['shuyukh']), len(r['talamid'])) == box_counts, (n, 'box counts', len(r['shuyukh']), len(r['talamid']), box_counts)
    body_raw = bodies[str(iw)]
    _head_tk = tk  # all live heads numbered TK 7030-7047 in 478 range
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

# 11) Expected counts (survey478 + part notes): jarh 8/4/4, hadith 2/4/10,
# deaths 1/1/14, relations full 100/101 displayed 54/58 dropped 46/43.
JARH_LITERAL = {7718, 7720, 7721, 7723, 7724, 7725, 7728, 7730}
JARH_FORMULATED = {7726, 7727, 7732, 7733}
JARH_UNKNOWN = {7719, 7722, 7729, 7731}
HADITH_TEXT = {7720, 7721}
HADITH_TOPIC = {7722, 7724, 7727, 7730}
HADITH_NONE = {7718, 7719, 7723, 7725, 7726, 7728, 7729, 7731, 7732, 7733}
DEATH_NUMERIC = {7718}
DEATH_TEXTUAL = {7723}
DEATH_UNKNOWN = {7719, 7720, 7721, 7722, 7724, 7725, 7726, 7727, 7728, 7729, 7730, 7731, 7732, 7733}
assert JARH_LITERAL | JARH_FORMULATED | JARH_UNKNOWN == set(EXPECTED_478)
assert HADITH_TEXT | HADITH_TOPIC | HADITH_NONE == set(EXPECTED_478)
assert DEATH_NUMERIC | DEATH_TEXTUAL | DEATH_UNKNOWN == set(EXPECTED_478)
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
assert (len(JARH_LITERAL), len(JARH_FORMULATED), len(JARH_UNKNOWN)) == (8, 4, 4)
assert (len(HADITH_TEXT), len(HADITH_TOPIC), len(HADITH_NONE)) == (2, 4, 10)
assert (len(DEATH_NUMERIC), len(DEATH_TEXTUAL), len(DEATH_UNKNOWN)) == (1, 1, 14)
_full_sh = sum(len(r['shuyukh']) for r in full); _full_ta = sum(len(r['talamid']) for r in full)
_box_sh = sum(len(r['shuyukh']) for r in trimmed); _box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {_full_sh}/{_full_ta}; displayed {_box_sh}/{_box_ta}; dropped {_full_sh-_box_sh}/{_full_ta-_box_ta}')
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (100, 101, 54, 58)
assert (_full_sh - _box_sh, _full_ta - _box_ta) == (46, 43)

# 12) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY478 OK')

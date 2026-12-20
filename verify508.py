# -*- coding: utf-8 -*-
# Independent verification of batch 508 (coordinator) — adapted from verify507.py.
# Entries 8325-8344 = 16 new (8198-8213) + 3 covered (8329 Abu Lubaba al-Ansari <-314,
# 8336 Abu Malik al-Ashari <-394, 8341 Abu Mahdhura al-Jumahi <-369) + 1 deferred (8335 no. 297).
# Breaks 456-2738 (2283 items, unchanged from 507; in-range 1178-1202, no new break).
# Deferrals before 508: 293 active, next 297; after: 294 active, next 298.
# SELF-EXCLUSION SITE 1 of 2 (280/324 lessons): EXPECTED_508 + header below;
# site 2 is the coverage-universe exclusion of batch508 in step 6.
import json, re, glob, os, unicodedata
from PIL import Image, ImageDraw, ImageFont
root = os.path.expanduser('~/workspace/rijal_isnad')
trimmed = json.load(open(f'{root}/data/batch508.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch508_full.json', encoding='utf-8'))
EXPECTED_508 = list(range(8198, 8214))
assert [r['n'] for r in trimmed] == EXPECTED_508, [r['n'] for r in trimmed]
assert [r['n'] for r in full] == EXPECTED_508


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
BRACKET_OK = {('trimmed', 8198, 'full'), ('full', 8198, 'full'), ('trimmed', 8201, 'full'), ('full', 8201, 'full'), ('trimmed', 8203, 'full'), ('full', 8203, 'full'), ('trimmed', 8210, 'full'), ('full', 8210, 'full'), ('trimmed', 8213, 'full'), ('full', 8213, 'full')}  # batch 508: literal Taqrib brackets in full at 8198 [أي أبو كبيرة] (Shamela 593), 8201 [حرف اللام] (594), 8203 [ولقبه اليسر] (594), 8210 [الكعبي] (595), 8213 [ويقال: أبو المورع] (596) — documented visible exceptions.
COLON_OK = {('trimmed', 8213, 'full'), ('full', 8213, 'full')}  # batch 508: colon in full at 8213 verbatim Taqrib (Shamela 596, entry 8344); FORBIDDEN_OK in validate_batch.py.
PAREN_OK = set()  # (coordinator, batch 508): no parens in any visible field.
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
WIDTH_OK = set()  # (coordinator, batch 508): discovery-measured max 1147.5px at 8212; no title reaches 1460px.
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
DROPPED_NONTHABIT_OK = set()  # batch 508: 2 non-thabit relations, both protected in boxes (8203 Adi ibn Thabit mursal, 8208 Suhayb ibn Sinan mursal); none dropped.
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
    exempt_chain = set()  # (coordinator, batch 508): DISCOVERY RUN — 8211 chain is himself alone (no shuyukh/talamid lists in his TK body).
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
ALLOWED_DUPES = set()  # (coordinator, batch 508): no duplicate-name pair inside the batch.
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
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch508.json and any batch508_part*.json). SELF-EXCLUSION SITE 2 of 2 in code
# distinctive-word checks; header/EXPECTED_508 above is the first site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) >= 508:  # (coordinator, batch 508): self + any later batch excluded — coverage is against PRIOR batches only (incl. assembled 507)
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
SUBSEQ_ALLOW = {(8200, 103), (8200, 720), (8201, 780), (8202, 8103), (8203, 464), (8204, 373), (8210, 6719), (8211, 293), (8211, 713), (8211, 6034), (8211, 6041)}  # batch 508: direct-read adjudication (103 Abu Musa Muhammad ibn al-Muthanna batch7 audit:42, tokens in 8200 full an Abi Musa; 720 Muawiya ibn Qurra batch45 audit:25 identity dispute; 780 Abd Allah ibn Amir batch48 audit:98 name dispute; 8103 Abu Abd Allah al-Madani batch502 audit:15 tokens subsequence in 8202 name/full; 464 Abu al-Yasar Kab ibn Amr batch29 audit:19, laqab al-Yasar in 8203 full; 373 Abu Said ibn al-Mualla batch23 audit:156, al-Mualla in 8204 full; 6719 al-Muthanna ibn Yazid batch415 audit:25, tokens in 8210 full; 293 Ubada ibn al-Samit batch19 audit:33 in 8211 full; 713 Muhammad ibn Zayd batch44 audit:93 tokens in 8211 full; 6034 Qays ibn Abaya batch372 audit:31 name dispute; 6041 Qays ibn Masud batch373 audit:17 tokens in 8211 full — all different men)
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
# this batch's name head (ابو)
# is flagged for direct-read adjudication; relatives (son/father) are
# the expected hits, a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = {(8198, 8102), (8204, 2646), (8204, 4544), (8210, 5855)}  # batch 508: direct-read (8102 Abu Abd Allah mawla Al Abi Burda batch502 audit:14 shares Al with 8198; 2646 al-Hasan ibn Umara al-Bajali mawlahum batch163 audit:95 and 4544 Abd Allah ibn Nafi al-Hashimi mawlahum batch279 audit:36 share mawlahum with 8204; 5855 Ghunaym ibn Qays al-Mazini al-Kabi batch361 audit:30 shares al-Kabi with 8210 — all different men)
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('ابن', 'ابو', 'ابي') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if 'ابو' in _pt and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')


# 7) Rank/tabaqa/full vs Taqrib norm text (entries 8325-8344; Shamela [593, 594, 595, 596])
entry_of = {8198: 8325, 8199: 8326, 8200: 8327, 8201: 8328, 8202: 8330, 8203: 8331, 8204: 8332, 8205: 8333, 8206: 8334, 8207: 8337, 8208: 8338, 8209: 8339, 8210: 8340, 8211: 8342, 8212: 8343, 8213: 8344}
LIVE_ENTRIES = {8333: 'أبو ليلى الخراساني مجهول من السادسة يقال هو عبد الله ابن ميسرة الحارثي ق حرف الميم', 8328: 'أبو الكنود الأزدي الكوفي هو عبد الله ابن عامر أو ابن عمران أو ابن عويمر وقيل ابن سعيد وقيل عمرو ابن حبشي مقبول من الثانية ق [حرف اللام]'}  # batch 508: live Shamela 594 entries 8328/8333 end «ق [حرف اللام]»/«ق حرف الميم» verbatim in full; norm dump puts the حرف headers on their own lines which the parser excludes, so check against live text
LIVE_SYMBOLS = {8328: '', 8333: ''}  # batch 508: fulls end [حرف اللام]/حرف الميم after symbol ق, so split_symbols yields no trailing symbol sequence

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
RANK_HEAD_ONLY = {}  # (coordinator, batch 508): no rank from TK head alone.
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 508): DISCOVERY — filled only if a rank is not worded in its Taqrib entry (live Shamela [593, 594, 595, 596]).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 508): none — 8203/8211 rank sahabi worded in entries 8331/8342 themselves.
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 508): none (8198 rank thiqa worded in entry 8325; companionship dispute documented in its special alert).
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
            print(f"  {r['n']} entry {e}: rank from live TK head OK (no rank wording in Taqrib entry)")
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
        print(f"  {r['n']} entry {e}: rank from live TK head OK (no rank wording in Taqrib entry)")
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


# 8) Numbering alerts: head numbers + offsets + neighbours + covered/deferred
# citations + every break-distance phrase in the span (456-2738) checked
# arithmetically. MAP from survey508.md (offsets from live heads head by
# head; live Taqrib Shamela [593, 594, 595, 596]). Part B cites in-range breaks
# 1178-1202 again after the span, so the break scan is restricted to the span.
MAP = {8198: (8325, 7586, 9507, 593, 739, 1921), 8199: (8326, 7588, 9511, 594, 738, 1923), 8200: (8327, 7589, 9517, 594, 738, 1928), 8201: (8328, 7590, 9518, 594, 738, 1928), 8202: (8330, 7592, 9523, 594, 738, 1931), 8203: (8331, 7593, 9524, 594, 738, 1931), 8204: (8332, 7594, 9525, 594, 738, 1931), 8205: (8333, 7595, 9526, 594, 738, 1931), 8206: (8334, 7596, 9527, 595, 738, 1931), 8207: (8337, 7599, 9534, 595, 738, 1935), 8208: (8338, 7600, 9536, 595, 738, 1936), 8209: (8339, 7601, 9539, 595, 738, 1938), 8210: (8340, 7602, 9540, 595, 738, 1938), 8211: (8342, 7605, 9547, 596, 737, 1942), 8212: (8343, 7606, 9548, 596, 737, 1942), 8213: (8344, 7608, 9552, 596, 736, 1944)}
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert (_tko is None or _e - _tko == _tk) and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {8329: 314, 8336: 394, 8341: 369}  # batch 508: Abu Lubaba al-Ansari <-314 (batch20) TK 7591/IW 9519, Abu Malik al-Ashari <-394 (batch25) TK 7598/IW 9531, Abu Mahdhura al-Jumahi <-369 (batch23) TK 7603/IW 9545 — numbered tarjamas in place
DEFERRED_IN_RANGE = {8335: 297}  # batch 508: one deferred by name, no numbered tarjama in place
DEFERRED_ALL = {7669: 271, 7689: 272, 7777: 273, 7779: 274, 7792: 275, 7890: 276, 7911: 277, 7915: 278, 7937: 279, 7941: 280, 7957: 281, 7986: 282, 8005: 283, 8018: 284, 8023: 285, 8028: 286, 8094: 287, 8127: 288, 8185: 289, 8199: 290, 8213: 291, 8254: 292, 8290: 293, 8296: 294, 8314: 295, 8322: 296, 8335: 297}  # cited in part D notes (8210-8213); last one is this batch's deferred
DEFERRED_CLOSED = {7502: 262, 7627: 270}  # closed earlier, cited in part D
BREAKS = {456: (6938, 6421, 6422), 457: (6940, 6422, 6423), 458: (6948, 6428, 6429), 459: (6953, 6432, 6433), 460: (6964, 6442, 6443), 461: (6967, 6444, 6445), 462: (6981, 6457, 6458), 463: (6992, 6467, 6468), 464: (7018, 6493, 6494), 465: (7019, 6493, 6494), 466: (7031, 6504, 6505), 467: (7042, 6513, 6514), 468: (7055, 6525, 6526), 469: (7093, 6562, 6563), 470: (7094, 6562, 6563), 471: (7096, 6562, 6563), 472: (7110, 6577, 6578), 473: (7122, 6589, 6590), 474: (7163, 6631, 6632), 475: (7168, 6635, 6636), 476: (7169, 6635, 6636), 477: (7170, 6636, 6637), 478: (7172, 6637, 6638), 479: (7186, 6650, 6651), 480: (7194, 6657, 6658), 481: (7195, 6657, 6658), 482: (7196, 6657, 6658), 483: (7197, 6657, 6658), 484: (7198, 6657, 6658), 485: (7224, 6684, 6685), 486: (7238, 6698, 6699), 487: (7249, 6708, 6709), 488: (7279, 6737, 6738), 489: (7280, 6737, 6738), 490: (7286, 6742, 6743), 491: (7313, 6768, 6769), 492: (7314, 6768, 6769), 493: (7315, 6768, 6769), 494: (7321, 6773, 6774), 495: (7331, 6784, 6785), 496: (7364, 6816, 6817), 497: (7365, 6816, 6817), 498: (7402, 6853, 6854), 499: (7403, 6853, 6854), 500: (7428, 6877, 6878), 501: (7454, 6902, 6903), 502: (7470, 6918, 6919), 503: (7473, 6920, 6921), 504: (7490, 6934, 6935), 505: (7495, 6938, 6939), 506: (7503, 6945, 6946), 507: (7514, 6955, 6956), 508: (7516, 6956, 6957), 509: (7525, 6964, 6965), 510: (7586, 7027, 7028), 511: (7587, 7027, 7028), 512: (7588, 7027, 7028), 513: (7589, 7027, 7028), 514: (7590, 7027, 7028), 515: (7591, 7027, 7028), 516: (7596, 7030, 7031), 517: (7624, 7058, 7059), 518: (7636, 7071, 7072), 519: (7638, 7072, 7073), 520: (7654, 7088, 7089), 521: (7675, 7108, 7109), 522: (7688, 7120, 7121), 523: (7694, 7125, 7126), 524: (7781, 7212, 7213), 525: (7789, 7219, 7220), 526: (7795, 7224, 7225), 527: (7803, 7231, 7232), 528: (7835, 7263, 7264), 529: (7846, 7272, 7273), 530: (7847, 7272, 7273), 531: (7850, 7275, 7276), 532: (7871, 7296, 7297), 533: (7874, 7298, 7299), 534: (7885, 7307, 7309), 535: (7890, 7312, 7313), 536: (7894, 7315, 7316), 537: (7907, 7327, 7329), 538: (7927, 7346, 7347), 539: (7928, 7346, 7347), 540: (7929, 7346, 7347), 541: (7931, 7347, 7348), 542: (7936, 7352, 7353), 543: (7937, 7352, 7353), 544: (7976, 7391, 7392), 545: (7980, 7394, 7395), 546: (8005, 7418, 7419), 547: (8006, 7418, 7419), 548: (8011, 7422, 7423), 549: (8013, 7423, 7424), 550: (8014, 7423, 7424), 551: (8018, 7426, 7427), 552: (8045, 7452, 7453), 553: (8060, 7466, 7467), 554: (8061, 7466, 7467), 555: (8062, 7466, 7467), 556: (8072, 7475, 7476), 557: (8075, 7477, 7478), 558: (8076, 7477, 7478), 559: (8083, 7482, 7483), 560: (8094, 7492, 7493), 561: (8104, 7501, 7502), 562: (8118, 7515, 7516), 563: (8131, 7528, 7529), 564: (8144, 7540, 7541), 565: (8146, 7542, 7543), 566: (8164, 7561, 7562), 567: (8165, 7561, 7562), 568: (8168, 7563, 7564), 569: (8170, 7564, 7565), 570: (8180, 7573, 7574), 571: (8185, 7577, 7578), 572: (8192, 7584, 7585), 573: (8199, 7590, 7591), 574: (8240, 7632, 7633), 575: (8243, 7634, 7635), 576: (8247, 7637, 7638), 577: (8252, 7641, 7642), 578: (8292, 7681, 7682), 579: (8293, 7681, 7682), 580: (8296, 7682, 7683), 581: (8325, 7711, 7712), 582: (8335, 7720, 7721), 583: (8343, 7727, 7728), 584: (8357, 7740, 7741), 585: (8363, 7745, 7746), 586: (8365, 7746, 7747), 587: (8377, 7757, 7758), 588: (8378, 7757, 7758), 589: (8386, 7764, 7765), 590: (8391, 7768, 7769), 591: (8396, 7772, 7773), 592: (8400, 7775, 7776), 593: (8406, 7782, 7783), 594: (8413, 7788, 7789), 595: (8420, 7795, 7796), 596: (8421, 7795, 7796), 597: (8422, 7795, 7796), 598: (8424, 7796, 7797), 599: (8425, 7796, 7797), 600: (8430, 7800, 7801), 601: (8443, 7812, 7813), 602: (8445, 7813, 7814), 603: (8471, 7838, 7839), 604: (8472, 7838, 7839), 605: (8476, 7841, 7842), 606: (8479, 7843, 7844), 607: (8487, 7850, 7851), 608: (8489, 7851, 7852), 609: (8493, 7854, 7855), 610: (8498, 7858, 7859), 611: (8499, 7858, 7859), 612: (8512, 7870, 7871), 613: (8520, 7877, 7878), 614: (8541, 7898, 7899), 615: (8557, 7914, 7916), 616: (8561, 7918, 7919), 617: (8565, 7921, 7922), 618: (8567, 7922, 7923), 619: (8568, 7922, 7923), 620: (8572, 7925, 7926), 621: (8573, 7925, 7926), 622: (8574, 7925, 7926), 623: (8575, 7925, 7926), 624: (8576, 7925, 7926), 625: (8577, 7925, 7926), 626: (8578, 7925, 7926), 627: (8580, 7926, 7927), 628: (8581, 7926, 7927), 629: (8587, 7931, 7932), 630: (8588, 7931, 7932), 631: (8589, 7931, 7932), 632: (8591, 7932, 7933), 633: (8592, 7932, 7933), 634: (8593, 7932, 7933), 635: (8594, 7932, 7933), 636: (8596, 7933, 7934), 637: (8598, 7934, 7935), 638: (8599, 7934, 7935), 639: (8600, 7934, 7935), 640: (8601, 7934, 7935), 641: (8602, 7934, 7935), 642: (8605, 7936, 7937), 643: (8606, 7936, 7938), 644: (8608, 7938, 7939), 645: (8609, 7938, 7939), 646: (8611, 7939, 7940), 647: (8612, 7939, 7940), 648: (8613, 7939, 7940), 649: (8614, 7939, 7940), 650: (8615, 7939, 7940), 651: (8617, 7940, 7942), 652: (8619, 7942, 7943), 653: (8620, 7942, 7943), 654: (8621, 7942, 7943), 655: (8623, 7943, 7944), 656: (8624, 7943, 7944), 657: (8625, 7943, 7944), 658: (8626, 7943, 7944), 659: (8627, 7943, 7944), 660: (8628, 7943, 7944), 661: (8629, 7943, 7944), 662: (8631, 7944, 7945), 663: (8632, 7944, 7945), 664: (8636, 7947, 7948), 665: (8637, 7947, 7948), 666: (8638, 7947, 7948), 667: (8640, 7948, 7949), 668: (8641, 7948, 7949), 669: (8642, 7948, 7949), 670: (8643, 7948, 7949), 671: (8644, 7948, 7949), 672: (8645, 7948, 7949), 673: (8646, 7948, 7949), 674: (8647, 7948, 7949), 675: (8649, 7949, 7950), 676: (8650, 7949, 7950), 677: (8652, 7950, 7951), 678: (8653, 7950, 7951), 679: (8654, 7950, 7951), 680: (8656, 7951, 7952), 681: (8657, 7951, 7952), 682: (8660, 7953, 7954), 683: (8661, 7953, 7954), 684: (8662, 7953, 7954), 685: (8665, 7955, 7956), 686: (8666, 7955, 7956), 687: (8667, 7955, 7956), 688: (8668, 7955, 7956), 689: (8673, 7960, 7961), 690: (8675, 7961, 7962), 691: (8676, 7961, 7962), 692: (8678, 7962, 7963), 693: (8679, 7962, 7963), 694: (8680, 7962, 7963), 695: (8682, 7963, 7964), 696: (8683, 7963, 7964), 697: (8684, 7963, 7964), 698: (8685, 7963, 7964), 699: (8686, 7963, 7964), 700: (8687, 7963, 7964), 701: (8691, 7966, 7967), 702: (8694, 7968, 7969), 703: (8695, 7968, 7969), 704: (8704, 7976, 7977), 705: (8710, 7981, 7982), 706: (8717, 7988, 7989), 707: (8718, 7988, 7989), 708: (8720, 7989, 7990), 709: (8724, 7992, 7993), 710: (8729, 7996, 7997), 711: (8730, 7996, 7997), 712: (8732, 7997, 7998), 713: (8733, 7997, 7998), 714: (8734, 7997, 7998), 715: (8735, 7997, 7998), 716: (8738, 7999, 8000), 717: (8742, 8002, 8003), 718: (8743, 8002, 8003), 719: (8744, 8002, 8003), 720: (8747, 8004, 8006), 721: (8748, 8004, 8006), 722: (8749, 8004, 8006), 723: (8750, 8004, 8006), 724: (8751, 8004, 8006), 725: (8752, 8004, 8006), 726: (8753, 8004, 8006), 727: (8754, 8004, 8006), 728: (8755, 8004, 8006), 729: (8756, 8004, 8006), 730: (8757, 8004, 8006), 731: (8759, 8006, 8007), 732: (8762, 8008, 8009), 733: (8763, 8008, 8009), 734: (8764, 8008, 8009), 735: (8768, 8011, 8012), 736: (8769, 8011, 8012), 737: (8773, 8014, 8015), 738: (8775, 8015, 8016), 739: (8778, 8017, 8019), 740: (8779, 8017, 8019), 741: (8781, 8019, 8020), 742: (8784, 8021, 8022), 743: (8786, 8022, 8024), 744: (8787, 8022, 8024), 745: (8789, 8024, 8025), 746: (8790, 8024, 8025), 747: (8791, 8024, 8025), 748: (8792, 8024, 8025), 749: (8793, 8024, 8025), 750: (8794, 8024, 8025), 751: (8795, 8024, 8025), 752: (8796, 8024, 8025), 753: (8798, 8025, 8026), 754: (8800, 8026, 8027), 755: (8801, 8026, 8027), 756: (8803, 8027, 8029), 757: (8805, 8029, 8030), 758: (8807, 8030, 8031), 759: (8810, 8032, 8033), 760: (8811, 8032, 8033), 761: (8815, 8035, 8036), 762: (8816, 8035, 8036), 763: (8822, 8040, 8041), 764: (8823, 8040, 8041), 765: (8827, 8043, 8044), 766: (8828, 8043, 8044), 767: (8830, 8044, 8045), 768: (8831, 8044, 8045), 769: (8832, 8044, 8045), 770: (8834, 8045, 8046), 771: (8835, 8045, 8046), 772: (8836, 8045, 8046), 773: (8839, 8047, 8048), 774: (8840, 8047, 8048), 775: (8841, 8047, 8048), 776: (8844, 8049, 8050), 777: (8845, 8049, 8050), 778: (8829, 8043, 8044), 779: (8851, 8053, 8054), 780: (8852, 8053, 8054), 781: (8854, 8054, 8055), 782: (8855, 8054, 8055), 783: (8857, 8055, 8056), 784: (8858, 8055, 8056), 785: (8859, 8055, 8056), 786: (8862, 8057, 8058), 787: (8864, 8058, 8059), 788: (8865, 8058, 8059), 789: (8867, 8059, 8060), 790: (8868, 8059, 8060), 791: (8869, 8059, 8060), 792: (8871, 8060, 8061), 793: (8874, 8062, 8063), 794: (8876, 8063, 8064), 795: (8877, 8063, 8064), 796: (8878, 8063, 8064), 797: (8879, 8063, 8064), 798: (8880, 8063, 8064), 799: (8881, 8063, 8064), 800: (8882, 8063, 8064), 801: (8883, 8063, 8064), 802: (8884, 8063, 8064), 803: (8885, 8063, 8064), 804: (8886, 8063, 8064), 805: (8889, 8065, 8066), 806: (8890, 8065, 8066), 807: (8893, 8067, 8068), 808: (8894, 8067, 8068), 809: (8895, 8067, 8068), 810: (8897, 8068, 8069), 811: (8899, 8069, 8070), 812: (8900, 8069, 8070), 813: (8902, 8070, 8071), 814: (8903, 8070, 8071), 815: (8904, 8070, 8071), 816: (8907, 8072, 8073), 817: (8911, 8075, 8076), 818: (8912, 8075, 8076), 819: (8914, 8076, 8077), 820: (8917, 8078, 8079), 821: (8918, 8078, 8079), 822: (8919, 8078, 8079), 823: (8920, 8078, 8079), 824: (8924, 8081, 8082), 825: (8926, 8082, 8083), 826: (8928, 8083, 8084), 827: (8930, 8084, 8085), 828: (8931, 8084, 8085), 829: (8932, 8084, 8085), 830: (8934, 8085, 8086), 831: (8935, 8085, 8086), 832: (8936, 8085, 8086), 833: (8937, 8085, 8086), 834: (8938, 8085, 8086), 835: (8939, 8085, 8086), 836: (8940, 8085, 8086), 837: (8941, 8085, 8086), 838: (8942, 8085, 8086), 839: (8943, 8085, 8086), 840: (8945, 8086, 8087), 841: (8946, 8086, 8087), 842: (8950, 8089, 8090), 843: (8952, 8090, 8091), 844: (8954, 8091, 8092), 845: (8955, 8091, 8092), 846: (8956, 8091, 8092), 847: (8958, 8092, 8093), 848: (8960, 8093, 8095), 849: (8961, 8093, 8095), 850: (8962, 8093, 8095), 851: (8963, 8093, 8095), 852: (8964, 8093, 8095), 853: (8966, 8095, 8096), 854: (8969, 8097, 8098), 855: (8971, 8098, 8099), 856: (8972, 8098, 8099), 857: (8973, 8098, 8099), 858: (8974, 8098, 8099), 859: (8976, 8099, 8100), 860: (8980, 8102, 8103), 861: (8981, 8102, 8103), 862: (8982, 8102, 8103), 863: (8983, 8102, 8103), 864: (8984, 8102, 8103), 865: (8985, 8102, 8103), 866: (8986, 8102, 8103), 867: (8987, 8102, 8103), 868: (8988, 8102, 8103), 869: (8989, 8102, 8103), 870: (8990, 8102, 8103), 871: (8991, 8102, 8103), 872: (8992, 8102, 8103), 873: (8993, 8102, 8103), 874: (8994, 8102, 8103), 875: (8996, 8103, 8104), 876: (8997, 8103, 8104), 877: (8998, 8103, 8104), 878: (9000, 8104, 8105), 879: (9001, 8104, 8105), 880: (9002, 8104, 8105), 881: (9003, 8104, 8105), 882: (9004, 8104, 8105), 883: (9005, 8104, 8105), 884: (9007, 8105, 8106), 885: (9008, 8105, 8106), 886: (9009, 8105, 8106), 887: (9010, 8105, 8106), 888: (9013, 8107, 8108), 889: (9014, 8107, 8108), 890: (9015, 8107, 8108), 891: (9017, 8108, 8109), 892: (9022, 8112, 8113), 893: (9023, 8112, 8113), 894: (9025, 8113, 8114), 895: (9026, 8113, 8114), 896: (9029, 8115, 8116), 897: (9030, 8115, 8116), 898: (9033, 8117, 8118), 899: (9034, 8117, 8118), 900: (9035, 8117, 8118), 901: (9038, 8119, 8120), 902: (9039, 8119, 8120), 903: (9041, 8120, 8121), 904: (9045, 8123, 8124), 905: (9047, 8124, 8125), 906: (9049, 8125, 8126), 907: (9052, 8128, 8129), 908: (9053, 8128, 8129), 909: (9057, 8131, 8132), 910: (9058, 8131, 8132), 911: (9062, 8134, 8135), 912: (9063, 8134, 8135), 913: (9065, 8135, 8136), 914: (9066, 8135, 8136), 915: (9067, 8135, 8136), 916: (9068, 8135, 8136), 917: (9069, 8135, 8136), 918: (9070, 8135, 8136), 919: (9071, 8135, 8136), 920: (9074, 8137, 8138), 921: (9079, 8141, 8142), 922: (9080, 8141, 8142), 923: (9083, 8143, 8144), 924: (9084, 8143, 8144), 925: (9085, 8143, 8144), 926: (9087, 8144, 8145), 927: (9088, 8144, 8145), 928: (9089, 8144, 8145), 929: (9092, 8146, 8147), 930: (9093, 8146, 8147), 931: (9094, 8146, 8147), 932: (9095, 8146, 8147), 933: (9096, 8146, 8147), 934: (9100, 8149, 8150), 935: (9101, 8149, 8150), 936: (9102, 8149, 8150), 937: (9103, 8149, 8150), 938: (9104, 8149, 8150), 939: (9106, 8150, 8151), 940: (9107, 8150, 8151), 941: (9109, 8151, 8152), 942: (9110, 8151, 8152), 943: (9112, 8152, 8153), 944: (9113, 8152, 8153), 945: (9115, 8153, 8154), 946: (9117, 8154, 8156), 947: (9118, 8154, 8156), 948: (9119, 8154, 8156), 949: (9121, 8156, 8157), 950: (9123, 8157, 8158), 951: (9124, 8157, 8158), 952: (9126, 8158, 8159), 953: (9129, 8160, 8161), 954: (9130, 8160, 8161), 955: (9131, 8160, 8161), 956: (9132, 8160, 8161), 957: (9136, 8163, 8164), 958: (9137, 8163, 8164), 959: (9139, 8164, 8165), 960: (9140, 8164, 8165), 961: (9141, 8164, 8165), 962: (9142, 8164, 8165), 963: (9143, 8164, 8165), 964: (9144, 8164, 8165), 965: (9145, 8164, 8165), 966: (9146, 8164, 8165), 967: (9152, 8169, 8170), 968: (9154, 8170, 8171), 969: (9155, 8170, 8171), 970: (9158, 8172, 8173), 971: (9159, 8172, 8173), 972: (9160, 8172, 8173), 973: (9161, 8172, 8173), 974: (9164, 8174, 8175), 975: (9166, 8175, 8176), 976: (9167, 8175, 8176), 977: (9168, 8175, 8176), 978: (9169, 8175, 8176), 979: (9170, 8175, 8176), 980: (9171, 8175, 8176), 981: (9172, 8175, 8176), 982: (9173, 8175, 8176), 983: (9174, 8175, 8176), 984: (9175, 8175, 8176), 985: (9176, 8175, 8176), 986: (9178, 8176, 8177), 987: (9179, 8176, 8177), 988: (9180, 8176, 8177), 989: (9181, 8176, 8177), 990: (9184, 8178, 8179), 991: (9186, 8179, 8180), 992: (9188, 8180, 8181), 993: (9189, 8180, 8181), 994: (9191, 8181, 8182), 995: (9193, 8182, 8183), 996: (9195, 8183, 8184), 997: (9196, 8183, 8184), 998: (9200, 8187, 8188), 999: (9202, 8188, 8189), 1000: (9203, 8188, 8189), 1001: (9206, 8190, 8191), 1002: (9207, 8190, 8191), 1003: (9208, 8190, 8191), 1004: (9209, 8190, 8191), 1005: (9210, 8190, 8191), 1006: (9211, 8190, 8191), 1007: (9214, 8192, 8193), 1008: (9215, 8192, 8193), 1009: (9218, 8194, 8195), 1010: (9219, 8194, 8195), 1011: (9222, 8196, 8197), 1012: (9223, 8196, 8197), 1013: (9225, 8197, 8198), 1014: (9227, 8198, 8200), 1015: (9228, 8198, 8200), 1016: (9230, 8200, 8201), 1017: (9231, 8200, 8201), 1018: (9232, 8200, 8201), 1019: (9235, 8202, 8203), 1020: (9236, 8202, 8203), 1021: (9238, 8203, 8204), 1022: (9241, 8205, 8206), 1023: (9242, 8205, 8206), 1024: (9243, 8205, 8206), 1025: (9244, 8205, 8206), 1026: (9247, 8207, 8208), 1027: (9249, 8208, 8209), 1028: (9251, 8209, 8210), 1029: (9252, 8209, 8210), 1030: (9253, 8209, 8210), 1031: (9258, 8214, 8215), 1032: (9264, 8219, 8220), 1033: (9267, 8221, 8222), 1034: (9268, 8221, 8222), 1035: (9269, 8221, 8222), 1036: (9270, 8221, 8222), 1037: (9272, 8222, 8223), 1038: (9274, 8223, 8224), 1039: (9275, 8223, 8224), 1040: (9276, 8223, 8224), 1041: (9277, 8223, 8224), 1042: (9281, 8226, 8227), 1043: (9282, 8226, 8227), 1044: (9283, 8226, 8227), 1045: (9284, 8226, 8227), 1046: (9285, 8226, 8227), 1047: (9286, 8226, 8227), 1048: (9287, 8226, 8227), 1049: (9288, 8226, 8227), 1050: (9289, 8226, 8227), 1051: (9292, 8228, 8229), 1052: (9293, 8228, 8229), 1053: (9295, 8229, 8230), 1054: (9297, 8230, 8232), 1055: (9301, 8234, 8235), 1056: (9303, 8235, 8236), 1057: (9304, 8235, 8236), 1058: (9305, 8235, 8236), 1059: (9306, 8235, 8236), 1060: (9307, 8235, 8236), 1061: (9308, 8235, 8236), 1062: (9311, 8237, 8238), 1063: (9314, 8239, 8242), 1064: (9317, 8241, 8240), 1065: (9318, 8241, 8240), 1066: (9319, 8241, 8240), 1067: (9322, 8243, 8244), 1068: (9324, 8244, 8246), 1069: (9327, 8247, 8249), 1070: (9330, 8250, 8251), 1071: (9331, 8250, 8251), 1072: (9332, 8250, 8251), 1073: (9335, 8252, 8253), 1074: (9338, 8255, 8257), 1075: (9342, 8258, 8259), 1076: (9343, 8258, 8259), 1077: (9344, 8258, 8259), 1078: (9345, 8258, 8259), 1079: (9346, 8258, 8259), 1080: (9347, 8258, 8259), 1081: (9350, 8260, 8261), 1082: (9353, 8262, 8263), 1083: (9356, 8264, 8265), 1084: (9357, 8264, 8265), 1085: (9358, 8264, 8265), 1086: (9359, 8264, 8265), 1087: (9360, 8264, 8265), 1088: (9361, 8264, 8265), 1089: (9362, 8264, 8265), 1090: (9363, 8264, 8265), 1091: (9364, 8264, 8265), 1092: (9365, 8264, 8265), 1093: (9366, 8264, 8265), 1094: (9367, 8264, 8265), 1095: (9369, 8265, 8266), 1096: (9370, 8265, 8266), 1097: (9372, 8266, 8268), 1098: (9373, 8266, 8268), 1099: (9375, 8268, 8267), 1100: (9377, 8267, 8269), 1101: (9379, 8269, 8270), 1102: (9383, 8272, 8273), 1103: (9386, 8274, 8275), 1104: (9387, 8274, 8275), 1105: (9389, 8275, 8276), 1106: (9390, 8275, 8276), 1107: (9391, 8275, 8276), 1108: (9392, 8275, 8276), 1109: (9394, 8276, 8277), 1110: (9397, 8278, 8279), 1111: (9401, 8281, 8282), 1112: (9402, 8281, 8282), 1113: (9403, 8281, 8282), 1114: (9407, 8284, 8285), 1115: (9410, 8286, 8287), 1116: (9411, 8286, 8287), 1117: (9412, 8286, 8287), 1118: (9413, 8286, 8287), 1119: (9415, 8287, 8288), 1120: (9416, 8287, 8288), 1121: (9417, 8287, 8288), 1122: (9418, 8287, 8288), 1123: (9419, 8287, 8288), 1124: (9420, 8287, 8288), 1125: (9421, 8287, 8288), 1126: (9423, 8288, 8289), 1127: (9424, 8288, 8289), 1128: (9425, 8288, 8289), 1129: (9428, 8291, 8292), 1130: (9429, 8291, 8292), 1131: (9431, 8292, 8293), 1132: (9436, 8297, 8298), 1133: (9440, 8300, 8301), 1134: (9441, 8300, 8301), 1135: (9442, 8300, 8301), 1136: (9443, 8300, 8301), 1137: (9444, 8300, 8301), 1138: (9445, 8300, 8301), 1139: (9446, 8300, 8301), 1140: (9447, 8300, 8301), 1141: (9448, 8300, 8301), 1142: (9449, 8300, 8301), 1143: (9450, 8300, 8301), 1144: (9454, 8303, 8304), 1145: (9456, 8304, 8305), 1146: (9457, 8304, 8305), 1147: (9458, 8304, 8305), 1148: (9459, 8304, 8305), 1149: (9462, 8306, 8307), 1150: (9463, 8306, 8307), 1151: (9464, 8306, 8307), 1152: (9465, 8306, 8307), 1153: (9466, 8306, 8307), 1154: (9467, 8306, 8307), 1155: (9468, 8306, 8307), 1156: (9471, 8308, 8309), 1157: (9472, 8308, 8309), 1158: (9475, 8310, 8311), 1159: (9476, 8310, 8311), 1160: (9478, 8311, 8312), 1161: (9480, 8312, 8313), 1162: (9482, 8313, 8315), 1163: (9483, 8313, 8315), 1164: (9484, 8313, 8315), 1165: (9485, 8313, 8315), 1166: (9487, 8315, 8316), 1167: (9488, 8315, 8316), 1168: (9489, 8315, 8316), 1169: (9490, 8315, 8316), 1170: (9491, 8315, 8316), 1171: (9492, 8315, 8316), 1172: (9493, 8315, 8316), 1173: (9494, 8315, 8316), 1174: (9495, 8315, 8316), 1175: (9496, 8315, 8316), 1176: (9498, 8316, 8317), 1177: (9499, 8316, 8317), 1178: (9508, 8325, 8326), 1179: (9509, 8325, 8326), 1180: (9510, 8325, 8326), 1181: (9512, 8326, 8327), 1182: (9513, 8326, 8327), 1183: (9514, 8326, 8327), 1184: (9515, 8326, 8327), 1185: (9516, 8326, 8327), 1186: (9520, 8329, 8330), 1187: (9521, 8329, 8330), 1188: (9522, 8329, 8330), 1189: (9528, 8334, 8336), 1190: (9529, 8334, 8336), 1191: (9530, 8334, 8336), 1192: (9532, 8336, 8337), 1193: (9533, 8336, 8337), 1194: (9535, 8337, 8338), 1195: (9537, 8338, 8339), 1196: (9538, 8338, 8339), 1197: (9541, 8340, 8341), 1198: (9542, 8340, 8341), 1199: (9543, 8340, 8341), 1200: (9544, 8340, 8341), 1201: (9546, 8341, 8342), 1202: (9549, 8343, 8345), 1203: (9551, 8345, 8344), 1204: (9553, 8344, 8347), 1205: (9554, 8344, 8347), 1206: (9557, 8348, 8349), 1207: (9558, 8348, 8349), 1208: (9562, 8351, 8352), 1209: (9563, 8351, 8352), 1210: (9564, 8351, 8352), 1211: (9568, 8354, 8355), 1212: (9569, 8354, 8355), 1213: (9571, 8355, 8356), 1214: (9573, 8356, 8357), 1215: (9577, 8361, 8362), 1216: (9578, 8361, 8362), 1217: (9581, 8363, 8364), 1218: (9582, 8363, 8364), 1219: (9584, 8364, 8365), 1220: (9585, 8364, 8365), 1221: (9586, 8364, 8365), 1222: (9587, 8364, 8365), 1223: (9588, 8364, 8365), 1224: (9591, 8366, 8367), 1225: (9594, 8368, 8369), 1226: (9595, 8368, 8369), 1227: (9598, 8370, 8371), 1228: (9599, 8370, 8371), 1229: (9603, 8373, 8374), 1230: (9604, 8373, 8374), 1231: (9606, 8374, 8375), 1232: (9607, 8374, 8375), 1233: (9608, 8374, 8375), 1234: (9611, 8376, 8378), 1235: (9612, 8376, 8378), 1236: (9613, 8376, 8378), 1237: (9614, 8376, 8378), 1238: (9615, 8376, 8378), 1239: (9617, 8378, 8379), 1240: (9618, 8378, 8379), 1241: (9620, 8379, 8380), 1242: (9621, 8379, 8380), 1243: (9622, 8379, 8380), 1244: (9623, 8379, 8380), 1245: (9627, 8382, 8383), 1246: (9628, 8382, 8383), 1247: (9629, 8382, 8383), 1248: (9630, 8382, 8383), 1249: (9631, 8382, 8383), 1250: (9634, 8385, 8386), 1251: (9635, 8385, 8386), 1252: (9636, 8385, 8386), 1253: (9637, 8385, 8386), 1254: (9639, 8386, 8387), 1255: (9641, 8387, 8390), 1256: (9642, 8387, 8390), 1257: (9643, 8387, 8390), 1258: (9644, 8387, 8390), 1259: (9646, 8390, 8391), 1260: (9648, 8391, 8392), 1261: (9649, 8391, 8392), 1262: (9650, 8391, 8392), 1263: (9653, 8393, 8394), 1264: (9654, 8393, 8394), 1265: (9656, 8394, 8395), 1266: (9657, 8394, 8395), 1267: (9658, 8394, 8395), 1268: (9660, 8395, 8397), 1269: (9661, 8395, 8397), 1270: (9662, 8395, 8397), 1271: (9663, 8395, 8397), 1272: (9666, 8398, 8399), 1273: (9667, 8398, 8399), 1274: (9668, 8398, 8399), 1275: (9669, 8398, 8399), 1276: (9671, 8399, 8400), 1277: (9672, 8399, 8400), 1278: (9673, 8399, 8400), 1279: (9675, 8400, 8401), 1280: (9676, 8400, 8401), 1281: (9677, 8400, 8401), 1282: (9683, 8406, 8408), 1283: (9684, 8406, 8408), 1284: (9686, 8408, 8409), 1285: (9687, 8408, 8409), 1286: (9689, 8409, 8410), 1287: (9690, 8409, 8410), 1288: (9693, 8411, 8412), 1289: (9694, 8411, 8412), 1290: (9697, 8413, 8414), 1291: (9698, 8413, 8414), 1292: (9700, 8414, 8415), 1293: (9701, 8414, 8415), 1294: (9702, 8414, 8415), 1295: (9703, 8414, 8415), 1296: (9704, 8414, 8415), 1297: (9706, 8415, 8416), 1298: (9707, 8415, 8416), 1299: (9709, 8416, 8417), 1300: (9710, 8416, 8417), 1301: (9712, 8417, 8418), 1302: (9713, 8417, 8418), 1303: (9715, 8418, 8419), 1304: (9718, 8420, 8421), 1305: (9720, 8421, 8423), 1306: (9721, 8421, 8423), 1307: (9725, 8425, 8426), 1308: (9726, 8425, 8426), 1309: (9727, 8425, 8426), 1310: (9728, 8425, 8426), 1311: (9729, 8425, 8426), 1312: (9730, 8425, 8426), 1313: (9731, 8425, 8426), 1314: (9733, 8426, 8427), 1315: (9734, 8426, 8427), 1316: (9735, 8426, 8427), 1317: (9736, 8426, 8427), 1318: (9737, 8426, 8427), 1319: (9738, 8426, 8427), 1320: (9739, 8426, 8427), 1321: (9743, 8429, 8430), 1322: (9744, 8429, 8430), 1323: (9745, 8429, 8430), 1324: (9747, 8430, 8431), 1325: (9750, 8432, 8433), 1326: (9752, 8433, 8434), 1327: (9753, 8433, 8434), 1328: (9754, 8433, 8434), 1329: (9755, 8433, 8434), 1330: (9756, 8433, 8434), 1331: (9759, 8435, 8437), 1332: (9760, 8435, 8437), 1333: (9762, 8437, 8438), 1334: (9763, 8437, 8438), 1335: (9764, 8437, 8438), 1336: (9765, 8437, 8438), 1337: (9766, 8437, 8438), 1338: (9767, 8437, 8438), 1339: (9768, 8437, 8438), 1340: (9771, 8439, 8440), 1341: (9772, 8439, 8440), 1342: (9775, 8441, 8442), 1343: (9777, 8442, 8443), 1344: (9778, 8442, 8443), 1345: (9779, 8442, 8443), 1346: (9780, 8442, 8443), 1347: (9781, 8442, 8443), 1348: (9782, 8442, 8443), 1349: (9783, 8442, 8443), 1350: (9785, 8443, 8444), 1351: (9786, 8443, 8444), 1352: (9788, 8444, 8445), 1353: (9792, 8447, 8449), 1354: (9793, 8447, 8449), 1355: (9799, 8453, 8454), 1356: (9800, 8453, 8454), 1357: (9802, 8454, 8455), 1358: (9803, 8454, 8455), 1359: (9804, 8454, 8455), 1360: (9805, 8454, 8455), 1361: (9806, 8454, 8455), 1362: (9807, 8454, 8455), 1363: (9808, 8454, 8455), 1364: (9810, 8455, 8456), 1365: (9811, 8455, 8456), 1366: (9812, 8455, 8456), 1367: (9813, 8455, 8456), 1368: (9814, 8455, 8456), 1369: (9815, 8455, 8456), 1370: (9817, 8456, 8458), 1371: (9818, 8456, 8458), 1372: (9819, 8456, 8458), 1373: (9820, 8456, 8458), 1374: (9821, 8456, 8458), 1375: (9822, 8456, 8458), 1376: (9824, 8458, 8459), 1377: (9825, 8458, 8459), 1378: (9826, 8458, 8459), 1379: (9827, 8458, 8459), 1380: (9828, 8458, 8459), 1381: (9829, 8458, 8459), 1382: (9830, 8458, 8459), 1383: (9831, 8458, 8459), 1384: (9832, 8458, 8459), 1385: (9833, 8458, 8459), 1386: (9834, 8458, 8459), 1387: (9835, 8458, 8459), 1388: (9836, 8458, 8459), 1389: (9837, 8458, 8459), 1390: (9838, 8458, 8459), 1391: (9839, 8458, 8459), 1392: (9840, 8458, 8459), 1393: (9841, 8458, 8459), 1394: (9842, 8458, 8459), 1395: (9843, 8458, 8459), 1396: (9845, 8459, 8460), 1397: (9846, 8459, 8460), 1398: (9847, 8459, 8460), 1399: (9848, 8459, 8460), 1400: (9849, 8459, 8460), 1401: (9850, 8459, 8460), 1402: (9851, 8459, 8460), 1403: (9852, 8459, 8460), 1404: (9853, 8459, 8460), 1405: (9854, 8459, 8460), 1406: (9855, 8459, 8460), 1407: (9856, 8459, 8460), 1408: (9857, 8459, 8460), 1409: (9858, 8459, 8460), 1410: (9859, 8459, 8460), 1411: (9860, 8459, 8460), 1412: (9861, 8459, 8460), 1413: (9862, 8459, 8460), 1414: (9863, 8459, 8460), 1415: (9864, 8459, 8460), 1416: (9865, 8459, 8460), 1417: (9866, 8459, 8460), 1418: (9867, 8459, 8460), 1419: (9868, 8459, 8460), 1420: (9869, 8459, 8460), 1421: (9870, 8459, 8460), 1422: (9871, 8459, 8460), 1423: (9872, 8459, 8460), 1424: (9873, 8459, 8460), 1425: (9874, 8459, 8460), 1426: (9875, 8459, 8460), 1427: (9876, 8459, 8460), 1428: (9877, 8459, 8460), 1429: (9878, 8459, 8460), 1430: (9879, 8459, 8460), 1431: (9880, 8459, 8460), 1432: (9881, 8459, 8460), 1433: (9882, 8459, 8460), 1434: (9883, 8459, 8460), 1435: (9884, 8459, 8460), 1436: (9885, 8459, 8460), 1437: (9886, 8459, 8460), 1438: (9887, 8459, 8460), 1439: (9888, 8459, 8460), 1440: (9889, 8459, 8460), 1441: (9890, 8459, 8460), 1442: (9891, 8459, 8460), 1443: (9892, 8459, 8460), 1444: (9893, 8459, 8460), 1445: (9894, 8459, 8460), 1446: (9895, 8459, 8460), 1447: (9896, 8459, 8460), 1448: (9897, 8459, 8460), 1449: (9898, 8459, 8460), 1450: (9899, 8459, 8460), 1451: (9901, 8460, 8461), 1452: (9903, 8461, 8462), 1453: (9904, 8461, 8462), 1454: (9906, 8462, 8463), 1455: (9907, 8462, 8463), 1456: (9909, 8463, 8464), 1457: (9910, 8463, 8464), 1458: (9911, 8463, 8464), 1459: (9912, 8463, 8464), 1460: (9914, 8464, 8465), 1461: (9915, 8464, 8465), 1462: (9916, 8464, 8465), 1463: (9918, 8465, 8466), 1464: (9919, 8465, 8466), 1465: (9920, 8465, 8466), 1466: (9921, 8465, 8466), 1467: (9922, 8465, 8466), 1468: (9923, 8465, 8466), 1469: (9924, 8465, 8466), 1470: (9925, 8465, 8466), 1471: (9926, 8465, 8466), 1472: (9927, 8465, 8466), 1473: (9928, 8465, 8466), 1474: (9929, 8465, 8466), 1475: (9931, 8466, 8467), 1476: (9932, 8466, 8467), 1477: (9933, 8466, 8467), 1478: (9934, 8466, 8467), 1479: (9935, 8466, 8467), 1480: (9936, 8466, 8467), 1481: (9937, 8466, 8467), 1482: (9938, 8466, 8467), 1483: (9939, 8466, 8467), 1484: (9941, 8467, 8468), 1485: (9942, 8467, 8468), 1486: (9943, 8467, 8468), 1487: (9944, 8467, 8468), 1488: (9945, 8467, 8468), 1489: (9946, 8467, 8468), 1490: (9947, 8467, 8468), 1491: (9948, 8467, 8468), 1492: (9949, 8467, 8468), 1493: (9950, 8467, 8468), 1494: (9951, 8467, 8468), 1495: (9952, 8467, 8468), 1496: (9953, 8467, 8468), 1497: (9954, 8467, 8468), 1498: (9955, 8467, 8468), 1499: (9956, 8467, 8468), 1500: (9957, 8467, 8468), 1501: (9958, 8467, 8468), 1502: (9959, 8467, 8468), 1503: (9960, 8467, 8468), 1504: (9961, 8467, 8468), 1505: (9962, 8467, 8468), 1506: (9963, 8467, 8468), 1507: (9964, 8467, 8468), 1508: (9965, 8467, 8468), 1509: (9966, 8467, 8468), 1510: (9967, 8467, 8468), 1511: (9968, 8467, 8468), 1512: (9969, 8467, 8468), 1513: (9970, 8467, 8468), 1514: (9971, 8467, 8468), 1515: (9973, 8468, 8469), 1516: (9974, 8468, 8469), 1517: (9975, 8468, 8469), 1518: (9976, 8468, 8469), 1519: (9977, 8468, 8469), 1520: (9978, 8468, 8469), 1521: (9979, 8468, 8469), 1522: (9980, 8468, 8469), 1523: (9981, 8468, 8469), 1524: (9982, 8468, 8469), 1525: (9983, 8468, 8469), 1526: (9984, 8468, 8469), 1527: (9985, 8468, 8469), 1528: (9986, 8468, 8469), 1529: (9987, 8468, 8469), 1530: (9988, 8468, 8469), 1531: (9989, 8468, 8469), 1532: (9991, 8469, 8470), 1533: (9992, 8469, 8470), 1534: (9993, 8469, 8470), 1535: (9994, 8469, 8470), 1536: (9995, 8469, 8470), 1537: (9996, 8469, 8470), 1538: (9997, 8469, 8470), 1539: (9998, 8469, 8470), 1540: (9999, 8469, 8470), 1541: (10000, 8469, 8470), 1542: (10001, 8469, 8470), 1543: (10002, 8469, 8470), 1544: (10003, 8469, 8470), 1545: (10004, 8469, 8470), 1546: (10005, 8469, 8470), 1547: (10006, 8469, 8470), 1548: (10007, 8469, 8470), 1549: (10008, 8469, 8470), 1550: (10009, 8469, 8470), 1551: (10010, 8469, 8470), 1552: (10011, 8469, 8470), 1553: (10012, 8469, 8470), 1554: (10013, 8469, 8470), 1555: (10014, 8469, 8470), 1556: (10015, 8469, 8470), 1557: (10016, 8469, 8470), 1558: (10017, 8469, 8470), 1559: (10018, 8469, 8470), 1560: (10019, 8469, 8470), 1561: (10020, 8469, 8470), 1562: (10021, 8469, 8470), 1563: (10022, 8469, 8470), 1564: (10023, 8469, 8470), 1565: (10024, 8469, 8470), 1566: (10026, 8470, 8471), 1567: (10027, 8470, 8471), 1568: (10028, 8470, 8471), 1569: (10029, 8470, 8471), 1570: (10030, 8470, 8471), 1571: (10031, 8470, 8471), 1572: (10032, 8470, 8471), 1573: (10033, 8470, 8471), 1574: (10034, 8470, 8471), 1575: (10035, 8470, 8471), 1576: (10036, 8470, 8471), 1577: (10038, 8471, 8472), 1578: (10039, 8471, 8472), 1579: (10040, 8471, 8472), 1580: (10041, 8471, 8472), 1581: (10042, 8471, 8472), 1582: (10043, 8471, 8472), 1583: (10044, 8471, 8472), 1584: (10045, 8471, 8472), 1585: (10046, 8471, 8472), 1586: (10047, 8471, 8472), 1587: (10048, 8471, 8472), 1588: (10049, 8471, 8472), 1589: (10050, 8471, 8472), 1590: (10051, 8471, 8472), 1591: (10052, 8471, 8472), 1592: (10053, 8471, 8472), 1593: (10054, 8471, 8472), 1594: (10055, 8471, 8472), 1595: (10057, 8472, 8473), 1596: (10059, 8473, 8474), 1597: (10060, 8473, 8474), 1598: (10061, 8473, 8474), 1599: (10062, 8473, 8474), 1600: (10063, 8473, 8474), 1601: (10064, 8473, 8474), 1602: (10065, 8473, 8474), 1603: (10066, 8473, 8474), 1604: (10067, 8473, 8474), 1605: (10068, 8473, 8474), 1606: (10070, 8474, 8475), 1607: (10071, 8474, 8475), 1608: (10072, 8474, 8475), 1609: (10073, 8474, 8475), 1610: (10074, 8474, 8475), 1611: (10075, 8474, 8475), 1612: (10076, 8474, 8475), 1613: (10077, 8474, 8475), 1614: (10078, 8474, 8475), 1615: (10079, 8474, 8475), 1616: (10081, 8475, 8476), 1617: (10082, 8475, 8476), 1618: (10083, 8475, 8476), 1619: (10084, 8475, 8476), 1620: (10086, 8476, 8477), 1621: (10088, 8477, 8478), 1622: (10089, 8477, 8478), 1623: (10090, 8478, 8479), 1624: (10091, 8478, 8479), 1625: (10092, 8478, 8479), 1626: (10093, 8478, 8479), 1627: (10094, 8478, 8479), 1628: (10096, 8479, 8480), 1629: (10097, 8479, 8480), 1630: (10098, 8479, 8480), 1631: (10099, 8479, 8480), 1632: (10100, 8479, 8480), 1633: (10101, 8479, 8480), 1634: (10103, 8480, 8481), 1635: (10104, 8480, 8481), 1636: (10105, 8480, 8481), 1637: (10106, 8480, 8481), 1638: (10107, 8480, 8481), 1639: (10110, 8482, 8483), 1640: (10111, 8482, 8483), 1641: (10112, 8482, 8483), 1642: (10113, 8482, 8483), 1643: (10114, 8482, 8483), 1644: (10115, 8482, 8483), 1645: (10116, 8482, 8483), 1646: (10118, 8483, 8484), 1647: (10119, 8483, 8484), 1648: (10120, 8483, 8484), 1649: (10121, 8483, 8484), 1650: (10122, 8483, 8484), 1651: (10123, 8483, 8484), 1652: (10124, 8483, 8484), 1653: (10125, 8483, 8484), 1654: (10126, 8483, 8484), 1655: (10127, 8483, 8484), 1656: (10128, 8483, 8484), 1657: (10129, 8483, 8484), 1658: (10130, 8483, 8484), 1659: (10132, 8484, 8485), 1660: (10133, 8484, 8485), 1661: (10134, 8484, 8485), 1662: (10135, 8484, 8485), 1663: (10136, 8484, 8485), 1664: (10137, 8484, 8485), 1665: (10138, 8484, 8485), 1666: (10139, 8484, 8485), 1667: (10140, 8484, 8485), 1668: (10141, 8484, 8485), 1669: (10142, 8484, 8485), 1670: (10143, 8484, 8485), 1671: (10144, 8484, 8485), 1672: (10146, 8485, 8486), 1673: (10147, 8485, 8486), 1674: (10148, 8485, 8486), 1675: (10149, 8485, 8486), 1676: (10150, 8485, 8486), 1677: (10151, 8485, 8486), 1678: (10152, 8485, 8486), 1679: (10153, 8485, 8486), 1680: (10154, 8485, 8486), 1681: (10155, 8485, 8486), 1682: (10156, 8485, 8486), 1683: (10157, 8485, 8486), 1684: (10158, 8485, 8486), 1685: (10159, 8485, 8486), 1686: (10160, 8485, 8486), 1687: (10161, 8485, 8486), 1688: (10162, 8485, 8486), 1689: (10163, 8485, 8486), 1690: (10165, 8486, 8487), 1691: (10166, 8486, 8487), 1692: (10167, 8486, 8487), 1693: (10168, 8486, 8487), 1694: (10169, 8486, 8487), 1695: (10170, 8486, 8487), 1696: (10171, 8486, 8487), 1697: (10172, 8486, 8487), 1698: (10173, 8486, 8487), 1699: (10174, 8486, 8487), 1700: (10175, 8486, 8487), 1701: (10176, 8486, 8487), 1702: (10177, 8486, 8487), 1703: (10178, 8486, 8487), 1704: (10179, 8486, 8487), 1705: (10180, 8486, 8487), 1706: (10181, 8486, 8487), 1707: (10182, 8486, 8487), 1708: (10183, 8486, 8487), 1709: (10184, 8486, 8487), 1710: (10185, 8486, 8487), 1711: (10187, 8487, 8488), 1712: (10188, 8487, 8488), 1713: (10189, 8487, 8488), 1714: (10190, 8487, 8488), 1715: (10191, 8487, 8488), 1716: (10192, 8487, 8488), 1717: (10193, 8487, 8488), 1718: (10194, 8487, 8488), 1719: (10195, 8487, 8488), 1720: (10196, 8487, 8488), 1721: (10197, 8487, 8488), 1722: (10198, 8487, 8488), 1723: (10199, 8487, 8488), 1724: (10200, 8487, 8488), 1725: (10201, 8487, 8488), 1726: (10202, 8487, 8488), 1727: (10204, 8488, 8489), 1728: (10205, 8488, 8489), 1729: (10206, 8488, 8489), 1730: (10207, 8488, 8489), 1731: (10208, 8488, 8489), 1732: (10209, 8488, 8489), 1733: (10210, 8488, 8489), 1734: (10211, 8488, 8489), 1735: (10212, 8488, 8489), 1736: (10213, 8488, 8489), 1737: (10214, 8488, 8489), 1738: (10215, 8488, 8489), 1739: (10216, 8488, 8489), 1740: (10217, 8488, 8489), 1741: (10218, 8488, 8489), 1742: (10219, 8488, 8489), 1743: (10220, 8488, 8489), 1744: (10221, 8488, 8489), 1745: (10222, 8488, 8489), 1746: (10223, 8488, 8489), 1747: (10224, 8488, 8489), 1748: (10226, 8489, 8490), 1749: (10227, 8489, 8490), 1750: (10228, 8489, 8490), 1751: (10229, 8489, 8490), 1752: (10230, 8489, 8490), 1753: (10231, 8489, 8490), 1754: (10232, 8489, 8490), 1755: (10233, 8489, 8490), 1756: (10234, 8489, 8490), 1757: (10235, 8489, 8490), 1758: (10236, 8489, 8490), 1759: (10237, 8489, 8490), 1760: (10238, 8489, 8490), 1761: (10239, 8489, 8490), 1762: (10240, 8489, 8490), 1763: (10241, 8489, 8490), 1764: (10242, 8489, 8490), 1765: (10243, 8489, 8490), 1766: (10244, 8489, 8490), 1767: (10245, 8489, 8490), 1768: (10246, 8489, 8490), 1769: (10247, 8489, 8490), 1770: (10248, 8489, 8490), 1771: (10249, 8489, 8490), 1772: (10250, 8489, 8490), 1773: (10251, 8489, 8490), 1774: (10252, 8489, 8490), 1775: (10253, 8489, 8490), 1776: (10254, 8489, 8490), 1777: (10255, 8489, 8490), 1778: (10257, 8490, 8491), 1779: (10258, 8490, 8491), 1780: (10259, 8490, 8491), 1781: (10260, 8490, 8491), 1782: (10261, 8490, 8491), 1783: (10262, 8490, 8491), 1784: (10263, 8490, 8491), 1785: (10264, 8490, 8491), 1786: (10265, 8490, 8491), 1787: (10266, 8490, 8491), 1788: (10267, 8490, 8491), 1789: (10268, 8490, 8491), 1790: (10269, 8490, 8491), 1791: (10270, 8490, 8491), 1792: (10271, 8490, 8491), 1793: (10272, 8490, 8491), 1794: (10273, 8490, 8491), 1795: (10274, 8490, 8491), 1796: (10276, 8491, 8492), 1797: (10277, 8491, 8492), 1798: (10278, 8491, 8492), 1799: (10279, 8491, 8492), 1800: (10280, 8491, 8492), 1801: (10281, 8491, 8492), 1802: (10282, 8491, 8492), 1803: (10283, 8491, 8492), 1804: (10284, 8491, 8492), 1805: (10285, 8491, 8492), 1806: (10286, 8491, 8492), 1807: (10287, 8491, 8492), 1808: (10288, 8491, 8492), 1809: (10289, 8491, 8492), 1810: (10290, 8491, 8492), 1811: (10291, 8491, 8492), 1812: (10294, 8493, 8494), 1813: (10296, 8494, 8495), 1814: (10299, 8496, 8497), 1815: (10302, 8498, 8499), 1816: (10303, 8498, 8499), 1817: (10304, 8498, 8499), 1818: (10305, 8498, 8499), 1819: (10306, 8498, 8499), 1820: (10307, 8498, 8499), 1821: (10308, 8498, 8499), 1822: (10309, 8498, 8499), 1823: (10310, 8498, 8499), 1824: (10311, 8498, 8499), 1825: (10312, 8498, 8499), 1826: (10313, 8498, 8499), 1827: (10314, 8498, 8499), 1828: (10315, 8498, 8499), 1829: (10316, 8498, 8499), 1830: (10317, 8498, 8499), 1831: (10318, 8498, 8499), 1832: (10319, 8498, 8499), 1833: (10320, 8498, 8499), 1834: (10321, 8498, 8499), 1835: (10322, 8498, 8499), 1836: (10323, 8498, 8499), 1837: (10324, 8498, 8499), 1838: (10325, 8498, 8499), 1839: (10326, 8498, 8499), 1840: (10327, 8498, 8499), 1841: (10328, 8498, 8499), 1842: (10329, 8498, 8499), 1843: (10330, 8498, 8499), 1844: (10331, 8498, 8499), 1845: (10332, 8498, 8499), 1846: (10333, 8498, 8499), 1847: (10334, 8498, 8499), 1848: (10335, 8498, 8499), 1849: (10336, 8498, 8499), 1850: (10337, 8498, 8499), 1851: (10338, 8498, 8499), 1852: (10339, 8498, 8499), 1853: (10340, 8498, 8499), 1854: (10341, 8498, 8499), 1855: (10342, 8498, 8499), 1856: (10343, 8498, 8499), 1857: (10344, 8498, 8499), 1858: (10345, 8498, 8499), 1859: (10346, 8498, 8499), 1860: (10347, 8498, 8499), 1861: (10348, 8498, 8499), 1862: (10349, 8498, 8499), 1863: (10350, 8498, 8499), 1864: (10351, 8498, 8499), 1865: (10352, 8498, 8499), 1866: (10353, 8498, 8499), 1867: (10354, 8498, 8499), 1868: (10355, 8498, 8499), 1869: (10356, 8498, 8499), 1870: (10357, 8498, 8499), 1871: (10358, 8498, 8499), 1872: (10359, 8498, 8499), 1873: (10360, 8498, 8499), 1874: (10361, 8498, 8499), 1875: (10362, 8498, 8499), 1876: (10363, 8498, 8499), 1877: (10364, 8498, 8499), 1878: (10365, 8498, 8499), 1879: (10366, 8498, 8499), 1880: (10367, 8498, 8499), 1881: (10368, 8498, 8499), 1882: (10369, 8498, 8499), 1883: (10370, 8498, 8499), 1884: (10372, 8499, 8500), 1885: (10373, 8499, 8500), 1886: (10374, 8499, 8500), 1887: (10375, 8499, 8500), 1888: (10376, 8499, 8500), 1889: (10377, 8499, 8500), 1890: (10378, 8499, 8500), 1891: (10379, 8499, 8500), 1892: (10380, 8499, 8500), 1893: (10381, 8499, 8500), 1894: (10382, 8499, 8500), 1895: (10383, 8499, 8500), 1896: (10384, 8499, 8500), 1897: (10385, 8499, 8500), 1898: (10386, 8499, 8500), 1899: (10387, 8499, 8500), 1900: (10389, 8500, 8501), 1901: (10390, 8500, 8501), 1902: (10391, 8500, 8501), 1903: (10392, 8500, 8501), 1904: (10393, 8500, 8501), 1905: (10394, 8500, 8501), 1906: (10395, 8500, 8501), 1907: (10396, 8500, 8501), 1908: (10397, 8500, 8501), 1909: (10398, 8500, 8501), 1910: (10399, 8500, 8501), 1911: (10400, 8500, 8501), 1912: (10401, 8500, 8501), 1913: (10402, 8500, 8501), 1914: (10403, 8500, 8501), 1915: (10404, 8500, 8501), 1916: (10405, 8500, 8501), 1917: (10406, 8500, 8501), 1918: (10407, 8500, 8501), 1919: (10408, 8500, 8501), 1920: (10409, 8500, 8501), 1921: (10410, 8500, 8501), 1922: (10411, 8500, 8501), 1923: (10412, 8500, 8501), 1924: (10413, 8500, 8501), 1925: (10414, 8500, 8501), 1926: (10415, 8500, 8501), 1927: (10416, 8500, 8501), 1928: (10417, 8500, 8501), 1929: (10418, 8500, 8501), 1930: (10419, 8500, 8501), 1931: (10420, 8500, 8501), 1932: (10421, 8500, 8501), 1933: (10422, 8500, 8501), 1934: (10423, 8500, 8501), 1935: (10424, 8500, 8501), 1936: (10425, 8500, 8501), 1937: (10426, 8500, 8501), 1938: (10427, 8500, 8501), 1939: (10428, 8500, 8501), 1940: (10429, 8500, 8501), 1941: (10430, 8500, 8501), 1942: (10431, 8500, 8501), 1943: (10432, 8500, 8501), 1944: (10433, 8500, 8501), 1945: (10434, 8500, 8501), 1946: (10435, 8500, 8501), 1947: (10436, 8500, 8501), 1948: (10437, 8500, 8501), 1949: (10438, 8500, 8501), 1950: (10439, 8500, 8501), 1951: (10440, 8500, 8501), 1952: (10441, 8500, 8501), 1953: (10442, 8500, 8501), 1954: (10444, 8501, 8502), 1955: (10445, 8501, 8502), 1956: (10446, 8501, 8502), 1957: (10447, 8501, 8502), 1958: (10448, 8501, 8502), 1959: (10449, 8501, 8502), 1960: (10450, 8501, 8502), 1961: (10451, 8501, 8502), 1962: (10452, 8501, 8502), 1963: (10453, 8501, 8502), 1964: (10454, 8501, 8502), 1965: (10455, 8501, 8502), 1966: (10456, 8501, 8502), 1967: (10457, 8501, 8502), 1968: (10458, 8501, 8502), 1969: (10459, 8501, 8502), 1970: (10460, 8501, 8502), 1971: (10461, 8501, 8502), 1972: (10462, 8501, 8502), 1973: (10463, 8501, 8502), 1974: (10464, 8501, 8502), 1975: (10465, 8501, 8502), 1976: (10466, 8501, 8502), 1977: (10467, 8501, 8502), 1978: (10468, 8501, 8502), 1979: (10469, 8501, 8502), 1980: (10470, 8501, 8502), 1981: (10471, 8501, 8502), 1982: (10472, 8501, 8502), 1983: (10473, 8501, 8502), 1984: (10474, 8501, 8502), 1985: (10475, 8501, 8502), 1986: (10476, 8501, 8502), 1987: (10477, 8501, 8502), 1988: (10478, 8501, 8502), 1989: (10479, 8501, 8502), 1990: (10480, 8501, 8502), 1991: (10481, 8501, 8502), 1992: (10482, 8501, 8502), 1993: (10483, 8501, 8502), 1994: (10484, 8501, 8502), 1995: (10485, 8501, 8502), 1996: (10486, 8501, 8502), 1997: (10487, 8501, 8502), 1998: (10488, 8501, 8502), 1999: (10489, 8501, 8502), 2000: (10490, 8501, 8502), 2001: (10491, 8501, 8502), 2002: (10492, 8501, 8502), 2003: (10493, 8501, 8502), 2004: (10494, 8501, 8502), 2005: (10495, 8501, 8502), 2006: (10496, 8501, 8502), 2007: (10497, 8501, 8502), 2008: (10498, 8501, 8502), 2009: (10499, 8501, 8502), 2010: (10500, 8501, 8502), 2011: (10501, 8501, 8502), 2012: (10502, 8501, 8502), 2013: (10503, 8501, 8502), 2014: (10504, 8501, 8502), 2015: (10505, 8501, 8502), 2016: (10506, 8501, 8502), 2017: (10507, 8501, 8502), 2018: (10508, 8501, 8502), 2019: (10510, 8502, 8503), 2020: (10511, 8502, 8503), 2021: (10512, 8502, 8503), 2022: (10513, 8502, 8503), 2023: (10514, 8502, 8503), 2024: (10515, 8502, 8503), 2025: (10516, 8502, 8503), 2026: (10517, 8502, 8503), 2027: (10518, 8502, 8503), 2028: (10519, 8502, 8503), 2029: (10520, 8502, 8503), 2030: (10521, 8502, 8503), 2031: (10522, 8502, 8503), 2032: (10523, 8502, 8503), 2033: (10524, 8502, 8503), 2034: (10525, 8502, 8503), 2035: (10526, 8502, 8503), 2036: (10527, 8502, 8503), 2037: (10528, 8502, 8503), 2038: (10529, 8502, 8503), 2039: (10530, 8502, 8503), 2040: (10531, 8502, 8503), 2041: (10532, 8502, 8503), 2042: (10533, 8502, 8503), 2043: (10534, 8502, 8503), 2044: (10535, 8502, 8503), 2045: (10536, 8502, 8503), 2046: (10537, 8502, 8503), 2047: (10538, 8502, 8503), 2048: (10539, 8502, 8503), 2049: (10540, 8502, 8503), 2050: (10541, 8502, 8503), 2051: (10542, 8502, 8503), 2052: (10543, 8502, 8503), 2053: (10544, 8502, 8503), 2054: (10545, 8502, 8503), 2055: (10546, 8502, 8503), 2056: (10547, 8502, 8503), 2057: (10548, 8502, 8503), 2058: (10549, 8502, 8503), 2059: (10550, 8502, 8503), 2060: (10551, 8502, 8503), 2061: (10552, 8502, 8503), 2062: (10553, 8502, 8503), 2063: (10554, 8502, 8503), 2064: (10555, 8502, 8503), 2065: (10556, 8502, 8503), 2066: (10557, 8502, 8503), 2067: (10558, 8502, 8503), 2068: (10559, 8502, 8503), 2069: (10560, 8502, 8503), 2070: (10561, 8502, 8503), 2071: (10562, 8502, 8503), 2072: (10563, 8502, 8503), 2073: (10564, 8502, 8503), 2074: (10565, 8502, 8503), 2075: (10566, 8502, 8503), 2076: (10567, 8502, 8503), 2077: (10568, 8502, 8503), 2078: (10569, 8502, 8503), 2079: (10570, 8502, 8503), 2080: (10571, 8502, 8503), 2081: (10572, 8502, 8503), 2082: (10573, 8502, 8503), 2083: (10574, 8502, 8503), 2084: (10575, 8502, 8503), 2085: (10576, 8502, 8503), 2086: (10577, 8502, 8503), 2087: (10578, 8502, 8503), 2088: (10579, 8502, 8503), 2089: (10580, 8502, 8503), 2090: (10581, 8502, 8503), 2091: (10582, 8502, 8503), 2092: (10583, 8502, 8503), 2093: (10584, 8502, 8503), 2094: (10585, 8502, 8503), 2095: (10586, 8502, 8503), 2096: (10587, 8502, 8503), 2097: (10588, 8502, 8503), 2098: (10589, 8502, 8503), 2099: (10590, 8502, 8503), 2100: (10591, 8502, 8503), 2101: (10592, 8502, 8503), 2102: (10593, 8502, 8503), 2103: (10594, 8502, 8503), 2104: (10595, 8502, 8503), 2105: (10596, 8502, 8503), 2106: (10597, 8502, 8503), 2107: (10598, 8502, 8503), 2108: (10599, 8502, 8503), 2109: (10600, 8502, 8503), 2110: (10601, 8502, 8503), 2111: (10602, 8502, 8503), 2112: (10603, 8502, 8503), 2113: (10604, 8502, 8503), 2114: (10605, 8502, 8503), 2115: (10606, 8502, 8503), 2116: (10607, 8502, 8503), 2117: (10608, 8502, 8503), 2118: (10609, 8502, 8503), 2119: (10610, 8502, 8503), 2120: (10611, 8502, 8503), 2121: (10612, 8502, 8503), 2122: (10613, 8502, 8503), 2123: (10614, 8502, 8503), 2124: (10615, 8502, 8503), 2125: (10616, 8502, 8503), 2126: (10617, 8502, 8503), 2127: (10618, 8502, 8503), 2128: (10619, 8502, 8503), 2129: (10620, 8502, 8503), 2130: (10621, 8502, 8503), 2131: (10622, 8502, 8503), 2132: (10623, 8502, 8503), 2133: (10624, 8502, 8503), 2134: (10625, 8502, 8503), 2135: (10626, 8502, 8503), 2136: (10627, 8502, 8503), 2137: (10628, 8502, 8503), 2138: (10629, 8502, 8503), 2139: (10630, 8502, 8503), 2140: (10631, 8502, 8503), 2141: (10632, 8502, 8503), 2142: (10633, 8502, 8503), 2143: (10634, 8502, 8503), 2144: (10635, 8502, 8503), 2145: (10636, 8502, 8503), 2146: (10637, 8502, 8503), 2147: (10638, 8502, 8503), 2148: (10639, 8502, 8503), 2149: (10640, 8502, 8503), 2150: (10641, 8502, 8503), 2151: (10642, 8502, 8503), 2152: (10643, 8502, 8503), 2153: (10644, 8502, 8503), 2154: (10645, 8502, 8503), 2155: (10646, 8502, 8503), 2156: (10647, 8502, 8503), 2157: (10648, 8502, 8503), 2158: (10649, 8502, 8503), 2159: (10650, 8502, 8503), 2160: (10651, 8502, 8503), 2161: (10652, 8502, 8503), 2162: (10653, 8502, 8503), 2163: (10654, 8502, 8503), 2164: (10655, 8502, 8503), 2165: (10656, 8502, 8503), 2166: (10657, 8502, 8503), 2167: (10658, 8502, 8503), 2168: (10659, 8502, 8503), 2169: (10660, 8502, 8503), 2170: (10661, 8502, 8503), 2171: (10662, 8502, 8503), 2172: (10663, 8502, 8503), 2173: (10664, 8502, 8503), 2174: (10665, 8502, 8503), 2175: (10666, 8502, 8503), 2176: (10667, 8502, 8503), 2177: (10668, 8502, 8503), 2178: (10669, 8502, 8503), 2179: (10670, 8502, 8503), 2180: (10671, 8502, 8503), 2181: (10672, 8502, 8503), 2182: (10673, 8502, 8503), 2183: (10674, 8502, 8503), 2184: (10675, 8502, 8503), 2185: (10676, 8502, 8503), 2186: (10677, 8502, 8503), 2187: (10678, 8502, 8503), 2188: (10679, 8502, 8503), 2189: (10680, 8502, 8503), 2190: (10681, 8502, 8503), 2191: (10682, 8502, 8503), 2192: (10683, 8502, 8503), 2193: (10684, 8502, 8503), 2194: (10685, 8502, 8503), 2195: (10686, 8502, 8503), 2196: (10687, 8502, 8503), 2197: (10688, 8502, 8503), 2198: (10689, 8502, 8503), 2199: (10690, 8502, 8503), 2200: (10691, 8502, 8503), 2201: (10692, 8502, 8503), 2202: (10693, 8502, 8503), 2203: (10694, 8502, 8503), 2204: (10695, 8502, 8503), 2205: (10696, 8502, 8503), 2206: (10697, 8502, 8503), 2207: (10698, 8502, 8503), 2208: (10699, 8502, 8503), 2209: (10700, 8502, 8503), 2210: (10701, 8502, 8503), 2211: (10702, 8502, 8503), 2212: (10703, 8502, 8503), 2213: (10704, 8502, 8503), 2214: (10705, 8502, 8503), 2215: (10706, 8502, 8503), 2216: (10707, 8502, 8503), 2217: (10708, 8502, 8503), 2218: (10709, 8502, 8503), 2219: (10710, 8502, 8503), 2220: (10711, 8502, 8503), 2221: (10712, 8502, 8503), 2222: (10713, 8502, 8503), 2223: (10714, 8502, 8503), 2224: (10715, 8502, 8503), 2225: (10716, 8502, 8503), 2226: (10717, 8502, 8503), 2227: (10718, 8502, 8503), 2228: (10719, 8502, 8503), 2229: (10720, 8502, 8503), 2230: (10721, 8502, 8503), 2231: (10722, 8502, 8503), 2232: (10723, 8502, 8503), 2233: (10724, 8502, 8503), 2234: (10725, 8502, 8503), 2235: (10726, 8502, 8503), 2236: (10727, 8502, 8503), 2237: (10728, 8502, 8503), 2238: (10729, 8502, 8503), 2239: (10730, 8502, 8503), 2240: (10731, 8502, 8503), 2241: (10732, 8502, 8503), 2242: (10733, 8502, 8503), 2243: (10734, 8502, 8503), 2244: (10735, 8502, 8503), 2245: (10736, 8502, 8503), 2246: (10737, 8502, 8503), 2247: (10738, 8502, 8503), 2248: (10739, 8502, 8503), 2249: (10740, 8502, 8503), 2250: (10741, 8502, 8503), 2251: (10742, 8502, 8503), 2252: (10743, 8502, 8503), 2253: (10744, 8502, 8503), 2254: (10745, 8502, 8503), 2255: (10746, 8502, 8503), 2256: (10747, 8502, 8503), 2257: (10748, 8502, 8503), 2258: (10749, 8502, 8503), 2259: (10750, 8502, 8503), 2260: (10751, 8502, 8503), 2261: (10752, 8502, 8503), 2262: (10753, 8502, 8503), 2263: (10754, 8502, 8503), 2264: (10755, 8502, 8503), 2265: (10756, 8502, 8503), 2266: (10757, 8502, 8503), 2267: (10758, 8502, 8503), 2268: (10759, 8502, 8503), 2269: (10760, 8502, 8503), 2270: (10761, 8502, 8503), 2271: (10762, 8502, 8503), 2272: (10763, 8502, 8503), 2273: (10764, 8502, 8503), 2274: (10765, 8502, 8503), 2275: (10766, 8502, 8503), 2276: (10767, 8502, 8503), 2277: (10768, 8502, 8503), 2278: (10769, 8502, 8503), 2279: (10770, 8502, 8503), 2280: (10771, 8502, 8503), 2281: (10772, 8502, 8503), 2282: (10773, 8502, 8503), 2283: (10774, 8502, 8503), 2284: (10775, 8502, 8503), 2285: (10776, 8502, 8503), 2286: (10777, 8502, 8503), 2287: (10778, 8502, 8503), 2288: (10779, 8502, 8503), 2289: (10780, 8502, 8503), 2290: (10781, 8502, 8503), 2291: (10782, 8502, 8503), 2292: (10783, 8502, 8503), 2293: (10784, 8502, 8503), 2294: (10785, 8502, 8503), 2295: (10786, 8502, 8503), 2296: (10787, 8502, 8503), 2297: (10788, 8502, 8503), 2298: (10789, 8502, 8503), 2299: (10790, 8502, 8503), 2300: (10791, 8502, 8503), 2301: (10792, 8502, 8503), 2302: (10793, 8502, 8503), 2303: (10794, 8502, 8503), 2304: (10795, 8502, 8503), 2305: (10796, 8502, 8503), 2306: (10797, 8502, 8503), 2307: (10798, 8502, 8503), 2308: (10799, 8502, 8503), 2309: (10800, 8502, 8503), 2310: (10801, 8502, 8503), 2311: (10802, 8502, 8503), 2312: (10803, 8502, 8503), 2313: (10804, 8502, 8503), 2314: (10805, 8502, 8503), 2315: (10806, 8502, 8503), 2316: (10807, 8502, 8503), 2317: (10808, 8502, 8503), 2318: (10809, 8502, 8503), 2319: (10810, 8502, 8503), 2320: (10811, 8502, 8503), 2321: (10812, 8502, 8503), 2322: (10813, 8502, 8503), 2323: (10814, 8502, 8503), 2324: (10815, 8502, 8503), 2325: (10816, 8502, 8503), 2326: (10817, 8502, 8503), 2327: (10818, 8502, 8503), 2328: (10819, 8502, 8503), 2329: (10820, 8502, 8503), 2330: (10821, 8502, 8503), 2331: (10822, 8502, 8503), 2332: (10823, 8502, 8503), 2333: (10824, 8502, 8503), 2334: (10825, 8502, 8503), 2335: (10826, 8502, 8503), 2336: (10827, 8502, 8503), 2337: (10828, 8502, 8503), 2338: (10829, 8502, 8503), 2339: (10830, 8502, 8503), 2340: (10831, 8502, 8503), 2341: (10832, 8502, 8503), 2342: (10833, 8502, 8503), 2343: (10834, 8502, 8503), 2344: (10835, 8502, 8503), 2345: (10836, 8502, 8503), 2346: (10837, 8502, 8503), 2347: (10838, 8502, 8503), 2348: (10839, 8502, 8503), 2349: (10840, 8502, 8503), 2350: (10841, 8502, 8503), 2351: (10842, 8502, 8503), 2352: (10843, 8502, 8503), 2353: (10844, 8502, 8503), 2354: (10845, 8502, 8503), 2355: (10846, 8502, 8503), 2356: (10847, 8502, 8503), 2357: (10848, 8502, 8503), 2358: (10849, 8502, 8503), 2359: (10850, 8502, 8503), 2360: (10851, 8502, 8503), 2361: (10852, 8502, 8503), 2362: (10853, 8502, 8503), 2363: (10854, 8502, 8503), 2364: (10855, 8502, 8503), 2365: (10856, 8502, 8503), 2366: (10857, 8502, 8503), 2367: (10858, 8502, 8503), 2368: (10859, 8502, 8503), 2369: (10860, 8502, 8503), 2370: (10861, 8502, 8503), 2371: (10862, 8502, 8503), 2372: (10863, 8502, 8503), 2373: (10864, 8502, 8503), 2374: (10865, 8502, 8503), 2375: (10866, 8502, 8503), 2376: (10867, 8502, 8503), 2377: (10868, 8502, 8503), 2378: (10869, 8502, 8503), 2379: (10870, 8502, 8503), 2380: (10871, 8502, 8503), 2381: (10872, 8502, 8503), 2382: (10873, 8502, 8503), 2383: (10874, 8502, 8503), 2384: (10875, 8502, 8503), 2385: (10876, 8502, 8503), 2386: (10877, 8502, 8503), 2387: (10878, 8502, 8503), 2388: (10879, 8502, 8503), 2389: (10880, 8502, 8503), 2390: (10881, 8502, 8503), 2391: (10882, 8502, 8503), 2392: (10883, 8502, 8503), 2393: (10884, 8502, 8503), 2394: (10885, 8502, 8503), 2395: (10886, 8502, 8503), 2396: (10887, 8502, 8503), 2397: (10888, 8502, 8503), 2398: (10889, 8502, 8503), 2399: (10890, 8502, 8503), 2400: (10891, 8502, 8503), 2401: (10892, 8502, 8503), 2402: (10893, 8502, 8503), 2403: (10894, 8502, 8503), 2404: (10895, 8502, 8503), 2405: (10896, 8502, 8503), 2406: (10897, 8502, 8503), 2407: (10898, 8502, 8503), 2408: (10899, 8502, 8503), 2409: (10900, 8502, 8503), 2410: (10901, 8502, 8503), 2411: (10902, 8502, 8503), 2412: (10903, 8502, 8503), 2413: (10904, 8502, 8503), 2414: (10905, 8502, 8503), 2415: (10906, 8502, 8503), 2416: (10907, 8502, 8503), 2417: (10908, 8502, 8503), 2418: (10909, 8502, 8503), 2419: (10910, 8502, 8503), 2420: (10911, 8502, 8503), 2421: (10912, 8502, 8503), 2422: (10913, 8502, 8503), 2423: (10914, 8502, 8503), 2424: (10915, 8502, 8503), 2425: (10916, 8502, 8503), 2426: (10917, 8502, 8503), 2427: (10918, 8502, 8503), 2428: (10919, 8502, 8503), 2429: (10920, 8502, 8503), 2430: (10921, 8502, 8503), 2431: (10922, 8502, 8503), 2432: (10923, 8502, 8503), 2433: (10924, 8502, 8503), 2434: (10925, 8502, 8503), 2435: (10926, 8502, 8503), 2436: (10927, 8502, 8503), 2437: (10928, 8502, 8503), 2438: (10929, 8502, 8503), 2439: (10930, 8502, 8503), 2440: (10931, 8502, 8503), 2441: (10932, 8502, 8503), 2442: (10933, 8502, 8503), 2443: (10934, 8502, 8503), 2444: (10935, 8502, 8503), 2445: (10936, 8502, 8503), 2446: (10937, 8502, 8503), 2447: (10938, 8502, 8503), 2448: (10939, 8502, 8503), 2449: (10940, 8502, 8503), 2450: (10941, 8502, 8503), 2451: (10942, 8502, 8503), 2452: (10943, 8502, 8503), 2453: (10944, 8502, 8503), 2454: (10945, 8502, 8503), 2455: (10946, 8502, 8503), 2456: (10947, 8502, 8503), 2457: (10948, 8502, 8503), 2458: (10950, 8503, 8504), 2459: (10951, 8503, 8504), 2460: (10952, 8503, 8504), 2461: (10953, 8503, 8504), 2462: (10955, 8504, 8505), 2463: (10956, 8504, 8505), 2464: (10957, 8504, 8505), 2465: (10958, 8504, 8505), 2466: (10959, 8504, 8505), 2467: (10960, 8504, 8505), 2468: (10961, 8504, 8505), 2469: (10962, 8504, 8505), 2470: (10964, 8505, 8506), 2471: (10965, 8505, 8506), 2472: (10966, 8505, 8506), 2473: (10967, 8505, 8506), 2474: (10968, 8505, 8506), 2475: (10969, 8505, 8506), 2476: (10970, 8505, 8506), 2477: (10971, 8505, 8506), 2478: (10972, 8505, 8506), 2479: (10973, 8505, 8506), 2480: (10974, 8505, 8506), 2481: (10975, 8505, 8506), 2482: (10976, 8505, 8506), 2483: (10977, 8505, 8506), 2484: (10978, 8505, 8506), 2485: (10979, 8505, 8506), 2486: (10980, 8505, 8506), 2487: (10981, 8505, 8506), 2488: (10982, 8505, 8506), 2489: (10983, 8505, 8506), 2490: (10984, 8505, 8506), 2491: (10985, 8505, 8506), 2492: (10986, 8505, 8506), 2493: (10987, 8505, 8506), 2494: (10988, 8505, 8506), 2495: (10989, 8505, 8506), 2496: (10990, 8505, 8506), 2497: (10991, 8505, 8506), 2498: (10992, 8505, 8506), 2499: (10993, 8505, 8506), 2500: (10994, 8505, 8506), 2501: (10995, 8505, 8506), 2502: (10996, 8505, 8506), 2503: (10997, 8505, 8506), 2504: (10998, 8505, 8506), 2505: (10999, 8505, 8506), 2506: (11000, 8505, 8506), 2507: (11001, 8505, 8506), 2508: (11002, 8505, 8506), 2509: (11003, 8505, 8506), 2510: (11004, 8505, 8506), 2511: (11005, 8505, 8506), 2512: (11006, 8505, 8506), 2513: (11007, 8505, 8506), 2514: (11008, 8505, 8506), 2515: (11009, 8505, 8506), 2516: (11010, 8505, 8506), 2517: (11011, 8505, 8506), 2518: (11012, 8505, 8506), 2519: (11013, 8505, 8506), 2520: (11014, 8505, 8506), 2521: (11015, 8505, 8506), 2522: (11016, 8505, 8506), 2523: (11017, 8505, 8506), 2524: (11018, 8505, 8506), 2525: (11019, 8505, 8506), 2526: (11020, 8505, 8506), 2527: (11021, 8505, 8506), 2528: (11022, 8505, 8506), 2529: (11023, 8505, 8506), 2530: (11024, 8505, 8506), 2531: (11025, 8505, 8506), 2532: (11026, 8505, 8506), 2533: (11027, 8505, 8506), 2534: (11028, 8505, 8506), 2535: (11029, 8505, 8506), 2536: (11030, 8505, 8506), 2537: (11031, 8505, 8506), 2538: (11032, 8505, 8506), 2539: (11033, 8505, 8506), 2540: (11034, 8505, 8506), 2541: (11035, 8505, 8506), 2542: (11036, 8505, 8506), 2543: (11037, 8505, 8506), 2544: (11038, 8505, 8506), 2545: (11039, 8505, 8506), 2546: (11040, 8505, 8506), 2547: (11041, 8505, 8506), 2548: (11042, 8505, 8506), 2549: (11043, 8505, 8506), 2550: (11044, 8505, 8506), 2551: (11045, 8505, 8506), 2552: (11046, 8505, 8506), 2553: (11047, 8505, 8506), 2554: (11048, 8505, 8506), 2555: (11049, 8505, 8506), 2556: (11050, 8505, 8506), 2557: (11051, 8505, 8506), 2558: (11052, 8505, 8506), 2559: (11053, 8505, 8506), 2560: (11054, 8505, 8506), 2561: (11055, 8505, 8506), 2562: (11056, 8505, 8506), 2563: (11057, 8505, 8506), 2564: (11058, 8505, 8506), 2565: (11059, 8505, 8506), 2566: (11060, 8505, 8506), 2567: (11061, 8505, 8506), 2568: (11062, 8505, 8506), 2569: (11063, 8505, 8506), 2570: (11064, 8505, 8506), 2571: (11065, 8505, 8506), 2572: (11066, 8505, 8506), 2573: (11067, 8505, 8506), 2574: (11068, 8505, 8506), 2575: (11069, 8505, 8506), 2576: (11070, 8505, 8506), 2577: (11071, 8505, 8506), 2578: (11072, 8505, 8506), 2579: (11073, 8505, 8506), 2580: (11074, 8505, 8506), 2581: (11075, 8505, 8506), 2582: (11076, 8505, 8506), 2583: (11077, 8505, 8506), 2584: (11078, 8505, 8506), 2585: (11079, 8505, 8506), 2586: (11080, 8505, 8506), 2587: (11081, 8505, 8506), 2588: (11082, 8505, 8506), 2589: (11083, 8505, 8506), 2590: (11084, 8505, 8506), 2591: (11085, 8505, 8506), 2592: (11086, 8505, 8506), 2593: (11087, 8505, 8506), 2594: (11088, 8505, 8506), 2595: (11089, 8505, 8506), 2596: (11090, 8505, 8506), 2597: (11091, 8505, 8506), 2598: (11092, 8505, 8506), 2599: (11093, 8505, 8506), 2600: (11094, 8505, 8506), 2601: (11095, 8505, 8506), 2602: (11096, 8505, 8506), 2603: (11097, 8505, 8506), 2604: (11098, 8505, 8506), 2605: (11099, 8505, 8506), 2606: (11100, 8505, 8506), 2607: (11101, 8505, 8506), 2608: (11102, 8505, 8506), 2609: (11103, 8505, 8506), 2610: (11104, 8505, 8506), 2611: (11105, 8505, 8506), 2612: (11106, 8505, 8506), 2613: (11107, 8505, 8506), 2614: (11108, 8505, 8506), 2615: (11109, 8505, 8506), 2616: (11110, 8505, 8506), 2617: (11111, 8505, 8506), 2618: (11112, 8505, 8506), 2619: (11113, 8505, 8506), 2620: (11114, 8505, 8506), 2621: (11115, 8505, 8506), 2622: (11116, 8505, 8506), 2623: (11117, 8505, 8506), 2624: (11118, 8505, 8506), 2625: (11119, 8505, 8506), 2626: (11120, 8517, 8518), 2627: (11121, 8517, 8518), 2628: (11122, 8517, 8518), 2629: (11125, 8519, 8520), 2630: (11126, 8519, 8520), 2631: (11127, 8519, 8520), 2632: (11128, 8519, 8520), 2633: (11129, 8519, 8520), 2634: (11130, 8519, 8520), 2635: (11132, 8520, 8521), 2636: (11133, 8520, 8521), 2637: (11134, 8520, 8521), 2638: (11135, 8520, 8521), 2639: (11136, 8520, 8521), 2640: (11137, 8520, 8521), 2641: (11138, 8520, 8521), 2642: (11139, 8520, 8521), 2643: (11140, 8520, 8521), 2644: (11141, 8520, 8521), 2645: (11142, 8520, 8521), 2646: (11143, 8520, 8521), 2647: (11144, 8520, 8521), 2648: (11145, 8520, 8521), 2649: (11146, 8520, 8521), 2650: (11147, 8520, 8521), 2651: (11148, 8520, 8521), 2652: (11149, 8520, 8521), 2653: (11150, 8520, 8521), 2654: (11151, 8520, 8521), 2655: (11152, 8520, 8521), 2656: (11153, 8520, 8521), 2657: (11154, 8520, 8521), 2658: (11155, 8520, 8521), 2659: (11156, 8520, 8521), 2660: (11157, 8520, 8521), 2661: (11158, 8520, 8521), 2662: (11159, 8520, 8521), 2663: (11160, 8520, 8521), 2664: (11161, 8520, 8521), 2665: (11162, 8520, 8521), 2666: (11163, 8520, 8521), 2667: (11164, 8520, 8521), 2668: (11165, 8520, 8521), 2669: (11166, 8520, 8521), 2670: (11167, 8520, 8521), 2671: (11168, 8520, 8521), 2672: (11169, 8521, 8522), 2673: (11170, 8521, 8522), 2674: (11171, 8521, 8522), 2675: (11172, 8521, 8522), 2676: (11173, 8521, 8522), 2677: (11174, 8521, 8522), 2678: (11175, 8521, 8522), 2679: (11176, 8521, 8522), 2680: (11177, 8521, 8522), 2681: (11178, 8521, 8522), 2682: (11179, 8521, 8522), 2683: (11180, 8522, 8523), 2684: (11181, 8522, 8523), 2685: (11182, 8524, 8525), 2686: (11183, 8524, 8525), 2687: (11184, 8524, 8525), 2688: (11185, 8524, 8525), 2689: (11186, 8524, 8525), 2690: (11203, 8542, 8543), 2691: (11216, 8553, 8554), 2692: (11233, 8569, 8570), 2693: (11237, 8572, 8573), 2694: (11239, 8573, 8574), 2695: (11243, 8576, 8577), 2696: (11258, 8591, 8592), 2697: (11259, 8592, 8594), 2698: (11264, 8596, 8598), 2699: (11315, 8649, 8650), 2700: (11316, 8649, 8650), 2701: (11317, 8649, 8650), 2702: (11318, 8649, 8650), 2703: (11326, 8656, 8658), 2704: (11330, 8660, 8662), 2705: (11348, 8678, 8679), 2706: (11351, 8679, 8680), 2707: (11364, 8692, 8693), 2708: (11366, 8693, 8694), 2709: (11383, 8709, 8710), 2710: (11387, 8712, 8713), 2711: (11389, 8713, 8714), 2712: (11401, 8724, 8725), 2713: (11404, 8726, 8728), 2714: (11407, 8729, 8730), 2715: (11415, 8736, 8737), 2716: (11425, 8747, 8748), 2717: (11433, 8753, 8755), 2718: (11434, 8753, 8755), 2719: (11436, 8755, 8756), 2720: (11455, 8778, 8779), 2721: (11458, 8780, 8781), 2722: (11461, 8782, 8783), 2723: (11467, 8746, 8765), 2724: (11468, 8746, 8765), 2725: (11470, 8765, 8766), 2726: (11478, 8783, 8784), 2727: (11481, 8785, 8786), 2728: (11483, 8786, 8816), 2729: (11484, 8786, 8816), 2730: (11485, 8786, 8816), 2731: (11486, 8786, 8816), 2732: (11487, 8786, 8816), 2733: (11488, 8786, 8816), 2734: (11489, 8786, 8816), 2735: (11490, 8786, 8816), 2736: (11491, 8786, 8816), 2737: (11496, 8818, 8819), 2738: (11497, 8818, 8819)}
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
    m2 = re.search(r'الترجمة تساوي المدخل ناقص (\d+) وإسلام ويب تساوي الترجمة زائد (\d+)', note)
    if not m2:
        errors.append((n, 'offset phrase missing'))
    else:
        tkoff, iwoff = int(m2.group(1)), int(m2.group(2))
        if entry - tkoff != tk or tk + iwoff != iw or (tkoff, iwoff) != (tkoff_exp, iwoff_exp):
            errors.append((n, 'offset arithmetic', tkoff, iwoff, 'expected', tkoff_exp, iwoff_exp))
    mn = re.search(r'المدخل قبله (\d+)', note)
    mp = re.search(r'المدخل بعده (\d+)', note)
    # (coordinator, batch 493): a neighbour may cite the next NUMBERED entry
    # when the immediately adjacent entry is deferred by name and the note
    # says so (490: 7924 entry 8017 cites next 8019, deferred 8018 between).
    def _neighbour_ok(got, want, step):
        if got == want:
            return True
        skipped = want
        return (got == want + step and skipped in DEFERRED_IN_RANGE
                and str(skipped) in note)
    if not mn or not _neighbour_ok(int(mn.group(1)), entry - 1, -1):
        errors.append((n, 'prev entry', mn.group(1) if mn else None, entry - 1))
    if not mp or not _neighbour_ok(int(mp.group(1)), entry + 1, 1):
        errors.append((n, 'next entry', mp.group(1) if mp else None, entry + 1))
    for ce, cn in COVERED.items():
        if str(ce) not in note or not any(x in note for x in (f'مغطى بالراوي {cn}', f'مغطاة بالراوي {cn}', f'مغطاة مكتوبة بالراوي {cn}', f'مغطى مكتوب بالراوي {cn}')):
            errors.append((n, 'covered citation', ce, cn))
    for de, dn in DEFERRED_IN_RANGE.items():
        # (batch 508: deferred 8335 cited in every note via HISTORY_508 paragraph)
        # part D additionally lists it among all remaining deferrals.
        if str(de) not in note or 'بلا ترجمة مستقلة مرقمة' not in note or not re.search(rf'المؤجل {dn}\b', note):
            errors.append((n, 'deferred-in-range citation', de, dn))
    # Part D cites every remaining deferral + the two closures individually.
    if n >= 8210:
        for de, dn in list(DEFERRED_ALL.items()) + list(DEFERRED_CLOSED.items()):
            if str(de) not in note or not re.search(rf'المؤجل {dn}\b', note):
                errors.append((n, 'deferred citation (part D)', de, dn))
    if not DEFERRED_IN_RANGE:
        if not any(x in note for x in ('ولا مؤجل بالاسم في مدى الدفعة', 'ولا مؤجلة في الدفعة', 'ولا مؤجلة في المدى', 'ولا مؤجلة في مدى الدفعة', 'وصفر مؤجلة', 'ولا مؤجلة فالمداخل', 'ولا مؤجلة فيها')):
            errors.append((n, 'no-deferral clause missing'))
    if '293' not in note or '294' not in note or not re.search(r'(?:التالي|المؤجل التالي) 298', note):
        errors.append((n, 'active/next deferral count (293/297 before, 294/298 after)'))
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
        # (coordinator, batch 508): assemble508.py's canonical dist_phrase
        # writes «يقع قبل هذا المدخل مباشرة» (dist 0) at span ends/inside —
        # expect 0 there, not a negative distance (505 precedent).
        expect = 0 if ba < entry < bb else (entry - bb if direction == 'قبل' else ba - entry)
        if dist != expect:
            errors.append((n, 'break distance', bn, direction, dist, expect))
        pm = re.search(r'بين المدخلين (\d+) و(\d+)', tail)
        if not pm or (int(pm.group(1)), int(pm.group(2))) != (ba, bb):
            errors.append((n, 'break position', bn, pm.groups() if pm else None, (ba, bb)))
    if seen_breaks != list(range(456, 2739)):
        errors.append((n, 'break span not 456-2738 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(2283 x 16 = 36528 expected)')
assert nphrases == 36528, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]


# 9) Triangulation: composition 8325-8344 = 16 new (8198-8213) + 3 covered
# (8329 Abu Lubaba al-Ansari <-314 TK 7591/IW 9519, 8336 Abu Malik al-Ashari <-394
# TK 7598/IW 9531, 8341 Abu Mahdhura al-Jumahi <-369 TK 7603/IW 9545) + 1 deferred
# (8335 no. 297, no numbered tarjama in place; survey508); no new breaks in 508 (456-2738 recorded earlier).
_bodies_live = json.load(open(f'{root}/tmp/508/live508/bodies508.json', encoding='utf-8'))
_bodies_ext = {}
_bodies = dict(_bodies_ext); _bodies.update(_bodies_live)
_sh = {}
for _p in [593, 594, 595, 596]:
    _sh[_p] = open(f'{root}/tmp/508/live508/sh_{ _p }.txt'.replace(' ',''), encoding='utf-8').read().translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))
def _head_tk(iw):
    m = re.search(r'^(?:\[ ص: \d+ \]\s*)?(?:باب \S+\s*)?:?\s*(\d+) -', _bodies[str(iw)])  # batch 508: live heads TK 7586-7608 (covered 7591/7598/7603); IW 9519/9527 page+chapter markers, IW 9545 page marker
    return int(m.group(1)) if m else None
COVERED_ROWS = [(8329, 314, 'data/batch20.json', 'data/audit_batch20.md', 77, 'التقريب: «أبو لبابة', 7591, 9519, 594), (8336, 394, 'data/batch25.json', 'data/audit_batch25.md', 11, 'تقريب التهذيب (ترجمة 8336)', 7598, 9531, 595), (8341, 369, 'data/batch23.json', 'data/audit_batch23.md', 112, '369 ـ أبو محذورة الجمحي', 7603, 9545, 596)]  # batch 508: covered in range
COVERED_NAMES = {}
for _entry, _cn, _mf, _af, _al, _marker, _tk, _iw, _shp in COVERED_ROWS:
    _main = {r['n']: r for r in json.load(open(f'{root}/{_mf}', encoding='utf-8'))}
    assert _cn in _main, ('covered main record missing', _entry, _cn)
    _audit_lines = open(f'{root}/{_af}', encoding='utf-8').read().splitlines()
    assert _marker in _audit_lines[_al-1], ('covered audit line', _entry, _af, _al, _audit_lines[_al-1][:120])
    assert _head_tk(_iw) == _tk, ('covered live head', _entry, _iw, _head_tk(_iw), _tk)
    assert str(_entry) in _sh[_shp], ('covered entry in live Taqrib', _entry, _shp)
    print(f'covered {_entry} <- {_cn} OK ({_mf} + {_af}:{_al} + live head TK {_tk}/IW {_iw} + Shamela {_shp})')
DEFERRED_ROWS = [(8335, 297, 'Abu Majada shaykh li-Ayyub', 7596, 9527, 7598, 9531, 595, '8335- أبو ماجدة')]  # batch 508: deferred in range; TK 7597 Abu Majada al-Sahmi (IW 9528) is a numbered tarjama with NO Taqrib entry (break 1189) between the neighbours
for _entry, _dn, _name, _tkb, _iwb, _tka, _iwa, _shp, _snip in DEFERRED_ROWS:
    assert _head_tk(_iwb) == _tkb and _head_tk(_iwa) == _tka, ('deferred neighbour heads', _entry)
    assert _tka == _tkb + 2 and _head_tk(9528) == 7597, ('deferred: only TK 7597 no-entry tarjama between neighbours', _entry)
    for _mid in range(_iwb + 1, _iwa):
        assert str(_mid) in _bodies and (_head_tk(_mid) is None or _mid == 9528), ('deferred: numbered body between neighbours', _entry, _mid)
    assert _snip in _sh[_shp], ('deferred live Taqrib snippet', _entry)
    print(f'deferred {_entry} (no. {_dn}) OK: no numbered body between IW {_iwb}/TK {_tkb} and IW {_iwa}/TK {_tka}; live Taqrib Shamela {_shp}')
# Identity disputes with independent numbered tarjamas (8198 Abu Kathir
# mawla Al Jahsh vs al-Jallah Abu Kathir 2417 and Abu Kathir mawla Umm
# Salama TK 7587 no entry, 8200 Abu Kinana qila Muawiya ibn Qurra 720
# not established, 8201 Abu al-Kunud name dispute vs Abd Allah ibn Amir
# 780, 8205 Abu Layla al-Khurasani qila Abd Allah ibn Maysara 4538,
# 8206 Abu Majid vs deferred 8335 and Abu Majada al-Sahmi TK 7597 no
# entry, 8211 Abu Muhammad al-Ansari Ubada ibn al-Samit not his shaykh,
# 8212 Abu Muhammad al-Hadrami qila Aflah, 8213 Abu Muhammad al-Hudhali
# qila Abu al-Murawwa) are new, not covered (survey508). Priors read
# directly in their main batch files below.
_main2417 = {r['n']: r for r in json.load(open(f'{root}/data/batch151.json', encoding='utf-8'))}
assert 2417 in _main2417 and _main2417[2417]['name'] == 'الجلاح أبو كثير المصري'
_main720 = {r['n']: r for r in json.load(open(f'{root}/data/batch45.json', encoding='utf-8'))}
assert 720 in _main720 and _main720[720]['name'] == 'معاوية بن قرة'
_main780 = {r['n']: r for r in json.load(open(f'{root}/data/batch48.json', encoding='utf-8'))}
assert 780 in _main780 and _main780[780]['name'] == 'عبد الله بن عامر'
_main4538 = {r['n']: r for r in json.load(open(f'{root}/data/batch279.json', encoding='utf-8'))}
assert 4538 in _main4538 and 'عبد الله بن ميسرة' in _main4538[4538]['name']
_main314 = {r['n']: r for r in json.load(open(f'{root}/data/batch20.json', encoding='utf-8'))}
assert 314 in _main314 and _main314[314]['name'] == 'أبو لبابة بن عبد المنذر'
_main394 = {r['n']: r for r in json.load(open(f'{root}/data/batch25.json', encoding='utf-8'))}
assert 394 in _main394 and _main394[394]['name'] == 'أبو مالك الأشعري'
_main369 = {r['n']: r for r in json.load(open(f'{root}/data/batch23.json', encoding='utf-8'))}
assert 369 in _main369 and _main369[369]['name'] == 'أبو محذورة الجمحي'
print('identity-dispute priors read directly: 2417 al-Jallah Abu Kathir (batch151), 720 Muawiya ibn Qurra (batch45), 780 Abd Allah ibn Amir (batch48), 4538 Abd Allah ibn Maysara (batch279), 314 Abu Lubaba (batch20), 394 Abu Malik al-Ashari (batch25), 369 Abu Mahdhura (batch23)')
# No new breaks in 508: breaks 456-2738 carried in the span unchanged (step 8).
print('three covered 8329 <-314, 8336 <-394, 8341 <-369 and one deferred 8335 in 508; no new breaks (456-2738 carried in span unchanged)')

# 508 caveats: 2 non-thabit relations protected in boxes, none dropped;
# identity disputes documented in special alerts (8198/8200/8201/8205/8206/8211/8212/8213);
# trims 8204 (7/4 to 6/4), 8207 (25/17 to 6/6), 8210 (8/9 to 6/6); 8211 boxes 0/0 chain himself; chain ends in boxes.
assert {(r['n'],x['name']) for r in trimmed for x in r['shuyukh']+r['talamid'] if x['status']!='thabit'} == {(8203,'عدي بن ثابت الأنصاري'),(8208,'صهيب بن سنان')}
assert sum(1 for r in trimmed for x in r['shuyukh']+r['talamid'] if x['status']!='thabit') == 2
assert len({r['full'] for r in trimmed if r['n'] in (8198,8200,8201,8205,8206,8211,8212,8213)})==8
for _n,_box in ((8204,(6,4)),(8207,(6,6)),(8210,(6,6)),(8211,(0,0))):
    _r=[r for r in trimmed if r['n']==_n][0]
    assert (len(_r['shuyukh']), len(_r['talamid'])) == _box, _n
print('caveats OK: 2 non-thabit protected in boxes, identity-dispute fulls distinct, trims 8204/8207/8210, 8211 empty boxes')


# 10) Every record vs its live body (TK head) + live Taqrib entry (full/rank
# tokens) + expected fields from survey508.md/part notes (live-read).
def norm_txt(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ـ','')
    # (coordinator, batch 493): narration symbol ٤ in a full field vs the
    # digit-translated live page (490: 7912) — map Eastern digits to ASCII.
    s = s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
    s = re.sub(r'[^\w\s]', ' ', s)
    return ' '.join(('بن' if w=='ابن' else w) for w in s.split())
EXPECTED_FIELDS = {8198: ('أبو كثير مولى آل جحش', 'ثقة', 'الثانية', 'أبو كثير', 'غير مذكورة', (2, 4), (2, 4)), 8199: ('أبو كرب الأزدي', 'مجهول', 'السابعة', 'أبو كرب', 'غير مذكورة', (1, 1), (1, 1)), 8200: ('أبو كنانة القرشي', 'مجهول', 'الثالثة', 'أبو كنانة', 'غير مذكورة', (1, 3), (1, 3)), 8201: ('أبو الكنود الأزدي الكوفي', 'مقبول', 'الثانية', 'أبو الكنود', 'غير مذكورة', (4, 4), (4, 4)), 8202: ('أبو ليلى بن عبد الله بن عبد الرحمن بن سهل الأنصاري المدني', 'ثقة', 'الرابعة', 'أبو ليلى', 'غير مذكورة', (2, 1), (2, 1)), 8203: ('أبو ليلى الأنصاري والد عبد الرحمن', 'صحابي', 'الأولى', 'أبو ليلى', 'عاش إلى خلافة علي وقيل قتل بصفين مع علي', (1, 2), (1, 2)), 8204: ('أبو ليلى الكندي مولاهم الكوفي', 'ثقة', 'الثانية', 'أبو ليلى', 'غير مذكورة', (7, 4), (6, 4)), 8205: ('أبو ليلى الخراساني', 'مجهول', 'السادسة', 'أبو ليلى', 'غير مذكورة', (1, 1), (1, 1)), 8206: ('أبو ماجد عن ابن مسعود', 'مجهول', 'الثانية', 'أبو ماجد', 'غير مذكورة', (1, 2), (1, 2)), 8207: ('أبو مالك النخعي الواسطي', 'متروك', 'السابعة', 'أبو مالك', 'غير مذكورة', (25, 17), (6, 6)), 8208: ('أبو المبارك عن عطاء', 'مجهول', 'السادسة', 'أبو المبارك', 'غير مذكورة', (3, 1), (3, 1)), 8209: ('أبو المثنى الجهني المدني', 'مقبول', 'الثالثة', 'أبو المثنى', 'غير مذكورة', (2, 2), (2, 2)), 8210: ('أبو المثنى الخزاعي الكعبي', 'ضعيف', 'السادسة', 'أبو المثنى', 'غير مذكورة', (8, 9), (6, 6)), 8211: ('أبو محمد الأنصاري', 'صحابي', 'الأولى', 'أبو محمد', 'قيل مات في خلافة عمر وقيل بعد ذلك وقيل مات بالمغرب', (0, 0), (0, 0)), 8212: ('أبو محمد الحضرمي غلام أبي أيوب', 'قيل هو أفلح وإلا فمجهول', 'الثالثة', 'أبو محمد', 'غير مذكورة', (1, 1), (1, 1)), 8213: ('أبو محمد الهذلي', 'مجهول', 'الثالثة', 'أبو محمد', 'غير مذكورة', (1, 1), (1, 1))}
for t, f in zip(trimmed, full):
    n = t['n']; entry, tk, iw, sh, _tko, _iwo = MAP[n]
    exp = EXPECTED_FIELDS[n]
    got = (t['name'], t['rank'], t['tabaqa'], t['kunya'], t['death'],
           (len(f['shuyukh']), len(f['talamid'])), (len(t['shuyukh']), len(t['talamid'])))
    assert got == exp, (n, 'fields', got, exp)
    assert _head_tk(iw) == tk, (n, 'live TK head', iw, _head_tk(iw), tk)
    _live = norm_txt(_sh[sh])
    _miss = [w for w in norm_txt(t['full']).split() if w not in _live.split()]
    assert not _miss, (n, 'full tokens not in live Taqrib page', sh, _miss[:5])
    # batch 508: 8203/8211 rank sahabi worded in live entries 8331/8342.
    assert n in RANK_TK_BODY or norm_txt(t['rank'])=='غير مذكوره' or norm_txt(t['rank']).split()[0] in _live or norm_txt(t['rank']) in _live or (norm_txt(t['rank']).split()[0]=='صحابي' and 'صحبه' in _live.split()), (n, 'rank not in live Taqrib', t['rank'])
    print(f"  {n} entry {entry} TK {tk} IW {iw} Shamela {sh}: fields + live head + live Taqrib OK")
print('all 16 records vs live bodies + live Taqrib entries OK')


# 11) Expected counts (survey508 + part notes):
# jarh (7, 0, 9) hadith (9, 1, 6) deaths (0, 2, 14) relations full (60, 53) box (38, 39) alerts 80.
JARH_LIT = [8199, 8204, 8206, 8207, 8208, 8209, 8210]
JARH_FORM = []
HADITH_TEXT = [8199, 8200, 8201, 8202, 8206, 8209, 8210, 8212, 8213]
HADITH_TOPIC = [8211]
DEATH_NUM = []
DEATH_TEXT = [8203, 8211]
for r in trimmed:
    n = r['n']
    if n in JARH_LIT:
        assert not r['jarh'].startswith('غير مذكور'), (n, 'jarh literal expected')
    elif n in JARH_FORM:
        assert r['jarh'].strip(), (n, 'jarh formulated expected non-empty')
    else:
        assert r['jarh'].startswith('غير مذكور'), (n, 'jarh unmentioned expected', r['jarh'][:60])
    if n in HADITH_TEXT:
        assert r['hadith'].strip() and not r['hadith'].startswith('لم يرد'), (n, 'hadith text expected')
    elif n in HADITH_TOPIC:
        # (coordinator, batch 493): topic hadith may be phrased «لم يرد ...
        # وإنما موضوعه» (490: 7921) — require the topic wording instead.
        assert r['hadith'].strip() and ('موضوع' in r['hadith'] or 'حديثه عن' in r['hadith'] or not r['hadith'].startswith('لم يرد')), (n, 'hadith topic expected')
    else:
        assert r['hadith'].startswith('لم يرد') or 'بلا نص' in r['hadith'] or r['hadith'].startswith('غير مذكور'), (n, 'hadith none expected', r['hadith'][:60])  # batch 508: all no-text start «لم يرد»
    if n in DEATH_NUM:
        assert re.search(r'\d', r['death']) or 'سنة' in r['death'], (n, 'numeric death expected', r['death'])
    elif n in DEATH_TEXT:
        assert r['death'] != 'غير مذكورة' and not re.search(r'^\d', r['death']), (n, 'textual death expected', r['death'])
    else:
        assert r['death'] == 'غير مذكورة', (n, 'death unmentioned expected', r['death'])
assert sum(len(r['alerts']) for r in trimmed) == 80
assert (sum(len(r['shuyukh']) for r in full), sum(len(r['talamid']) for r in full)) == (60, 53)
assert (sum(len(r['shuyukh']) for r in trimmed), sum(len(r['talamid']) for r in trimmed)) == (38, 39)
print('counts OK: jarh (7, 0, 9) hadith (9, 1, 6) deaths (0, 2, 14) relations full (60, 53) box (38, 39) alerts 80')

# 12) Summary
print(f"batch 508 verification: ALL CHECKS PASSED (16 narrators 8198-8213, entries 8325-8344)")


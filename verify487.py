#!/usr/bin/env python3
"""Independent coordinator verification for batch 487 (adapted from verify481.py).

Composition (survey487.md corrected at assembly): entries 7943-7961 (19) =
15 new (7862, 7863, 7865-7877) + 3 covered (7945 Abu Umama al-Balawi <-413,
7952 Abu Burda ibn Abi Musa <-602, 7953 Abu Burda ibn Niyar <-439) + 1
deferred by name (7957, deferral 281); 278 active, next 282; number 7864
VACANT (7945 is narrator 413 himself — batch26 main record + audit_batch26
line 49 + live head TK 7213/IW 8633; no renumbering, precedent 6215).
Offsets TK entry-732 then entry-733 from 7958; IW TK+1411 to TK+1446;
Shamela 544/545/546/547. Breaks 1454-1627 recorded here, positions in
515-516 range (1172 total 456-1627); breaks 652-689 inside the range
recorded earlier. Expected counts: jarh 6/2/7, hadith 12/1/2, deaths
2/3/10, relations full 25/34 displayed 25/34 dropped 0/0; non-thabit 1
(mukhtalaf 7876), none dropped. Steps: 1 visible scan (bracket exceptions
7868/7871 full verbatim), 2 chain-title widths, 3 hi/gauge, 4-5 dropped/
non-thabit, 6 coverage universe parts-first mains-overwrite (384 lesson;
self-exclusion sites 1-2 updated to 487, 324 lesson), 6b token-subsequence
(name AND full, 379/382; every flag direct-read, 395 lesson), 6c
distinctive-word (7864 lesson, head Abu), 7 rank/full vs Taqrib norm text,
8 numbering-alert arithmetic (5921 lesson; all 1172 break distance phrases
x 15), 9 covered/deferred/break triangulation vs main records + audit
lines + live bodies + live Taqrib, 10 every record vs its live body and
live Taqrib entry, 11 counts, 12 summary.
"""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch487.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch487_full.json', encoding='utf-8'))
EXPECTED_487 = [7862, 7863] + list(range(7865, 7878))  # batch 487: 15 new, 7864 VACANT (7945 covered <-413)  [SELF-EXCLUSION SITE 1 of 2, 324 lesson]
assert [r['n'] for r in trimmed] == EXPECTED_487
assert [r['n'] for r in full] == EXPECTED_487
assert 7864 not in [r['n'] for r in trimmed] and 7864 not in [r['n'] for r in full]

# 1) Visible-field scan (both files): brackets/colon/parens only where
# documented verbatim Taqrib full text (257/261 lessons, render-level fix).
BAD = re.compile(r'[A-Za-z]|\+|\u2014|:|\(|\)|\ufdfa|/|\ufffd|\[|\]|=|#')
BRACKET_OK = {('trimmed', 7868, 'full'), ('full', 7868, 'full'),
              ('trimmed', 7871, 'full'), ('full', 7871, 'full')}  # 7868 [قبل المائة] entry 7949 live Shamela 545; 7871 [يزيد بن عطارد] entry 7954 live Shamela 546 — verbatim Taqrib, tofu render-level.
COLON_OK = set()  # batch 487: no colon in any visible field.
PAREN_OK = set()  # batch 487: no parens in any visible field.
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
WIDTH_OK = set()  # (coordinator, batch 487): widest chain title 1124.30px at 7870, under the 1460 limit.
over = [(w, n) for w, n in widths if w >= 1460 and n not in WIDTH_OK]
assert not over, ('unexpected chain-title overflow:', over)

# 3) hi correctness + gauge
for r in trimmed:
    assert r['chain'][r['hi']] == r['name'], (r['n'], r['chain'], r['hi'])
    assert r['gauge'] == 0
print('hi + gauge OK for all 15')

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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 487): non-thabit 1 (mukhtalaf 7876 Amara ibn Ghaziyya) displayed, none dropped (0 dropped at all).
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
ALLOWED_DUPES = set()  # (coordinator, batch 487): no duplicate-name pair in 487.
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
# (coordinator, batch 487; 384 lesson): universe built parts-first,
# mains-overwrite — a stale part-file temporary record must never shadow
# the real main record of the same n. Exclude this batch itself
# (batch487.json and any batch487_part*.json). SELF-EXCLUSION SITE 2 of 2 in code
# (324 lesson): this prior list feeds exact-name, token-subsequence and
# distinctive-word checks; header/EXPECTED_487 above is the first site.
_universe = {}
_paths = sorted(glob.glob(f'{root}/data/batch[0-9]*.json'))
for _pass in ('part', 'main'):
    for path in _paths:
        m = re.search(r'batch(\d+)', path)
        if not m or int(m.group(1)) == 487:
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
SUBSEQ_ALLOW = {(7862, 2290)}  # (coordinator, batch 487): 1 flag, DIFFERENT man by direct read of prior MAIN record (395 rule): (7862,2290) Thabit al-Ansari walid Adi ibn Thabit (batch143 main record, audit_batch143 line 64) — tokens Thabit/al-Ansari inside 7862 full; 7862 is Abu Usayd ibn Thabit the Companion, entry 7943.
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


# 6c) Distinctive-word coverage check (7864<-413 lesson): a prior record
# sharing a RARE name token (df <= 5 in universe names) with a new record's
# name AND containing the batch head (Abu) is flagged for direct-read
# adjudication (395 rule); a same-man hit would stop the batch.
from collections import Counter as _Counter
_df = _Counter()
for _pn, _pt, _pf in prior_records:
    for _t in set(_pt):
        _df[_t] += 1
DISTINCTIVE_ALLOW = {(7873, 3587), (7877, 7171)}  # (coordinator, batch 487): 2 flags, DIFFERENT men by direct read of prior MAIN records (395 rule): (7873,3587) Said ibn Yahya al-Lakhmi Abu Yahya nazil Dimashq (batch220) via rare token Dimashq; (7877,7171) Maymun al-Kurdi Abu Basir, sixth tabaqa (batch443) vs 7877 Abu Basir al-Abdi al-Kufi al-A'ma, third tabaqa, entry 7961.
found_distinctive = set()
for r in trimmed:
    _rare = [t for t in norm(r['name']).split() if t not in ('ابو', 'ابي', 'ابن') and _df[t] <= 5]
    for _pn, _pt, _pf in prior_records:
        if 'ابو' in _pt and any(t in _pt for t in _rare):
            found_distinctive.add((r['n'], _pn))
assert found_distinctive <= DISTINCTIVE_ALLOW, ('NEW DISTINCTIVE-WORD COVERAGE CANDIDATE — review before writing', sorted(found_distinctive - DISTINCTIVE_ALLOW))
print('distinctive-word coverage check OK (candidates reviewed:', sorted(found_distinctive), ')')

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 7943-7961; 15 new, 3 covered, 1 deferred, 7864 vacant)
entry_of = {7862: 7943, 7863: 7944, 7865: 7946, 7866: 7947, 7867: 7948, 7868: 7949, 7869: 7950, 7870: 7951, 7871: 7954, 7872: 7955, 7873: 7956, 7874: 7958, 7875: 7959, 7876: 7960, 7877: 7961}  # batch 487 composition above; Shamela 544 (7862-7865), 545 (7866-7869), 546 (7870-7874), 547 (7875-7877).
LIVE_ENTRIES = {}  # (coordinator, batch 487): norm dump parses all 15 entries cleanly (discovery-checked); live sh_544/sh_545/sh_546/sh_547 checked again in step 10.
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
RANK_HEAD_ONLY = {}  # (coordinator, batch 487): no occurrence / every rank worded in its Taqrib entry (live sh_544/sh_545/sh_546/sh_547).
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 487): no occurrence / every rank worded in its Taqrib entry (live sh_544/sh_545/sh_546/sh_547).
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 487): no occurrence / every rank worded in its Taqrib entry (live sh_544/sh_545/sh_546/sh_547).
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 487): no occurrence / every rank worded in its Taqrib entry (live sh_544/sh_545/sh_546/sh_547).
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
print('rank/tabaqa/full match Taqrib norm text for all 15')

# 8) Numbering-alert arithmetic (5921 lesson): head TK/entry/IW/Shamela,
# offsets, neighbours, covered (7945<-413, 7952<-602, 7953<-439) + deferred
# 281 citations, vacant 7864, active/next 278/282, and all 1172 break
# distance phrases (456-1627) checked arithmetically per narrator. Part B
# cites breaks 652-689 again after the span; scan restricted to the span.
MAP = {7862: (7943, 7211, 8622, 544, 732, 1411), 7863: (7944, 7212, 8630, 544, 732, 1418),
       7865: (7946, 7214, 8634, 544, 732, 1420), 7866: (7947, 7215, 8635, 545, 732, 1420),
       7867: (7948, 7216, 8639, 545, 732, 1423), 7868: (7949, 7217, 8648, 545, 732, 1431),
       7869: (7950, 7218, 8651, 545, 732, 1433), 7870: (7951, 7219, 8655, 546, 732, 1436),
       7871: (7954, 7222, 8663, 546, 732, 1441), 7872: (7955, 7223, 8664, 546, 732, 1441),
       7873: (7956, 7224, 8669, 546, 732, 1445), 7874: (7958, 7225, 8670, 546, 733, 1445),
       7875: (7959, 7226, 8671, 547, 733, 1445), 7876: (7960, 7227, 8672, 547, 733, 1445),
       7877: (7961, 7228, 8674, 547, 733, 1446)}  # n: (entry, TK, IW, Shamela, TK-offset, IW-offset)
for _n, (_e, _tk, _iw, _sh, _tko, _iwo) in MAP.items():
    assert _e - _tko == _tk and _tk + _iwo == _iw, (_n, 'MAP offset arithmetic')
    assert entry_of[_n] == _e, (_n, 'entry_of vs MAP')
COVERED = {7945: 413, 7952: 602, 7953: 439}  # batch 487: 3 covered entries in range
DEFERRED_IN_RANGE = {7957: 281}
# BREAKS positions parsed from BREAKS_487.json (456-1627; old items
# unchanged from BREAKS_486, asserted in assemble487.py).
_brx = re.compile(r'^والكسر (\d+) صفحة إسلام ويب (\d+) .* بين المدخلين (\d+) و(\d+)')
BREAKS = {}
for _k, _v in json.load(open(f'{root}/tmp/487/BREAKS_487.json', encoding='utf-8')).items():
    _m = _brx.match(_v)
    assert _m, ('unparsable break', _k)
    BREAKS[int(_k)] = (int(_m.group(2)), int(_m.group(3)), int(_m.group(4)))
assert sorted(BREAKS) == list(range(456, 1628)), (len(BREAKS), min(BREAKS), max(BREAKS))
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
    cidx = -1
    for _phrase in ('والمداخل المغطاة في الدفعة ثلاثة', 'والمغطاة في الدفعة ثلاثة مداخل',
                    'والمغطاة في مدى الدفعة من المدخل 7943 إلى المدخل 7961 ثلاثة',
                    'والمغطاة في مدى الدفعة ثلاثة'):
        cidx = note.find(_phrase)
        if cidx >= 0:
            break
    if cidx < 0:
        errors.append((n, 'covered clause missing'))
    if 'الرقم 7864 شاغر بلا إعادة ترقيم' not in note:
        errors.append((n, 'vacant 7864 clause missing'))
    for ce, cn in COVERED.items():
        if f'مغطى بالراوي {cn}' not in note:
            errors.append((n, 'covered citation', ce, cn))
    # Deferred citations: all 15 cite 281 in range + 278 active/next 282;
    # part D (7874-7877) additionally cites remaining 271-280 and the
    # 262/270 closures (474).
    if '7957' not in note or not re.search(r'(?:مؤجلة بالاسم|المؤجل|مؤجل بالاسم رقم|مؤجل بالاسم) 281\b', note):
        errors.append((n, 'deferred 281 citation'))
    if n >= 7874:
        for _de, _dn in ((7669,271),(7689,272),(7777,273),(7779,274),(7792,275),
                         (7890,276),(7911,277),(7915,278),(7937,279),(7941,280),
                         (7502,262),(7627,270)):
            if str(_de) not in note:
                errors.append((n, 'deferred citation entry', _de, _dn))
    if not re.search(r'(?:الفعالون|الفعّالون|النشطون) 278', note) or not re.search(r'التالي 282', note):
        errors.append((n, 'active/next deferral count (278/282)'))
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
    if seen_breaks != list(range(456, 1628)):
        errors.append((n, 'break span not 456-1627 in order', len(seen_breaks)))
print('numbering-alert distance phrases checked:', nphrases, '(1172 x 15 = 17580 expected)')
assert nphrases == 17580, nphrases
print('numbering-alert errors:', errors if errors else 'NONE')
assert not errors, errors[:10]

# 9) Triangulation: 3 covered in range (7945<-413 direct read, 7952<-602,
# 7953<-439) + deferred 281 in range + remaining 271-280 and 262/270
# closures cited in part D + breaks 652-689 in range + 174 new breaks
# 1454-1627 + future deferred 8478, each by main record + audit line +
# live body head + live Taqrib text where applicable.
bodies = json.load(open(f'{root}/tmp/487/bodies_8119_10095.json', encoding='utf-8'))  # IW 8119-10095 live (surveys 474-487)
def _arab_digits(s):
    return s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
live_sh = {}
for _p in ('tmp/474/sh_524.txt', 'tmp/476/sh_525.txt',
           'tmp/481/sh_531.txt', 'tmp/481/sh_532.txt', 'tmp/484/sh_538.txt',
           'tmp/484/sh_539.txt', 'tmp/484/sh_540.txt', 'tmp/484/sh_543.txt',
           'tmp/484/sh_544.txt', 'tmp/484/sh_545.txt', 'tmp/484/sh_546.txt',
           'tmp/484/sh_547.txt', 'tmp/486/sh_613.txt', 'tmp/486/sh_614.txt',
           'tmp/486/sh_615.txt', 'tmp/486/sh_616.txt') + \
          tuple(f'tmp/487/sh_{_i}.txt' for _i in range(617, 631)):
    _t = _arab_digits(open(f'{root}/{_p}', encoding='utf-8').read())
    for _m in re.finditer(r'(\d{4})- (.+?)(?= \d{4}- |$)', _t, re.S):
        live_sh[int(_m.group(1))] = _m.group(2).strip()
assert all(e in live_sh for e in range(7943, 7962)), sorted(set(range(7943, 7962)) - set(live_sh))
assert all(e in live_sh for e in (7669, 7689, 7777, 7779, 7792, 7890, 7911, 7915, 7937, 7941, 8462, 8478, 8479)), sorted(live_sh)[:5]
def _main_record(path, n):
    dd = json.load(open(f'{root}/{path}', encoding='utf-8'))
    items = dd.values() if isinstance(dd, dict) else dd
    for rec in items:
        if isinstance(rec, dict) and rec.get('n') == n:
            return rec
    raise AssertionError((path, n, 'main record missing'))
# 3 covered entries: main record + audit line + live head + live Taqrib.
_COVERED_ROWS = [
    (7945, 413, 'data/batch26.json', 'أبو أمامة بن ثعلبة الأنصاري',
     'data/audit_batch26.md', 49, '413 أبو أمامة بن ثعلبة الأنصاري', 7213, '8633', 'أبو أمامة البلوي'),
    (7952, 602, 'data/batch37.json', 'أبو بردة بن أبي موسى الأشعري',
     'data/audit_batch37.md', 157, 'التقريب 7952', 7220, '8658', 'أبو بردة بن أبي موسى'),
    (7953, 439, 'data/batch27.json', 'أبو بردة بن نيار',
     'data/audit_batch27.md', 115, '439 — أبو بردة بن نيار', 7221, '8659', 'أبو بردة بن نيار'),
]
for _e, _cn, _path, _name, _audit, _aline, _astr, _tk, _iw, _frag in _COVERED_ROWS:
    _rec = _main_record(_path, _cn)
    assert _rec['name'] == _name, (_e, _cn, _rec['name'])
    _lines = open(f'{root}/{_audit}', encoding='utf-8').read().splitlines()
    assert _astr in _lines[_aline - 1], (_e, _audit, _aline, _lines[_aline - 1])
    assert re.search(rf'(?<!\d){_tk} -', bodies[_iw]), (_e, _iw, bodies[_iw][:160])
    assert _frag in bodies[_iw], (_e, _iw, bodies[_iw][:200])
    assert _frag.split()[0] in live_sh[_e] and _frag.split()[1] in live_sh[_e], (_e, live_sh[_e][:200])
# 7945<-413 direct-read identity: same TK tarjama, same name variants,
# same shuyukh/talamid core (413 record vs live body IW 8633).
_rec413 = _main_record('data/batch26.json', 413)
assert 'إياس بن ثعلبة الحارثي' in _rec413['full'] and 'البلوي' in _rec413['full']
assert 'إياس بن ثعلبة' in bodies['8633'] and 'حليف بني حارثة' in bodies['8633']
assert '7213' in open(f'{root}/data/audit_batch26.md', encoding='utf-8').read().splitlines()[49]  # audit_batch26 line 50: TK 7213 / IW 8633
print('  covered in range: 3 entries (7945<-413 batch26/audit26:49/TK7213, 7952<-602, 7953<-439) main record + audit line + live head + live Taqrib OK; 7864 vacant')
# Deferred 281 in range: no numbered TK between TK 7224 (IW 8669, entry
# 7956) and TK 7225 (IW 8670, entry 7958); mention inside 7956 body only.
assert re.search(r'(?<!\d)7224 -', bodies['8669']) and re.search(r'(?<!\d)7225 -', bodies['8670'])
assert 'أبو بشر صاحب أبي الزاهرية' in live_sh[7957], live_sh[7957][:200]
assert 'فلا أدري هو هذا' in bodies['8669']
print('  deferred 281:7957 remaining: consecutive live neighbour heads 7224/7225 + live Taqrib + mention in 7956 body OK')
# Remaining deferrals cited in part D (271-280) + closures 262/270:
# live Taqrib entry fragments; neighbour heads for 271-275 as in verify481.
for _e, _frag in ((7669, 'يحيى ابن يحيى'), (7689, 'يزيد ابن أمية'),
                  (7777, 'يزيد ابن معاوية ابن أبي سفيان'), (7779, 'يزيد ابن معاوية البكائي'),
                  (7792, 'يزيد ابن يزيد ابن جابر'), (7890, 'يوسف ابن ميمون'),
                  (7911, 'يونس ابن عبيد'), (7915, 'يونس ابن محمد'),
                  (7937, 'أبو إسحاق'), (7941, 'أبو الأسود')):
    assert _frag in live_sh[_e], (_e, live_sh[_e][:200])
assert re.search(r'(?<!\d)6943 -', bodies['8279']) and re.search(r'(?<!\d)6944 -', bodies['8280'])
assert re.search(r'(?<!\d)6963 -', bodies['8302']) and re.search(r'(?<!\d)6964 -', bodies['8303'])
assert re.search(r'(?<!\d)7050 -', bodies['8401']) and re.search(r'(?<!\d)7051 -', bodies['8402'])
assert re.search(r'(?<!\d)7052 -', bodies['8403'])
assert re.search(r'(?<!\d)7063 -', bodies['8416']) and re.search(r'(?<!\d)7064 -', bodies['8417'])
assert 'أبو الأسود السلمي' in bodies['8617'] and not re.search(r'(?<!\d)72\d\d -', bodies['8617'][:80])
print('  deferred 271-280 remaining (live Taqrib fragments + neighbour heads 271-275 + unnumbered 280 body) OK; 278 active, next 282')
# Breaks 652-689 inside the range (recorded earlier): unnumbered live
# bodies between the numbered heads; targets exist in the universe.
_universe_names = {n: rec['name'] for n, rec in _universe.items()}
for _bn in range(652, 690):
    _iw, _ba, _bb = BREAKS[_bn]
    assert str(_iw) in bodies, (_bn, _iw)
    assert not re.search(r'(?<!\d)72\d\d -', bodies[str(_iw)][:80]), (_bn, _iw, bodies[str(_iw)][:120])
print('  breaks 652-689 in range: unnumbered live bodies OK')
# New breaks 1454-1627: live bodies (unnumbered except eight numbered
# tarjamas with no Taqrib entry TK 7726/7727/7730/7731/7732/7733/7739/7741)
# + covered targets by main record in the universe (future target 8090
# and no-record names documented in survey487, skipped by number).
_breaks_raw = json.load(open(f'{root}/tmp/487/BREAKS_487.json', encoding='utf-8'))
_numbered_new = {}
for _bn in range(1454, 1628):
    _iw, _ba, _bb = BREAKS[_bn]
    assert str(_iw) in bodies, (_bn, _iw)
    _tm = re.search(r'تهذيب الكمال (77\d\d) بلا مدخل تقريب', _breaks_raw[str(_bn)])
    if _tm:
        _numbered_new[_bn] = int(_tm.group(1))
        assert re.search(rf'(?<!\d){_tm.group(1)} -', bodies[str(_iw)]), (_bn, _iw, bodies[str(_iw)][:160])
    else:
        assert not re.search(r'(?<!\d)77\d\d -', bodies[str(_iw)][:80]), (_bn, _iw, bodies[str(_iw)][:120])
    for _tn in re.findall(r'مغطى بالراوي (\d+)', _breaks_raw[str(_bn)]):
        _tn = int(_tn)
        if _tn <= 7877:
            assert _tn in _universe_names, (_bn, 'break target not in universe', _tn)
assert sorted(_numbered_new.values()) == [7726, 7727, 7730, 7731, 7732, 7733, 7739, 7741], _numbered_new
print('  breaks 1454-1627: live bodies + 8 numbered tarjamas + covered targets in universe OK')
# Future deferred 8478 (deferral 312 in 516): referral body IW 10090
# unnumbered between TK 7743 (IW 10087) and TK 7744 (IW 10095).
assert re.search(r'(?<!\d)7743 -', bodies['10087']) and re.search(r'(?<!\d)7744 -', bodies['10095'])
assert not re.search(r'(?<!\d)77\d\d -', bodies['10090'][:80])
assert 'ابن عبد الرحمن ابن سعيد' in live_sh[8478] and 'شيخ لزيد ابن الحباب' in live_sh[8478], live_sh[8478][:200]  # live text writes يروع for يربوع
print('  future deferred 8478: neighbour heads 7743/7744 + unnumbered referral body + live Taqrib OK')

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
# n: (name, rank, tabaqa, kunya, death, full shuyukh/talamid, box shuyukh/talamid) — survey487 + part notes

# n: (name, rank, tabaqa, kunya, death, full shuyukh/talamid, box shuyukh/talamid) — survey487 + part notes
EXPECTED_FIELDS = {7862: ('أبو أسيد بن ثابت', 'صحابي', 'الأولى', 'أبو أسيد', 'غير مذكورة', (1, 1), (1, 1)), 7863: ('أبو أفلح الهمداني', 'مقبول', 'الخامسة', 'أبو أفلح', 'غير مذكورة', (1, 3), (1, 3)), 7865: ('أبو أمامة التميمي', 'مقبول', 'الرابعة', 'أبو أمامة', 'غير مذكورة', (1, 3), (1, 3)), 7866: ('أبو أمية الشعباني', 'مقبول', 'الثانية', 'أبو أمية', 'غير مذكورة', (3, 3), (3, 3)), 7867: ('أبو أمية المخزومي', 'صحابي', 'الأولى', 'أبو أمية', 'غير مذكورة', (1, 1), (1, 1)), 7868: ('أبو أيوب المراغي', 'ثقة', 'الثالثة', 'أبو أيوب', 'مات بعد الثمانين قبل المائة', (5, 5), (5, 5)), 7869: ('أبو أيوب الشامي عن الزهري', 'مجهول', 'السابعة', 'أبو أيوب', 'غير مذكورة', (1, 1), (1, 1)), 7870: ('أبو البداح بن عاصم بن عدي البلوي', 'ثقة', 'الثالثة', 'أبو البداح', 'مات سنة 110 هـ وقيل 117 وقيل 119', (1, 3), (1, 3)), 7871: ('أبو البزري يزيد بن عطارد السدوسي', 'مقبول', 'الرابعة', 'أبو البزري', 'مات سنة بضع وعشرين', (1, 1), (1, 1)), 7872: ('أبو بسرة الغفاري', 'مقبول', 'الرابعة', 'أبو بسرة', 'غير مذكورة', (1, 1), (1, 1)), 7873: ('أبو بشر مؤذن مسجد دمشق', 'مقبول', 'السادسة', 'أبو بشر', 'مات سنة 130 هـ', (3, 3), (3, 3)), 7874: ('أبو بشر صاحب أبي وائل', 'مجهول', 'السادسة', 'أبو بشر', 'غير مذكورة', (1, 1), (1, 1)), 7875: ('أبو بشر شيخ الحسن بن صالح', 'مجهول', 'السابعة', 'أبو بشر', 'غير مذكورة', (1, 1), (1, 1)), 7876: ('أبو بشير الأنصاري', 'صحابي', 'الأولى', 'أبو بشير', 'مات بعد الستين يقال جاز المائة', (1, 4), (1, 4)), 7877: ('أبو بصير العبدي', 'مقبول', 'الثالثة', 'أبو بصير', 'غير مذكورة', (3, 3), (3, 3))}
mismatch = []
for r, f in zip(trimmed, full):
    n = r['n']
    entry, tk, iw, sh, _tko, _iwo = MAP[n]
    name, rank, tab, kunya, death, full_counts, box_counts = EXPECTED_FIELDS[n]
    assert (r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death']) == (name, rank, tab, kunya, death), (n, r['name'], r['rank'], r['tabaqa'], r['kunya'], r['death'])
    assert (len(f['shuyukh']), len(f['talamid'])) == full_counts, (n, 'full counts', len(f['shuyukh']), len(f['talamid']), full_counts)
    assert (len(r['shuyukh']), len(r['talamid'])) == box_counts, (n, 'box counts', len(r['shuyukh']), len(r['talamid']), box_counts)
    body_raw = bodies[str(iw)]
    _head_tk = tk  # all live heads numbered TK 7211-7228 in 487 range
    assert re.search(rf'(?<!\d){_head_tk} -', body_raw), (n, 'live head TK', _head_tk, body_raw[:160])
    # full/rank/tabaqa tokens contained in the live Taqrib entry
    ltoks = norm_entry(live_sh[entry]).split()
    ftoks, _fsym = split_symbols(norm_entry(r['full']).split())
    missing = [t for t in ftoks if t not in ltoks]
    assert not missing, (n, 'full tokens not in live Taqrib entry', entry, missing[:5])
    _ltoks_rank = [t[1:] if len(t) > 1 and t[0] in 'فو' else t for t in ltoks]  # glued rank prefixes
    for w in norm_entry(rank).split():
        assert w in ltoks or w in _ltoks_rank or (w + 'ا') in ltoks, (n, 'rank word not in live entry', entry, w)
    if not (rank == 'صحابي' and tab == 'الأولى'):
        # Companions: Taqrib entry states sahabi, no tabaqa word (7862/7867/7876)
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

# 11) Expected counts (survey487 corrected + part notes): jarh 6/2/7,
# hadith 12/1/2, deaths 2/3/10, relations full 25/34 displayed 25/34.
JARH_LITERAL = {7865, 7868, 7870, 7871, 7872, 7874}
JARH_FORMULATED = {7866, 7877}
JARH_UNKNOWN = {7862, 7863, 7867, 7869, 7873, 7875, 7876}
HADITH_TEXT = {7862, 7863, 7865, 7866, 7867, 7868, 7871, 7872, 7873, 7874, 7875, 7876}
HADITH_TOPIC = {7869}
HADITH_NONE = {7870, 7877}
DEATH_NUMERIC = {7870, 7873}
DEATH_TEXTUAL = {7868, 7871, 7876}
DEATH_UNKNOWN = {7862, 7863, 7865, 7866, 7867, 7869, 7872, 7874, 7875, 7877}
assert JARH_LITERAL | JARH_FORMULATED | JARH_UNKNOWN == set(EXPECTED_487)
assert HADITH_TEXT | HADITH_TOPIC | HADITH_NONE == set(EXPECTED_487)
assert DEATH_NUMERIC | DEATH_TEXTUAL | DEATH_UNKNOWN == set(EXPECTED_487)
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
assert (len(JARH_LITERAL), len(JARH_FORMULATED), len(JARH_UNKNOWN)) == (6, 2, 7)
assert (len(HADITH_TEXT), len(HADITH_TOPIC), len(HADITH_NONE)) == (12, 1, 2)
assert (len(DEATH_NUMERIC), len(DEATH_TEXTUAL), len(DEATH_UNKNOWN)) == (2, 3, 10)
_full_sh = sum(len(r['shuyukh']) for r in full); _full_ta = sum(len(r['talamid']) for r in full)
_box_sh = sum(len(r['shuyukh']) for r in trimmed); _box_ta = sum(len(r['talamid']) for r in trimmed)
print(f'relations full {_full_sh}/{_full_ta}; displayed {_box_sh}/{_box_ta}; dropped {_full_sh-_box_sh}/{_full_ta-_box_ta}')
assert (_full_sh, _full_ta, _box_sh, _box_ta) == (25, 34, 25, 34)
assert (_full_sh - _box_sh, _full_ta - _box_ta) == (0, 0)

# 12) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY487 OK')

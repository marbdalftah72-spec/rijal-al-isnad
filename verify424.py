#!/usr/bin/env python3
"""Independent coordinator verification for batch 424 (adapted from verify423.py)."""
import json, re, sys, glob, unicodedata
from PIL import Image, ImageDraw, ImageFont

root = '/home/hatch/workspace/rijal_isnad'
trimmed = json.load(open(f'{root}/data/batch424.json', encoding='utf-8'))
full = json.load(open(f'{root}/data/full_lists_archive/batch424_full.json', encoding='utf-8'))
EXPECTED_424 = [6854, 6855, 6856, 6857, 6858, 6859, 6860, 6861, 6862, 6863, 6864, 6865, 6866, 6867, 6868, 6869]  # batch 424 as assembled 2026-12-08: 16 new 6854-6869 sequential, no vacancy
assert [r['n'] for r in trimmed] == EXPECTED_424
assert [r['n'] for r in full] == EXPECTED_424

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
BRACKET_OK = {('trimmed', 6854, 'full'), ('full', 6854, 'full'), ('trimmed', 6859, 'full'), ('full', 6859, 'full'), ('trimmed', 6867, 'full'), ('full', 6867, 'full'), ('trimmed', 6859, 'note'), ('full', 6859, 'note')}  # (coordinator, batch 424): brackets in the `full` fields of 6854 («[والد سوادة]» + «[ويقال: اسمه عبد الله بن مخراق]», live Shamela 456, entry 6643), 6859 («[أبو عبيد الله]», live Shamela 456, entry 6648) and 6867 («[وكان يلقب الجرادة الصفراء]», live Shamela 457, entry 6660) are verbatim Taqrib text — verified directly in data/batch424.json and data/full_lists_archive/batch424_full.json; the data is correct and cannot be sanitized; the fix is render-level. PLUS the bracket in 6859's alert «كنيته» note («التقريب قال أبو عبد الله [أبو عبيد الله] والجسم قال أبو عبيد الله...») — a verbatim quotation of the same Taqrib wording inside the note, same class; the bracket renders as a tofu box in that alert note on the rendered pages. Allowed ONLY in these documented fields.
COLON_OK = {('trimmed', 6854, 'full'), ('full', 6854, 'full')}  # (coordinator, batch 424): colon in the `full` field of 6854 only («[ويقال: اسمه عبد الله بن مخراق]», live Shamela 456, entry 6643) — verbatim Taqrib text, same class as 4244/4254 (batch 261); the data is correct and cannot be sanitized; the fix is render-level. Allowed ONLY in this one documented `full` field.
# PAREN EXCEPTION (coordinator, batch 380): the FIRST parentheses ever in a
# `full` field — verbatim Taqrib text, kept literal: 6150 «(محمد ابن أحمد
# القرشي) النيسابوري...» (live Shamela 393, p3). Allowed ONLY in this one
# documented `full` field; no parentheses anywhere else in visible fields.
PAREN_OK = set()  # (coordinator, batch 424): no parentheses expected in batch 424 visible fields (to be confirmed by scan_batch.py 424).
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
# (coordinator, batch 424): widest title computed below — all 16 must be under 1460 px, no exception expected.
over = [(w, n) for w, n in widths if w >= 1460]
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
DROPPED_NONTHABIT_OK = set()  # (coordinator, batch 424): no dropped non-thabit relation — all 107 trimmed relations are thabit except the 2 mukhtalaf at 6860 (العباس بن ذريح, عياش العامري), both IN the boxes; the 93 dropped relations are all thabit; no mursal in this batch.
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
    exempt_chain = set()  # (coordinator, batch 424): no «رسول الله» chain head in this batch — every chain head is literally in its shuyukh box.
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
ALLOWED_DUPES = set()  # (coordinator, batch 424): no by-design duplicate normalized name expected — all 16 names distinct (the three مسلم بن مخراق men differ by full: العبدي / مولى حذيفة / مولى عائشة; مسلمة بن عبد الله بن ربعي vs مسلمة بن عبد الملك differ).
seen = {}
for r in trimmed:
    k = norm(r['name'])
    if k in seen:
        assert frozenset({k}) in ALLOWED_DUPES and seen[k] != r['n'], ('duplicate name', r['n'], r['name'])
        assert trimmed[[x['n'] for x in trimmed].index(seen[k])]['full'] != r['full'], ('dupe pair with identical full', r['n'])
    seen[k] = r['n']
prior = set()
prior_records = []  # (n, norm-name-tokens, norm-full-tokens) — for the token-subsequence coverage check
for path in sorted(glob.glob(f'{root}/data/batch[0-9]*.json')):
    # (coordinator, batch 383): part files (batch88_partD.json etc.) are DICT files
    # keyed by number — the old code skipped them entirely (both the regex and the
    # list-only loop), which hid record 1425 and let duplicate 6183 through.
    # Exclude this batch itself (batch424.json and any batch424_part*.json).
    m = re.search(r'batch(\d+)', path)
    if not m or int(m.group(1)) == 424:
        continue
    dd = json.load(open(path, encoding='utf-8'))
    items = dd.items() if isinstance(dd, dict) else [(r.get('n'), r) for r in dd if isinstance(r, dict)]
    for n, nn in items:
        try:
            nn_n = int(n)
        except Exception:
            continue
        if isinstance(nn, dict) and nn.get('name'):
            prior.add(norm(nn['name']))
            prior_records.append((nn_n, norm(nn['name']).split(), norm(nn.get('full', '')).split()))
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
SUBSEQ_ALLOW = {(6854, 6847), (6855, 267), (6858, 656), (6859, 270), (6859, 6847), (6867, 507), (6867, 581), (6868, 6872)}  # (coordinator, batch 424): all seven adjudicated by DIRECT READ of the prior record in its MAIN batch file + its audit line (rule 395) — all are RELATIVES or MASTERS of the new narrator, not the man himself: (6854, 6847) 6847 مسلم بن عبد الله in main batch423.json — «مسلم ابن عبد الله مجهول من مشايخ بقية من العاشرة ق» (audit423 lines 33/34 — hadith النهي عن الكرع) vs 6854 مسلم بن مخراق العبدي (صدوق، الرابعة) — the tokens «مسلم ابن عبد الله» match only across 6854's bracketed variant «[ويقال: اسمه عبد الله بن مخراق]» — cross-phrase artifact; (6855, 267) 267 حذيفة بن اليمان in main batch17.json — «حذيفة بن اليمان بن جابر العبسي... صاحب سر رسول الله» (audit17 line 85) — 6855's MASTER (مولى حذيفة), a Companion of the First tabaqa vs 6855 «مقبول من الثالثة»; (6858, 656) 656 مسلم بن يسار الجهني in main batch41.json — «مسلم بن يسار الجهني» (audit41 line 25) vs 6858 مسلم بن أبي مريم (ثقة، الرابعة) — the tokens match only because 6858's body says «واسمه: يسار»; (6859, 270) 270 أبو الدرداء in main batch17.json — «عويمر بن مالك بن زيد بن قيس الأنصاري الخزرجي ـ أبو الدرداء» (audit17 line 7 — among the 257-272 Companions) — 6859's SHAYKH (كاتبه), a Companion vs 6859 «ثقة مقرئ من كبار الثالثة»; (6859, 6847) same 6847 as above — the tokens «مسلم ابن عبد الله» match only across 6859's kunya «أبو عبد الله [أبو عبيد الله]» — cross-phrase artifact; (6867, 507) 507 مروان بن الحكم in main batch32.json — «مروان بن الحكم بن أبي العاص...» (audit32 line 16) — 6867's GRANDFATHER; (6867, 581) 581 عبد الملك بن مروان بن الحكم الأموي in main batch36.json — «عبد الملك بن مروان بن الحكم بن أبي العاص بن أمية القرشي الأموي أبو الوليد» (audit36 line 114) — 6867's FATHER. Same class as (6756, 6828) in 417 and (6842, 3007/3018/3414) in 423. (6868, 6872) ADDED by the independent verifier 2026-12-08 (cross-batch candidate fired only after batch 425 was written — verify424 at delivery could not see it): 6868 مسلمة بن علقمة المازني أبو محمد البصري «صدوق له أوهام من الثامنة» (entry 6661, TK 5957, IW 7201; chain داود بن أبي هند ← 6868 ← علي بن المديني) vs 6872 مسلمة بن محمد الثقفي البصري «لين الحديث من التاسعة» (entry 6665, TK 5961, IW 7205; chain خالد الحذاء ← 6872 ← مسدد بن مسرهد) — DIFFERENT MEN: different fathers (علقمة/محمد), different lineages (المازني/الثقفي), different ranks and tabaqas, separate TK tarajim four entries apart; the hit is the shared prefix «مسلمة بن» + «البصري». Same class as (6833, 6838) in 422.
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

# 7) Rank/tabaqa/full vs Taqrib norm text (entries 6643-6662; 6658 deferred by name, no entry; 6652-6654 covered, no new records)
entry_of = {6854: 6643, 6855: 6644, 6856: 6645, 6857: 6646, 6858: 6647, 6859: 6648, 6860: 6649, 6861: 6650, 6862: 6651, 6863: 6655, 6864: 6656, 6865: 6657, 6866: 6659, 6867: 6660, 6868: 6661, 6869: 6662}  # batch 424 composition (coordinator, live-verified 2026-12-08): sweep entries 6643-6662 (20 named entries): 16 new 6854-6869 sequential, no vacancy + 3 covered (6652 <- 654, 6653 <- 655, 6654 <- 656 — batch41 records + audit41 lines 13/20/27, verified by direct read) + 1 deferred by name (6658 <- #242) + 6 breaks (#479-#484) in range; TK = entry - 702 for 6643-6644, then - 703 from 6645 (6644 and 6645 share TK 5942), then - 704 from 6659 (6658 has no TK tarjama); IW = TK + 1237, then + 1238 from 6645, + 1239 from 6651 (break #479), + 1244 from 6659 (breaks #480-#484); Shamela 456 (6643-6648), 457 (6649-6662); next break #485 (not yet seen); next deferral #243; active deferrals 240.
# LIVE-PAGE NOTES (coordinator, batch 303): the norm dump entries 4126-4143 were read live on Shamela 285/286 (taqrib_walk_part303.md) and match the dump in substance; entries 4131-4132 are on Shamela 285 (printed 359), NOT 286 as assigned — Part C corrected this live; no live-entry override is needed.
# LIVE ENTRY (coordinator, batch 312): 5713/5714/5715 set a priori (see LIVE_ENTRIES below); the other 13 `full` fields are measured against the norm dump directly unless step 7 proves a displacement.
LIVE_ENTRIES = {}  # (coordinator, batch 424): no live-page override yet — to be filled if step 7 proves a norm-dump displacement; the bracketed tokens in 6854 («[والد سوادة]», «[ويقال: اسمه عبد الله بن مخراق]»), 6859 («[أبو عبيد الله]») and 6867 («[وكان يلقب الجرادة الصفراء]») survive normalization (brackets stripped, tokens kept).
LIVE_SYMBOLS = {}  # (coordinator, batch 424): no live-page override (see above).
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
RANK_HEAD_ONLY = {}  # (coordinator, batch 424): no occurrence expected (all ranks worded in their Taqrib entries).
# RANK-WORD EXCEPTION (coordinator, batch 289): none — all 15 ranks match
# their Taqrib entries word for word (retained history: 4686 in batch 288
# needed {'من': 'في'}).
RANK_WORD_OK = {}  # (coordinator, batch 424): no occurrence expected.
# RANK-TK-BODY EXCEPTION (coordinator, batch 291): 4713's rank «صحابي» is NOT
# worded in his Taqrib entry (3866 states only «ولد في حياة النبي...») — it is
# established from the live Tahdhib al-Kamal body itself (Islamweb 4159, read
# live by the coordinator): his grandfather Abu Lubaba brought him as an
# infant to the Prophet, who performed tahnik on him and prayed for him — so
# he met the Prophet and is a Companion; tabaqa «الأولى» likewise. Same class
# as 4250's RANK_HEAD_ONLY (batch 261), sourced from the TK body not the head.
RANK_TK_BODY = {}  # (coordinator, batch 424): no occurrence expected.
# RANK EXCEPTION (coordinator, batch 292): 4741's rank «مختلف في صحبته» is NOT worded in his Taqrib entry (3901 states only «يقال له صحبة وذكره ابن حبان في ثقات التابعين») — the rank is the book's established wording for a narrator whose companionship is disputed (Ibn Hibban lists him among the Tabi'in), on the precedent of 11 earlier narrators with this exact rank (480, 481, 504, 513, 530, 1867, 2097, 2102, 2294, 2296, 2299 — audit_batch150/151); tabaqa «غير مذكورة» on the same 2097/2102 precedent.
RANK_DIFF_COMPANIONSHIP = {}  # (coordinator, batch 424): no occurrence expected.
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
            print(f"  {r['n']} entry {e}: rank from live TK head OK («يقال إن له صحبة» — no rank in Taqrib entry)")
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
        print(f"  {r['n']} entry {e}: rank from live TK head OK («يقال إن له صحبة» — no rank in Taqrib entry)")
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

# 8) Summary counts
nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('VERIFY424 OK')

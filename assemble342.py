# -*- coding: utf-8 -*-
"""Assemble batch 342 from scout drafts (entries 4950-4959) + race-feed
cand_4960_4991.json (entries 4960-4967). 16 new narrators (5540-5555) =
Taqrib entries 4950, 4953, 4954, 4955, 4956, 4957, 4958, 4959, 4960,
4961, 4962, 4963, 4964, 4965, 4966, 4967 in entry order; in range
4950-4967 (18 entries): 2 covered (4951 عمر بن علي بن أبي طالب الأكبر
<- 551 batch34, 4952 عمر بن علي بن عطاء بن مقدم المقدمي <- 1136
batch70 - both verified by the assembler directly in their batch files:
name + rank + tabaqa + death match, and the live IW heads 5361/5362
match the covered records) + 0 deferred by name + 0 new breaks; next
break 302; next name-deferral #176. Resume batch 343 from entry 4968.
CORRECTION TO THE TASK BRIEF: the brief said "16 new, entries
4950-4965", but the scout (scout_4923-4954.json) marks 4951 and 4952
covered, verified live and in the batch files - so 4950-4965 holds only
14 new; entries 4966 and 4967 (cand records, TK 4304/4305, IW
5376/5377, Shamela 343) complete the sixteen. The brief's numbering
"(5550-5555)" for the cand entries is therefore corrected: 4960-4965
are 5548-5553 and 4966-4967 are 5554-5555.
CORRECTED LIVE-HEADS MAP (assembler, this run: Islamweb library
islamweb.net/ar/library/content/1001/ pages 5360-5377 fetched with
fetch_iw_342.py = urllib + browser User-Agent, no block/captcha on any
page; heads read from the fetched texts): IW 5360 = TK 4288 (4950),
5361 = 4289 (4951 covered), 5362 = 4290 (4952 covered), 5363 = 4291
(4953), 5364 = 4292 (4954), 5365 = 4293 (4955), 5366 = 4294 (4956),
5367 = 4295 (4957), 5368 = 4296 (4958), 5369 = 4297 (4959), 5370 =
4298 (4960), 5371 = 4299 (4961), 5372 = 4300 (4962), 5373 = 4301
(4963), 5374 = 4302 (4964), 5375 = 4303 (4965), 5376 = 4304 (4966),
5377 = 4305 (4967). TK = entry - 662 throughout; IW = TK + 1072
throughout; no wahm/referral page in the range. Shamela book/8609 pp.
342-343 read live by the assembler confirm the entry sequence
4950-4967 in order (printed 416-417), including the two unnumbered
referral lines: after 4960 «عمر ابن كثير ابن أفلح المكي يأتي في عمرو»
and after 4965 «عمر ابن محمد ابن صهبان تقدم في عمر ابن صهبان» - neither
consumes a page or a number (the following IW pages 5371 and 5376 come
with the next numbered tarjamas directly).
DECISIONS (assembler):
(a) NORM FILE GOVERNS (batches 337-341 lesson): the assembler
re-checked every `full` against tmp/taqrib_norm.txt with the
verify341 parser (body tokens + narration-symbol sequence): all 16
match, symbols identical. NO `full` correction in this batch
(FULL_FIX empty). The live Shamela reads of pp. 342-343 agree with the
norm file on every entry in the range.
(b) CAND RECORDS RE-VERIFIED, NOT MERELY TRUSTED: the TK finisher had
verified entries 4960-4965 live (cand verification block, 2026-12-05),
but the assembler re-fetched IW 5370-5377 himself in this run and
compared every «روى عن / روى عنه» list name-by-name against the cand
records and full_lists (tmp/check342_lists.py) - all match - and
checked the distinctive jarh/hadith phrases of every record against
its live body (all found; the apparent misses were link artefacts,
page markers, diacritics, or dual forms: 5372 «خفيه» not «الخفين»,
5377 «لم يذكره الزبير بن بكار في كتاب النسب»). The cand file
data/ahead_candidates/cand_4960_4991.json was NOT modified - copied
from only.
(c) 4954's APPARENT LIST MISMATCH RESOLVED: the first extraction of
IW 5364 showed «روى عن: أبيه، عن أبي هريرة / روى عنه: فليح بن
سليمان» - those lines belong to the OTHER عمر بن العلاء (الثقفي
المدني) quoted inside the body («إنما ذكر فيه: عمر بن العلاء الثقفي
المدني روى عن: أبيه...»). The tarjama itself opens «عن: نافع (خ) عن
ابن عمر...» and «وعنه: عبد الله بن رجاء الغداني، وأبو غسان يحيى بن
كثير العنبري (خ)» and closes «عن نافع، حدث عنه يحيى بن كثير
العنبري، وعبد الله بن رجاء الغداني» - the scout's 1+2 lists are
correct.
(d) BOX-NAME FIX (assembler): 4950's talamid «حكيم بن صهيب الصيرفي»
-> «حكيم بن صهيب» in the full archive: the live list reads «حكيم بن
صهيب والد سدير بن حكيم الصيرفي» - الصيرفي is the son Sudayr's laqab,
not Hakim's. The name is dropped by the trim anyway, so only the
archive shows it.
(e) HADITH ENRICHMENT (assembler): 4962's hadith field said «بنصه عند
المزي» but quoted no matn; the live body (IW 5372) quotes it in full,
so the matn was added verbatim: «كنت مع النبي صلى الله عليه وسلم في
سفر فتأخر لقضاء الحاجة ثم توضأ ومسح على خفيه ثم لحق الجيش فأمهم».
The field now counts بنصه (hadith 8/2/6 instead of 7/3/6).
(f) 4950's scout «القائمتان» alert wrongly says the 9 talamid were
«أدرجوا جميعا بلا قطع» - 9 exceeds the 6+6 cap, so a fame-first trim
to 6 was applied and the alert replaced by the central cut alert
(assemble341 pattern).
(g) NON-THABIT RELATIONS KEPT: the only non-thabit relations in this
batch are 5540's mursal shaykh النبي محمد صلى الله عليه وسلم (in the
shuyukh box, no trim on that side), 5554's mukhtalaf shaykh مكحول
الشامي (2+2, no trim), and 5555's mursal shaykh علي بن أبي طالب (2+2,
no trim) - NO non-thabit relation is dropped by any trim (verify342
step 5 asserts this). All dropped names are thabit and all are
documented by name in the cut alerts. Full untrimmed records are
archived to data/full_lists_archive/batch342_full.json BEFORE the
fame-first 6+6 trims.
(h) 4959's aqran dual placement: الأوزاعي and عمرو بن أبي قيس الرازي
are in the `aqran` field AND in the talamid box, exactly as al-Mizzi
wrote them («وهو من أقرانه» in the «روى عنه» list) - on the batch1
precedent (e.g. record 3: أبو هريرة in aqran and shuyukh; record 14:
أبو زرعة الرازي in aqran and talamid); documented in the «أقرانه»
alert. The fame-first trim drops عمرو بن أبي قيس from the talamid box
(he stays in `aqran`), so the «أقرانه» alert note is corrected to the
trimmed placement (ALERT_FIX) instead of claiming both are «في
الصندوقين معا».
(i) CHAIN-HEAD WORDING (scan flag, same person): 5553's chain head
«نافع مولى ابن عمر» vs the box name «نافع مولى جده عبد الله بن عمر»
and 5542's chain tail «يحيى بن كثير العنبري» vs the box name «أبو
غسان يحيى بن كثير العنبري» - scan_batch.py's prefix check flags both;
verify342's same-person (subsequence) matcher accepts both. Documented
in the audit, not harmonized.
(j) FAME-FIRST trims: chain members always kept; the trimmed records
are 5540 (talamid 9->6), 5543 (7+14->6+6), 5544 (talamid 8->6), 5547
(10+21->6+6), 5548 (shuyukh 8->6, cand pre-trimmed), 5552 (talamid
25->6, cand pre-trimmed), 5553 (19+23->6+6, cand pre-trimmed).
(k) NO COUNT ERRORS: every «القائمتان» alert of an untrimmed record
matches its JSON lists exactly.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout/cand alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin);
the cand numbering alerts' Latin «(urllib + browser UA)» disappears
with the numbering-note replacement.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUTS = (BASE + 'data/scout_ahead/scout_4923-4954.json',
          BASE + 'data/scout_ahead/scout_4955-4986.json')
CAND = BASE + 'data/ahead_candidates/cand_4960_4991.json'

NUM = {  # entry: (TK, IW, Shamela page) -- corrected live-heads map
    4950: (4288, 5360, 342), 4953: (4291, 5363, 342),
    4954: (4292, 5364, 342), 4955: (4293, 5365, 342),
    4956: (4294, 5366, 342), 4957: (4295, 5367, 342),
    4958: (4296, 5368, 342), 4959: (4297, 5369, 342),
    4960: (4298, 5370, 342), 4961: (4299, 5371, 342),
    4962: (4300, 5372, 342), 4963: (4301, 5373, 342),
    4964: (4302, 5374, 343), 4965: (4303, 5375, 343),
    4966: (4304, 5376, 343), 4967: (4305, 5377, 343),
}
OFF = {e: (662, 1072) for e in NUM}  # TK = entry - 662; IW = TK + 1072
ORDER = [4950, 4953, 4954, 4955, 4956, 4957, 4958, 4959,
         4960, 4961, 4962, 4963, 4964, 4965, 4966, 4967]
N0 = 5540

# `full` corrections to the norm file (tmp/taqrib_norm.txt): NONE in this
# batch - all 16 scout/cand `full` fields match the norm verbatim (body
# tokens + narration-symbol sequence, checked by the assembler with the
# verify341 parser).
FULL_FIX = {}

NAME_FIX = {}  # no name fix - see decision (b) above

# box-name fix (decision (d)): الصيرفي is Sudayr's laqab, not Hakim's
BOX_NAME_FIX = {'حكيم بن صهيب الصيرفي': 'حكيم بن صهيب'}

# hadith enrichment (decision (e)): 4962's field claimed «بنصه عند المزي»
# but quoted no matn; the matn is quoted verbatim from the live body
HADITH_FIX = {
 4962: ' ـ كنت مع النبي صلى الله عليه وسلم في سفر فتأخر لقضاء الحاجة '
       'ثم توضأ ومسح على خفيه ثم لحق الجيش فأمهم',
}

KEEPS = {  # fame-first 6+6 trims for the SCOUT records (cand records
          # arrive pre-trimmed; their drops are computed from full_lists);
          # names as in the archived full lists (after the relation-prefix
          # strip and BOX_NAME_FIX); chain members always kept
 4950: {'talamid': ['يزيد بن عبد الله بن الهاد',
                    'محمد بن إسحاق بن يسار', 'فضيل بن مرزوق',
                    'محمد بن حفص', 'محمد بن عبيد الله بن أبي رافع',
                    'حسين بن زيد بن علي بن الحسين']},
 4955: {'shuyukh': ['أبو النضر بسطام بن النضر الكوفي',
                    'حبيب بن الزبير', 'عبد الملك بن الأشج',
                    'عكرمة مولى ابن عباس', 'مصعب بن نوح الأنصاري',
                    'يزيد الضبي'],
        'talamid': ['عبد الله بن المبارك', 'وكيع بن الجراح',
                    'أبو نعيم الفضل بن دكين',
                    'عبد الصمد بن عبد الوارث', 'مسلم بن إبراهيم',
                    'أبو عاصم النبيل']},
 4956: {'talamid': ['يحيى بن سعيد القطان', 'عبد الله بن المبارك',
                    'أبو نعيم الفضل بن دكين',
                    'أبو عمر حفص بن عمر الحوضي',
                    'حرمي بن عمارة بن أبي حفصة',
                    'بكر بن عيسى الراسبي']},
 4959: {'shuyukh': ['عطاء بن أبي رباح', 'عمرو بن دينار',
                    'محمد بن مسلم بن شهاب الزهري',
                    'نافع مولى ابن عمر', 'هشام بن عروة',
                    'سعيد بن ميناء'],
        'talamid': ['سفيان بن عيينة', 'عبد الله بن وهب',
                    'عبد الرحمن بن عمرو الأوزاعي',
                    'أحمد بن عبد الله بن يونس',
                    'إسحاق بن سليمان الرازي', 'صدقة بن خالد']},
}

# alerts to add
ALERTS_ADD = {
 4965: [{'name': 'سطر إحالة بعده لا يستهلك صفحة',
         'note': 'في التقريب بعد هذا المدخل سطر غير مرقم عمر بن محمد بن '
                 'صهبان تقدم في عمر بن صهبان وقد تحقق حيا أن صفحة '
                 'إسلام ويب التالية 5376 جاءت بترجمة 4304 مباشرة فلم '
                 'يستهلك السطر صفحة ولا رقما'}],
}

# alert-note fix (assembler): 4959's «أقرانه» alert said both peers were
# «في الصندوقين معا», but the fame-first trim drops عمرو بن أبي قيس
# الرازي from the talamid box (he stays in the `aqran` field, and the
# cut alert documents his drop); the note is corrected to the trimmed
# placement, on the assemble341 pattern of rewriting alerts that the
# trim falsifies
ALERT_FIX = {
 4959: {'أقرانه': 'نص المزي على أن عبد الرحمن بن عمرو الأوزاعي وعمرو بن '
                  'أبي قيس الرازي من أقرانه وهما في تلاميذه كما عند المزي '
                  'حرفيا فأثبتا في حقل الأقران معا، والأوزاعي باق في صندوق '
                  'التلاميذ أيضا، وعمرو بن أبي قيس مسقط من صندوق التلاميذ '
                  'بالشهرة وموثق في تنبيه القطع'},
}

# numbering-note suffixes (adjacent covered / referral lines / next batch)
NOTE_SUFFIX = {
 4950: '، وقبلها المدخل 4949 مادة الدفعة 341، وبعدها المدخل 4951 مغطى '
       'بالسجل 551',
 4953: '، وقبلها المدخلان 4951 و4952 مغطيان بالسجلين 551 و1136',
 4954: '',
 4955: '',
 4956: '',
 4957: '',
 4958: '',
 4959: '',
 4960: '، وبعدها سطر إحالة بلا رقم في التقريب عمر بن كثير بن أفلح '
       'المكي يأتي في عمرو ولا يستهلك صفحة ولا رقما',
 4961: '، وقبلها سطر إحالة بلا رقم في التقريب عمر بن كثير بن أفلح '
       'المكي يأتي في عمرو',
 4962: '',
 4963: '',
 4964: '',
 4965: '، وبعدها سطر إحالة بلا رقم في التقريب عمر بن محمد بن صهبان '
       'تقدم في عمر بن صهبان ولا يستهلك صفحة ولا رقما',
 4966: '، وقبلها سطر إحالة بلا رقم في التقريب عمر بن محمد بن صهبان '
       'تقدم في عمر بن صهبان، وبعدها المدخل 4968 مادة الدفعة 343',
 4967: '، وبعدها المدخل 4968 مادة الدفعة 343',
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

def clean(s, strip_colon=True):
    if not isinstance(s, str):
        return s
    if strip_colon:
        # brackets in OUR OWN text (alerts/jarh/hadith) are rephrased away:
        # they would render as tofu AND fail the visible-field scan (batch
        # 334 decision (c)); brackets in `full` are Taqrib-verbatim and are
        # kept (strip_colon=False path never reaches here)
        s = s.replace(':', '').replace('[', '').replace(']', '')
    s = (s.replace(' ـ ', '، ')
          .replace('\ufdfa', 'صلى الله عليه وسلم')
          .replace('+', ' زائد ').replace('=', 'يساوي')
          .replace('(', ' ').replace(')', ' '))
    return re.sub(r'\s+', ' ', s).strip()

def clean_deep(x, strip_colon=True):
    if isinstance(x, str):
        return clean(x, strip_colon)
    if isinstance(x, list):
        return [clean_deep(v, strip_colon) for v in x]
    if isinstance(x, dict):
        return {k: clean_deep(v, strip_colon) for k, v in x.items()}
    return x

def add_alert(rec, name, note):
    rec['alerts'].append({'name': name, 'note': note})

def norm_death(d):
    if isinstance(d, str):
        s = d.strip()
        if re.fullmatch(r'\d+ هـ', s):
            return 'ت ' + s
        if re.fullmatch(r'بعد \d+ هـ', s):
            return 'ت ' + s
        if re.fullmatch(r'\d+', s):
            return 'ت ' + s + ' هـ'
        if s == 'غير مذكورة في الترجمة':
            return 'غير مذكورة'
    return d

# relation prefixes stripped from box names (batch-328 convention)
REL_PREFIXES = ('ابن ابن أخيه ', 'ابن أخيه ', 'ابن أخيها ',
                'أبوه ', 'جده ', 'عمه ', 'خاله ', 'ابنه ')
def strip_rel(name):
    for p in REL_PREFIXES:
        if name.startswith(p):
            return name[len(p):]
    return name

def clean_box_list(lst):
    out = []
    for b in lst:
        nb = {'name': BOX_NAME_FIX.get(b['name'], b['name']),
              'death': norm_death(b.get('death', 'غير مذكورة')),
              'status': b.get('status', 'thabit')}
        nb['name'] = strip_rel(nb['name'])
        out.append(nb)
    return out

scout = []
for _f in SCOUTS:
    scout += json.load(open(_f, encoding='utf-8'))
cand = json.load(open(CAND, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand['records']}
cand_full = cand['full_lists']
by_entry = {}
for r in scout:
    # scout drafts cover 4950-4959 only here: entries 4960-4967 also exist
    # as older scout drafts in scout_4955-4986.json, but the finished
    # race-feed cand records supersede them (TK-verified, 2026-12-05)
    if r.get('status') in ('جديد', 'new') and r.get('entry') in ORDER \
            and r['entry'] < 4960:
        assert r['entry'] not in by_entry, r['entry']
        by_entry[r['entry']] = ('scout', r)
for e in ORDER:
    if e in cand_rec:
        assert e not in by_entry, e
        by_entry[e] = ('cand', cand_rec[e])
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    src, r = by_entry[e]
    tk, iw, sh = NUM[e]
    n = N0 + i
    # `full` keeps its colon (verbatim Taqrib); every other field is
    # cleaned as in batch 341
    rec = {}
    for k in KEYS:
        if k == 'n':
            continue
        rec[k] = clean_deep(r[k], strip_colon=(k != 'full'))
    rec['n'] = n
    rec['gauge'] = 0
    # Latin status words in alert notes -> Arabic (scan forbids Latin)
    for a in rec['alerts']:
        a['note'] = (a['note'].replace('mukhtalaf', 'مختلف فيه')
                              .replace('mursal', 'مرسلة')
                              .replace('thabit', 'ثابت'))
    # normalize bare box deaths and strip relation prefixes from box names
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
            b['name'] = BOX_NAME_FIX.get(b['name'], b['name'])
            b['name'] = strip_rel(b['name'])
    # ---- assembler corrections ----
    if e in FULL_FIX:
        rec['full'] = FULL_FIX[e]
    if e in NAME_FIX:
        rec['name'] = NAME_FIX[e]
    if e in HADITH_FIX:
        rec['hadith'] = rec['hadith'] + HADITH_FIX[e]
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    for a in rec['alerts']:
        if e in ALERT_FIX and a['name'] in ALERT_FIX[e]:
            a['note'] = ALERT_FIX[e][a['name']]
    # ---- end corrections ----
    rec['jarh'] = clean(rec['jarh'])
    rec['hadith'] = clean(rec['hadith'])
    for a in rec['alerts']:
        a['note'] = clean(a['note'])
    # chain position must carry this narrator's own name
    hi = rec['hi']
    assert 0 <= hi < len(rec['chain']), (e, hi)
    rec['chain'][hi] = rec['name']
    for f in ('birth', 'age', 'death', 'city', 'kunya'):
        if not rec[f]:
            rec[f] = 'غير مذكورة'
    if isinstance(rec['places'], str):
        rec['places'] = [rec['places']] if rec['places'] else []
    # replace the scout's/cand's offset note with the live-verified numbering note
    off_tk, off_iw = OFF[e]
    note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي %d '
            'وإسلام ويب %d والشاملة ص %d، فالفرق مدخل التقريب ناقص الترجمة '
            '%d، وإسلام ويب يساوي الترجمة زائد %d' % (tk, iw, sh, off_tk, off_iw))
    note += NOTE_SUFFIX[e]
    note += '، وكل الصفحات فتحت حيا عند التجميع'
    new_alerts = []
    for a in rec['alerts']:
        if a['name'].startswith('ترقيم تراجم المزي والتقريب'):
            new_alerts.append({'name': 'ترقيم تراجم المزي والتقريب',
                               'note': note})
        elif a['name'] == 'مسودة كشاف':
            continue
        else:
            new_alerts.append(a)
    # unify the box-deaths note on the batch-320 wording
    for a in new_alerts:
        if a['name'] == 'وفيات الصناديق':
            a['note'] = ('سنوات وفيات الشيوخ والتلاميذ في الصناديق هي '
                         'المشهورة المتداولة لا نص المزي في كل موضع وما لم '
                         'يتحرر أثبت غير مذكورة')
    if not any(a['name'] == 'وفيات الصناديق' for a in new_alerts):
        new_alerts.append({'name': 'وفيات الصناديق',
                           'note': 'وفيات الشيوخ والتلاميذ في الصناديق من سجل الكتاب الموحد'})
    rec['alerts'] = new_alerts
    # ---- full (untrimmed) lists for the archive ----
    if src == 'cand':
        full_lists = {}
        for side in ('shuyukh', 'talamid'):
            full_lists[side] = clean_box_list(cand_full[str(e)][side])
    else:
        full_lists = {side: copy.deepcopy(rec[side])
                      for side in ('shuyukh', 'talamid')}
    full = copy.deepcopy(rec)
    full['entry'] = e
    full['shuyukh'] = full_lists['shuyukh']
    full['talamid'] = full_lists['talamid']
    archive.append(full)
    # ---- fame-first 6+6 trims (scout records via KEEPS; cand records
    # arrive pre-trimmed - assert their lists are within the full lists)
    keeps = KEEPS.get(e, {})
    dropped = {}
    for side in ('shuyukh', 'talamid'):
        if side in keeps:
            keep = keeps[side]
            names = [b['name'] for b in rec[side]]
            for k in keep:
                assert k in names, (e, side, k)
            dropped[side] = [b['name'] for b in rec[side] if b['name'] not in keep]
            rec[side] = [b for b in rec[side] if b['name'] in keep]
        else:
            # no KEEPS trim on this side: the record list must be within the
            # full list (equal for scout records; a pre-trimmed subset for
            # cand records - the drop comes from the full-vs-record diff)
            fn = [b['name'] for b in full_lists[side]]
            rn = [b['name'] for b in rec[side]]
            assert all(x in fn for x in rn), (e, side, 'record name outside full list')
            if src == 'scout':
                assert fn == rn, (e, side, 'scout list changed unexpectedly')
            if fn != rn:
                dropped[side] = [x for x in fn if x not in rn]
    if dropped:
        rec['alerts'] = [a for a in rec['alerts']
                         if 'القائمتان' not in a['name']
                         and 'القطع' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch342_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch342.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=1)

tot_s = sum(len(r['shuyukh']) for r in records)
tot_t = sum(len(r['talamid']) for r in records)
full_s = sum(len(r['shuyukh']) for r in archive)
full_t = sum(len(r['talamid']) for r in archive)
print('records:', len(records), 'n:', records[0]['n'], '-', records[-1]['n'])
print('box relations total:', tot_s + tot_t, '(shuyukh', tot_s, '+ talamid', tot_t, ')')
print('full relations total:', full_s + full_t, '(shuyukh', full_s, '+ talamid', full_t, ')')
print('dropped by trim:', (full_s + full_t) - (tot_s + tot_t))
for r in records:
    print(r['n'], len(r['shuyukh']), len(r['talamid']), len(r['alerts']), r['name'])

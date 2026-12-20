# -*- coding: utf-8 -*-
"""Assemble batch 340 from scout drafts scout_4891-4922.json (entries
4909-4922) and scout_4923-4954.json (entries 4923-4931). 16 new narrators
(5508-5523) = Taqrib entries 4911, 4912, 4913, 4914, 4915, 4916, 4917,
4921, 4922, 4923, 4924, 4925, 4927, 4928, 4929, 4931 in entry order; in
range 4909-4931 (23 entries): 5 covered (4909 عمر بن أبي سلمة بن عبد
الأسد <- 487 batch30_partE, 4910 عمر بن أبي سلمة بن عبد الرحمن بن عوف
<- 848 batch52_partD, 4918 عمر بن شبة <- 1600 batch99_partD, 4919 عمر
بن شبيب المسلي <- 1224 batch76_partB, 4930 عمر بن عبد الله بن الرومي
<- 1330 batch83_partA - all five verified by the assembler directly in
their batch files: name + rank + tabaqa + death match) + 2 deferred by
name (4920 #174 عمر بن شبيب الواسطي تمييز, 4926 #175 عمر بن عامر
البجلي تمييز) + break 297 (see (e) below); next break 298 (IW 5341
wahm, in batch 341's range - already confirmed live by this batch's
browser task); next name-deferral #176. Resume batch 341 from entry
4932.
CORRECTED LIVE-HEADS MAP (browser task, new Islamweb library
islamweb.net/ar/library/content/1001/ pages 5315-5342, 14:13-14:16 EET,
no block/captcha/rate-limit on any page; CONFIRMED, scout's computed IW
numbers NOT used): IW 5315 = TK 4246 (4909 covered), 5316 = 4247 (4910
covered), 5317 = 4248 (4911), 5318 = 4249 (4912), 5319 = 4250 (4913),
5320 = 4251 (4914), 5321 = 4252 (4915), 5322 = 4253 (4916), 5323 =
4254 (4917), 5324 = 4255 (4918 covered), 5325 = 4256 (4919 covered),
5326 = 4257 [تمييز] (4920 deferred #174), 5327 = 4258 (4921), 5328 =
4259 (4922), 5329 = 4260 (4923), 5330 = 4261 عمر بن طلحة بن عبيد الله
(break 297 - numbered in TK, unnumbered wahm line in Taqrib), 5331 =
4262 (4924), 5332 = 4263 (4925), 5333 = 4264 (4927), 5334 = 4265
(4928), 5335 = 4266 (4929), 5336 = 4267 (4930 covered), 5337 = 4268
(4931), 5338 = 4269 (4932), 5339 = 4270 (4933), 5340 = 4271 (4934),
5341 = WAHM عمر بن عبد الرحمن بن أمية الثقفي (break 298, batch 341),
5342 = 4272 (4935). TK = entry - 663 throughout; IW = TK + 1069
throughout this batch (constant - the break 297 page is numbered in
both TK and IW, so the offset does not shift; it shifts to +1070 from
4935 after the 5341 wahm page). Shamela book/8609 pp. 339-341 confirm
the entry sequence 4909-4935 in order (printed 413-415). NO referral
pages in this range.
DECISIONS (assembler):
(a) NORM FILE GOVERNS (batches 337-339 lesson): the browser task's
Shamela lines match the norm file verbatim for all 16 new entries - the
assembler re-checked every `full` against tmp/taqrib_norm.txt with the
verify339 parser (body tokens + narration-symbol sequence): all 16
match, symbols identical (4912 ends ٤, 4913 symbols empty «فق» -
ف not a symbol letter). NO `full` correction in this batch
(FULL_FIX empty). The browser task's Shamela prose table was accurate
this time, but the norm check is the authority and it passes.
(b) NO NAME FIX: names keep the scout's TK-based forms - 4912's «بن
عاصم» is al-Mizzi's own text (scout alert «نسبه وقيل في اسمه»: «هو
عمر بن سليمان بن عاصم بن عمر بن الخطاب بنص المزي»); 4913's «عمر أبو
سليمان» follows Taqrib (scout alert «رسم اسمه»: head «عمر أبي سليمان»
vs Taqrib «عمر أبو سليمان», name kept as in Taqrib); 4922's
«السمرقندي» is from the TK body/city (head says الخراساني; he lived in
Samarqand, city field سمرقند); 4923's «ويقال اسم أبيه محمد» and 4927's
bracketed tabaqa are documented in their own alerts. The `name` field
follows the TK head/body, the `full` field follows Taqrib verbatim; the
divergence is documented in the audit, not harmonized.
(c) `full` tofu: FOUR bracket pairs, all Taqrib-verbatim, kept -
4914 «[البصري]», 4922 «[عمران]» + «[أو]», 4927 «[الثامنة]»;
BRACKET_OK exceptions in verify340.py. Zero colons in this batch. `=`
zero. 4912's `full` ends with the Arabic-Indic digit ٤ (renders FINE,
batch-257 precedent).
(d) hi=1 for all 16 (scout correct; chain[1] is the narrator in every
record; the assembler still replaces chain[hi] with the full name as in
batches 336-339).
(e) BREAK 297 (project precedents: break 280 = wahm IW 5175, break 284
= wahm IW 5252): IW 5330 / TK 4261 عمر بن طلحة بن عبيد الله القرشي
التيمي المدني - a full numbered tarjama in Tahdhib al-Kamal, but in
Taqrib only an unnumbered wahm line after entry 4923 («عمر ابن طلحة
ابن عبيد الله [كذا وقع عنده] صوابه عمران ق») - so it consumes no
Taqrib entry number and is documented as a break, not a covered
entry. Because the page is numbered in BOTH TK (4261) and IW (5330),
the offset stays +1069 through the batch. Next break 298.
(f) 4926 DEFERRED #175: «عمر بن عامر البجلي الكوفي ضعيف من الثامنة
تمييز» - a numbered Taqrib entry marked تمييز, but NO independent TK
tarjama: the distinction lives only as a quotation inside tarjama
4263's body (al-Dawraqi via Yahya ibn Ma'in: «عمر بن عامر بجلي،
كوفي، ضعيف» - see 4925's alert «قول الدورقي في البجلي», which
documents that the quote belongs to 4926, not to 4925). Deferred by
name per protocol; the Douraqi quote must NOT be read as 4925's jarh.
(g) MURSAL RELATION KEPT: the only non-thabit relation in this batch
is 4925's shaykh حطان بن عبد الله الرقاشي (mursal, per al-Mizzi's own
wording in the shuyukh list - scout alert «حطان بن عبد الله الرقاشي
مرسل») - it is IN the fame-first keep list for 4925's shuyukh, so NO
non-thabit relation is dropped by any trim (verify339 step 5 asserts
this). All dropped names are thabit and all are documented by name in
the cut alerts. Full untrimmed records are archived to
data/full_lists_archive/batch340_full.json BEFORE the fame-first 6+6
trims.
(h) 4916's shuyukh box is EMPTY per al-Mizzi (scout alert «لا قائمة
شيوخ له عند المزي»: al-Mizzi lists no «روى عن» list; only Ma'n ibn
Isa's narration from him is given, with the athar about Abd al-Malik
ibn Marwan and al-Sha'bi) - the chain head عبد الملك بن مروان is an
athar narrator, not a box shaykh; verify's chain check only asserts
when the chain member is in the full boxes, so this passes by design
(batch-261 exemption pattern).
(i) 4927's tabaqa is «الثالثة» (scout alert «طبقة التقريب المعقوفة»:
the «[الثامنة]» after الثالثة is a bracketed correction in the Taqrib
text itself; rank «مقبول», tabaqa «الثالثة» are the adopted ones).
(j) FAME-FIRST trims: chain members always kept; the eight trimmed
records are 4911 (talamid 8->6), 4914 (9+16->6+6), 4915 (talamid
7->6), 4922 (15+13->6+6), 4923 (13+16->6+6), 4924 (7+11->6+6), 4925
(13+12->6+6, mursal حطان kept), 4929 (talamid 7->6).
(k) BREAK 298 PRE-NOTED (batch 341): IW 5341 «ومن الأوهام: عمر بن عبد
الرحمن بن أمية الثقفي، ابن أخي يعلى بن أمية... وهو وهم، إنما هو عمرو
بن عبد الرحمن. وسيأتي في موضعه على الصواب إن شاء الله» - an unnumbered
wahm page between 4934 (IW 5340) and 4935 (IW 5342); Taqrib likewise
has the unnumbered line «عمر ابن عبد الرحمن ابن أمية الثقفي [كذا
قال] صوابه عمرو يأتي» after 4934. It shifts IW to TK + 1070 from
4935; the batch-341 assembler re-confirms it live.
(l) NO COUNT ERRORS: every «القائمتان» alert matches its JSON lists
exactly (4925 has break alerts instead of a count alert; its lists
are 13+12 in the JSON).
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUTS = (BASE + 'data/scout_ahead/scout_4891-4922.json',
          BASE + 'data/scout_ahead/scout_4923-4954.json')

NUM = {  # entry: (TK, IW, Shamela page) -- corrected live-heads map
    4911: (4248, 5317, 339), 4912: (4249, 5318, 339),
    4913: (4250, 5319, 339), 4914: (4251, 5320, 339),
    4915: (4252, 5321, 339), 4916: (4253, 5322, 339),
    4917: (4254, 5323, 339), 4921: (4258, 5327, 340),
    4922: (4259, 5328, 340), 4923: (4260, 5329, 340),
    4924: (4262, 5331, 340), 4925: (4263, 5332, 340),
    4927: (4264, 5333, 340), 4928: (4265, 5334, 340),
    4929: (4266, 5335, 340), 4931: (4268, 5337, 340),
}
OFF = {  # entry: (TK offset, IW offset) -- constant +1069 this batch
    e: (663, 1069) for e in
    [4911, 4912, 4913, 4914, 4915, 4916, 4917, 4921, 4922, 4923,
     4924, 4925, 4927, 4928, 4929, 4931]
}
ORDER = [4911, 4912, 4913, 4914, 4915, 4916, 4917, 4921, 4922, 4923,
         4924, 4925, 4927, 4928, 4929, 4931]
N0 = 5508

# `full` corrections to the norm file (tmp/taqrib_norm.txt): NONE in this
# batch - all 16 scout `full` fields match the norm verbatim (body tokens
# + narration-symbol sequence, checked by the assembler with the
# verify339 parser).
FULL_FIX = {}

NAME_FIX = {}  # no name fix - see decision (b) above

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # (after the relation-prefix strip); chain members always kept;
          # 4925's mursal shaykh حطان بن عبد الله الرقاشي is KEPT (decision (g))
 4911: {'talamid': ['زيد بن الحباب', 'عبد الصمد بن عبد الوارث',
                    'عبد الوارث بن سعيد', 'كثير بن هشام',
                    'مسلم بن إبراهيم', 'الهيثم بن جميل']},
 4914: {'shuyukh': ['بحر بن كنيز السقاء', 'المبارك بن فضالة',
                    'عمر بن صهبان', 'يزيد بن زريع',
                    'أبو الأشهب العطاردي', 'أبو حمزة العطار'],
        'talamid': ['بشر بن موسى الأسدي', 'بكر بن خلف أبو بشر',
                    'عبد الله بن الزبير الحميدي',
                    'محمد بن مسلم بن وارة الرازي',
                    'هارون بن عبد الله الحمال', 'يعقوب بن سفيان']},
 4915: {'talamid': ['أبو أسامة حماد بن أسامة',
                    'عبد الله بن داود الخريبي', 'عبد الله بن المبارك',
                    'أبو نعيم الفضل بن دكين', 'مروان بن معاوية',
                    'وكيع بن الجراح']},
 4922: {'shuyukh': ['ثور بن يزيد الرحبي',
                    'عبد الرحمن بن عمرو الأوزاعي', 'قتادة بن دعامة',
                    'مقاتل بن حيان', 'يحيى بن أبي كثير', 'يونس بن عبيد'],
        'talamid': ['عيسى بن موسى غنجار البخاري',
                    'علي بن الحسن بن نعيم الشامي',
                    'محمد بن حمير السليحي',
                    'محمد بن يعلى السلمي زنبور', 'مخلد بن يزيد الحراني',
                    'مسلمة بن علي الخشني']},
 4923: {'shuyukh': ['ثابت البناني', 'زيد بن أسلم',
                    'محمد بن مسلم بن شهاب الزهري', 'محمد بن المنكدر',
                    'نافع مولى ابن عمر', 'هشام بن عروة'],
        'talamid': ['سعيد بن أبي هلال', 'عبيد الله بن موسى',
                    'عيسى بن يونس', 'محمد بن بكر البرساني',
                    'معلى بن أسد العمي', 'مندل بن علي']},
 4924: {'shuyukh': ['سعيد بن أبي سعيد المقبري',
                    'سعيد بن عبد الله بن سعد الأيلي',
                    'طلحة بن علقمة بن وقاص',
                    'عبد الله بن علقمة بن وقاص',
                    'ابن عمه محمد بن عمرو بن علقمة بن وقاص',
                    'أبو سهيل نافع بن مالك بن أبي عمر الأصبحي'],
        'talamid': ['أبو مصعب أحمد بن أبي بكر الزهري',
                    'عبد الله بن عبد الحكم المصري', 'عبد الله بن وهب',
                    'علي بن المديني',
                    'محمد بن إسماعيل بن أبي فديك',
                    'يعقوب بن محمد الزهري']},
 4925: {'shuyukh': ['أيوب السختياني', 'حطان بن عبد الله الرقاشي',
                    'حماد بن أبي سليمان', 'عاصم الأحول',
                    'عمرو بن دينار', 'قتادة بن دعامة'],
        'talamid': ['العباس بن الفضل الأنصاري', 'سالم بن نوح',
                    'سعيد بن أبي عروبة', 'عباد بن العوام',
                    'معتمر بن سليمان', 'يزيد بن زريع']},
 4929: {'talamid': ['أبو الأزهر أحمد بن الأزهر', 'أحمد بن يوسف السلمي',
                    'إسحاق بن عبد الله بن محمد بن يزيد السليماني',
                    'أيوب بن الحسن الزاهد',
                    'الحسين بن منصور بن جعفر بن عبد الله بن رزين السلمي',
                    'أبو قتيبة مسعود بن قتيبة بن زياد النيسابوري']},
}

# alerts to add
ALERTS_ADD = {
 4924: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة وهم بلا رقم ترجمة في التقريب في '
                 'إسلام ويب وهي الكسر 297، 5330 عمر بن طلحة بن عبيد '
                 'الله ترجمة المزي 4261 وسطر التقريب فيه بلا رقم صوابه '
                 'عمران، ولما كانت الصفحة مرقمة في التهذيب بقيت إسلام '
                 'ويب تساوي الترجمة زائد 1069'}],
}

# numbering-note suffixes (adjacent covered/breaks in range)
NOTE_SUFFIX = {
 4911: '، وقبلها المدخلان 4909 و4910 مغطيان بالسجلين 487 و848',
 4912: '، وقبلها المدخلان 4909 و4910 مغطيان بالسجلين 487 و848',
 4913: '، وقبلها المدخلان 4909 و4910 مغطيان بالسجلين 487 و848',
 4914: '، وقبلها المدخلان 4909 و4910 مغطيان بالسجلين 487 و848',
 4915: '، وقبلها المدخلان 4909 و4910 مغطيان بالسجلين 487 و848',
 4916: '، وقبلها المدخلان 4909 و4910 مغطيان بالسجلين 487 و848',
 4917: '، وبعدها المدخلان 4918 و4919 مغطيان بالسجلين 1600 و1224، '
       'والمدخل 4920 مؤجل بالاسم رقم 174',
 4921: '، وقبلها المدخلان 4918 و4919 مغطيان بالسجلين 1600 و1224، '
       'والمدخل 4920 مؤجل بالاسم رقم 174',
 4922: '، وقبلها المدخل 4920 مؤجل بالاسم رقم 174',
 4923: '، وقبلها المدخل 4920 مؤجل بالاسم رقم 174، وبعدها صفحة وهم '
       'عمر بن طلحة بن عبيد الله 5330 وهي الكسر 297',
 4924: '، وقبلها صفحة وهم عمر بن طلحة بن عبيد الله 5330 وهي الكسر '
       '297، وبعدها المدخل 4926 مؤجل بالاسم رقم 175',
 4925: '، وقبلها صفحة وهم عمر بن طلحة بن عبيد الله 5330 وهي الكسر '
       '297، والمدخل 4926 مؤجل بالاسم رقم 175',
 4927: '، وقبلها المدخل 4926 مؤجل بالاسم رقم 175، وبعدها المدخل 4930 '
       'مغطى بالسجل 1330',
 4928: '، وقبلها المدخل 4926 مؤجل بالاسم رقم 175، وبعدها المدخل 4930 '
       'مغطى بالسجل 1330',
 4929: '، وبعدها المدخل 4930 مغطى بالسجل 1330',
 4931: '، وقبلها المدخل 4930 مغطى بالسجل 1330، وبعدها المدخل 4932 '
       'مادة الدفعة 341',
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

scout = []
for _f in SCOUTS:
    scout += json.load(open(_f, encoding='utf-8'))
by_entry = {}
for r in scout:
    if r.get('status') in ('جديد', 'new') and r.get('entry') in ORDER:
        assert r['entry'] not in by_entry, r['entry']
        by_entry[r['entry']] = r
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    r = copy.deepcopy(by_entry[e])
    tk, iw, sh = NUM[e]
    n = N0 + i
    # `full` keeps its colon (verbatim Taqrib); every other field is
    # cleaned as in batch 337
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
    # normalize bare box deaths ('58 هـ' -> 'ت 58 هـ') and strip
    # relation prefixes from box names (decision (h))
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
            b['name'] = strip_rel(b['name'])
    # ---- assembler corrections ----
    if e in FULL_FIX:
        rec['full'] = FULL_FIX[e]
    if e in NAME_FIX:
        rec['name'] = NAME_FIX[e]
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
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
    # replace the scout's offset note with the live-verified numbering note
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
    full = copy.deepcopy(rec)
    full['entry'] = e
    archive.append(full)
    # fame-first 6+6 trims, al-Mizzi's order preserved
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

with open(BASE + 'data/full_lists_archive/batch340_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch340.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 341 from scout draft scout_4923-4954.json (entries
4932-4949). 16 new narrators (5524-5539) = Taqrib entries 4932, 4933,
4934, 4935, 4936, 4937, 4938, 4939, 4941, 4942, 4943, 4944, 4946,
4947, 4948, 4949 in entry order; in range 4932-4949 (18 entries): 2
covered (4940 عمر بن عبد العزيز الخليفة <- 718 batch44, 4945 عمر بن
عبيد الطنافسي <- 1108 batch69 - both verified by the assembler
directly in their batch files: name + rank + tabaqa + death match) +
0 deferred by name + 4 breaks (298-301, see (e) below); next break
302; next name-deferral #176. Resume batch 342 from entry 4950.
CORRECTED LIVE-HEADS MAP (browser task, new Islamweb library
islamweb.net/ar/library/content/1001/ pages 5338-5359, 12:35-12:38 UTC,
no block/captcha/rate-limit on any page; CONFIRMED, scout's computed IW
numbers NOT used): IW 5338 = TK 4269 (4932), 5339 = 4270 (4933), 5340 =
4271 (4934), 5341 = WAHM عمر بن عبد الرحمن بن أمية الثقفي (break 298 -
unnumbered wahm page, no TK number), 5342 = 4272 (4935), 5343 = 4273
(4936), 5344 = 4274 (4937), 5345 = 4275 (4938), 5346 = 4276 (4939),
5347 = 4277 (4940 covered), 5348 = 4278 (4941), 5349 = 4279 (4942),
5350 = 4280 (4943), 5351 = 4281 (4944), 5352 = 4282 (4945 covered),
5353 = 4283 (4946), 5354 = REFERRAL عمر بن عثمان بن عبد الرحمن بن
سعيد بن يربوع (break 299 - unnumbered, no TK number), 5355 = 4284 عمر
بن عثمان بن عفان (break 300 - numbered wahm in TK, unnumbered wahm
line in Taqrib: «وهو المحفوظ عن عمرو بن عثمان»), 5356 = 4285 (4947),
5357 = REFERRAL عمر بن عروة بن الزبير (break 301 - unnumbered, no TK
number), 5358 = 4286 (4948), 5359 = 4287 (4949). TK = entry - 663
through 4946, then - 662 from 4947 (break 300's numbered wahm tarjama
4284 consumes a TK number with no Taqrib entry); IW = TK + 1069
through 4934, + 1070 from 4935 (break 298), + 1071 from 4947 (break
299), + 1072 from 4948 (break 301). Shamela book/8609 pp. 340-342
confirm the entry sequence 4932-4949 in order (printed 414-416).
DECISIONS (assembler):
(a) NORM FILE GOVERNS (batches 337-340 lesson): the assembler
re-checked every `full` against tmp/taqrib_norm.txt with the
verify340 parser (body tokens + narration-symbol sequence): all 16
match, symbols identical (4937 symbols «عخدسق», 4946 symbols empty -
«ل» is not a symbol letter). NO `full` correction in this batch
(FULL_FIX empty). The browser task's Shamela prose table matched
4932-4934 and 4935-4949 exactly, but the norm check is the authority
and it passes. RESERVATION (see audit): the browser summary's
Shamela-340 names for entries 4919-4931 disagreed with the norm file
and with audit_batch340.md (another «عمر بن عبد الله» block: ibn
Uthman ibn Khuthaym, ibn Anbasa, ibn Qays...) while matching 4932-4934
and 4935-4949 exactly - the norm file governs; the disagreement
concerns batch 340's already-delivered range and does not touch batch
341's range, confirmed from all three sources.
(b) NO NAME FIX: names keep the scout's TK-based forms - 4941's
«وهب» is Taqrib's spelling (TK head «وهيب», documented in the alert
«وهب أو وهيب»); 4939's «ابن أيوب» is restored from the TK head
(Taqrib drops it, documented in the alert «نسبه»); 4946's «ابن سنان»
is dropped by Taqrib (documented in the alert «نسبه»). The `name`
field follows the TK head/body, the `full` field follows Taqrib
verbatim; the divergence is documented in the audit, not harmonized.
(c) `full` tofu: ZERO brackets, ZERO colons, `=` zero in this batch -
no `full` field contains `[`, `]` or `:` (all 16 verified against the
norm file); BRACKET_OK and COLON_OK are empty in verify341.py.
(d) hi=1 for all 16 (scout correct; chain[1] is the narrator in every
record; the assembler still replaces chain[hi] with the full name as in
batches 336-340).
(e) BREAKS 298-301 (project precedents: break 280 = wahm IW 5175,
break 284 = wahm IW 5252, break 297 = numbered wahm IW 5330):
298 = IW 5341 «ومن الأوهام: عمر بن عبد الرحمن بن أمية الثقفي، ابن
أخي يعلى بن أمية... وهو وهم، إنما هو عمرو بن عبد الرحمن» - an
unnumbered wahm page between 4934 (IW 5340) and 4935 (IW 5342);
Taqrib has the unnumbered line «عمر ابن عبد الرحمن ابن أمية الثقفي
[كذا قال] صوابه عمرو يأتي» after 4934; it shifts IW to TK + 1070
from 4935. 299 = IW 5354 عمر بن عثمان بن عبد الرحمن بن سعيد بن يربوع
المخزومي - pure referral to tarjama عمرو بن عثمان, no TK number;
shifts IW to + 1071 from 5355. 300 = IW 5355 / TK 4284 عمر بن عثمان
بن عفان - a full numbered tarjama in Tahdhib al-Kamal, but in Taqrib
only an unnumbered wahm line («في حديث أسامة عند س صوابه عمرو، تفرد
مالك بقوله عمر») - so it consumes a TK number with no Taqrib entry
(TK offset becomes - 662 from 4947) but, being numbered in IW too,
it does NOT shift the IW offset by itself. 301 = IW 5357 عمر بن عروة
بن الزبير - pure referral to tarjama عمر بن عبد الله بن عروة (entry
4931), no TK number; shifts IW to + 1072 from 4948. Next break 302.
(f) 4940 COVERED <- 718: عمر بن عبد العزيز بن مروان الخليفة - verified
directly in batch44.json: «عمر بن عبد العزيز»، «عد مع الخلفاء
الراشدين»، الطبقة الرابعة، «مات في رجب سنة 101 هـ وله أربعون سنة».
4945 COVERED <- 1108: عمر بن عبيد بن أبي أمية الطنافسي - verified
directly in batch69.json: «عمر بن عبيد»، صدوق، الطبقة الثامنة، ت 185 هـ.
(g) MURSAL RELATION KEPT: the only non-thabit relation in this batch
is 5526's shaykh أنس بن مالك (mursal, per Yahya ibn Ma'in via
al-Dawraqi: «لم يسمع من أحد من أصحاب النبي صلى الله عليه وسلم» -
scout alert «إرساله عن أنس») - it is IN the fame-first keep list for
5526's shuyukh, so NO non-thabit relation is dropped by any trim
(verify341 step 5 asserts this). All dropped names are thabit and all
are documented by name in the cut alerts. Full untrimmed records are
archived to data/full_lists_archive/batch341_full.json BEFORE the
fame-first 6+6 trims.
(h) 4941's irsal is in his hadith, not his hearing from his shaykh:
Taqrib «مجهول أرسل شيئا» - the irsal is in the marfu' hadith via
Kharija ibn Zayd, so his shaykh خارجة بن زيد بن ثابت is thabit (scout
alert «إرساله»).
(i) 4943's father is narrator 5009 (عبد الواحد بن قيس) - documented in
the scout alert «أبوه», not a box relation.
(j) FAME-FIRST trims: chain members always kept; the nine trimmed
records are 5525 (shuyukh 8->6, talamid 13->6), 5526 (15+14->6+6,
mursal أنس kept), 5529 (11+13->6+6), 5530 (talamid 7->6), 5531
(8+9->6+6), 5534 (20+27->6+6), 5535 (talamid 17->6), 5537 (shuyukh
8->6), 5538 (shuyukh 9->6).
(k) 4948's «مولى لابن الأسقع» is an unnamed shaykh as al-Mizzi wrote
him - dropped by the fame-first trim of 5538's shuyukh and documented
by name in the cut alert; preserved in the full archive.
(l) NO COUNT ERRORS: every «القائمتان» alert matches its JSON lists
exactly.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUTS = (BASE + 'data/scout_ahead/scout_4923-4954.json',)

NUM = {  # entry: (TK, IW, Shamela page) -- corrected live-heads map
    4932: (4269, 5338, 340), 4933: (4270, 5339, 340),
    4934: (4271, 5340, 340), 4935: (4272, 5342, 341),
    4936: (4273, 5343, 341), 4937: (4274, 5344, 341),
    4938: (4275, 5345, 341), 4939: (4276, 5346, 341),
    4941: (4278, 5348, 341), 4942: (4279, 5349, 341),
    4943: (4280, 5350, 341), 4944: (4281, 5351, 341),
    4946: (4283, 5353, 341), 4947: (4285, 5356, 341),
    4948: (4286, 5358, 342), 4949: (4287, 5359, 342),
}
OFF = {  # entry: (TK offset, IW offset) -- shifts at breaks 298/299/300/301
    4932: (663, 1069), 4933: (663, 1069), 4934: (663, 1069),
    4935: (663, 1070), 4936: (663, 1070), 4937: (663, 1070),
    4938: (663, 1070), 4939: (663, 1070), 4941: (663, 1070),
    4942: (663, 1070), 4943: (663, 1070), 4944: (663, 1070),
    4946: (663, 1070), 4947: (662, 1071),
    4948: (662, 1072), 4949: (662, 1072),
}
ORDER = [4932, 4933, 4934, 4935, 4936, 4937, 4938, 4939,
         4941, 4942, 4943, 4944, 4946, 4947, 4948, 4949]
N0 = 5524

# `full` corrections to the norm file (tmp/taqrib_norm.txt): NONE in this
# batch - all 16 scout `full` fields match the norm verbatim (body tokens
# + narration-symbol sequence, checked by the assembler with the
# verify340 parser).
FULL_FIX = {}

NAME_FIX = {}  # no name fix - see decision (b) above

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # (after the relation-prefix strip); chain members always kept;
          # 4934's mursal shaykh أنس بن مالك is KEPT (decision (g))
 4933: {'shuyukh': ['أنس بن مالك', 'سعيد بن جبير',
                    'عبد الله بن أبي أوفى',
                    'عبد الله بن يعلى بن مرة الثقفي',
                    'عرفجة بن عبد الله الثقفي', 'المنهال بن عمرو'],
        'talamid': ['إسرائيل بن يونس', 'جرير بن عبد الحميد',
                    'سفيان الثوري', 'عباد بن العوام',
                    'عبد الرحمن بن عبد الله المسعودي',
                    'مروان بن معاوية الفزاري']},
 4934: {'shuyukh': ['أنس بن مالك', 'سالم بن عبد الله بن عمر',
                    'سعيد بن أبي هلال', 'محمد بن كعب القرظي',
                    'هشام بن عروة', 'أبو سلمة بن عبد الرحمن'],
        'talamid': ['إسماعيل بن عياش', 'بشر بن المفضل',
                    'عبد الله بن لهيعة', 'عيسى بن يونس',
                    'الليث بن سعد', 'يونس بن يزيد الأيلي']},
 4937: {'shuyukh': ['سليمان الأعمش', 'عمار الدهني', 'محمد بن جحادة',
                    'محمد بن عبد الرحمن بن أبي ليلى',
                    'منصور بن المعتمر', 'يحيى بن سعيد الأنصاري'],
        'talamid': ['إبراهيم بن مهدي المصيصي', 'الحسن بن عرفة',
                    'داود بن رشيد', 'سريج بن يونس',
                    'عثمان بن أبي شيبة', 'يحيى بن معين']},
 4938: {'talamid': ['إسحاق بن حازم المدني', 'سفيان الثوري',
                    'سفيان بن عيينة', 'شبل بن عباد المكي',
                    'عبد الملك بن جريج', 'هشيم بن بشير']},
 4939: {'shuyukh': ['إبراهيم بن المنذر الحزامي',
                    'سعيد بن كثير بن عفير',
                    'عبد العزيز بن عمران بن أيوب بن مقلاص',
                    'عمرو بن خالد الحراني',
                    'يحيى بن عبد الله بن بكير', 'يوسف بن عدي'],
        'talamid': ['النسائي',
                    'أحمد بن الحسن بن إسحاق بن عتبة الرازي',
                    'أبو جعفر أحمد بن محمد بن سلامة الطحاوي',
                    'أبو القاسم سليمان بن أحمد الطبراني',
                    'عبد الله بن جعفر بن الورد',
                    'يحيى بن محمد بن صاعد']},
 4943: {'shuyukh': ['عبد الرحمن بن عمرو الأوزاعي', 'مالك بن أنس',
                    'سعيد بن عبد العزيز',
                    'عبد الرحمن بن يزيد بن جابر',
                    'يحيى بن الحارث الذماري', 'أبو إسحاق الفزاري'],
        'talamid': ['إسحاق بن راهويه',
                    'عبد الرحمن بن إبراهيم دحيم', 'هشام بن عمار',
                    'أبو مسهر عبد الأعلى بن مسهر', 'صفوان بن صالح',
                    'سليمان بن عبد الرحمن الدمشقي']},
 4944: {'talamid': ['أحمد بن الحسن بن خراش',
                    'أحمد بن منصور الرمادي', 'أحمد بن يوسف السلمي',
                    'عباس بن محمد الدوري', 'علي بن المديني',
                    'محمد بن إسماعيل البخاري']},
 4947: {'shuyukh': ['إسحاق بن يحيى بن طلحة بن عبيد الله',
                    'سعيد بن عبد الرحمن الجمحي',
                    'عبد الأعلى بن عبد الله بن أبي فروة',
                    'عبيد الله بن عمر العمري',
                    'عثمان بن عمر بن موسى التيمي',
                    'يونس بن يزيد الأيلي']},
 4948: {'shuyukh': ['السائب بن يزيد', 'عبد الله بن عباس',
                    'عبيد الله بن عياض', 'نافع بن جبير بن مطعم',
                    'أبو سلمة بن عبد الرحمن', 'يحيى بن يعمر']},
}

# alerts to add
ALERTS_ADD = {
 4935: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة وهم بلا رقم ترجمة في التقريب في '
                 'إسلام ويب وهي الكسر 298، 5341 عمر بن عبد الرحمن بن '
                 'أمية الثقفي وهم إنما هو عمرو بن عبد الرحمن، ولما '
                 'كانت الصفحة بلا رقم في التهذيب تحركت إسلام ويب '
                 'فصارت تساوي الترجمة زائد 1070'}],
 4947: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحتا كسر في إسلام ويب، 5354 إحالة '
                 'عمر بن عثمان بن عبد الرحمن بن سعيد بن يربوع إلى '
                 'ترجمة عمرو بن عثمان وهي الكسر 299، و5355 عمر بن '
                 'عثمان بن عفان ترجمة المزي 4284 وسطر التقريب فيه بلا '
                 'رقم صوابه عمرو وهي الكسر 300، ولما كانت 5355 مرقمة '
                 'في التهذيب صارت الترجمة تساوي المدخل ناقص 662، '
                 'وتقدمت إسلام ويب فصارت تساوي الترجمة زائد 1071'}],
 4948: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة إحالة في إسلام ويب وهي الكسر '
                 '301، 5357 عمر بن عروة بن الزبير إحالة إلى ترجمة '
                 'عمر بن عبد الله بن عروة المدخل 4931، فتقدمت إسلام '
                 'ويب وصارت تساوي الترجمة زائد 1072'}],
}

# numbering-note suffixes (adjacent covered/breaks in range)
NOTE_SUFFIX = {
 4932: '، وقبلها المدخل 4931 مادة الدفعة 340، وبعدها صفحة وهم 5341 '
       'وهي الكسر 298',
 4933: '، وقبلها صفحة وهم 5341 وهي الكسر 298',
 4934: '، وبعدها صفحة وهم 5341 وهي الكسر 298',
 4935: '، وقبلها صفحة وهم 5341 وهي الكسر 298',
 4936: '',
 4937: '',
 4938: '',
 4939: '، وبعدها المدخل 4940 مغطى بالسجل 718',
 4941: '، وقبلها المدخل 4940 مغطى بالسجل 718',
 4942: '، وقبلها المدخل 4940 مغطى بالسجل 718',
 4943: '',
 4944: '، وبعدها المدخل 4945 مغطى بالسجل 1108',
 4946: '، وقبلها المدخل 4945 مغطى بالسجل 1108، وبعدها صفحتا كسر 5354 '
       'و5355 وهما الكسران 299 و300',
 4947: '، وقبلها صفحتا كسر 5354 و5355 وهما الكسران 299 و300، وبعدها '
       'صفحة إحالة 5357 وهي الكسر 301',
 4948: '، وقبلها صفحة إحالة 5357 وهي الكسر 301، وبعدها المدخل 4950 '
       'مادة الدفعة 342',
 4949: '، وقبلها صفحة إحالة 5357 وهي الكسر 301، وبعدها المدخل 4950 '
       'مادة الدفعة 342',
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

with open(BASE + 'data/full_lists_archive/batch341_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch341.json', 'w', encoding='utf-8') as f:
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

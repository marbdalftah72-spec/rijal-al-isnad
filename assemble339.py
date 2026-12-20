# -*- coding: utf-8 -*-
"""Assemble batch 339 from scout drafts scout_4859-4890.json (entry 4890)
and scout_4891-4922.json (entries 4891-4908). 16 new narrators (5492-5507)
= Taqrib entries 4890, 4891, 4892, 4894, 4895, 4896, 4897, 4898, 4899,
4900, 4901, 4902, 4905, 4906, 4907, 4908 in entry order; in range
4890-4908: 3 covered (4893 عمر بن ذر <- 939 batch58, 4903 عمر بن سعد بن
أبي وقاص <- 605 batch38, 4904 عمر بن سعد بن عبيد الحفري <- 1215 batch75
- all three verified by the assembler directly in their batch files:
name + rank + tabaqa + death match) + 0 deferred by name + breaks
290-296 (see (f) below); next break 297; next name-deferral #174.
Resume batch 340 from entry 4909.
CORRECTED LIVE-HEADS MAP (browser task, new Islamweb library
islamweb.net/ar/library/content/1001/ pages 5289-5314, 13:44-13:47 EET,
no block/captcha/rate-limit on any page; CONFIRMED, scout's computed IW
numbers NOT used): IW 5289 = TK 4227 (4890), 5290 = 4228 (4891), 5291 =
4229 (4892), 5292 = 4230 (4893 covered), 5293 = 4231 (4894), 5294 =
referral عمر بن ربيعة (break 290), 5295 = referral عمر بن الرماح
(break 291), 5296 = 4232 (4895), 5297 = 4233 (4896), 5298 = 4234
(4897), 5299 = 4235 (4898), 5300 = 4236 (4899), 5301 = referral عمر بن
سالم أبو عثمان (break 292), 5302 = 4237 (4900), 5303 = 4238 (4901),
5304 = 4239 (4902), 5305 = 4240 (4903 covered), 5306 = 4241 (4904
covered), 5307 = referral عمر بن سعد أبو كبشة (break 293), 5308 = WAHM
عمر بن سعد الكلاعي (break 294), 5309 = 4242 (4905), 5310 = 4243
(4906), 5311 = 4244 (4907), 5312 = WAHM عمر بن سفيان (break 295),
5313 = referral عمر بن أبي سفيان (break 296), 5314 = 4245 (4908).
TK = entry - 663 throughout; IW = TK + 1062 at 4890, then +1064 from
4895, +1065 from 4900, +1067 from 4905, +1069 from 4908. Shamela
book/8609 pp. 338-339 confirm the entry sequence 4890-4908 in order
(printed 412-413).
DECISIONS (assembler):
(a) SHAMELA PROSE TABLE ERRORS AGAIN (browser task's own table, NOT the
live pages - same failure mode as batches 337-338): its table gave wrong
ranks/tabaqa for SEVEN entries - 4901 «صدوق من السادسة» (norm: مقبول من
الرابعة), 4902 «ثقة من الثالثة» (norm: مقبول من الثالثة), 4903 «ثقة من
الثانية» (norm: صدوق من الثانية), 4904 «ثقة عابد من الثامنة» (norm: من
التاسعة), 4905 «ثقة من الخامسة» (norm: من السادسة), 4906 «ثقة من
السادسة» + symbols «بخ م ت س» (norm: من السابعة + «م د س»), 4907
«صدوق من السابعة» (norm: مجهول من السابعة). The assembler re-fetched
Shamela 8609/338 and /339 directly (browser.open text fetch, crawled
11:49-11:50 UTC): every entry 4890-4908 matches the norm file verbatim.
The norm file governs; the browser task's IW table IS corroborated (its
TK numbers match the scout JSON alerts entry by entry, and its seven
unnumbered-page quotes fit the arithmetic gaps + the Taqrib referral
lines).
(b) THREE `full` CORRECTIONS (scout vs norm file, all confirmed live on
Shamela 338-339 - the scout's `full` fields are NOT Taqrib-verbatim in
these three; see FULL_FIX): 4890 (scout «الزرقي الأنصاري المدني
قاضيها» and drops «ويقال ابن عبد الرحمن ابن خلدة»; norm: «ويقال ابن
عبد الرحمن ابن خلدة ... الأنصاري المدني قاضيها» with NO «الزرقي»);
4902 (scout «ابن عائذ» is the TK head; Taqrib says «عمر ابن سعد
المؤذن»); 4905 (scout adds «القرشي» from the TK head; norm has no
«القرشي»). The thirteen unchanged `full` fields match the norm
verbatim. Names keep the scout's TK-based forms (see (e) for 4895) -
the `name` field follows the TK head, the `full` field follows Taqrib
verbatim; the divergence is documented in the audit, not harmonized.
(c) `full` tofu: TWO bracket pairs, in 4892 «[مقبول]» and 4895
«[التغلبي]» - both Taqrib-verbatim, kept; FORBIDDEN_OK/BRACKET_OK
exceptions in verify339.py. Zero colons in this batch. `=` zero.
4895's `full` ends with the Arabic-Indic digit ٤ (renders FINE,
batch-257 precedent).
(d) hi=1 for all 16 (scout correct; chain[1] is the narrator in every
record; the assembler still replaces chain[hi] with the full name as in
batches 336-338, because 4895's chain[1] «عمر بن روبة التغلبي»
becomes the corrected name «عمر بن رؤبة التغلبي الشامي»).
(e) NAME FIX 4895: «روبة» -> «رؤبة» per the TK head (IW 5296 «عمر بن
رؤبة التغلبي الشامي الحمصي») - the scout's own alert «رسم اسمه»
documents the difference («رسمه المزي في رأس الترجمة رؤبة بالهمز
ورسمه التقريب روبة بلا»); the `name` field follows the TK head per
batch-338 decision (b); `full` keeps Taqrib «روبة».
(f) BREAKS 290-296 (project precedents: break 280 = wahm IW 5175,
break 284 = wahm IW 5252): IW 5294 referral «عمر بن ربيعة، أبو ربيعة
الإيادي. يأتي في الكنى» (break 290, offset +1062 -> +1064); IW 5295
referral «عمر بن الرماح، هو: عمر بن ميمون بن الرماح. يأتي» (break
291); IW 5301 referral «عمر بن سالم، أبو عثمان الأنصاري. يأتي في
الكنى» (break 292, offset -> +1065); IW 5307 referral «عمر بن سعد
أبو كبشة الأنماري. يأتي في الكنى» (break 293, offset -> +1067); IW
5308 wahm «ومن الأوهام: عمر بن سعد الكلاعي. روى عن: خالد بن معدان.
روى له الترمذي. كذا قال، وهو خطأ، إنما هو: بحير بن سعد. وقد تقدم»
(break 294); IW 5312 wahm «ومن الأوهام: عمر بن سفيان. عن: أبيه عن
عمر في اللقطة. وعنه: عمرو بن شعيب. روى له النسائي. هكذا وقع عنده في
بعض الروايات، والصواب: عمرو بن سفيان، وسيأتي» (break 295, offset ->
+1069); IW 5313 referral «عمر بن أبي سفيان الثقفي، ويقال: عمرو بن
أبي سفيان، وسيأتي» (break 296). Each Taqrib referral line on Shamela
338-339 is the same item, not a second break. Next break 297.
(g) MURSAL RELATIONS KEPT: the two non-thabit relations in this batch
are BOTH kept in their boxes - 4900 أسامة بن زيد (mursal, in the
shuyukh box) and 4902 النبي صلى الله عليه وسلم (mursal, in the
shuyukh box) - and neither record is trimmed at all, so NO non-thabit
relation is dropped by any trim. Dropped names are all documented by
name in the cut alerts. Full untrimmed records are archived to
data/full_lists_archive/batch339_full.json BEFORE the fame-first 6+6
trims.
(h) 4902's shaykh is the Prophet himself (mursal - the alert
«روايته عن النبي مرسلة»); the chain head is سعد القرظ, not the
Prophet. 4900's mursal shaykh أسامة بن زيد is likewise in the box
only; the chain head is جعفر بن عمرو بن حريث.
(i) 4908 NORM-DUMP POLLUTION: the parsed norm entry for 4908 carries
a trailing displaced fragment «صلى الله عليه وسلم صحابي صغير أمه»
which belongs to entry 4909 (عمر بن أبي سلمة ... «صحابي صغير أمه أم
سلمة») - batch-266 fragmentation precedent; the scout `full` («مولى
أم سلمة صدوق من الثالثة د ت») matches the live Shamela 339 line
verbatim; no fix. The verify script's token-subset check is unaffected
(the fragment only ADDS tokens to the norm entry).
(j) 4897's IW head reads literally «عمر بن زكريا بن أبي زائدة» while
the page body says «أخو زكريا بن أبي زائدة» (browser task re-opened
and magnified the first line to confirm) - the name stays «عمر بن أبي
زائدة» (Taqrib + TK body); documented, not harmonized.
(k) FAME-FIRST trims: chain members always kept; the six trimmed
records are 4891 (19+21), 4892 (4+7 talamid only), 4894 (5+19 talamid
only), 4896 (5+12 talamid only), 4897 (11+23), 4905 (16+18).
(l) NO COUNT ERRORS: every «القائمتان» alert matches its JSON lists
exactly (4905 has break alerts instead of a count alert; its lists
are 16+18 in the JSON).
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUTS = (BASE + 'data/scout_ahead/scout_4859-4890.json',
          BASE + 'data/scout_ahead/scout_4891-4922.json')

NUM = {  # entry: (TK, IW, Shamela page) -- corrected live-heads map
    4890: (4227, 5289, 338), 4891: (4228, 5290, 338),
    4892: (4229, 5291, 338), 4894: (4231, 5293, 338),
    4895: (4232, 5296, 338), 4896: (4233, 5297, 338),
    4897: (4234, 5298, 338), 4898: (4235, 5299, 338),
    4899: (4236, 5300, 338), 4900: (4237, 5302, 338),
    4901: (4238, 5303, 339), 4902: (4239, 5304, 339),
    4905: (4242, 5309, 339), 4906: (4243, 5310, 339),
    4907: (4244, 5311, 339), 4908: (4245, 5314, 339),
}
OFF = {  # entry: (TK offset, IW offset)
    4890: (663, 1062), 4891: (663, 1062), 4892: (663, 1062),
    4894: (663, 1062), 4895: (663, 1064), 4896: (663, 1064),
    4897: (663, 1064), 4898: (663, 1064), 4899: (663, 1064),
    4900: (663, 1065), 4901: (663, 1065), 4902: (663, 1065),
    4905: (663, 1067), 4906: (663, 1067), 4907: (663, 1067),
    4908: (663, 1069),
}
ORDER = [4890, 4891, 4892, 4894, 4895, 4896, 4897, 4898, 4899, 4900,
         4901, 4902, 4905, 4906, 4907, 4908]
N0 = 5492

# `full` corrections to the norm file (tmp/taqrib_norm.txt), each confirmed
# live on Shamela 8609/336-338 by the assembler; the scout's versions are
# documented in the audit log. Unchanged entries are not listed.
FULL_FIX = {
 4890: 'عمر ابن خلدة ويقال ابن عبد الرحمن ابن خلدة بفتح المعجمة وسكون اللام الأنصاري المدني قاضيها ثقة من الثالثة د ق',
 4902: 'عمر ابن سعد المؤذن أخو عمار مقبول من الثالثة ق',
 4905: 'عمر ابن سعيد ابن أبي حسين النوفلي المكي ثقة من السادسة خ م مد ت س ق',
}

NAME_FIX = {  # name follows the TK head (batch-338 decision (b))
 4895: 'عمر بن رؤبة التغلبي الشامي',
}

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # (after the relation-prefix strip); chain members always kept
 4891: {'shuyukh': ['عوف الأعرابي', 'يونس بن عبيد',
                    'علي بن زيد بن جدعان', 'عطاء الخراساني',
                    'عبد الكريم أبو أمية البصري',
                    'محمد بن عمرو بن علقمة'],
        'talamid': ['محمد بن بشار بندار', 'عمرو بن علي الفلاس',
                    'خليفة بن خياط',
                    'هشام بن عبد الملك الطيالسي أبو الوليد',
                    'حبان بن هلال', 'محمد بن المثنى أبو موسى']},
 4892: {'talamid': ['إسحاق بن إبراهيم الفراديسي أبو النضر',
                    'سليمان بن عبد الرحمن الدمشقي',
                    'عبد الأعلى بن مسهر الغساني أبو مسهر',
                    'هشام بن عمار', 'الوليد بن مسلم',
                    'يحيى بن حمزة الحضرمي القاضي']},
 4894: {'talamid': ['عبد الله بن المبارك', 'عبد الرزاق بن همام',
                    'وكيع بن الجراح', 'أبو نعيم الفضل بن دكين',
                    'أبو يوسف القاضي', 'أبو معاوية الضرير']},
 4896: {'talamid': ['يحيى بن يحيى النيسابوري', 'أحمد بن عبدة الضبي',
                    'معلى بن أسد العمي', 'يحيى بن حسان التنيسي',
                    'إبراهيم بن مهدي المصيصي',
                    'أيوب بن محمد الهاشمي']},
 4897: {'shuyukh': ['عامر الشعبي', 'قيس بن أبي حازم',
                    'عكرمة مولى ابن عباس', 'أبو إسحاق السبيعي',
                    'أبو بردة بن أبي موسى الأشعري',
                    'القاسم بن مخيمرة'],
        'talamid': ['عبد الرحمن بن مهدي', 'هشيم بن بشير',
                    'الضحاك بن مخلد أبو عاصم', 'مسلم بن إبراهيم',
                    'النضر بن شميل', 'إسحاق بن منصور السلولي']},
 4905: {'shuyukh': ['طاوس بن كيسان', 'عطاء بن أبي رباح',
                    'القاسم بن محمد بن أبي بكر', 'محمد بن المنكدر',
                    'عمرو بن شعيب', 'عبد الله بن أبي مليكة'],
        'talamid': ['سفيان الثوري', 'يحيى بن سعيد القطان',
                    'وهيب بن خالد', 'عبد الله بن داود الخريبي',
                    'أبو عاصم الضحاك بن مخلد', 'عبد الله بن المبارك']},
}

# alerts to add
ALERTS_ADD = {
 4895: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحتا إحالة بلا رقم ترجمة في إسلام ويب '
                 'وهما الكسران 290 و291، 5294 عمر بن ربيعة أبو ربيعة '
                 'الإيادي يأتي في الكنى، و5295 عمر بن الرماح هو عمر بن '
                 'ميمون بن الرماح يأتي، فصارت إسلام ويب تساوي الترجمة '
                 'زائد 1064 بعد أن كانت زائد 1062'}],
 4900: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة إحالة بلا رقم ترجمة في إسلام ويب '
                 'وهي الكسر 292، 5301 عمر بن سالم أبو عثمان الأنصاري '
                 'يأتي في الكنى، فصارت إسلام ويب تساوي الترجمة زائد '
                 '1065 بعد أن كانت زائد 1064'}],
 4905: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحتا إحالة ووهم بلا رقم ترجمة في '
                 'إسلام ويب وهما الكسران 293 و294، 5307 عمر بن سعد أبو '
                 'كبشة الأنماري يأتي في الكنى، و5308 ومن الأوهام عمر بن '
                 'سعد الكلاعي روى عن خالد بن معدان روى له الترمذي كذا '
                 'قال وهو خطأ إنما هو بحير بن سعد وقد تقدم، فصارت '
                 'إسلام ويب تساوي الترجمة زائد 1067 بعد أن كانت زائد '
                 '1065'}],
 4908: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحتا وهم وإحالة بلا رقم ترجمة في '
                 'إسلام ويب وهما الكسران 295 و296، 5312 ومن الأوهام '
                 'عمر بن سفيان عن أبيه عن عمر في اللقطة وعنه عمرو بن '
                 'شعيب روى له النسائي هكذا وقع عنده في بعض الروايات '
                 'والصواب عمرو بن سفيان وسيأتي، و5313 عمر بن أبي سفيان '
                 'الثقفي ويقال عمرو بن أبي سفيان وسيأتي، فصارت إسلام '
                 'ويب تساوي الترجمة زائد 1069 بعد أن كانت زائد 1067'}],
}

# numbering-note suffixes (adjacent covered/breaks in range)
NOTE_SUFFIX = {
 4890: '، وبعدها المدخل 4893 مغطى بالسجل 939',
 4891: '، وبعدها المدخل 4893 مغطى بالسجل 939',
 4892: '، وبعدها المدخل 4893 مغطى بالسجل 939',
 4894: '، وقبلها المدخل 4893 مغطى بالسجل 939، وبعدها صفحتا إحالة عمر '
       'بن ربيعة 5294 وهي الكسر 290 وعمر بن الرماح 5295 وهي الكسر 291',
 4895: '، وقبلها صفحتا إحالة عمر بن ربيعة 5294 وهي الكسر 290 وعمر بن '
       'الرماح 5295 وهي الكسر 291',
 4896: '، وقبلها صفحتا إحالة عمر بن ربيعة 5294 وهي الكسر 290 وعمر بن '
       'الرماح 5295 وهي الكسر 291',
 4897: '',
 4898: '',
 4899: '، وبعدها صفحة إحالة عمر بن سالم 5301 وهي الكسر 292',
 4900: '، وقبلها صفحة إحالة عمر بن سالم 5301 وهي الكسر 292، والمدخلان '
       '4903 و4904 مغطيان بالسجلين 605 و1215',
 4901: '، والمدخلان 4903 و4904 مغطيان بالسجلين 605 و1215',
 4902: '، وبعدها المدخلان 4903 و4904 مغطيان بالسجلين 605 و1215',
 4905: '، وقبلها المدخلان 4903 و4904 مغطيان بالسجلين 605 و1215، '
       'وصفحتا إحالة عمر بن سعد أبو كبشة 5307 وهي الكسر 293 ووهم عمر '
       'بن سعد الكلاعي 5308 وهي الكسر 294',
 4906: '، وقبلها صفحتا إحالة عمر بن سعد أبو كبشة 5307 وهي الكسر 293 '
       'ووهم عمر بن سعد الكلاعي 5308 وهي الكسر 294',
 4907: '، وقبلها صفحتا إحالة عمر بن سعد أبو كبشة 5307 وهي الكسر 293 '
       'ووهم عمر بن سعد الكلاعي 5308 وهي الكسر 294، وبعدها صفحة وهم '
       'عمر بن سفيان 5312 وهي الكسر 295 وصفحة إحالة عمر بن أبي سفيان '
       '5313 وهي الكسر 296',
 4908: '، وقبلها صفحة وهم عمر بن سفيان 5312 وهي الكسر 295 وصفحة إحالة '
       'عمر بن أبي سفيان 5313 وهي الكسر 296، وبعدها المدخل 4909 مادة '
       'الدفعة 340',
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

with open(BASE + 'data/full_lists_archive/batch339_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch339.json', 'w', encoding='utf-8') as f:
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

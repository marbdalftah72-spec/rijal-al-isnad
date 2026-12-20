# -*- coding: utf-8 -*-
"""Assemble batch 338 from scout draft scout_4859-4890.json (entries
4871-4889). 16 new narrators (5476-5491) = Taqrib entries 4871, 4872,
4873, 4875, 4876, 4877, 4878, 4879, 4881, 4882, 4883, 4884, 4885, 4886,
4887, 4889 in entry order; in range 4871-4889: 3 covered (4874 عمر بن
حبيب بن محمد العدوي <- 1243 batch77, 4880 عمر بن حفص بن غياث <- 1376
batch85, 4888 عمر بن الخطاب الفاروق <- 258 batch17 - all three verified
by the assembler directly in their batch files: name + rank + tabaqa +
death match) + 0 deferred by name + breaks 285-289 (see (f) below);
next break 290; next name-deferral #174. Resume batch 339 from entry
4890.
CORRECTED LIVE-HEADS MAP (browser task, new Islamweb library
islamweb.net/ar/library/content/1001/ pages 5266-5288, 12:48-12:54 EET,
no block/captcha/rate-limit on any page; CONFIRMED, scout's computed IW
numbers NOT used): IW 5266 = referral عمر بن جاوان (break 285); 5267 =
TK 4209 (4872), 5268 = 4210 (4873), 5269 = 4211 (4874 covered), 5270 =
4212 (4875), 5271 = WAHM عمر بن الحسن بن إبراهيم (break 286), 5272 =
4213 (4876), 5273 = 4214 (4877), 5274 = 4215 (4878), 5275 = 4216
(4879), 5276 = 4217 (4880 covered), 5277 = 4218 (4881), 5278 = 4219
(4882), 5279 = 4220 (4883), 5280 = WAHM عمر بن الحكم السلمي (break
287), 5281 = 4221 (4884), 5282 = 4222 (4885), 5283 = 4223 (4886), 5284
= referral عمر بن حية (break 288), 5285 = referral عمر بن أبي خثعم
(break 289), 5286 = 4224 (4887), 5287 = 4225 (4888 covered), 5288 =
4226 (4889). TK = entry - 663 throughout; IW = TK + 1057 at 4871, then
+1058 from 4872, +1059 from 4876, +1060 from 4884, +1062 from 4887.
Shamela book/8609 pp. 336-338 confirm the entry sequence 4871-4890 in
order (printed 410-412).
DECISIONS (assembler):
(a) SHAMELA PROSE SUMMARY ERRORS AGAIN (browser task's own summary,
NOT the live pages - same failure mode as batch 337 decision (b)): its
prose gave 4872 as «عمر ابن جعثم ابن عاهان ويقال ابن جعثم القرشي
ويقال اليحصبي الحمصي» and abbreviated most entries (dropping the
dabt phrases, «مولاهم» in 4876, «بمهملة مكسورة بعدها موحدة» in 4887,
«في شوال» in 4889). The assembler re-fetched Shamela 8609/336, 337,
338 directly (browser.open text fetch, crawled 10:59-11:00 UTC): every
entry 4871-4890 matches the norm file verbatim. The norm file governs;
the browser task's IW table IS corroborated (its TK numbers match the
scout JSON alerts entry by entry, and its five unnumbered-page quotes
fit the arithmetic gaps + the Taqrib referral lines).
(b) TEN `full` CORRECTIONS (scout vs norm file, all confirmed live on
Shamela 336-338 - the scout's `full` fields are NOT Taqrib-verbatim
in these ten; see FULL_FIX): 4876 (scout invented the dabt «بضم
الجيم وفتح الميم بعدها مهملة» and the symbols «م قد»; norm: «مولاهم»
+ «م ف»); 4877 (scout added «بمهملة وموحدة مصغر» + «أبو الحسن» +
«مات في حدود سنة خمسين ومائتين»; norm: «مات في حدود الخمسين»);
4878 (scout «ابن عائذ» is the TK head; Taqrib says «القرظ»); 4879
(scout dabt «بفتح الواو وتشديد المهملة وآخره موحدة» + «الحمصي» +
«ومائتين»; norm: «بضم الواو بعدها مهملة خفيفة وبموحدة» + «مات سنة
ست وأربعين»); 4882 (scout «الحجازي» + «ومائة»; norm: «المدني» +
«مات سنة سبع عشرة»); 4884 (scout «العدوي» + symbols missing «ت»;
norm: «العمري» + «خت م د ت ق»); 4885 (scout DROPPED the bracketed
«[وقيل: عمرو]» - restored, Taqrib-verbatim, tofu brackets + colon);
4886 (scout dropped «بالتحتانية» - restored); 4887 (scout added
«أبو حفص» and dropped «بمهملة مكسورة بعدها موحدة»); 4889 (scout
«وسكون الفوقانية» + «أبو حفص» + «ومائتين», dropped «في شوال» +
«بقاف ومعجمة مصغر»; norm governs). The six unchanged `full` fields
(4871, 4872, 4873, 4875, 4881, 4883) match the norm verbatim.
Names keep the scout's TK-based forms («الحجازي» in 4882, «العدوي»
in 4884, «الحمصي» in 4879, «أبو حفص» in 4887/4889) - the `name`
field follows the TK head, the `full` field follows Taqrib verbatim;
the divergence is documented in the audit, not harmonized.
(c) `full` tofu: ONE bracket pair + ONE colon, both in 4885
(«[وقيل: عمرو]» - Taqrib-verbatim, kept; FORBIDDEN_OK/COLON_OK
exceptions in verify338.py). Zero other brackets/colons in this
batch. 4872's `full` has no brackets. `=` zero.
(d) hi=1 for all 16 (scout correct; chain[1] is the narrator in every
record; the assembler still replaces chain[hi] with the full name as
in batches 336-337, because 4872/4876/4878/4879/4883/4887/4889
chain[1] use abbreviated names).
(e) No Prophet in any chain head here; 4886's chain head is Umm
al-Darda (a woman Companion, scout's documented design; her
shaykh-status alert «طريق مخبر» kept, and مخبر is mukhtalaf - kept
in the box, no trim on that record anyway).
(f) BREAKS 285-289 (project precedents: break 280 = wahm IW 5175,
break 284 = wahm IW 5252): IW 5266 referral «عمر بن جاوان، ويقال:
عمرو بن جاوان. يأتي فيمن اسمه عمرو» (break 285, offset +1057 ->
+1058); IW 5271 wahm «ومن الأوهام: عمر بن الحسن بن إبراهيم... وهو
وهم قبيح وتخليط فاحش إنما هو محمد بن الحسين بن إبراهيم وهو ابن
إشكاب. وسيأتي» (break 286, offset -> +1059); IW 5280 wahm «ومن
الأوهام: عمر بن الحكم السلمي... عن معاوية بن الحكم السلمي وهو
المحفوظ» (break 287, offset -> +1060); IW 5284 referral «عمر بن
حية، ويقال: عمرو بن حية. يأتي فيمن اسمه عمرو» (break 288 - NOTE
the spelling: IW says «حية», Shamela/Taqrib says «حنة بنون صوابه
عمرو» - a source-spelling difference, documented); IW 5285
referral «عمر بن أبي خثعم هو عمر بن عبد الله بن أبي خثعم. يأتي»
(break 289, offset -> +1062). Each Taqrib referral line on Shamela
336-337 is the same item, not a second break. Next break 290.
(g) FAME-FIRST trims: chain members always kept; the two non-thabit
relations in this batch are BOTH kept in their boxes (4872 شريق
الهوزني mukhtalaf - kept in the 6; 4886 مخبر mukhtalaf - no trim
on that record) - so NO non-thabit relation is dropped by any
trim. Dropped names are all documented by name in the cut alerts.
Full untrimmed records are archived to
data/full_lists_archive/batch338_full.json BEFORE the fame-first 6+6
trims.
(h) BOX-NAME RELATION PREFIXES (batch-328 convention): «أبوه»/«جده»/
«عمه»/«ابن أخيه»/«ابن ابن أخيه» are stripped from box names so the
box matches the chain spelling (4877 «أبوه حفص بن صبيح الشيباني»
-> «حفص بن صبيح الشيباني»; 4878 «أبوه حفص بن عمر بن سعد» ->
«حفص بن عمر بن سعد» and «جده عمر بن سعد المؤذن» -> «عمر بن سعد
المؤذن» - the latter IS the chain head; 4883 «ابن أخيه جعفر بن عبد
الله بن الحكم» -> «جعفر بن عبد الله بن الحكم» and «ابن ابن أخيه
عبد الحميد بن جعفر» -> «عبد الحميد بن جعفر» - the latter IS the
chain tail; 4884 «عمه سالم بن عبد الله بن عمر» -> «سالم بن عبد
الله بن عمر» - the chain head). Alert-note prose keeps the prefixed
forms (e.g. 4878's «أبوه في الكتاب» alert).
(i) SCOUT COUNT ERROR: 4889's «القائمتان» alert says «31 شيخا» but
the JSON lists 30 shuyukh names - the list governs, the count is
wrong by one; documented in the audit. (The alert is replaced by
the cut alert anyway.)
(j) 4878's alert claim verified: «أبوه حفص بن عمر بن سعد القرظ هو
الراوي 2791» - confirmed in batch170.json (حفص بن عمر بن سعد
القرظ المدني المؤذن، مقبول، الثالثة).
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4859-4890.json'

NUM = {  # entry: (TK, IW, Shamela page) -- corrected live-heads map
    4871: (4208, 5265, 336), 4872: (4209, 5267, 336),
    4873: (4210, 5268, 336), 4875: (4212, 5270, 337),
    4876: (4213, 5272, 337), 4877: (4214, 5273, 337),
    4878: (4215, 5274, 337), 4879: (4216, 5275, 337),
    4881: (4218, 5277, 337), 4882: (4219, 5278, 337),
    4883: (4220, 5279, 337), 4884: (4221, 5281, 337),
    4885: (4222, 5282, 337), 4886: (4223, 5283, 337),
    4887: (4224, 5286, 337), 4889: (4226, 5288, 338),
}
OFF = {  # entry: (TK offset, IW offset)
    4871: (663, 1057), 4872: (663, 1058), 4873: (663, 1058),
    4875: (663, 1058), 4876: (663, 1059), 4877: (663, 1059),
    4878: (663, 1059), 4879: (663, 1059), 4881: (663, 1059),
    4882: (663, 1059), 4883: (663, 1059), 4884: (663, 1060),
    4885: (663, 1060), 4886: (663, 1060), 4887: (663, 1062),
    4889: (663, 1062),
}
ORDER = [4871, 4872, 4873, 4875, 4876, 4877, 4878, 4879, 4881, 4882,
         4883, 4884, 4885, 4886, 4887, 4889]
N0 = 5476

# `full` corrections to the norm file (tmp/taqrib_norm.txt), each confirmed
# live on Shamela 8609/336-338 by the assembler; the scout's versions are
# documented in the audit log. Unchanged entries are not listed.
FULL_FIX = {
 4876: 'عمر ابن حسين ابن عبد الله الجمحي مولاهم أبو قدامة المكي ثقة من الرابعة م ف',
 4877: 'عمر ابن حفص ابن صبيح الشيباني البصري صدوق من الحادية عشرة مات في حدود الخمسين ت',
 4878: 'عمر ابن حفص ابن عمر ابن سعد القرظ المدني المؤذن فيه لين من السابعة ق',
 4879: 'عمر ابن حفص ابن عمر ابن سعد ابن مالك الحميري الوصابي بضم الواو بعدها مهملة خفيفة وبموحدة مقبول من صغار العاشرة مات سنة ست وأربعين د',
 4882: 'عمر ابن الحكم ابن ثوبان المدني صدوق من الثالثة مات سنة سبع عشرة وله ثمانون سنة خت م د س ق',
 4884: 'عمر ابن حمزة ابن عبد الله ابن عمر ابن الخطاب العمري المدني ضعيف من السادسة خت م د ت ق',
 4885: 'عمر ابن حوشب الصنعاني [وقيل: عمرو] مجهول من السابعة مد',
 4886: 'عمر ابن حيان بالتحتانية الدمشقي مجهول من السابعة ت',
 4887: 'عمر ابن الخطاب ابن زكريا الراسبي بمهملة مكسورة بعدها موحدة البصري مقبول من التاسعة ق',
 4889: 'عمر ابن الخطاب السجستاني بكسر المهملة والجيم وسكون المهملة بعدها مثناة نزيل الأهواز القشيري بقاف ومعجمة مصغر صدوق من الحادية عشرة مات في شوال سنة أربع وستين وقد قارب التسعين د',
}

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # (after the relation-prefix strip); chain members always kept
 4872: {'shuyukh': ['خالد بن معدان', 'زيد بن أبي أنيسة',
                    'عمرو بن قيس السكوني', 'راشد بن سعد',
                    'سليم بن عامر', 'شريق الهوزني']},
 4873: {'shuyukh': ['عمرو بن دينار', 'محمد بن مسلم بن شهاب الزهري',
                    'عطاء بن أبي رباح', 'إسماعيل بن أمية',
                    'عبد الله بن أبي نجيح', 'عبد الله بن كثير القارئ'],
        'talamid': ['سفيان بن عيينة', 'عبد الرزاق بن همام',
                    'مسلم بن خالد الزنجي', 'عتاب بن بشير الجزري',
                    'رباح بن زيد الصنعاني',
                    'سعد بن الصلت البجلي قاضي شيراز']},
 4877: {'shuyukh': ['عبد الرحمن بن مهدي', 'يحيى بن سعيد القطان',
                    'أبو عاصم الضحاك بن مخلد',
                    'أبو داود سليمان بن داود الطيالسي',
                    'عبد الله بن وهب', 'محمد بن عبد الله الأنصاري'],
        'talamid': ['الترمذي', 'محمد بن إسحاق بن خزيمة',
                    'أبو عروبة الحسين بن محمد الحراني',
                    'عمرو بن محمد بن بجير البجيري',
                    'أحمد بن عبد الكريم الزعفراني العسكري',
                    'علي بن عبد الله الفرغاني']},
 4879: {'talamid': ['أبو داود', 'أبو حاتم محمد بن إدريس الرازي',
                    'أبو بكر عبد الله بن أبي داود',
                    'أبو بكر أحمد بن عمرو بن أبي عاصم',
                    'أبو عروبة الحسين بن محمد الحراني',
                    'عمرو بن إسحاق بن إبراهيم بن العلاء الزبيدي']},
 4882: {'shuyukh': ['أبو هريرة', 'سعد بن أبي وقاص',
                    'عبد الله بن عمرو بن العاص', 'أبو سعيد الخدري',
                    'كعب بن مالك', 'أبو سلمة بن عبد الرحمن'],
        'talamid': ['يحيى بن أبي كثير', 'يحيى بن سعيد الأنصاري',
                    'محمد بن عمرو بن علقمة',
                    'محمد بن إبراهيم بن الحارث التيمي',
                    'سعيد بن أبي سعيد المقبري',
                    'شريك بن عبد الله بن أبي نمر']},
 4883: {'shuyukh': ['أبو هريرة', 'أنس بن مالك', 'جابر بن عبد الله',
                    'عبد الله بن عمرو بن العاص', 'كعب بن مالك',
                    'أم حبيبة بنت أبي سفيان']},
 4884: {'shuyukh': ['سالم بن عبد الله بن عمر', 'محمد بن كعب القرظي',
                    'أبو سهل نافع بن مالك بن أبي عامر',
                    'حصين بن مصعب', 'العباس بن عبد الرحمن بن ميناء',
                    'عمر بن هارون بن يزيد الزرقي']},
 4889: {'shuyukh': ['محمد بن يوسف الفريابي', 'أبو اليمان الحكم بن نافع',
                    'عبيد الله بن موسى', 'أبو عاصم الضحاك بن مخلد',
                    'سعيد بن الحكم بن أبي مريم المصري',
                    'عبد الله بن محمد النفيلي'],
        'talamid': ['أبو داود', 'أبو بكر أحمد بن عمرو بن أبي عاصم',
                    'أبو بكر أحمد بن عمرو بن عبد الخالق البزار',
                    'أبو بكر عبد الله بن أبي داود',
                    'عبدان بن أحمد الأهوازي',
                    'أبو سعيد أحمد بن محمد بن زياد ابن الأعرابي']},
}

# alerts to add
ALERTS_ADD = {
 4872: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة إحالة بلا رقم ترجمة في إسلام ويب '
                 'وهي الكسر 285، 5266 عمر بن جاوان ويقال عمرو بن جاوان '
                 'يأتي فيمن اسمه عمرو، فصارت إسلام ويب تساوي الترجمة '
                 'زائد 1058 بعد أن كانت زائد 1057'}],
 4876: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة وهم بلا رقم ترجمة في إسلام ويب '
                 'وهي الكسر 286، 5271 ومن الأوهام عمر بن الحسن بن '
                 'إبراهيم وهو وهم قبيح وتخليط فاحش إنما هو محمد بن '
                 'الحسين بن إبراهيم وهو ابن إشكاب، فصارت إسلام ويب '
                 'تساوي الترجمة زائد 1059 بعد أن كانت زائد 1058'}],
 4884: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة وهم بلا رقم ترجمة في إسلام ويب '
                 'وهي الكسر 287، 5280 ومن الأوهام عمر بن الحكم السلمي '
                 'عن النبي صلى الله عليه وسلم قصة الجارية والصواب '
                 'معاوية بن الحكم السلمي وهو المحفوظ، فصارت إسلام ويب '
                 'تساوي الترجمة زائد 1060 بعد أن كانت زائد 1059'}],
 4887: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحتا إحالة بلا رقم ترجمة في إسلام '
                 'ويب وهما الكسران 288 و289، 5284 عمر بن حية ويقال '
                 'عمرو بن حية يأتي فيمن اسمه عمرو، و5285 عمر بن أبي '
                 'خثعم هو عمر بن عبد الله بن أبي خثعم يأتي، فصارت '
                 'إسلام ويب تساوي الترجمة زائد 1062 بعد أن كانت زائد '
                 '1060، وفي التقريب تكتب حنة بنون لا حية'}],
}

# numbering-note suffixes (adjacent covered/breaks in range)
NOTE_SUFFIX = {
 4871: '، وبعدها صفحة إحالة عمر بن جاوان 5266 وهي الكسر 285، ثم '
       'المداخل 4872 و4873 و4875 مادة هذه الدفعة والمدخل 4874 مغطى '
       'بالسجل 1243',
 4872: '، وقبلها صفحة إحالة عمر بن جاوان 5266 وهي الكسر 285، والمدخل '
       '4874 مغطى بالسجل 1243',
 4873: '، وقبلها صفحة إحالة عمر بن جاوان 5266 وهي الكسر 285، والمدخل '
       '4874 مغطى بالسجل 1243',
 4875: '، وقبلها صفحة وهم عمر بن الحسن بن إبراهيم 5271 وهي الكسر 286، '
       'والمدخل 4880 مغطى بالسجل 1376',
 4876: '، وقبلها صفحة وهم عمر بن الحسن بن إبراهيم 5271 وهي الكسر 286، '
       'والمدخل 4880 مغطى بالسجل 1376',
 4877: '، والمدخل 4880 مغطى بالسجل 1376',
 4878: '، والمدخل 4880 مغطى بالسجل 1376',
 4879: '، والمدخل 4880 مغطى بالسجل 1376، وبعدها صفحة وهم عمر بن الحكم '
       'السلمي 5280 وهي الكسر 287',
 4881: '، وقبلها المدخل 4880 مغطى بالسجل 1376، وبعدها صفحة وهم عمر بن '
       'الحكم السلمي 5280 وهي الكسر 287',
 4882: '، وقبلها صفحة وهم عمر بن الحكم السلمي 5280 وهي الكسر 287',
 4883: '، وقبلها صفحة وهم عمر بن الحكم السلمي 5280 وهي الكسر 287',
 4884: '، وقبلها صفحة وهم عمر بن الحكم السلمي 5280 وهي الكسر 287، '
       'وبعدها صفحتا إحالة عمر بن حية 5284 وهي الكسر 288 وعمر بن أبي '
       'خثعم 5285 وهي الكسر 289، والمدخل 4888 مغطى بالسجل 258',
 4885: '، وقبلها صفحة وهم عمر بن الحكم السلمي 5280 وهي الكسر 287، '
       'وبعدها صفحتا إحالة عمر بن حية 5284 وهي الكسر 288 وعمر بن أبي '
       'خثعم 5285 وهي الكسر 289، والمدخل 4888 مغطى بالسجل 258',
 4886: '، وقبلها صفحة وهم عمر بن الحكم السلمي 5280 وهي الكسر 287، '
       'وبعدها صفحتا إحالة عمر بن حية 5284 وهي الكسر 288 وعمر بن أبي '
       'خثعم 5285 وهي الكسر 289، والمدخل 4888 مغطى بالسجل 258',
 4887: '، وقبلها صفحتا إحالة عمر بن حية 5284 وهي الكسر 288 وعمر بن أبي '
       'خثعم 5285 وهي الكسر 289، والمدخل 4888 مغطى بالسجل 258، '
       'وبعدها المدخل 4890 مادة الدفعة 339',
 4889: '، وقبلها المدخل 4888 مغطى بالسجل 258، وبعدها المدخل 4890 مادة '
       'الدفعة 339',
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

scout = json.load(open(SCOUT, encoding='utf-8'))
by_entry = {}
for r in scout:
    if r.get('status') == 'جديد' and r.get('entry') in ORDER:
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

with open(BASE + 'data/full_lists_archive/batch338_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch338.json', 'w', encoding='utf-8') as f:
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

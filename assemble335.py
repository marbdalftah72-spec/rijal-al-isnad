# -*- coding: utf-8 -*-
"""Assemble batch 335 from scout drafts scout_4795-4826.json (entries
4813-4826) and scout_4827-4858.json (entries 4827-4830). 16 new narrators
(5428-5443) = Taqrib entries 4813, 4814, 4815, 4816, 4817, 4818, 4819,
4820, 4821, 4823, 4824, 4826, 4827, 4828, 4829, 4830 in entry order;
in range 4813-4830: 2 covered-by-name deferrals already counted in the
334 survey (#170: 4822 عمار بن رزيق العامري [تمييز], #171: 4825 عمار بن
سعد التجيبي [تمييز]); 0 confirmed breaks; next break 281; next
name-deferral #172 (= 4835 عمار بن هارون المستملي [تمييز], live-confirmed
at TK 4173 / IW 5226 in the heads task below). Resume batch 336 from
entry 4831 (4831/4832 new, 4833 covered, 4834 new, 4835 deferred #172,
4836 covered - see scout_4827-4858.json).
Six researchers (R4/R5/R6 of batch 334) read the Taqrib texts on Shamela
8609/332-334 in full; the scout `full` texts match the live Taqrib text
verbatim except the NINE corrections applied below (all confirmed live by
the researchers AND against tmp/taqrib_norm.txt lines 9293-9328, read by
the assembler). LIVE HEADS (browser tasks, new Islamweb library
islamweb.net/ar/library/content/1001/): IW 5185-5217 (batch 334 run, 33
pages) confirmed TK 4132-4164, IW = TK + 1053, no break 281 in range,
[tamyiz] live at TK 4160 (IW 5213, 4822) and TK 4163 (IW 5216, 4825), TK
4156 in IW 5209 «علي، غير منسوب» numbered (offset break to entry - 662
at 4819 confirmed, not claimed); IW 5218-5227 (this run, 10:55-10:59 EET,
10 pages) confirmed TK 4165-4174 fully sequential, no gap, no repeat, no
referral/wahm/separator page, IW - TK = 1053 in all ten, names as
expected, [tamyiz] in ONE page only as expected: TK 4173 (IW 5226, entry
4835) - so deferral #172 is live-confirmed; tails confirm «بلا نص» for
the hadith of 4827 (ends «وقد كتبنا حديثه في ترجمة الزبيب بن ثعلبة»),
4829 (ends with the Ibn Hibban mention + «روى له الجماعة سوى
البخاري») and 4830 (ends with the Ibn Hibban mention). So ALL TK/IW
numbers of batch 335 are live-confirmed now.
TK = entry - 663 through 4818, then - 662 from 4819 (TK 4156 «علي غير
منسوب» numbered with no Taqrib entry); IW = TK + 1053 throughout.
BREAK 280 = IW 5175 (wahm page, no numbered tarjama) is SETTLED (audit
333). IW 5147 separator question is SETTLED (pure separator, not a
break) - do not reopen.
DECISIONS (assembler, live-verified where stated):
(a) `full` corrections (verbatim Taqrib, live Shamela 332/333 + norm dump):
4816 «بضم [الصاد] المهملة» (brackets are literal Taqrib text - keep,
tofu at render level); 4817 «أبي زياد» NOT «أبي هلال» (record name stays
«أبي هلال» as in al-Mizzi, with a khilaf alert); 4819 add «سنة» before
final «س»; 4820 add «ومائتين» after «ستين»; 4821 add «بتقديم الراء
مصغر» after «رزيق»; 4823 add «بفتح القاف والراء بعدها ظاء معجمة» after
«القرظ»; 4824 add «بمهملة مفتوحة ثم لام ساكنة بعدها هاء مفتوحة» after
«السلهمي», add «وسلهم من مراد» after «المصري», add «وقد» before «أرسل»;
4826 add «بالمعجمة ثم الموحدة» after «الضبي», add «إلا أنه» before
«قديم الموت», add «[ومائة]» after «الستين» (literal brackets - keep);
4829 `full` kept verbatim INCLUDING its colon «[ويقال: مولى بني
الحارث]» and brackets «[أبو عمرو]» (Taqrib text, live Shamela 334 +
norm dump; colon/tofu at render level - validate_batch.py carries the
(5442, 'full', ':') exception on the 4244/4254 precedent).
(b) Deaths: 4817 «مات سنة بضع عشرة ومائة» (Taqrib wording; scout field
empty); 4826 «بعد 160 هـ» (scout field empty; recorded verbatim as
ordered in the 334 survey).
(c) 4813: al-Mizzi merged al-Bukhari's shaykh and the صاحب الطعام shaykh
of al-Mahamili in one tarjama - lists kept as-is WITH the scout's
تفريق الخطيب alert (already present).
(d) 4817: record name «أبي هلال» (al-Mizzi) vs `full` «أبي زياد»
(Taqrib) with a dedicated khilaf alert (added below).
(e) 4818: no separate record under «سهل أبو الأسد» - record 2239
(بكير بن وهب الجزري, batch139) lists BOTH names among his talamid
(«سهل أبو الأسد», «علي أبو الأسد», «أبو صالح الحنفي») - added as an
alert below; the scout's «اسمه وكنيته» alert stays.
(f) 4814: three of the trimmed talamid (شريك بن عبد الله بن أبي نمر،
أبو طوالة، نعيم المجمر) stay in the aqran field (already there in the
scout) - a dedicated alert below preserves the fact after the
«القائمتان» alert is replaced by the cut alert.
(g) 4819: the offset break (TK 4156 علي غير منسوب, no Taqrib entry) is
preserved as a dedicated alert (the scout's numbering alert is replaced
by the computed numbering note).
(h) FAME-FIRST trims: the researchers' keeps are re-ordered by fame
(PLAN.md: القطع 6+6 الأشهر أولا) where they drop famous names for
obscure ones; chain members and mursal/mukhtalaf relations are always
kept: 4816 حفص بن سليمان + هارون بن عبد الله الحمال; 4817 عبيد الله بن
زحر; 4819 سلمة بن الفضل + النسائي; 4820 سفيان بن عيينة + النسائي; 4821
منصور بن المعتمر + يحيى بن آدم; 4824 عبد الله بن لهيعة; 4826 سفيان
الثوري + عبد الله بن المبارك; 4829 عبد الله بن عباس + حماد بن سلمة +
علي بن أبي طالب (mursal); 4830 الحسن البصري + روح بن عبادة. Mursal /
mukhtalaf kept in boxes: ركانة بن عبد يزيد mursal (4815), أبو صالح
الحنفي mukhtalaf (4818), النبي ﷺ mursal + عمر بن حفص mukhtalaf (4823),
عمر بن الخطاب mursal (4824), علي بن أبي طالب mursal (4829).
Full untrimmed records are archived to data/full_lists_archive/
batch335_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; no such prefix occurs in this batch's lists)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4795-4826.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4827-4858.json'

NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4813: (4150, 5203, 332), 4814: (4151, 5204, 332),
    4815: (4152, 5205, 332), 4816: (4153, 5206, 332),
    4817: (4154, 5207, 332), 4818: (4155, 5208, 332),
    4819: (4157, 5210, 333), 4820: (4158, 5211, 333),
    4821: (4159, 5212, 333), 4823: (4161, 5214, 333),
    4824: (4162, 5215, 333), 4826: (4164, 5217, 333),
    4827: (4165, 5218, 333), 4828: (4166, 5219, 333),
    4829: (4167, 5220, 334), 4830: (4168, 5221, 334),
}
OFF = {e: (663 if e <= 4818 else 662, 1053) for e in NUM}
ORDER = [4813, 4814, 4815, 4816, 4817, 4818, 4819, 4820, 4821, 4823,
         4824, 4826, 4827, 4828, 4829, 4830]
N0 = 5428

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # chain members + mursal/mukhtalaf are always kept
 4814: {'talamid': ['إسحاق بن عبد الله بن أبي طلحة', 'بكير بن الأشج',
                    'سعيد بن أبي هلال', 'سليمان بن بلال',
                    'محمد بن إسحاق بن يسار',
                    'يحيى بن علي بن يحيى بن خلاد']},
 4816: {'shuyukh': ['حفص بن سليمان الغاضري المقرئ', 'سليمان الأعمش',
                    'زكريا بن أبي زائدة', 'فطر بن خليفة',
                    'فضيل بن مرزوق', 'يونس بن أبي إسحاق'],
        'talamid': ['هارون بن عبد الله الحمال',
                    'أحمد بن أبي سريج الرازي',
                    'إسحاق بن بهلول التنوخي',
                    'الحسين بن علي بن يزيد الصدائي',
                    'عبد الرحمن بن محمد بن سلام الطرسوسي',
                    'محمد بن حرب النشائي الواسطي']},
 4817: {'talamid': ['عبيد الله بن زحر', 'بكر بن عمرو المعافري المصري',
                    'عثمان بن أبي العاتكة',
                    'محمد بن عبيد الله العرزمي الكوفي',
                    'يحيى بن الحارث الذماري',
                    'أبو فروة يزيد بن سنان الرهاوي']},
 4819: {'shuyukh': ['سلمة بن الفضل الأبرش', 'جرير بن عبد الحميد الرازي',
                    'عبد الله بن المبارك', 'أبو تميلة يحيى بن واضح',
                    'زافر بن سليمان', 'حميد بن عبد الرحمن الرؤاسي'],
        'talamid': ['النسائي', 'الحسن بن سفيان النسائي',
                    'يعقوب بن سفيان الفارسي', 'القاسم بن زكريا المطرز',
                    'أحمد بن سيار المروزي',
                    'عبدان بن محمد بن عيسى المروزي']},
 4820: {'shuyukh': ['سفيان بن عيينة', 'جرير بن عبد الحميد الرازي',
                    'يحيى بن سعيد القطان', 'يزيد بن هارون',
                    'أبو بكر بن عياش', 'عبد الوهاب بن عبد المجيد الثقفي'],
        'talamid': ['النسائي', 'ابن ماجه', 'عبد الرحمن بن أبي حاتم',
                    'محمد بن جرير الطبري', 'أبو بكر عبد الله بن أبي داود',
                    'أبو بكر أحمد بن عمرو بن أبي عاصم']},
 4821: {'shuyukh': ['منصور بن المعتمر', 'سليمان الأعمش',
                    'أبو إسحاق السبيعي', 'عطاء بن السائب',
                    'محمد بن عبد الرحمن بن أبي ليلى',
                    'مغيرة بن مقسم الضبي'],
        'talamid': ['يحيى بن آدم', 'زيد بن الحباب',
                    'أبو الأحوص سلام بن سليم', 'قبيصة بن عقبة',
                    'أبو أحمد الزبيري', 'علي بن هاشم بن البريد']},
 4824: {'talamid': ['عبد الله بن لهيعة', 'حيوة بن شريح',
                    'بكير بن الأشج', 'يحيى بن أيوب الغافقي',
                    'عياش بن عباس القتباني', 'عطاء بن دينار']},
 4826: {'shuyukh': ['سفيان الثوري', 'سليمان الأعمش', 'هشام بن عروة',
                    'محمد بن عبد الرحمن بن أبي ليلى', 'عاصم الأحول',
                    'عبد الله بن حسن بن حسن بن علي بن أبي طالب'],
        'talamid': ['عبد الله بن المبارك', 'عبد الله بن إدريس',
                    'أبو نعيم الفضل بن دكين',
                    'أبو غسان مالك بن إسماعيل النهدي',
                    'عبد الرحمن بن محمد المحاربي',
                    'خلف بن تميم الدارمي']},
 4829: {'shuyukh': ['عبد الله بن عباس', 'علي بن أبي طالب',
                    'جابر بن عبد الله', 'أبو هريرة', 'أبو سعيد الخدري',
                    'سعد بن أبي وقاص'],
        'talamid': ['حماد بن سلمة', 'شعبة بن الحجاج', 'حميد الطويل',
                    'خالد الحذاء', 'عوف الأعرابي', 'يونس بن عبيد']},
 4830: {'shuyukh': ['الحسن البصري', 'محمد بن سيرين',
                    'منصور بن عبد الله', 'الربيع بن لوط',
                    'صالح بن عبيد',
                    'كثير بن اليمان أبو اليمان الرحال المديني'],
        'talamid': ['روح بن عبادة', 'مسلم بن إبراهيم',
                    'أبو الوليد هشام بن عبد الملك الطيالسي',
                    'عبد الصمد بن عبد الوارث', 'قرة بن حبيب',
                    'حجاج بن نصير']},
}

# `full` overrides (verbatim Taqrib, live Shamela 332/333/334 + norm dump)
FULL_OVERRIDES = {
 4816: 'علي ابن يزيد ابن سليم الصدائي بضم [الصاد] المهملة وتخفيف الدال '
       'بمدة الأكفاني فيه لين من التاسعة عس',
 4817: 'علي ابن يزيد ابن أبي زياد الألهاني أبو عبد الملك الدمشقي صاحب '
       'القاسم ابن عبد الرحمن ضعيف من السادسة مات سنة بضع عشرة ومائة ت ق',
 4819: 'عمار ابن الحسن الهلالي أبو الحسن الرازي نزيل نسا ثقة من العاشرة '
       'مات سنة اثنتين وأربعين وله ثلاث وثمانون سنة س',
 4820: 'عمار ابن خالد ابن يزيد ابن دينار الواسطي التمار أبو الفضل أو أبو '
       'إسماعيل ثقة من صغار العاشرة مات سنة ستين ومائتين س ق',
 4821: 'عمار ابن رزيق بتقديم الراء مصغر الضبي أو التميمي أبو الأحوص '
       'الكوفي لا بأس به من الثامنة مات سنة تسع وخمسين م د س ق',
 4823: 'عمار ابن سعد القرظ بفتح القاف والراء بعدها ظاء معجمة المؤذن '
       'مقبول من الثالثة ووهم من زعم أن له صحبة ق',
 4824: 'عمار ابن سعد السلهمي بمهملة مفتوحة ثم لام ساكنة بعدها هاء مفتوحة '
       'المصري وسلهم من مراد مقبول من السادسة وقد أرسل عن عمر مات سنة '
       'ثمان وأربعين بخ د',
 4826: 'عمار ابن سيف الضبي بالمعجمة ثم الموحدة أبو عبد الرحمن الكوفي '
       'ضعيف الحديث عابد من الثامنة إلا أنه قديم الموت مات بعد الستين '
       '[ومائة] ت ق',
 4829: 'عمار ابن أبي عمار مولى بني هاشم [ويقال: مولى بني الحارث] أبو عمر '
       '[أبو عمرو] ويقال أبو عبد الله صدوق ربما أخطأ من الثالثة مات بعد '
       'العشرين م ٤',
}

# field overrides vs the scout (see decisions (b))
FIELD_OVERRIDES = {
 4817: {'death': 'مات سنة بضع عشرة ومائة'},
 4826: {'death': 'بعد 160 هـ'},
}

# alerts to add
ALERTS_ADD = {
 4814: [{'name': 'أقرانه من تلاميذه',
         'note': 'أربعة من تلاميذه نص المزي على أنهم من أقرانه فأثبتوا في '
                 'الأقران وهم إسحاق بن عبد الله بن أبي طلحة وشريك بن عبد '
                 'الله بن أبي نمر وأبو طوالة ونعيم المجمر، والثلاثة '
                 'الأخيرة مسقطون بالقطع وباقون في الأقران'}],
 4817: [{'name': 'خلاف الاسم بين المزي والتقريب',
         'note': 'اسم السجل علي بن يزيد بن أبي هلال كما عند المزي، ونص '
                 'التقريب الحي يقول أبي زياد وأيدته نقول مطبوعة تقتبس '
                 'التقريب، فأثبت الاسم كما عند المزي وصحح الكامل وحده '
                 'إلى أبي زياد كما في نص التقريب'}],
 4818: [{'name': 'لا سجل منفصل باسم سهل أبو الأسد',
         'note': 'لا سجل منفصل في الكتاب باسم سهل أبو الأسد، وسجل 2239 '
                 'بكير بن وهب الجزري يدرج الاسمين علي أبو الأسد وسهل أبو '
                 'الأسد في تلاميذه'}],
 4819: [{'name': 'انكسار الإزاحة عند هذا المدخل',
         'note': 'ترجمة علي غير منسوب 4156 عند المزي لا يقابلها مدخل '
                 'مرقم في التقريب فانكسرت الإزاحة من 663 إلى 662 عند هذا '
                 'المدخل، وقبل ترجمته في صفحة إسلام ويب نفسها إحالة غير '
                 'مرقمة عمار بن أكيمة ويقال عمارة يأتي فلم تستهلك صفحة '
                 'مستقلة'}],
 4826: [{'name': 'وفاته',
         'note': 'لم ترد سنة وفاته برقم في ترجمته عند المزي وقال العجلي '
                 'موته بعد موت سفيان بقليل وقال التقريب مات بعد الستين '
                 'ومائة فأثبتت الوفاة بعد 160 هـ بلفظ التقريب'}],
}

# alerts to drop by name (stale: they claim the death was left empty)
ALERTS_DROP = {
 4817: ['وفاته'],
 4826: ['وفاته'],
}

# numbering-note suffixes (adjacent covered/deferred in range)
NOTE_SUFFIX = {
 4813: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4814: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4815: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4816: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4817: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4818: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4819: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4820: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4821: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4823: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4824: '، والمدخل 4822 مؤجل بالاسم 170 تمييز، والمدخل 4825 مؤجل بالاسم '
       '171 تمييز',
 4826: '، وبعدها المداخل 4831 و4832 مادة الدفعة 336، والمدخل 4835 مؤجل '
       'بالاسم 172 تمييز',
 4827: '، وبعدها المداخل 4831 و4832 مادة الدفعة 336، والمدخل 4835 مؤجل '
       'بالاسم 172 تمييز',
 4828: '، وبعدها المداخل 4831 و4832 مادة الدفعة 336، والمدخل 4835 مؤجل '
       'بالاسم 172 تمييز',
 4829: '، وبعدها المداخل 4831 و4832 مادة الدفعة 336، والمدخل 4835 مؤجل '
       'بالاسم 172 تمييز',
 4830: '، وبعدها المداخل 4831 و4832 مادة الدفعة 336، والمدخل 4835 مؤجل '
       'بالاسم 172 تمييز',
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

scout = []
for path in (SCOUT1, SCOUT2):
    scout.extend(json.load(open(path, encoding='utf-8')))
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
    # `full` keeps its colon (verbatim Taqrib, e.g. 4829 «[ويقال: ...]»);
    # every other field is cleaned as in batch 334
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
    # normalize bare box deaths ('58 هـ' -> 'ت 58 هـ')
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
    # ---- live-verified corrections (researchers R4-R6 + heads tasks) ----
    if e in FULL_OVERRIDES:
        rec['full'] = FULL_OVERRIDES[e]
    for k, v in FIELD_OVERRIDES.get(e, {}).items():
        rec[k] = v
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    # ---- end corrections ----
    rec['jarh'] = clean(rec['jarh'])
    rec['hadith'] = clean(rec['hadith'])
    for a in rec['alerts']:
        a['note'] = clean(a['note'])
    # drop resolved alerts by name
    for drop_name in ALERTS_DROP.get(e, []):
        rec['alerts'] = [a for a in rec['alerts'] if a['name'] != drop_name]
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

with open(BASE + 'data/full_lists_archive/batch335_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch335.json', 'w', encoding='utf-8') as f:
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

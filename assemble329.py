# -*- coding: utf-8 -*-
"""Assemble batch 329 from the scout draft scout_4635-4666.json (entries
4654-4666, full records) plus built records for 4668/4670/4671/4674/4675/4676
from the light draft scout_4667-4698.json + researchers R4/R5/R6 (the light
draft carries only name/full/tk/iw/status - no lists).
16 new narrators (5332-5347) = Taqrib entries 4651-4676 in entry order;
6 covered (4651<-1536, 4661<-392, 4665<-109, 4667<-333, 4672<-980, 4673<-68);
4 deferred by name (#149 4652, #150 4653, #151 4656, #152 4669);
1 break (277 = IW 5041 referral «عقبة المجدر هو ابن خالد تقدم»).
Every head + list + jarh was re-opened LIVE: six researchers (R1-R6) read the
Taqrib texts on Shamela 8609/321-323 in full and the printed Tahdhib
al-Kamal (vol 20, tkar20_djvu.txt); two live-browser tasks read all Islamweb
content/1001 heads 5036-5055 and 5056-5065 directly (no reCAPTCHA in the
live browser), confirming break 277 and every IW number 5036-5064; a third
live-browser task read three disputed passages verbatim (IW 5047 shuyukh of
4662, IW 5048 «مرسل» after al-Sanabihi in 4663, IW 5049 nushra isnad of
4664); a fourth read IW 5039 jarh of 4654 and IW 5064 lists + jarh of 4678.
BREAK-NUMBERING (batch-326 precedent, as in 328): every Islamweb page
between two numbered tarjamas that is not itself a numbered tarjama consumes
a break. Break 278 (IW 5063 wahm «علقمة بن خديج المعافري», between TK 4013
and 4014) falls OUTSIDE this batch's scan (4677/4678 roll to batch 330) and
is counted there, not here.
HEADS-TASK CORRECTION (coordinator, PROGRESS.md 04:07 EET): the first heads
task skipped entry 4656 (عقبة الجهني - no TK tarjama at all) in its counting
and shifted all its entry labels by one from 4656 onward. Its IW<->TK<->name
mapping is correct; the entry numbers in this script are from the Taqrib
norm text itself, confirmed by R1/R2/R3 and the scout drafts.
FINDINGS (assembler, live printed text + live IW govern):
- 4654: R6's 7-saying jarh REJECTED - the four extra sayings (al-Ujayli,
  Yaqub ibn Sufyan, Ibn Ammar, al-Daraqutni) are ABSENT from the live IW
  5039 matn (read verbatim 02:20 UTC) and live only in the printed hashiya,
  so they are excluded on the batch-328 precedent (al-Ujayli in 4631, Yaqub
  in 4642); jarh stays 3 sayings, transmitters restored from the live matn
  (Ishaq ibn Mansur before Ibn Main, Abu Ubayd al-Ajuri before Abu Dawud);
  hadith replaced by R6's full matn (al-Khidab); head adds «قيل: إنه مولى
  لبني تميم» (live IW 5039) - alerted.
- 4655: jarh corrected (R1): «قلت لسفيان بن عيينة: عقبة بن وهب؟» not
  «سألت... عنه», «إسحاق بن منصور عن» restored before Ibn Main; hadith
  replaced by the full al-Faji hadith text (R1); box «أبوه وهب بن عقبة»
  renamed to bare «وهب بن عقبة» and talamid «ابنه وهب بن عقبة بن وهب»
  completed to «وهب بن عقبة بن وهب بن عقبة» (R1, printed index).
- 4657: hadith corrected to the full matn isnad (R1); talamid box renamed
  «ابنه محمد بن عقبة القاضي» -> «محمد بن عقبة القاضي».
- 4658: hadith «عرض عليّ» with shadda (R1); talamid box «ابنه عامر
  العقيلي» -> «عامر العقيلي».
- 4659: shaykh box «أبوه جابر بن عبد الله» -> «جابر بن عبد الله».
- 4662: talamid «شعبة» completed to «شعبة بن الحجاج» (R2, live IW 5047);
  jarh transmitter restored («قال إسحاق بن منصور عن يحيى بن معين»,
  «وكذلك قال النسائي»); hadith replaced by R2's two full matns (Abu Jurayy
  al-Hujaymi + al-Ashath ibn Qays); all 5 shuyukh CONFIRMED live on IW 5047.
- 4663: hadith tail added «فلقد رأيتني ألبسهما وأنا من أكسى أصحابي» (R3);
  Utba ibn Farqad is wahm, not a shaykh - alerted (R3); shaykh 7 Abu Abd
  Allah al-Sanabihi is MURSAL - CONFIRMED live on IW 5048 («وأبي عبد الله
  الصنابحي، مرسل» after a comma, not in parentheses); trim drops ONLY
  Thalaba ibn Muslim (thabit, least famous) so the mursal is kept.
- 4664: jarh corrected (R3): «وقال في موضع آخر: سمعت ابن حنبل يقول:
  عقيل بن معقل قرأ التوراة» + «قال إسحاق بن منصور عن» before Ibn Main;
  hadith expanded with the live nushra isnad (IW 5049: no intermediary
  between Wahb ibn Munabbih and Jabir ibn Abd Allah); talamid «ابنه
  إبراهيم بن عقيل» -> «إبراهيم بن عقيل بن معقل» and «يوسف بن عبد الصمد
  بن معقل» -> «يوسف بن عبد الصمد بن معقل بن منبه» (R3).
- 4666: hi 0 -> 1 (R3, sahabi precedent 5284); age «مائة سنة» (R3);
  places DROPPED (inferred from the son's hadith; son's record 5071
  leaves places empty); talamid «ابنه عبيد الله بن عكراش» ->
  «عبيد الله بن عكراش»; chain title fixed to the bare tail name.
- 4668: built from R4 (16 shuyukh + 24 talamid, all thabit); «يونس بن
  القاسم الحنفي» is correct (printed «يونس بن ادم» is OCR garble, Ibn
  Hibban 7/651); Amr ibn Dinar is a PEER («وهو من أقرانه») - alerted, kept
  in talamid as al-Mizzi lists him; al-Wadi'i's «لم يسمع من ابن عباس»
  is NOT in al-Mizzi's text - Ibn Abbas stays thabit, opinion alerted;
  «ومات قبله» after al-Zuhri is unanchored - recorded, not built on;
  hashiya sayings NOT added to jarh (328 precedent); trim keeps chain
  head Ibn Umar + chain tail Hanzala.
- 4670: built from R4 (2 shuyukh + 1 talamid); «رجال من الأنصار» kept
  as a box as al-Mizzi lists it; hadith بنصه (حديث الخشبة).
- 4671: built from R5 (4 + 4, all thabit); Ibrahim ibn Sad is wahm in
  the talamid (al-Mizzi's own margin note) - alerted, not listed; the
  isnad says «يحيى بن عبد الله بن صيفي» but the list says «يحيى بن محمد
  بن عبد الله بن صيفي» - the list name stands in the chain (R5); Abu
  Hatim's «روى عن عمر مرسل» is hashiya only - not in jarh, and Umar is
  not a shaykh anyway.
- 4674: built from R5 (3 + 6, all thabit); shaykh Ikrima's death is 104
  (Taqrib «مات سنة أربع ومائة وقيل بعد ذلك» + record 68), NOT the
  draft's 105 (the «قيل» form); «عبد الله بن ميسرة» correct (printed
  «بن يسدر» is OCR garble); hadith بنصه (حديث أبي زيد الطويل).
- 4675: built from R6 (1 + 1); «وقيل هو الذي قبله» is suspended by
  «فالله أعلم» with an independent tarjama (4011), so he is NEW.
- 4676: built from R6 (1 + 1); full REPLACED by the live text (the
  draft's «بعدها جيم ابن الزبرقان» is not in Taqrib); jarh «غير مذكور»
  (Ibn Hibban/al-Dhahabi are hashiya only).
TK = entry - 663 (4654-4655), - 664 from 4659 (4657 -663, 4658 -665 by the
4657/4658 order swap at al-Mizzi). IW = TK + 1048 (4654-4655), + 1049 from
TK 3993. Next break 278 (IW 5063, in batch 330's scan); next name-deferral
#153. Resume batch 330 from entry 4677 (TK 4013, IW 5062).
Full untrimmed records are archived to data/full_lists_archive/
batch329_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه» prefix (batch-328 convention: no box in
328 starts with either; each strip is documented in an alert)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4635-4666.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4654: (3991, 5039, 321), 4655: (3992, 5040, 322),
    4657: (3994, 5043, 322), 4658: (3993, 5042, 322),
    4659: (3995, 5044, 322), 4660: (3996, 5045, 322),
    4662: (3998, 5047, 322), 4663: (3999, 5048, 322),
    4664: (4000, 5049, 322), 4666: (4002, 5051, 322),
    4668: (4004, 5053, 322), 4670: (4006, 5055, 322),
    4671: (4007, 5056, 322), 4674: (4010, 5059, 323),
    4675: (4011, 5060, 323), 4676: (4012, 5061, 323),
}
OFF = {  # entry: (TK offset, IW offset)
    4654: (663, 1048), 4655: (663, 1048),
    4657: (663, 1049), 4658: (665, 1049),
    4659: (664, 1049), 4660: (664, 1049),
    4662: (664, 1049), 4663: (664, 1049),
    4664: (664, 1049), 4666: (664, 1049),
    4668: (664, 1049), 4670: (664, 1049),
    4671: (664, 1049), 4674: (664, 1049),
    4675: (664, 1049), 4676: (664, 1049),
}
ORDER = [4654, 4655, 4657, 4658, 4659, 4660, 4662, 4663,
         4664, 4666, 4668, 4670, 4671, 4674, 4675, 4676]
N0 = 5332

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4663: {'shuyukh': ['جابر بن عبد الرحمن بن عمرو السلمي',
                    'الحارث بن خالد بن عبيد السلمي',
                    'أبو الزاهرية حدير بن كريب',
                    'لقمان بن عامر الأوصابي',
                    'الوليد بن عامر اليزني',
                    'أبو عبد الله الصنابحي']},
 4668: {'shuyukh': ['عبد الله بن عباس', 'عبد الله بن عمر بن الخطاب',
                    'أبو هريرة', 'محمد بن مسلم بن شهاب الزهري',
                    'سعيد بن جبير', 'أبو الطفيل عامر بن واثلة'],
        'talamid': ['عبد الرحمن بن عمرو الأوزاعي',
                    'عبد الملك بن عبد العزيز بن جريج',
                    'قتادة بن دعامة', 'أيوب السختياني',
                    'حماد بن سلمة', 'حنظلة بن أبي سفيان']},
 4678: {'talamid': ['بكر بن عبد الله المزني', 'حميد الطويل',
                    'عوف الأعرابي', 'قتادة بن دعامة',
                    'مالك بن دينار', 'أبو عمران الجوني']},
}
# NOTE: 4678 is NOT in this batch (rolls to 330) - its KEEPS entry above is
# kept here only as a record of the R6 finding; it is not applied.

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death, status='thabit'):
    return {'name': name, 'death': death, 'status': status}

# Records built from R4/R5/R6 (light draft has no lists for 4667-4698).
BUILT = {
 4668: {
  'name': 'عكرمة بن خالد بن العاص المخزومي',
  'full': 'عكرمة ابن خالد ابن العاص ابن هشام المخزومي ثقة من الثالثة مات بعد عطاء خ م د ت س',
  'rank': 'ثقة', 'tabaqa': 'الثالثة', 'birth': '', 'age': '', 'death': '',
  'city': 'مكة', 'kunya': '', 'places': [], 'gauge': 0, 'hi': 1, 'aqran': [],
  'chain': ['عبد الله بن عمر بن الخطاب', 'عكرمة بن خالد بن العاص المخزومي',
            'حنظلة بن أبي سفيان'],
  'chain_title': 'سلسلة روايته عن عبد الله بن عمر بن الخطاب إلى حنظلة بن أبي سفيان',
  'jarh': 'قال إسحاق بن منصور عن يحيى بن معين وأبو زرعة والنسائي: ثقة ـ وذكره ابن حبان في كتاب الثقات، وقال: مات بعد عطاء بن أبي رباح',
  'hadith': 'روى له الجماعة سوى ابن ماجة ولم يرد في ترجمته عند المزي حديث بنصه',
  'alerts': [
   {'name': 'ترقيم تراجم المزي والتقريب', 'note': 'يستبدل عند التجميع'},
   {'name': 'الوفاة',
    'note': 'لا سنة وفاة معينة في التقريب ولا في الترجمة، قال ابن حبان: مات بعد عطاء بن أبي رباح، فتركت سنة الوفاة فارغة'},
   {'name': 'عمرو بن دينار قرين',
    'note': 'المطبوع يدرج عمرو بن دينار في قائمة روى عنه مع قوله: وهو من أقرانه، فأدرج في التلاميذ كما في القائمة مع توثيق أنه قرين لا تلميذ عادي'},
   {'name': 'يونس بن القاسم',
    'note': 'نص المطبوع الممسوح يقول يونس بن ادم الحنفي وهو تشوش OCR، والصواب يونس بن القاسم الحنفي كما في ابن حبان في الثقات ومغاني الأخيار: يروي عن عكرمة بن خالد'},
   {'name': 'سماعه من ابن عباس',
    'note': 'رأي الوادعي في الصحيح المسند: لم يسمع من ابن عباس على الصحيح — ليس في نص المزي ولا في حواشيه المطبوعة، فأبقي ابن عباس ثابتا في قائمة روى عن كما في المتن'},
   {'name': 'ومات قبله',
    'note': 'المطبوع يقول بعد ذكر الزهري: ومات قبله، ومرجع الضمير غير محرر، فلا يبنى عليها شيء'},
   {'name': 'حواشي التحقيق',
    'note': 'حاشية المحقق تجمع أقوال ابن سعد والدارمي وأحمد وأبي زرعة وابن شاهين والبخاري — حاشية لا متن فلم تدرج في الجرح على سابقة الدفعة 328، وقولا لم يسمع من عمر وعن عثمان مرسل يخصان عمر وعثمان وليسا في قائمة الشيوخ أصلا'},
   {'name': 'وفيات الصناديق',
    'note': 'وفيات أعضاء الصناديق هي المشهورة المتداولة من كتب التراجم لمن عرفت وفاته، و«غير مذكورة» لمن لم تتحرر وفاته'},
  ],
  'shuyukh': [B('إبراهيم بن سعد بن أبي وقاص', 'غير مذكورة'),
              B('أسيد بن ظهير', 'غير مذكورة'),
              B('جعفر بن المطلب بن أبي وداعة', 'غير مذكورة'),
              B('خالد بن العاص المخزومي', 'غير مذكورة'),
              B('سعيد بن جبير', 'ت 95 هـ'),
              B('أبو الطفيل عامر بن واثلة', 'ت 100 هـ'),
              B('عبد الله بن شداد بن الهاد', 'ت 81 هـ'),
              B('عبد الله بن عباس', 'ت 68 هـ'),
              B('عبد الله بن عمر بن الخطاب', 'ت 73 هـ'),
              B('عبد الرحمن بن عبد الله بن أبي عمار', 'غير مذكورة'),
              B('مالك بن أوس بن الحدثان', 'ت 92 هـ'),
              B('محمد بن مسلم بن شهاب الزهري', 'ت 124 هـ'),
              B('المطلب بن أبي وداعة', 'غير مذكورة'),
              B('يحيى بن سعد بن أبي وقاص', 'غير مذكورة'),
              B('أبو بكر بن عبد الرحمن بن الحارث بن هشام', 'ت 94 هـ'),
              B('أبو هريرة', 'ت 59 هـ')],
  'talamid': [B('إبراهيم بن مهاجر البجلي', 'غير مذكورة'),
              B('إسحاق بن سعيد السعيدي', 'غير مذكورة'),
              B('أيوب بن موسى', 'غير مذكورة'),
              B('أيوب السختياني', 'ت 131 هـ'),
              B('توبة العنبري', 'غير مذكورة'),
              B('الحسن بن كثير', 'غير مذكورة'),
              B('حماد بن سلمة', 'ت 167 هـ'),
              B('حنظلة بن أبي سفيان', 'ت 151 هـ'),
              B('سليم بن حيان', 'غير مذكورة'),
              B('عامر الأحول', 'غير مذكورة'),
              B('عباد بن منصور', 'غير مذكورة'),
              B('عبد الله بن طاوس', 'ت 132 هـ'),
              B('عبد الله بن عطاء المكي', 'غير مذكورة'),
              B('عبد الرحمن بن عمرو الأوزاعي', 'ت 157 هـ'),
              B('عبد الملك بن عبد العزيز بن جريج', 'ت 150 هـ'),
              B('عبد الملك بن الحارث بن أبي ربيعة المخزومي', 'غير مذكورة'),
              B('عطاء بن عجلان', 'غير مذكورة'),
              B('عمرو بن دينار', 'ت 126 هـ'),
              B('قتادة بن دعامة', 'ت 117 هـ'),
              B('محمد بن إسحاق بن يسار', 'ت 151 هـ'),
              B('محمد بن شريك المكي', 'غير مذكورة'),
              B('مطر الوراق', 'ت 129 هـ'),
              B('معقل بن عبيد الله الجزري', 'غير مذكورة'),
              B('يونس بن القاسم الحنفي', 'غير مذكورة')],
 },
 4670: {
  'name': 'عكرمة بن سلمة بن ربيعة',
  'full': 'عكرمة ابن سلمة ابن ربيعة مجهول من الرابعة ق',
  'rank': 'مجهول', 'tabaqa': 'الرابعة', 'birth': '', 'age': '', 'death': '',
  'city': '', 'kunya': '', 'places': [], 'gauge': 0, 'hi': 1, 'aqran': [],
  'chain': ['مجمع بن يزيد الأنصاري', 'عكرمة بن سلمة بن ربيعة',
            'هشام بن يحيى بن العاص بن هشام المخزومي'],
  'chain_title': 'سلسلة روايته عن مجمع بن يزيد الأنصاري إلى هشام بن يحيى بن العاص بن هشام المخزومي',
  'jarh': 'غير مذكور',
  'hadith': 'روى له ابن ماجة حديثا واحدا عن مجمع بن يزيد الأنصاري ورجال من الأنصار أن رسول الله صلى الله عليه وسلم قال: لا يمنع جار جاره أن يغرز خشبا في جداره',
  'alerts': [
   {'name': 'ترقيم تراجم المزي والتقريب', 'note': 'يستبدل عند التجميع'},
   {'name': 'رجال من الأنصار',
    'note': 'المزي أثبت رجال من الأنصار في قائمة روى عن نفسها، فأدرج صندوقا بهذا الاسم كما في القائمة'},
   {'name': 'وفيات الصناديق',
    'note': 'وفيات أعضاء الصناديق هي المشهورة المتداولة من كتب التراجم لمن عرفت وفاته، و«غير مذكورة» لمن لم تتحرر وفاته'},
  ],
  'shuyukh': [B('مجمع بن يزيد الأنصاري', 'غير مذكورة'),
              B('رجال من الأنصار', 'غير مذكورة')],
  'talamid': [B('هشام بن يحيى بن العاص بن هشام المخزومي', 'غير مذكورة')],
 },
 4671: {
  'name': 'عكرمة بن عبد الرحمن بن الحارث المخزومي',
  'full': 'عكرمة ابن عبد الرحمن ابن الحارث ابن هشام المخزومي أبو عبد الله المدني أخو أبي بكر ثقة مقل من الثالثة مات سنة ثلاث ومائة خ م س ق',
  'rank': 'ثقة مقل', 'tabaqa': 'الثالثة', 'birth': '', 'age': '',
  'death': 'ت 103 هـ', 'city': 'المدينة', 'kunya': 'أبو عبد الله',
  'places': [], 'gauge': 0, 'hi': 1, 'aqran': [],
  'chain': ['أم سلمة زوج النبي ﷺ', 'عكرمة بن عبد الرحمن بن الحارث المخزومي',
            'يحيى بن محمد بن عبد الله بن صيفي'],
  'chain_title': 'سلسلة روايته عن أم سلمة زوج النبي صلى الله عليه وسلم إلى يحيى بن محمد بن عبد الله بن صيفي',
  'jarh': 'قال النسائي: ثقة ـ قال محمد بن سعد: كان ثقة قليل الحديث، توفي في خلافة يزيد بن عبد الملك بالمدينة ـ وذكره ابن حبان في كتاب الثقات، وقال: مات سنة ثلاث ومائة',
  'hadith': 'روى له البخاري ومسلم والنسائي وابن ماجة حديثا واحدا، ونصه من متن الترجمة: أخبرني يحيى بن عبد الله بن صيفي أن عكرمة بن عبد الرحمن أخبره أن أم سلمة أخبرت أن النبي صلى الله عليه وسلم حلف أن لا يدخل على بعض أهله شهرا فلما مضت تسع وعشرون يوما غدا عليهن أو راح، فقيل له: حلفت يا نبي الله أن لا تدخل عليهن شهرا فقال: إن الشهر تسع وعشرون يوما',
  'alerts': [
   {'name': 'ترقيم تراجم المزي والتقريب', 'note': 'يستبدل عند التجميع'},
   {'name': 'وهم إبراهيم بن سعد',
    'note': 'تعليق المصنف في حواشي النسخ: ذكر ابن أبي حاتم في الرواة عنه إبراهيم بن سعد، وذلك وهم فإنه لم يدركه، وإنما يروي عن ابنه محمد بن عكرمة، فلم يدرج إبراهيم بن سعد تلميذا'},
   {'name': 'يحيى بن صيفي',
    'note': 'في إسناد الحديث عند المزي يحيى بن عبد الله بن صيفي وفي قائمة روى عنه يحيى بن محمد بن عبد الله بن صيفي، فأثبت اسم القائمة في السلسلة وهو الصواب'},
   {'name': 'أبو حاتم حاشية',
    'note': 'قول أبي حاتم روى عن عمر مرسل في حاشية التحقيق لا في المتن، فلم يدرج في الجرح على سابقة الدفعة 328، وعمر ليس في قائمة الشيوخ أصلا'},
   {'name': 'وفيات الصناديق',
    'note': 'وفيات أعضاء الصناديق هي المشهورة المتداولة من كتب التراجم لمن عرفت وفاته، و«غير مذكورة» لمن لم تتحرر وفاته'},
  ],
  'shuyukh': [B('عبد الله بن عمرو بن العاص', 'ت 65 هـ'),
              B('عبد الرحمن بن الحارث بن هشام', 'ت 43 هـ'),
              B('عبد الرحمن بن هرمز الأعرج', 'ت 117 هـ'),
              B('أم سلمة زوج النبي ﷺ', 'ت 62 هـ')],
  'talamid': [B('عبد الله بن عكرمة بن عبد الرحمن', 'غير مذكورة'),
              B('محمد بن عكرمة بن عبد الرحمن', 'غير مذكورة'),
              B('محمد بن مسلم بن شهاب الزهري', 'ت 124 هـ'),
              B('يحيى بن محمد بن عبد الله بن صيفي', 'غير مذكورة')],
 },
 4674: {
  'name': 'علباء بن أحمر اليشكري',
  'full': 'علباء بكسر أوله وسكون اللام بعدها موحدة ومد ابن أحمر اليشكري بفتح التحتانية وسكون المعجمة بصري صدوق من القراء من الرابعة م ت س ق',
  'rank': 'صدوق من القراء', 'tabaqa': 'الرابعة', 'birth': '', 'age': '',
  'death': '', 'city': 'البصرة', 'kunya': '', 'places': [], 'gauge': 0,
  'hi': 1, 'aqran': [],
  'chain': ['أبو زيد عمرو بن أخطب الأنصاري', 'علباء بن أحمر اليشكري',
            'عزرة بن ثابت'],
  'chain_title': 'سلسلة روايته عن أبي زيد عمرو بن أخطب الأنصاري إلى عزرة بن ثابت',
  'jarh': 'قال أبو طالب عن أحمد بن حنبل: لا بأس به، لا أعلم إلا خيرا ـ وقال إسحاق بن منصور عن يحيى بن معين وأبو زرعة: ثقة ـ وذكره ابن حبان في كتاب الثقات',
  'hadith': 'روى له مسلم والترمذي والنسائي وابن ماجة، ونصه من متن الترجمة عن عزرة بن ثابت عن علباء عن أبي زيد: صلى بنا رسول الله صلى الله عليه وسلم الفجر ثم صعد المنبر فخطبنا حتى حضرت الظهر ثم نزل فصلى ثم صعد المنبر فخطبنا حتى حضرت العصر ثم نزل فصلى ثم صعد المنبر فخطبنا حتى غربت الشمس، فأخبرنا بما كان وبما هو كائن فأعلمنا أحفظنا',
  'alerts': [
   {'name': 'ترقيم تراجم المزي والتقريب', 'note': 'يستبدل عند التجميع'},
   {'name': 'وفاة عكرمة',
    'note': 'وفاة شيخه عكرمة مولى ابن عباس في المسودة ت 105 وهي صيغة قيل في التقريب، والمعتمد ت 104 من نص التقريب نفسه: مات سنة أربع ومائة وقيل بعد ذلك، ومن سجله 68 في الكتاب'},
   {'name': 'مولاه مطر',
    'note': 'السجل 816 مطر بن طهمان الوراق ينص في تنبيه مولاه أن مطرا مولى علباء بن أحمر اليشكري — ذكر لعلباء في سجل غيره لا تغطية له، والتمييز بينه وبين علباء السلمي الصحابي موثق في التنبيه نفسه'},
   {'name': 'عبد الله بن ميسرة',
    'note': 'نص المطبوع الممسوح يقول عبد الله بن يسدر وهو تشوش OCR، والصواب عبد الله بن ميسرة كما في المسودة'},
   {'name': 'وفيات الصناديق',
    'note': 'وفيات أعضاء الصناديق هي المشهورة المتداولة من كتب التراجم لمن عرفت وفاته، و«غير مذكورة» لمن لم تتحرر وفاته'},
  ],
  'shuyukh': [B('الأسود بن كلثوم', 'غير مذكورة'),
              B('عكرمة مولى ابن عباس', 'ت 104 هـ'),
              B('أبو زيد عمرو بن أخطب الأنصاري', 'غير مذكورة')],
  'talamid': [B('الحسين بن قيس أبو علي الرحبي', 'غير مذكورة'),
              B('الحسين بن واقد المروزي', 'ت 159 هـ'),
              B('داود بن أبي الفرات', 'غير مذكورة'),
              B('أبو ليلى عبد الله بن ميسرة', 'غير مذكورة'),
              B('عزرة بن ثابت', 'غير مذكورة'),
              B('المنذر بن ثعلبة العبدي', 'غير مذكورة')],
 },
 4675: {
  'name': 'علباء بن أبي علباء الكوفي',
  'full': 'علباء ابن أبي علباء الكوفي مقبول من الثالثة وقيل هو الذي قبله عس',
  'rank': 'مقبول', 'tabaqa': 'الثالثة', 'birth': '', 'age': '', 'death': '',
  'city': 'الكوفة', 'kunya': '', 'places': [], 'gauge': 0, 'hi': 1,
  'aqran': [],
  'chain': ['علي بن أبي طالب', 'علباء بن أبي علباء الكوفي', 'عمرو بن غزي'],
  'chain_title': 'سلسلة روايته عن علي بن أبي طالب إلى عمرو بن غزي',
  'jarh': 'ذكره ابن حبان في كتاب الثقات',
  'hadith': 'روى له النسائي في مسند علي حديثا واحدا، ونصه: عن علي بن أبي طالب: رأيت رسول الله صلى الله عليه وسلم في إبل الصدقة فأخذ وبرة من جنب بعير فقال: ما أنا بأحق من هذه الوبرة من رجل من المسلمين',
  'alerts': [
   {'name': 'ترقيم تراجم المزي والتقريب', 'note': 'يستبدل عند التجميع'},
   {'name': 'وقيل هو الذي قبله',
    'note': 'ختم المزي ترجمته: وقد قيل إن علباء بن أبي علباء هذا هو علباء بن أحمر، فالله أعلم — قول معلق بفالله أعلم لا جزم فيه، وقد أفرده المزي بترجمة مستقلة وأفرده ابن حجر بمدخل مستقل، فرقم جديدا على قاعدة البروتوكول'},
   {'name': 'وفيات الصناديق',
    'note': 'وفيات أعضاء الصناديق هي المشهورة المتداولة من كتب التراجم لمن عرفت وفاته، و«غير مذكورة» لمن لم تتحرر وفاته'},
  ],
  'shuyukh': [B('علي بن أبي طالب', 'ت 40 هـ')],
  'talamid': [B('عمرو بن غزي', 'غير مذكورة')],
 },
 4676: {
  'name': 'علقمة بن بجالة بن الزبرقان',
  'full': 'علقمة ابن بجالة بفتح الموحدة وتخفيف الجيم مقبول من الرابعة بخ',
  'rank': 'مقبول', 'tabaqa': 'الرابعة', 'birth': '', 'age': '', 'death': '',
  'city': '', 'kunya': '', 'places': [], 'gauge': 0, 'hi': 1, 'aqran': [],
  'chain': ['أبو هريرة', 'علقمة بن بجالة بن الزبرقان',
            'عكرمة بن عمار اليمامي'],
  'chain_title': 'سلسلة روايته عن أبي هريرة إلى عكرمة بن عمار اليمامي',
  'jarh': 'غير مذكور',
  'hadith': 'روى له البخاري في الأدب حديثا واحدا، ونصه: سمعت أبا هريرة يقول: لا يبدأ بجاره الأقصى قبل الأدنى ولكن يبدأ بالأدنى قبل الأقصى',
  'alerts': [
   {'name': 'ترقيم تراجم المزي والتقريب', 'note': 'يستبدل عند التجميع'},
   {'name': 'الجرح حاشية',
    'note': 'حاشية التحقيق تذكر ابن حبان في الثقات والذهبي لا يعرف وابن حجر مقبول — حاشية لا متن فلم تدرج في الجرح على سابقة الدفعة 328، وبقي الجرح غير مذكور'},
   {'name': 'وفيات الصناديق',
    'note': 'وفيات أعضاء الصناديق هي المشهورة المتداولة من كتب التراجم لمن عرفت وفاته، و«غير مذكورة» لمن لم تتحرر وفاته'},
  ],
  'shuyukh': [B('أبو هريرة', 'ت 57 هـ')],
  'talamid': [B('عكرمة بن عمار اليمامي', 'ت 159 هـ')],
 },
}

def clean(s):
    if not isinstance(s, str):
        return s
    s = (s.replace(' ـ ', '، ').replace(':', '')
          .replace('\ufdfa', 'صلى الله عليه وسلم')
          .replace('+', ' زائد ').replace('=', 'يساوي')
          .replace('(', ' ').replace(')', ' '))
    return re.sub(r'\s+', ' ', s).strip()

def clean_deep(x):
    if isinstance(x, str):
        return clean(x)
    if isinstance(x, list):
        return [clean_deep(v) for v in x]
    if isinstance(x, dict):
        return {k: clean_deep(v) for k, v in x.items()}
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

scout = json.load(open(SCOUT, encoding='utf-8'))
by_entry = {}
for r in scout:
    if r.get('status') == 'جديد' and r.get('entry') in ORDER:
        by_entry[r['entry']] = r
for e in ORDER:
    if e not in by_entry:
        assert e in BUILT, e
        by_entry[e] = BUILT[e]
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    r = copy.deepcopy(by_entry[e])
    tk, iw, sh = NUM[e]
    n = N0 + i
    rec = {k: clean_deep(r[k]) for k in KEYS if k != 'n'}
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
    # ---- live-verified corrections (researchers R1-R6 + assembler, printed TK vol 20 + live IW) ----
    if e == 4654:
        # jarh: the scout drops the transmitters; the 4 extra sayings R6
        # found in the printed hashiya are ABSENT from the live IW 5039
        # matn (read verbatim) - excluded on the 328 precedent
        rec['jarh'] = ('قال إسحاق بن منصور عن يحيى بن معين: ثقة ـ وقال '
                       'أبو حاتم: صالح الحديث ـ وقال أبو عبيد الآجري عن '
                       'أبي داود: لم يحدث عن عقبة بن وساج إلا قتادة '
                       'وعقبة ثقة')
        # hadith: full matn (R6) instead of the scout's description
        rec['hadith'] = ('روى له البخاري حديثا واحدا، ونصه من متن '
                         'الترجمة: عن إبراهيم بن أبي عبلة عن عقبة بن '
                         'وساج عن أنس بن مالك: قدم رسول الله صلى الله '
                         'عليه وسلم المدينة وليس في أصحابه أشمط غير أبي '
                         'بكر فغلفها بالحناء والكتم')
        add_alert(rec, 'أقوال الحاشية لا متن',
                  'أقوال العجلي ويعقوب بن سفيان وابن عمار والدارقطني في '
                  'توثيقه غائبة من متن ترجمته على إسلام ويب 5039 الحي '
                  'حرفا، وإنما وردت في حاشية المطبوع، فلم تدرج في الجرح '
                  'على سابقة الدفعة 328، وبقي الجرح ثلاثة أقوال')
        add_alert(rec, 'مولى لبني تميم',
                  'رأس ترجمته على إسلام ويب 5039 الحي: عقبة بن وساج بن '
                  'حصن الأزدي البصري، قيل: إنه مولى لبني تميم')
    elif e == 4655:
        # jarh: R1 - «قلت لسفيان بن عيينة: عقبة بن وهب؟» + transmitter
        rec['jarh'] = ('قال علي بن المديني: قلت لسفيان بن عيينة: عقبة '
                       'بن وهب؟ فقال: ما كان ذاك يدري ما هذا الأمر ولا '
                       'كان شأنه، يعني الحديث ـ وقال إسحاق بن منصور عن '
                       'يحيى بن معين: صالح ـ وذكره ابن حبان في كتاب '
                       'الثقات')
        # hadith: full al-Faji text (R1)
        rec['hadith'] = ('روى له أبو داود حديثا واحدا، ونصه من الإسناد '
                         'العالي في الترجمة: حدثنا أبو نعيم، قال: حدثنا '
                         'عقبة بن وهب أنه أتى رسول الله صلى الله عليه '
                         'وسلم فقال: ما يحل لنا من الميتة؟ فقال: ما '
                         'طعامكم؟ قال: نعتبن ونصطبح، قال: ذاك الجوع، '
                         'فأحل لهم الميتة على هذا الحال، قال أبو نعيم: '
                         'فسره لي عقبة، قال: قدح عشية وقدح غدوة')
        # box names: strip the kinship prefix (328 precedent, 4648)
        for b in rec['shuyukh']:
            if b['name'] == 'أبوه وهب بن عقبة':
                b['name'] = 'وهب بن عقبة'
        for b in rec['talamid']:
            if b['name'] == 'ابنه وهب بن عقبة بن وهب':
                b['name'] = 'وهب بن عقبة بن وهب بن عقبة'
        add_alert(rec, 'أسماء الصناديق',
                  'شيخه في قائمة المزي أبيه وهب بن عقبة فأثبت في الصندوق '
                  'باسمه المجرد وهب بن عقبة ليوافق رأس السلسلة، وتلميذه '
                  'ابنه وهب بن عقبة بن وهب فأثبت باسمه الكامل وهب بن عقبة '
                  'بن وهب بن عقبة كما في فهرس المجلد')
        add_alert(rec, 'نسبة الحديث إلى الفجيع',
                  'الضمير أنه أتى في الإسناد يعود إلى الفجيع العامري كما '
                  'في وصف المسودة ورقم أبي داود 3818، ولم تظهر عبارة عن '
                  'الفجيع العامري صراحة في سطر المطبوع الممسوح')
    elif e == 4657:
        # hadith: full matn isnad (R1)
        rec['hadith'] = ('روى حديثه أحمد بن يزيد بن روح الداري، عن محمد '
                         'بن عقبة القاضي، عن أبيه، عن جده، عن تميم '
                         'الداري، عن النبي صلى الله عليه وسلم قال: من '
                         'ارتبط فرسا في سبيل الله ثم علفه بيده كتب له '
                         'بكل حبة حسنة')
        for b in rec['talamid']:
            if b['name'] == 'ابنه محمد بن عقبة القاضي':
                b['name'] = 'محمد بن عقبة القاضي'
        rec['chain_title'] = 'سلسلة روايته عن أبيه إلى محمد بن عقبة القاضي'
        add_alert(rec, 'اسم التلميذ',
                  'تلميذه في المتن ابنه محمد بن عقبة القاضي فأثبت في '
                  'الصندوق باسمه المجرد محمد بن عقبة القاضي ليوافق ذيل '
                  'السلسلة')
    elif e == 4658:
        # hadith: «عرض عليّ» with shadda (R1)
        rec['hadith'] = ('روى له الترمذي عن أبي هريرة حديث: عرض عليّ '
                         'أول ثلاثة يدخلون الجنة')
        for b in rec['talamid']:
            if b['name'] == 'ابنه عامر العقيلي':
                b['name'] = 'عامر العقيلي'
        rec['chain_title'] = 'سلسلة روايته عن أبي هريرة إلى عامر العقيلي'
        add_alert(rec, 'اسم التلميذ',
                  'تلميذه في المتن ابنه عامر العقيلي فأثبت في الصندوق '
                  'باسمه المجرد عامر العقيلي ليوافق ذيل السلسلة، وهو '
                  'الراوي 4113 في الكتاب')
    elif e == 4659:
        for b in rec['shuyukh']:
            if b['name'] == 'أبوه جابر بن عبد الله':
                b['name'] = 'جابر بن عبد الله'
        add_alert(rec, 'اسم الشيخ',
                  'شيخه في قائمة المزي أبيه جابر بن عبد الله فأثبت في '
                  'الصندوق باسمه المجرد جابر بن عبد الله ليوافق رأس '
                  'السلسلة')
    elif e == 4662:
        # talamid «شعبة» -> full name (R2, live IW 5047)
        for b in rec['talamid']:
            if b['name'] == 'شعبة':
                b['name'] = 'شعبة بن الحجاج'
        # jarh: transmitter + «وكذلك قال النسائي» (R2, printed text)
        rec['jarh'] = ('قال إسحاق بن منصور عن يحيى بن معين: ثقة ـ '
                       'وكذلك قال النسائي ـ وقال أبو حاتم: صالح')
        # hadith: both full matns (R2)
        rec['hadith'] = ('ورد في ترجمته عند المزي حديثان بنصيهما: الأول '
                         'حديث أبي جري الهجيمي، رواه النسائي عن محمد بن '
                         'عبد الله المخرمي عن هشام بن عبد الملك '
                         'الطيالسي عن سلام بن مسكين: حدثنا عقيل بن طلحة '
                         'السلمي عن أبي جري الهجيمي أنه قال: يا رسول '
                         'الله إنا قوم من أهل البادية نحب أن تعلمنا عملا '
                         'لعل الله أن ينفعنا به، قال: لا تحقرن من '
                         'المعروف شيئا ولو أن تفرغ من دلوك في إناء '
                         'المستسقي، ولو أن تكلم أخاك ووجهك إليه منبسط، '
                         'وإياك وسبل الإزار فإنها من الخيلاء، والخيلاء لا '
                         'يحبها الله، وإن سبك رجل بما يعلم منك فلا تسبه '
                         'بما تعلم منه فيكون أجر ذلك لك، ووباله عليه ـ '
                         'والثاني حديث الأشعث بن قيس، رواه ابن ماجه من '
                         'حديث يزيد بن هارون وغيره عن حماد بن سلمة: '
                         'حدثنا حماد بن سلمة عن عقيل بن طلحة عن مسلم بن '
                         'هيصم عن الأشعث بن قيس قال: أتيت النبي صلى الله '
                         'عليه وسلم في رهط من قومي لا يروني أفضلهم، '
                         'فقلنا: يا رسول الله إنا نزعم أنكم منا، فقال '
                         'النبي صلى الله عليه وسلم: لا نحن بنو النضر بن '
                         'كنانة، لا ننتفي من أبينا، ولا نقفوا أمنا، قال '
                         'الأشعث: لا أسمع أحدا نفى قريشا من النضر بن '
                         'كنانة إلا جلدته')
    elif e == 4663:
        # hadith tail (R3)
        rec['hadith'] = ('روى له أبو داود عن لقمان بن عامر عن عتبة بن '
                         'عبد السلمي قال: استكسيت رسول الله صلى الله '
                         'عليه وسلم فكساني خيشتين، فلقد رأيتني ألبسهما '
                         'وأنا من أكسى أصحابي')
        # live IW 5048 confirmation appended to the mursal alert
        for a in rec['alerts']:
            if a['name'] == 'علاقة مرسلة':
                a['note'] += '، وأكدت صفحة إسلام ويب 5048 الحية: وأبي عبد الله الصنابحي، مرسل'
        add_alert(rec, 'عتبة بن فرقد وهم',
                  'تعقيب حاشية المطبوع على صاحب الكمال: ذكر في شيوخه '
                  'عتبة بن فرقد وهو وهم، فإنه لم يدركه، وإنما يروي عن '
                  'لقمان بن عامر عن عتبة بن عبد، فلم يدرج عتبة بن فرقد '
                  'شيخا')
    elif e == 4664:
        # jarh: «قرأ التوراة» + transmitter (R3)
        rec['jarh'] = ('قال أبو الحسن الميموني عن أحمد بن حنبل: عقيل بن '
                       'معقل من ثقاتهم، وعبد الصمد بن معقل: ثقة، وهما من '
                       'أهل اليمن ـ وقال في موضع آخر: سمعت ابن حنبل '
                       'يقول: عقيل بن معقل قرأ التوراة ـ وقال إسحاق بن '
                       'منصور عن يحيى بن معين: ثقة')
        # hadith: live nushra isnad (IW 5049)
        rec['hadith'] = ('روى له أبو داود حديثين، وحديث النشرة عند المزي '
                         'بإسناد عبد الرزاق عن عقيل بن معقل قال: سمعت '
                         'وهب بن منبه يحدث عن جابر بن عبد الله قال: سئل '
                         'النبي صلى الله عليه وسلم عن النشرة فقال: هي '
                         'من عمل الشيطان')
        for b in rec['talamid']:
            if b['name'] == 'ابنه إبراهيم بن عقيل':
                b['name'] = 'إبراهيم بن عقيل بن معقل'
            if b['name'] == 'يوسف بن عبد الصمد بن معقل':
                b['name'] = 'يوسف بن عبد الصمد بن معقل بن منبه'
        add_alert(rec, 'أسماء التلاميذ',
                  'تلميذه ابنه إبراهيم بن عقيل فأثبت باسمه الكامل إبراهيم '
                  'بن عقيل بن معقل، وتلميذه يوسف بن عبد الصمد بن معقل '
                  'فأثبت باسمه الكامل يوسف بن عبد الصمد بن معقل بن منبه '
                  'كما في المطبوع')
    elif e == 4666:
        # hi 0 -> 1, age «مائة سنة» (R3); places dropped (inferred from
        # the son's hadith; son's record 5071 leaves places empty)
        rec['hi'] = 1
        rec['age'] = 'مائة سنة'
        rec['places'] = []
        for b in rec['talamid']:
            if b['name'] == 'ابنه عبيد الله بن عكراش':
                b['name'] = 'عبيد الله بن عكراش'
        rec['chain_title'] = ('سلسلة روايته عن النبي صلى الله عليه وسلم '
                              'إلى عبيد الله بن عكراش')
        add_alert(rec, 'المدينة من حديث الابن',
                  'قيد المسودة المدينة قدم عليها بصدقات قومه مستنتج من '
                  'حديث الابن المكتوب في ترجمة ابنه عبيد الله، لا من نص '
                  'ترجمة عكراش نفسها، وسجل الابن 5071 نفسه يترك places '
                  'فارغة، فحذف القيد')
        add_alert(rec, 'اسم التلميذ',
                  'تلميذه في المتن ابنه عبيد الله بن عكراش فأثبت في '
                  'الصندوق باسمه المجرد عبيد الله بن عكراش ليوافق ذيل '
                  'السلسلة، وهو الراوي 5071 في الكتاب')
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
    if e == 4654:
        note += '، والمدخل 4651 مغطى سابقا بترجمته 3988، والمدخلان 4652 و4653 مؤجلان بالاسم 149 و150 تمييز'
    if e == 4655:
        note += '، والمدخل 4656 مؤجل بالاسم 151 بلا ترجمة، وبعدها صفحة الإحالة 5041 وهي الكسر 277'
    if e == 4657:
        note += '، وبينها وبين 4655 صفحة الإحالة 5041 وهي الكسر 277 بعد سقوط المدخل 4656 بلا ترجمة'
    if e == 4658:
        note += '، وبينها وبين 4655 صفحة الإحالة 5041 وهي الكسر 277، وترتيب المزي هنا يخالف ترتيب التقريب فيقدم العقيلي على الشامي'
    if e == 4662:
        note += '، والمدخل 4661 مغطى سابقا بترجمته 3997'
    if e == 4666:
        note += '، والمدخل 4665 مغطى سابقا بترجمته 4001'
    if e == 4668:
        note += '، والمدخل 4667 مغطى سابقا بترجمته 4003'
    if e == 4670:
        note += '، والمدخل 4669 مؤجل بالاسم 152 تمييز'
    if e == 4671:
        note += '، والمدخلان 4672 و4673 مغطيان سابقا بترجمتيهما 4008 و4009'
    if e == 4674:
        note += '، والمدخلان 4672 و4673 مغطيان سابقا بترجمتيهما 4008 و4009'
    if e == 4675:
        note += '، والمدخل 4669 مؤجل بالاسم 152 تمييز'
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
                         and 'تنبيه القطع' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch329_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch329.json', 'w', encoding='utf-8') as f:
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

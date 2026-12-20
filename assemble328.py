# -*- coding: utf-8 -*-
"""Assemble batch 328 from the scout drafts scout_4603-4634.json
(entries 4631-4634) and scout_4635-4666.json (entries 4635-4650).
16 new narrators (5316-5331) = Taqrib entries 4631-4650 in entry order;
2 covered (4641<-338, 4647<-461);
2 deferred by name (#147 4637, #148 4639);
4 breaks (273 = IW 5020 wahm «عقبة بن أبي زينب», 274 = IW 5022
referral «عقبة بن شداد», 275 = IW 5028 referral «عقبة بن عبيد أبو
الرحال في الكنى», 276 = IW 5034 referral «عقبة ويقال عتبة بن محمد
بن الحارث»).
Every head + list + jarh was re-opened LIVE: six researchers (R1-R6)
read the Taqrib texts on Shamela 8609/320-321 in full and the printed
Tahdhib al-Kamal (vol 20, archive.org tkar20_djvu.txt); a live-browser
task read all Islamweb content/1001 heads 5014-5037 directly (no
reCAPTCHA in the live browser), confirming the four breaks; a second
live-browser task read the four disputed passages verbatim (IW 5023
talamid of 4640, IW 5025 jarh + lists of 4642, IW 5029 talamid of
4645, IW 5032 shuyukh of 4648); and the assembler himself re-read
the printed Tahdhib al-Kamal vol 20 text to settle every discrepancy
(see audit).
BREAK-NUMBERING DECISION (coordinator, interim note 03:05 EET):
R2/R3/R4/R5 recommended NOT numbering the four unnumbered pages as
breaks; REJECTED on the batch-326 precedent (audit_batch326.md line
27: entry 4595 deferred by name #144 AND its page IW 4978 counted
as break 270). Every Islamweb page between two numbered tarjamas
that is not itself a numbered tarjama consumes a break, whether it
is a deferred entry's page or a referral with no entry.
FINDINGS (assembler, live printed text governs):
- 4631: the scout's `full` is wrong on all four R1 entries — replaced
  by the live texts; 4631's shaykh list is ONE (Ibn Amr thabit) — Ibn
  Umar is NOT in «روى عن» at all, only in al-Ala'i's hashiya, so he
  is no box at all (not mukhtalaf); the hashiya texts are documented
  in an alert. The scout's jarh adds al-Ujayli's «بصري تابعي ثقة» —
  that saying is NOT in the matn at all, only in Bashar Awwad's
  hashiya («وثقه العجلى وابن سعد...») — REMOVED from jarh.
- 4634: tabaqa «الأولى» (sahabi precedent 5284); jarh completed to
  all five sayings from R1 (Ahmad via al-Maymuni, Abu Hatim x2,
  al-Zubayr ibn Bakkar, Ibn Abd al-Barr); hadith filled with the
  standard «روى له... ولم يرد... حديث بنصه» (the scout left it empty).
- 4636: trim 19+15 -> 6+6; Isra'il ibn Yunus death ت 160 (register
  majority, R2 — the scout's ت 162 is the minority form).
- 4642: jarh rewritten from the printed text + live IW 5025: al-Nasai
  «ليس بثقة» CONFIRMED live (printed OCR garbled); Amr ibn Ali
  «ليس بالحافظ» CONFIRMED live with its continuation; Abu Hatim's
  «قيل له» continuation (Muhammad ibn Awf's report) restored from
  the printed text; Abu Salama al-Tabudhaki's statement on the
  tadlis restored in its printed form («عن قيس بن سعد عن عطاء»);
  Yaqub ibn Sufyan «ضعيف» is a printed-edition HASHIYA only — it
  does not appear on live IW 5025 at all — EXCLUDED.
- 4645: the two talamid the printed extraction garbles (al-Hakam ibn
  al-Mubarak, Sulayman ibn Abd al-Rahman) CONFIRMED live on IW 5029
  (5th and 6th in the list); the full 23-name list stands.
- 4648: the five shuyukh CONFIRMED live on IW 5032 (the printed
  extraction shows only two); the scout's five stand, in live order.
- 4640: the first two talamid (Subayh Abu al-Wasim, al-Salt ibn
  Dinar) CONFIRMED live on IW 5023.
- 4646: chain tail fixed to the full box name (Abu Abd al-Rahman
  al-Nadr ibn Mansur al-Anazi al-Fazari); a second mawquf hadith in
  the body is noted in an alert (R4).
- 4649: the scout's hi=0 is WRONG (the chain's middle is the
  narrator) — set hi=1; the Prophet stays the chain head.
- 4648: the shaykh box «أبوه قبيصة بن عقبة» renamed to the bare name
  «قبيصة بن عقبة» so chain head and box agree (the live list calls
  him «أبيه قبيصة بن عقبة» — documented in an alert).
- 4631/4632/4633/4634 `full` replaced by the live texts (R1); 4645's
  `full` in the scout file is CLEAN (R4's «ع��بة» corruption claim
  does not reproduce in the file bytes — no fix needed).
- 4637/4639 deferred: R2's chain for 4637 is REJECTED as worded
  («رؤية» Ibn Umar is not riwaya); the grandfather of al-Hakam ibn
  Abi Sulayman (ibn Ghaylan vs ibn Abi Mahlaq) stays OPEN until the
  deferral is resolved from live IW 5020.
TK = entry - 661 (4631-4636), - 662 from 4638, - 663 from 4640.
IW = TK + 1044, + 1045 from TK 3976, + 1046 from TK 3977, + 1047
from TK 3982, + 1048 from TK 3987. Next break 277; next
name-deferral #149. Resume batch 329 from entry 4651 (TK 3988,
IW 5036).
Full untrimmed records are archived to data/full_lists_archive/
batch328_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT_A = BASE + 'data/scout_ahead/scout_4603-4634.json'
SCOUT_B = BASE + 'data/scout_ahead/scout_4635-4666.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4631: (3970, 5014, 320), 4632: (3971, 5015, 320),
    4633: (3972, 5016, 320), 4634: (3973, 5017, 320),
    4635: (3974, 5018, 320), 4636: (3975, 5019, 320),
    4638: (3976, 5021, 320), 4640: (3977, 5023, 321),
    4642: (3979, 5025, 321), 4643: (3980, 5026, 321),
    4644: (3981, 5027, 321), 4645: (3982, 5029, 321),
    4646: (3983, 5030, 321), 4648: (3985, 5032, 321),
    4649: (3986, 5033, 321), 4650: (3987, 5035, 321),
}
OFF = {  # entry: (TK offset, IW offset)
    4631: (661, 1044), 4632: (661, 1044), 4633: (661, 1044),
    4634: (661, 1044), 4635: (661, 1044), 4636: (661, 1044),
    4638: (662, 1045), 4640: (663, 1046), 4642: (663, 1046),
    4643: (663, 1046), 4644: (663, 1046), 4645: (663, 1047),
    4646: (663, 1047), 4648: (663, 1047), 4649: (663, 1047),
    4650: (663, 1048),
}
ORDER = [4631, 4632, 4633, 4634, 4635, 4636, 4638, 4640,
         4642, 4643, 4644, 4645, 4646, 4648, 4649, 4650]
N0 = 5316

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4636: {'shuyukh': ['عبيد الله بن عمر', 'مالك بن أنس',
                    'شعبة بن الحجاج', 'سليمان الأعمش',
                    'هشام بن عروة', 'مسعر بن كدام'],
        'talamid': ['أحمد بن حنبل', 'إسحاق بن راهويه',
                    'أبو نعيم الفضل بن دكين',
                    'أبو بكر عبد الله بن محمد بن أبي شيبة',
                    'محمد بن عبد الله بن نمير',
                    'أبو سعيد عبد الله بن سعيد الأشج']},
 4642: {'shuyukh': ['عطاء بن أبي رباح', 'الحسن البصري',
                    'محمد بن سيرين', 'قتادة', 'نافع مولى ابن عمر',
                    'سالم بن عبد الله بن عمر'],
        'talamid': ['عبد الله بن المبارك', 'يزيد بن هارون',
                    'شيبان بن فروخ', 'آدم بن أبي إياس',
                    'عبيد الله بن موسى', 'أبو قتيبة سلم بن قتيبة']},
 4644: {'talamid': ['سليمان التيمي', 'عبد الله بن عون',
                    'علي بن زيد بن جدعان', 'قتادة',
                    'محمد بن سيرين', 'يحيى بن أبي كثير']},
 4645: {'shuyukh': ['عبد الرحمن بن عمرو الأوزاعي', 'إسماعيل بن عياش',
                    'يونس بن يزيد الأيلي', 'سعيد بن عبد العزيز',
                    'إبراهيم بن أدهم', 'أرطاة بن المنذر'],
        'talamid': ['العباس بن الوليد بن مزيد البيروتي',
                    'أبو مسهر عبد الأعلى بن مسهر الغساني',
                    'نعيم بن حماد', 'عيسى بن يونس الفاخوري',
                    'هارون بن معروف', 'عبد الوهاب بن نجدة الحوطي']},
 4648: {'talamid': ['النسائي', 'محمد بن إسحاق بن خزيمة',
                    'محمد بن عبد الله الحضرمي',
                    'محمد بن مسلم بن وارة الرازي',
                    'محمد بن علي الحكيم الترمذي',
                    'عبيد بن كثير التمار الكوفي']},
 4650: {'shuyukh': ['عبد الله بن عمرو بن العاص', 'عبد الله بن عمر',
                    'عقبة بن عامر الجهني', 'أبو تميم الجيشاني',
                    'أبو عبد الرحمن الحبلي',
                    'عبد الله بن الحارث بن جزء الزبيدي'],
        'talamid': ['جعفر بن ربيعة', 'حرملة بن عمران',
                    'حيوة بن شريح', 'عبد الله بن لهيعة',
                    'سليمان بن أبي زينب', 'عامر بن يحيى المعافري']},
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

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

scout = json.load(open(SCOUT_A, encoding='utf-8')) + json.load(open(SCOUT_B, encoding='utf-8'))
by_entry = {}
for r in scout:
    if r.get('status') == 'جديد' and r.get('entry') in ORDER:
        by_entry[r['entry']] = r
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
    # ---- live-verified corrections (researchers R1-R6 + assembler, printed TK vol 20) ----
    if e == 4631:
        # full: live Taqrib (Shamela 320) — the scout's wording differs
        # («يقال له يعقوب أيضا» vs live «ويقال فيه يعقوب»)
        rec['full'] = ('عقبة ابن أوس السدوسي البصري ويقال فيه يعقوب وقيل '
                       'هما أخوان صدوق من الرابعة ووهم من قال له صحبة '
                       'د س ق')
        # jarh: the scout adds al-Ujayli's «بصري تابعي ثقة» — NOT in the
        # matn at all, only in Bashar Awwad's hashiya — REMOVED; the
        # transmitter of Ibn Main's saying restored (R1)
        rec['jarh'] = ('قال عباس الدوري عن يحيى بن معين: عقبة بن أوس هو '
                       'يعقوب بن أوس ـ وقال محمد بن سعد: كان ثقة قليل '
                       'الحديث ـ وذكره ابن حبان في كتاب الثقات')
        # shuyukh: ONE only — Ibn Umar is not in «روى عن» at all, only
        # in al-Ala'i's hashiya, so he is no box at all (not mukhtalaf)
        rec['shuyukh'] = [b for b in rec['shuyukh']
                          if b['name'] != 'عبد الله بن عمر بن الخطاب']
        assert len(rec['shuyukh']) == 1
        # replace the scout's «القائمتان» alert (it claimed Ibn Umar
        # mukhtalaf) and fix the «اسمه» alert («أيضا» is not in the text)
        new_alerts = []
        for a in rec['alerts']:
            if a['name'] == 'القائمتان':
                new_alerts.append({'name': 'القائمتان',
                    'note': ('روى عن عبد الله بن عمرو بن العاص وحده في '
                             'متن المزي فأدرج شيخا واحدا ثابتا، ولم يدرج '
                             'عبد الله بن عمر بن الخطاب صندوقا لأنه لا '
                             'يرد في قائمة روى عن أصلا وإنما في حاشية '
                             'العلائي، وفي الحاشية نفسها عن ابن الجنيد '
                             'عن الغلابي أنه لم يسمع من عبد الله بن عمرو '
                             'وإنما يقول قال عبد الله بن عمرو، فأبقي ابن '
                             'عمرو ثابتا على سابقة 4606 إذ لا تبنى حالة '
                             'سماع على حاشية مطبوعة، وعنه 3 تلاميذ '
                             'فأدرجوا جميعا بلا قطع')})
            elif a['name'] == 'اسمه':
                new_alerts.append({'name': 'اسمه',
                    'note': ('يقال فيه يعقوب بن أوس، وقال ابن معين: عقبة '
                             'بن أوس هو يعقوب بن أوس، وقيل هما أخوان، '
                             'ووهم من قال له صحبة كما في التقريب')})
            else:
                new_alerts.append(a)
        rec['alerts'] = new_alerts
        add_alert(rec, 'قول العجلي حاشية لا متن',
                  'قول أحمد بن عبد الله العجلي بصري تابعي ثقة ليس في متن '
                  'الترجمة أصلا، إنما ورد في حاشية المحقق بشار عواد '
                  'بصيغة التلخيص وثقه العجلى وابن سعد ويعقوب وابن حبان '
                  'ولم يتكلم فيه أحد، فحذف من الجرح على قاعدة المشروع')
    elif e == 4632:
        # full: live Taqrib — the scout drops the whole ضبط phrase
        rec['full'] = ('عقبة ابن التوأم بمثناة مفتوحة ثم واو ساكنة ثم '
                       'همزة ثم ميم مقبول من السابعة م')
        for a in rec['alerts']:
            if a['name'] == 'القائمتان':
                a['note'] = a['note'].replace('فأدرجا بلا قطع',
                                              'فأدرجا جميعا بلا قطع')
    elif e == 4633:
        # full: live Taqrib — the scout's ضبط wording differs throughout
        rec['full'] = ('عقبة ابن أبي ثبيت بالمثلثة ثم الموحدة مصغر '
                       'وآخره مثناة [وهو ابن سريج] الراسبي البصري ثقة '
                       'من السادسة ق')
        # jarh: transmitter restored (R1)
        rec['jarh'] = ('قال إسحاق بن منصور عن يحيى بن معين: ثقة ـ '
                       'وذكره ابن حبان في كتاب الثقات')
    elif e == 4634:
        # full: live Taqrib — the scout adds «القرشي» and drops the
        # brackets around [أبو سروعة]
        rec['full'] = ('عقبة ابن الحارث ابن عامر ابن نوفل ابن عبد مناف '
                       'النوفلي [أبو سروعة] المكي صحابي من مسلمة الفتح '
                       'بقي إلى بعد الخمسين خ د ت س')
        rec['tabaqa'] = 'الأولى'
        # jarh: completed to all five sayings from R1 (the scout kept
        # only Ahmad and Abu Hatim's first)
        rec['jarh'] = ('قال أبو الحسن الميموني عن أحمد بن حنبل: عقبة بن '
                       'الحارث رجل من أصحاب النبي صلى الله عليه وسلم قد '
                       'روى عنه غير شيء ـ وقال أبو حاتم: عقبة بن الحارث '
                       'بن عامر أبو سروعة له صحبة، روى عنه ابن أبي مليكة '
                       'ـ وقال أبو حاتم في موضع آخر: أبو سروعة قاتل '
                       'خبيب له صحبة، اسمه عقبة بن الحارث بن عامر، '
                       'وليس هو عندي بعقبة بن الحارث الذي روى عنه ابن '
                       'أبي مليكة، ذاك قديم وهذا أدركه ابن أبي مليكة ـ '
                       'وقال الزبير بن بكار: فولد الحارث بن عامر: عقبة، '
                       'وهو أبو سروعة، وهو الذي قتل خبيب بن عدي ـ وقال '
                       'أبو عمر بن عبد البر: وأصح من هذا كله ما رواه '
                       'سفيان بن عيينة عن عمرو بن دينار أنه سمع جابر بن '
                       'عبد الله يقول: الذي قتل خبيبا أبو سروعة عقبة بن '
                       'الحارث بن عامر بن نوفل')
        rec['hadith'] = ('روى له البخاري وأبو داود والترمذي والنسائي '
                         'ولم يرد في ترجمته عند المزي حديث بنصه')
    elif e == 4636:
        # Isra'il ibn Yunus: ت 160 (register majority, R2)
        for b in rec['shuyukh']:
            if b['name'] == 'إسرائيل بن يونس':
                b['death'] = 'ت 160 هـ'
    elif e == 4642:
        # jarh: rewritten from the printed text + live IW 5025 — al-Nasai
        # «ليس بثقة» and Amr ibn Ali «ليس بالحافظ» confirmed live; Abu
        # Hatim's «قيل له» continuation and Abu Salama's statement
        # restored; Yaqub ibn Sufyan stays OUT (printed-edition hashiya
        # only — absent from live IW 5025 entirely)
        rec['jarh'] = ('قال عبد الله بن أحمد بن حنبل: سئل أبي عن عقبة '
                       'الأصم فقال: البراء بن عبد الله الغنوي أحب إلي '
                       'منه ـ وقال عباس الدوري عن يحيى بن معين: ليس '
                       'بشيء، وقال في موضع آخر: ليس بثقة ـ وقال أبو '
                       'سلمة التبوذكي: أخبرني الحسين بن عربي قال: نظرت '
                       'في كتاب عقبة الأصم فإذا أحاديثه هذه التي يحدث '
                       'بها عن عطاء إنما هي في كتابه عن قيس بن سعد عن '
                       'عطاء ـ وقال عبد الرحمن بن أبي حاتم: سألت أبي عن '
                       'عقبة الأصم فقال: لين الحديث، ليس بقوي، وأبو '
                       'هلال أحب إلينا منه، قيل له: إن محمد بن عوف حكى '
                       'عن أحمد بن حنبل أن عقبة الأصم ثقة، فقال: كيف '
                       'بما يروي عن عطاء عن أبي هريرة عن النبي صلى الله '
                       'عليه وسلم أنه نهى عن النظر في النجوم وحديث آخر '
                       'جميعا منكرين ـ وقال عمرو بن علي: روى عن الحسن '
                       'وعطاء، وكان ضعيفا واهي الحديث ليس بالحافظ، ما '
                       'سمعت أحدا يحدث عنه إلا أبا قتيبة، سمعته مرة '
                       'يقول: حدثنا عقبة الرفاعي ـ وقال أبو داود: ضعيف '
                       'ـ وقال النسائي: ليس بثقة ـ وقال أبو أحمد بن '
                       'عدي: بعض أحاديثه مستقيمة وبعضها ما لا يتابع '
                       'عليه')
    elif e == 4646:
        # chain tail: full box name (the scout abbreviates it); a second
        # mawquf hadith in the body is noted in an alert (R4)
        rec['chain'] = ['علي بن أبي طالب', 'عقبة بن علقمة اليشكري',
                        'أبو عبد الرحمن النضر بن منصور العنزي الفزاري']
        rec['chain_title'] = ('سلسلة روايته عن علي بن أبي طالب إلى أبي '
                              'عبد الرحمن النضر بن منصور العنزي الفزاري')
        add_alert(rec, 'حديث ثان موقوف في الجسم',
                  'في الجسم حديث ثان موقوف رواه أبو هشام الرفاعي عن '
                  'النضر بن منصور موقوفا: الزبير وطلحة جاراي في الجنة، '
                  'فذكر في التنبيه لا في حقل الحديث')
    elif e == 4648:
        # box name «أبوه قبيصة بن عقبة» -> bare name so chain head and
        # box agree (the live list calls him «أبيه قبيصة بن عقبة»)
        for b in rec['shuyukh']:
            if b['name'] == 'أبوه قبيصة بن عقبة':
                b['name'] = 'قبيصة بن عقبة'
        add_alert(rec, 'أبوه قبيصة بن عقبة',
                  'شيخه الخامس في قائمة المزي هو أبوه قبيصة بن عقبة، '
                  'وأثبت في الصندوق باسمه المجرد قبيصة بن عقبة ليوافق '
                  'رأس السلسلة، وهو الراوي 123 في الكتاب')
    elif e == 4649:
        # the scout's hi=0 is WRONG — the narrator is the middle of the
        # chain, not its head; the Prophet stays the chain head
        rec['hi'] = 1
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
    if e == 4638:
        note += '، وبينهما صفحة الوهم 5020 وهي الكسر 273 بعد سقوط المدخل 4637 بلا ترجمة'
    if e == 4640:
        note += '، وبينهما صفحة الإحالة 5022 وهي الكسر 274 بعد سقوط المدخل 4639 بلا ترجمة'
    if e == 4642:
        note += '، والمدخل 4641 مغطى سابقا بترجمته 3978'
    if e == 4645:
        note += '، وبينهما صفحة الإحالة 5028 وهي الكسر 275'
    if e == 4648:
        note += '، والمدخل 4647 مغطى سابقا بترجمته 3984'
    if e == 4650:
        note += '، وبينهما صفحة الإحالة 5034 وهي الكسر 276'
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

with open(BASE + 'data/full_lists_archive/batch328_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch328.json', 'w', encoding='utf-8') as f:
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

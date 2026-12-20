# -*- coding: utf-8 -*-
"""Assemble batch 327 from the scout draft scout_4603-4634.json
(entries 4609-4630).
16 new narrators (5300-5315) = Taqrib entries 4609-4630 in entry order;
4 covered (4612<-1094, 4616<-795, 4622<-794, 4625<-82);
2 deferred by name (#145 4614, #146 4620);
2 breaks (271 = IW 4995 wahm «عطاء الزيات», 272 = IW 5005 wahm
«عطية بن قيس... النهي عن النوم على بطنه»).
Every head + list + jarh was re-opened LIVE: six researchers (R1-R6)
read the Taqrib texts on Shamela 8609/318-320 in full and the printed
Tahdhib al-Kamal (vol 20, archive.org tkar20_djvu.txt); a live-browser
task read all Islamweb content/1001 heads 4992-5013 directly (no
reCAPTCHA in the live browser); a second live-browser task read the
full matn of 4629 (IW 5012) and the lists of 4630 (IW 5013) verbatim;
a third live-browser task read the disputed passages verbatim
(IW 5000 matn of 4617, IW 5003 talamid of 4621, IW 5009 الضحاك بن
حمرة + دحيم for 4626); and the assembler himself re-read the printed
Tahdhib al-Kamal vol 20 text to settle every discrepancy (see audit).
FINDINGS (assembler, live printed text governs):
- 4611 Abu Hurayra: mukhtalaf (al-Mizzi «وهو حديث مختلف في إسناده»);
  the scout already marked it so and R1 recommends it — the isnad
  dispute attaches to this sole link, on the 4596 precedent (a single
  dispute against the isnad's claim is mukhtalaf, not mursal).
- 4621 talamid: the printed extraction shows only two explicitly
  (ربيعة garbled to «ربيعة بن السعدي») — live IW 5003 confirms all
  four verbatim: إسماعيل بن عبيد الله، ربيعة بن يزيد الدمشقي، عطية
  بن قيس، محمد بن عطية السعدي.
- 4623 عن/عنه inversion: the printed extraction lists عبد الملك بن
  عمير وكثير بن السائب ومجاهد under «روى عن» — WRONG; the hadith
  isnad in the same body («عن عبد الملك بن عمير عن عطية القرظي») and
  «أخرجه النسائي من حديث مجاهد عنه» prove all three are talamid.
- 4626 الضحاك بن حمرة (not حمزة): live IW 5009 reads «الضحاك بن
  حمرة الأملوكي» verbatim; and دحيم «ضعيف الحديث» verbatim — the
  scout's spellings stand.
- 4617 matn: live IW 5000 confirms the scout's wording verbatim.
- 4629 hadith: the scout's matn is abridged; replaced by the full
  matn from live IW 5012. 4630 lists: live IW 5013 confirms the
  garbled names «خالد بن زياد بن جارية» and «محمد بن عبد الله بن عباد».
- 4615, 4624, 4626, 4627, 4630 need 6+6 trims — the scout's
  «بلا قطع» claims are false under the render cap of 6 (batch 293).
TK = entry - 659 (4609-4613), - 660 from 4615 (4614 [تمييز] has no TK
tarjama), - 661 from 4621 (4620 [تمييز] has no TK tarjama). IW = TK
+ 1042 (4609-4611), + 1043 from TK 3953 (break 271), + 1044 from TK
3962 (break 272). Next break 273; next name-deferral #147.
Full untrimmed records are archived to data/full_lists_archive/
batch327_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal») are
replaced with Arabic (visible-field scan forbids Latin)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4603-4634.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4609: (3950, 4992, 318), 4610: (3951, 4993, 318),
    4611: (3952, 4994, 318), 4613: (3954, 4997, 319),
    4615: (3955, 4998, 319), 4617: (3957, 5000, 319),
    4618: (3958, 5001, 319), 4619: (3959, 5002, 319),
    4621: (3960, 5003, 319), 4623: (3962, 5006, 319),
    4624: (3963, 5007, 319), 4626: (3965, 5009, 319),
    4627: (3966, 5010, 320), 4628: (3967, 5011, 320),
    4629: (3968, 5012, 320), 4630: (3969, 5013, 320),
}
OFF = {  # entry: (TK offset, IW offset)
    4609: (659, 1042), 4610: (659, 1042), 4611: (659, 1042),
    4613: (659, 1043), 4615: (660, 1043), 4617: (660, 1043),
    4618: (660, 1043), 4619: (660, 1043), 4621: (661, 1043),
    4623: (661, 1044), 4624: (661, 1044), 4626: (661, 1044),
    4627: (661, 1044), 4628: (661, 1044), 4629: (661, 1044),
    4630: (661, 1044),
}
ORDER = [4609, 4610, 4611, 4613, 4615, 4617, 4618, 4619,
         4621, 4623, 4624, 4626, 4627, 4628, 4629, 4630]
N0 = 5300

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4615: {'shuyukh': ['عامر الشعبي', 'أنس بن مالك',
                    'عكرمة مولى ابن عباس', 'محمد بن جحادة',
                    'الضحاك بن مزاحم', 'أبو إسحاق الشيباني'],
        'talamid': ['سفيان الثوري', 'شريك بن عبد الله النخعي',
                    'أبو أسامة حماد بن أسامة', 'عبد الواحد بن زياد',
                    'سيف بن عمر التميمي', 'مندل بن علي']},
 4624: {'shuyukh': ['سفيان بن عيينة', 'مسعر بن كدام',
                    'شريك بن عبد الله', 'أبو حنيفة النعمان بن ثابت',
                    'محمد بن مسلم الطائفي', 'قيس بن الربيع'],
        'talamid': ['الحسين بن عيسى البسطامي',
                    'أحمد بن أبي طيبة الجرجاني',
                    'إسحاق بن إبراهيم الطلقي الجرجاني',
                    'عباد بن يعقوب الأسدي',
                    'عبد الجبار بن عاصم النسائي',
                    'هشام بن عبيد الله الرازي']},
 4626: {'shuyukh': ['سليم بن عامر الخبائري', 'عطاء بن أبي رباح',
                    'قتادة بن دعامة', 'عطاء بن يزيد الليثي',
                    'سعد بن إبراهيم بن عبد الرحمن بن عوف',
                    'الضحاك بن حمرة الأملوكي'],
        'talamid': ['الوليد بن مسلم', 'بقية بن الوليد',
                    'أبو اليمان الحكم بن نافع',
                    'عبد الله بن محمد النفيلي', 'علي بن عياش',
                    'مسلمة بن علي الخشني']},
 4627: {'shuyukh': ['شعبة بن الحجاج', 'سفيان الثوري', 'مالك بن أنس',
                    'ليث بن سعد', 'عبد الرحمن بن عمرو الأوزاعي',
                    'مسعر بن كدام'],
        'talamid': ['مسعود بن جويرية الموصلي',
                    'إسحاق بن أبي إسرائيل',
                    'علي بن حجر السعدي المروزي',
                    'عبيد الله بن عمر القواريري', 'داود بن رشيد',
                    'عبد الله بن محمد النفيلي']},
 4630: {'talamid': ['حسان بن أبي وجزة',
                    'خالد بن زياد بن جارية الأنصاري',
                    'عبد الملك بن عمير', 'مجاهد بن جبر المكي',
                    'محمد بن عبيد الله الثقفي أبو عون',
                    'يعلى بن عطاء العامري']},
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
    # '58 هـ' -> 'ت 58 هـ'; 'بعد 160 هـ' -> 'ت بعد 160 هـ';
    # bare '146' -> 'ت 146 هـ'; 'غير مذكورة في الترجمة' -> 'غير مذكورة'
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
    if r['status'] == 'جديد':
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
        a['note'] = a['note'].replace('mukhtalaf', 'مختلف فيه'
                                      ).replace('mursal', 'مرسلة')
    # normalize bare box deaths ('58 هـ' -> 'ت 58 هـ')
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
    # ---- live-verified corrections (researchers R1-R6 + assembler, printed TK vol 20) ----
    if e == 4609:
        # second hadith in the body (R1): يعلى عن أبيه عن أوس بن أبي أوس
        # (الوضوء عند الكظامة، رواه أبو داود) — the scout omitted it
        rec['hadith'] = (rec['hadith'] + ' ـ وحديث ثان في الجسم: عن يعلى '
                         'بن عطاء عن أبيه عن أوس بن أبي أوس الثقفي قال: '
                         'رأيت رسول الله صلى الله عليه وسلم أتى كظامة '
                         'قوم فتوضأ ومسح على نعليه وقدميه، رواه أبو داود '
                         'وليس له عنده غيره')
    elif e == 4610:
        # chain tail: the scout abbreviates it; the full name is in the
        # talamid list and in al-Mizzi's head (R1)
        rec['chain'] = ['أبو أسيد بن ثابت الأنصاري', 'عطاء الشامي',
                        'عبد الله بن عيسى بن عبد الرحمن بن أبي ليلى']
        rec['chain_title'] = ('سلسلة روايته عن أبي أسيد بن ثابت إلى عبد '
                              'الله بن عيسى بن عبد الرحمن بن أبي ليلى')
    elif e == 4611:
        # Abu Hurayra: mukhtalaf, not thabit (al-Mizzi «وهو حديث مختلف
        # في إسناده»); the scout already marked it so, R1 recommends it;
        # decided mukhtalaf on the 4596 precedent — the isnad dispute
        # attaches to this sole link
        add_alert(rec, 'روايته عن أبي هريرة مختلف فيها',
                  'قال المزي عن حديثه الوحيد عن أبي هريرة: وهو حديث مختلف '
                  'في إسناده، فسماعه منه مختلف فيه لا ثابت، على سابقة نفي '
                  'السماع في 5271 و5272؛ ولم يصف المزي روايته عنه بالمرسل '
                  'صريحا فلم تجعل مرسلة')
    elif e == 4613:
        # sahaba tabaqa normalized to the book's ordinal wording
        # (precedent: 5284 in batch 326)
        rec['tabaqa'] = 'الأولى'
        # سليم بن عامر: ت 130 هـ, not ت 112 (R2 — the scout swapped his
        # death with Makhul's; the register has ت 130 nine times)
        for b in rec['talamid']:
            if b['name'] == 'سليم بن عامر':
                b['death'] = 'ت 130 هـ'
        # غضيف: the relations register says غير مذكورة (7 uses); record
        # 504's own «بضع وستين» is noted as a discrepancy in the audit
    elif e == 4615:
        # box deaths from the unified register (R2): إبراهيم التيمي ت 92،
        # الضحاك ت 105 (not 102)، أبو أسامة ت 201، أبو مخنف ت 157،
        # مندل ت 167، نوح بن دراج ت 182
        deaths = {'إبراهيم التيمي': 'ت 92 هـ', 'الضحاك بن مزاحم': 'ت 105 هـ',
                  'أبو أسامة حماد بن أسامة': 'ت 201 هـ',
                  'أبو مخنف لوط بن يحيى': 'ت 157 هـ',
                  'مندل بن علي': 'ت 167 هـ', 'نوح بن دراج': 'ت 182 هـ'}
        for b in rec['shuyukh'] + rec['talamid']:
            if b['name'] in deaths:
                b['death'] = deaths[b['name']]
    elif e == 4618:
        # chain tail: the scout drops the kunya; the full name is in the
        # talamid list and in al-Mizzi's head (R3)
        rec['chain'] = ['القاسم أبو عبد الرحمن الشامي',
                        'عطية بن سليمان أبو الغيث',
                        'أبو سفيان عبد الرحمن بن عبد رب']
        rec['chain_title'] = ('سلسلة روايته عن القاسم أبي عبد الرحمن إلى '
                              'أبي سفيان عبد الرحمن بن عبد رب')
    elif e == 4621:
        # full: the scout's text has a corrupted char «��لشام» — the live
        # Taqrib reads «نزل الشام» (R4)
        rec['full'] = ('عطية ابن عروة السعدي جد عروة ابن محمد مختلف في '
                       'اسم جده وربما قيل فيه عطية ابن سعد صحابي نزل '
                       'الشام له ثلاثة أحاديث د ت ق')
        rec['tabaqa'] = 'الأولى'
        # talamid: live IW 5003 confirms all four verbatim (the printed
        # extraction shows only two explicitly) — the scout's list stands
    elif e == 4623:
        rec['tabaqa'] = 'الأولى'
        # box deaths from the unified register (R6): عبد الملك بن عمير
        # ت 136، مجاهد بن جبر المكي ت 104
        for b in rec['talamid']:
            if b['name'] == 'عبد الملك بن عمير':
                b['death'] = 'ت 136 هـ'
            if b['name'] == 'مجاهد بن جبر المكي':
                b['death'] = 'ت 104 هـ'
    elif e == 4626:
        # full: live Taqrib (Shamela 319) reads «عفير بالتصغير» — the
        # scout's «بفتح أوله ومهملة وفاء مكبر» is not in the text (R5)
        rec['full'] = ('عفير بالتصغير ابن معدان الحمصي المؤذن ضعيف من '
                       'السابعة ت ق')
        # سليم بن عامر الخبائري: ت 130 هـ (same correction as 4613)
        for b in rec['shuyukh']:
            if b['name'] == 'سليم بن عامر الخبائري':
                b['death'] = 'ت 130 هـ'
        # jarh: the scout omits two body statements (R5) and the
        # transmitters of Ibn Main's three sayings and Ahmad's — rewritten
        # in full from the printed body; دحيم «ضعيف الحديث» and الضحاك
        # بن حمرة confirmed verbatim on live IW 5009
        rec['jarh'] = ('قال أحمد بن أبي يحيى عن أحمد بن حنبل: ضعيف منكر '
                       'الحديث ـ وقال إسحاق بن منصور عن يحيى بن معين: لا '
                       'شيء ـ وقال عثمان بن سعيد الدارمي عن يحيى بن معين: '
                       'ليس بشيء ـ وقال دحيم: ضعيف الحديث ـ وقال عباس '
                       'الدوري عن يحيى بن معين: ليس بثقة ـ وقال الجوزجاني: '
                       'قلت ليحيى بن معين: عفير بن معدان تضمه إلى أبي '
                       'مهدي؟ قال: هو قريب منه، أحاديث سليم بن عامر تلك '
                       'من أين وقع عليها ـ وقال أبو مسهر عن محمد بن شعيب: '
                       'أبرأ إليكم من حديث عفير بن معدان وسعيد بن سنان '
                       'وهو أبو مهدي ـ وقال أبو حاتم: ضعيف الحديث يكثر '
                       'الرواية عن سليم بن عامر عن أبي أمامة عن النبي صلى '
                       'الله عليه وسلم ما لا أصل له لا يشتغل بروايته ـ '
                       'وقال أبو داود: شيخ صالح ضعيف الحديث ـ وقال '
                       'النسائي: ليس بثقة ولا يكتب حديثه ـ وقال أبو أحمد '
                       'بن عدي: عامة رواياته غير محفوظة')
        # hadith: the scout left it empty — بلا نص with the standard
        # formulation (symbols ت ق = الترمذي وابن ماجة)
        rec['hadith'] = ('روى له الترمذي وابن ماجة ولم يرد في ترجمته عند '
                         'المزي حديث بنصه')
    elif e == 4627:
        # jarh: the scout drops Ibn Ammar's «كان كأنه عراقي» (R5)
        rec['jarh'] = rec['jarh'].replace(
            'كان عفيف أحفظ من المعافى بن عمران',
            'كان عفيف أحفظ من المعافى بن عمران كان كأنه عراقي')
    elif e == 4628:
        # chain: the scout's head «أبو أيوب الأنصاري» is not a direct
        # shaykh — the direct shaykh is the unnamed man of Banu Asad
        # (R5); the talmid's name has a corrupted char «��» in the scout
        rec['chain'] = ['رجل من بني أسد بن خزيمة',
                        'عفيف بن عمرو بن المسيب السهمي',
                        'بكير بن عبد الله بن الأشج']
        rec['chain_title'] = ('سلسلة روايته عن رجل من بني أسد بن خزيمة '
                              'إلى بكير بن عبد الله بن الأشج')
        for b in rec['talamid']:
            if 'بكير' in b['name']:
                b['name'] = 'بكير بن عبد الله بن الأشج'
        for a in rec['alerts']:
            if 'ما��ك' in a['note']:
                a['note'] = a['note'].replace('ما��ك', 'مالك')
    elif e == 4629:
        rec['tabaqa'] = 'الأولى'
        # full: the scout adds «ابن قيس» after «عم الأشعث» — not in the
        # live Taqrib text nor the norm dump (R6)
        rec['full'] = ('عفيف الكندي عم الأشعث وأخوه لأمه صحابي له حديث '
                       'في فضل علي س')
        # hadith: the scout's matn is abridged; the full matn from live
        # IW 5012 (the prayer scene is in the body verbatim)
        rec['hadith'] = ('روى له النسائي في خصائص علي حديثه بنصه، عن ابن '
                         'عفيف الكندي عن جده عفيف قال: جئت في الجاهلية '
                         'إلى مكة وأنا أريد أن أبتاع لأهلي من ثيابها '
                         'وعطرها فأتيت العباس وكان رجلا تاجرا فإني عنده '
                         'جالس إذ أقبل شاب فنظر إلى السماء ثم قام مستقبل '
                         'الكعبة فلم ألبث إلا يسيرا حتى جاء غلام فقام عن '
                         'يمينه ثم لم ألبث إلا يسيرا حتى جاءت امرأة فقامت '
                         'خلفهما فركع الشاب فركع الغلام والمرأة فرفع الشاب '
                         'فرفع الغلام والمرأة فسجد الشاب فسجد الغلام '
                         'والمرأة فقلت: يا عباس أمر عظيم، فقال: أمر عظيم، '
                         'تدري من هذا الشاب؟ هذا محمد بن عبد الله ابن أخي، '
                         'تدري من هذا الغلام؟ هذا علي بن أبي طالب ابن أخي، '
                         'تدري من هذه المرأة؟ هذه خديجة بنت خويلد زوجته، '
                         'إن ابن أخي هذا حدثني أن ربه رب السماوات والأرض '
                         'أمره بهذا الدين، ولا والله ما على ظهر الأرض على '
                         'هذا الدين غير هؤلاء الثلاثة')
    elif e == 4630:
        # full: live Taqrib (Shamela 320) — the scout drops the ضبط
        # phrase «بفتح أوله وتشديد القاف» and the brackets around
        # [الكوفي]; both restored verbatim (R6) — the bracket is verbatim
        # Taqrib, tofu documented, BRACKET_OK exception in verify
        rec['full'] = ('عقار بفتح أوله وتشديد القاف ابن المغيرة ابن شعبة '
                       'الثقفي [الكوفي] ثقة من الثالثة إلا أنه قديم الموت')
        # box deaths from the unified register (R6): المغيرة ت 50،
        # عبد الملك بن عمير ت 136، مجاهد بن جبر المكي ت 104
        deaths = {'المغيرة بن شعبة': 'ت 50 هـ',
                  'عبد الملك بن عمير': 'ت 136 هـ',
                  'مجاهد بن جبر المكي': 'ت 104 هـ'}
        for b in rec['shuyukh'] + rec['talamid']:
            if b['name'] in deaths:
                b['death'] = deaths[b['name']]
    # ---- end corrections ----
    # corrections are written with ':' separators; the visible-field scan
    # forbids ':' in every visible field, so clean them now (same as the
    # scout fields above: ':' dropped, ' ـ ' -> '، ')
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
    if e == 4613:
        note += '، وبينهما صفحة الوهم 4995 وهي الكسر 271، بعد سقوط المدخل 4612 مغطى سابقا'
    if e == 4615:
        note += '، بعد سقوط المدخل 4614 بلا ترجمة'
    if e == 4621:
        note += '، بعد سقوط المدخل 4620 بلا ترجمة'
    if e == 4623:
        note += '، وبينهما صفحة الوهم 5005 وهي الكسر 272'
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

with open(BASE + 'data/full_lists_archive/batch327_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch327.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 326 from the scout drafts scout_4571-4602.json
(entries 4584-4602) and scout_4603-4634.json (entries 4603-4608).
16 new narrators (5284-5299) = Taqrib entries 4584-4608 in entry order;
5 covered (4591<-31, 4592<-837, 4600<-855, 4601<-827, 4605<-636);
4 deferred by name (#141 4587, #142 4588, #143 4590, #144 4595);
2 breaks (269 = IW 4971 wahm «عطاء بن خالد», 270 = IW 4978 wahm
«عطاء بن أبي علقمة»).
Every head + list + jarh was re-opened LIVE: six researchers (R1-R6)
read the Taqrib texts on Shamela 8609/316-318 in full and the printed
Tahdhib al-Kamal (vol 20, archive.org tkar20_djvu.txt) where Islamweb
reCAPTCHA blocked browser.open; a live-browser task read all 25
Islamweb content/1001 heads 4967-4991 directly (no reCAPTCHA in the
live browser); a second live-browser task read four disputed passages
verbatim (IW 4968, 4981, 4982, 4990); and the assembler himself
re-read the printed Tahdhib al-Kamal vol 20 text for 4589 (jarh
completions) and 4596 (Uthman sama' dispute) and used it to settle
every discrepancy (see audit).
FINDINGS (assembler, live printed text governs):
- 4598 father's name: the scout said al-Mizzi's head has «سعد»;
  R4 "corrected" it to «سعيد» from the garbled printed OCR («سعندج»).
  Live IW 4981 reads «واسم أبيه أبي مروان سعد» verbatim — R4's
  correction is REJECTED, the scout's «سعد» stands (an OCR ambiguity
  resolved by the live page of the same source, not a contradiction
  of a clear printed reading).
- 4599 Abu Zur'a: live IW 4982 confirms the draft's wording
  including «فيهم فيه» verbatim, and adds «روى عنه ابن المبارك»
  before «دفن كتبه» — inserted.
- 4585 funeral-dua matn: live IW 4968 confirms «وأكرم نزله ومنقلبه»
  and the full matn — the draft's description-only hadith is replaced
  by the matn itself.
- 4607 «مرسلا»: live IW 4990 reads «ورواه من وجه آخر مرسلا» — the
  mursal is another chain of the same hadith, NOT Ata's narration
  from Abu Hurayra («سمعت أبا هريرة») — the scout's alert stands.
- 4596 Uthman: R4 said mukhtalaf, an independent re-reader said
  mursal (Ibn al-Madini «لم يلق عثمان», no counter-statement).
  DECIDED mukhtalaf: the project's own precedents 5271 (Mu'adh:
  «لم يسمعه منه وقد أدركه») and 5272 (Habib: al-Bukhari «لم يسمع
  من عروة») treat a single denial of sama' against the isnad's
  claim as mukhtalaf; mursal is reserved for cases where al-Mizzi
  himself labels the narration «مرسل» (5250, 5251, 5265, 5220).
  The printed body confirms the denial in the hashiya and the
  «عن عثمان» claim in the isnad.
- 4608 Ibn Abbas: mukhtalaf (al-Shaybani «ولا أظنه ذكره إلا عن ابن
  عباس»); the scout misattributed «أظنه» to Abu Ishaq — corrected.
- 4608 hadith: the draft said «بلا نص مستقل» — wrong; the matn is
  in the printed body verbatim (R6) — replaced by the matn itself.
- 4589 needs a shuyukh trim (8 -> 6): R2's «بلا قطع» claim is false
  under the render cap of 6 (batch 293 lesson); 4604 likewise
  (7+8 -> 6+6) despite R6's «بلا قطع».
TK = entry - 657 (4584-4587), - 658 from 4589 (4588 has no TK
tarjama), - 659 from 4596 (4595 is a wahm page). IW = TK + 1040
(4584-4587), + 1041 from TK 3931 (break 269), + 1042 from TK 3937
(break 270). Next break 271; next name-deferral #145.
Full untrimmed records are archived to data/full_lists_archive/
batch326_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal») are
replaced with Arabic (visible-field scan forbids Latin)."""
import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4571-4602.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4603-4634.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4584: (3927, 4967, 316), 4585: (3928, 4968, 317),
    4586: (3929, 4969, 317), 4589: (3931, 4972, 317),
    4593: (3935, 4976, 317), 4594: (3936, 4977, 317),
    4596: (3937, 4979, 318), 4597: (3938, 4980, 318),
    4598: (3939, 4981, 318), 4599: (3940, 4982, 318),
    4602: (3943, 4985, 318), 4603: (3944, 4986, 318),
    4604: (3945, 4987, 318), 4606: (3947, 4989, 318),
    4607: (3948, 4990, 318), 4608: (3949, 4991, 318),
}
OFF = {  # entry: (TK offset, IW offset)
    4584: (657, 1040), 4585: (657, 1040), 4586: (657, 1040),
    4589: (658, 1041), 4593: (658, 1041), 4594: (658, 1041),
    4596: (659, 1042), 4597: (659, 1042), 4598: (659, 1042),
    4599: (659, 1042), 4602: (659, 1042), 4603: (659, 1042),
    4604: (659, 1042), 4606: (659, 1042), 4607: (659, 1042),
    4608: (659, 1042),
}
ORDER = [4584, 4585, 4586, 4589, 4593, 4594, 4596, 4597,
         4598, 4599, 4602, 4603, 4604, 4606, 4607, 4608]
N0 = 5284

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4586: {'shuyukh': ['حرمي بن عمارة بن أبي حفصة',
                    'أبو نعيم الفضل بن دكين', 'يحيى بن آدم',
                    'محمد بن خازم الضرير أبو معاوية', 'زيد بن الحباب',
                    'يحيى بن يحيى النيسابوري'],
        'talamid': ['أحمد بن شعيب النسائي', 'محمد بن يزيد بن ماجة',
                    'عبد الله بن عبد الرحمن الدارمي',
                    'محمد بن إدريس الرازي أبو حاتم',
                    'عبد الله بن محمد بن أبي الدنيا أبو بكر',
                    'محمد بن عثمان بن أبي شيبة']},
 4589: {'shuyukh': ['سعيد بن جبير', 'حكيم بن شريك الهذلي',
                    'شفي الأصبحي', 'عباس بن جليد الحجري',
                    'عبد الله بن مسروح', 'عمار بن سعد التجيبي']},
 4594: {'shuyukh': ['عكرمة بن خالد المخزومي', 'أنس بن مالك',
                    'الحسن البصري', 'محمد بن سيرين',
                    'أبو الزبير المكي', 'عبد الله بن أبي مليكة'],
        'talamid': ['مروان بن معاوية الفزاري', 'حماد بن سلمة',
                    'إسماعيل بن عياش', 'عبد الوارث بن سعيد',
                    'هشام بن حسان', 'إبراهيم بن أدهم']},
 4598: {'talamid': ['موسى بن عقبة', 'سفيان الثوري', 'شعبة بن الحجاج',
                    'مسعر بن كدام', 'منصور بن المعتمر',
                    'محمد بن إسحاق بن يسار']},
 4599: {'shuyukh': ['سليمان الأعمش', 'سفيان الثوري', 'جعفر بن برقان',
                    'محمد بن عمرو بن علقمة', 'العلاء بن المسيب',
                    'واصل الأحدب'],
        'talamid': ['عبد الله بن المبارك', 'هشام بن عمار',
                    'الربيع بن نافع الحلبي أبو توبة',
                    'عمرو بن أبي سلمة التنيسي',
                    'موسى بن أيوب النصيبي',
                    'محمد بن المبارك الصوري']},
 4604: {'shuyukh': ['أبو هريرة', 'تميم الداري',
                    'عبيد الله بن عدي بن الخيار',
                    'أبو أيوب الأنصاري', 'أبو ثعلبة الخشني',
                    'أبو سعيد الخدري'],
        'talamid': ['محمد بن مسلم بن شهاب الزهري',
                    'سهيل بن أبي صالح', 'ذكوان أبو صالح السمان',
                    'إسماعيل بن عبيد الله بن أبي المهاجر',
                    'سليمان بن عطاء بن يزيد', 'هلال بن ميمون الرملي']},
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

scout = json.load(open(SCOUT1, encoding='utf-8')) + json.load(open(SCOUT2, encoding='utf-8'))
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
    if e == 4584:
        # full: live Taqrib (Shamela 316) keeps the ضبط phrase «بالزاي»
        rec['full'] = 'عصام المزني بالزاي صحابي له حديث واحد د ت س'
        # sahaba tabaqa normalized to the book's ordinal wording
        # (precedent: 5269 in batch 325)
        rec['tabaqa'] = 'الأولى'
        # the Prophet as shaykh, on the 5269 precedent — no empty box
        rec['shuyukh'] = [{'name': 'النبي محمد', 'death': 'ت 11 هـ',
                           'status': 'thabit'}]
        rec['hi'] = 1
        rec['chain'] = ['النبي محمد', 'عصام المزني', 'ابن عصام المزني']
        rec['chain_title'] = 'سلسلة روايته عن النبي محمد إلى ابنه'
        rec['alerts'] = [a for a in rec['alerts']
                         if a['name'] != 'صندوق الشيوخ فارغ']
        add_alert(rec, 'القائمتان',
                  'القائمتان كاملتان عند المزي 1 من الشيوخ و1 من '
                  'التلاميذ فأدرجا جميعا بلا قطع')
    elif e == 4585:
        # full: live Taqrib (Shamela 317) — both ضبط phrases + «شامي»
        rec['full'] = ('عصمة بكسر أوله وسكون المهملة ابن راشد الأملوكي '
                       'بضم الهمزة واللام وسكون الميم بينهما شامي مجهول '
                       'من السابعة ق')
        # city from «شامي» in the live Taqrib text (R1)
        rec['city'] = 'الشام'
        # hadith: the matn itself, live IW 4968 (the draft only described it)
        rec['hadith'] = ('حديثه عن حبيب بن عبيد عن عوف بن مالك: صلى رسول '
                         'الله صلى الله عليه وسلم على جنازة فسمعته يقول '
                         'اللهم صل عليه واغفر له وارحمه وعافه واعف عنه '
                         'وأكرم نزله ومنقلبه واغسله بماء وثلج وبرد ونقه من '
                         'الخطايا كما ينقى الثوب الأبيض من الدنس وأبدله '
                         'بداره دارا خيرا من داره وأهلا خيرا من أهله وقه '
                         'فتنة القبر وعذاب النار، أخرجه ابن ماجة من طريق '
                         'إسماعيل بن عياش عنه')
    elif e == 4586:
        # full: live Taqrib (Shamela 317) — «بضم النون» restored
        rec['full'] = ('عصمة ابن الفضل النميري بضم النون أبو الفضل '
                       'النيسابوري نزيل بغداد ثقة من الحادية عشرة مات سنة '
                       'خمسين ومائتين س ق')
    elif e == 4589:
        # full: live Taqrib (Shamela 317) — «بالراء والتحتانية الثقيلة»;
        # the scout's «ومائة» is NOT in the live text (same spurious
        # insertion as 4597/4598/4599) — the norm dump agrees
        rec['full'] = ('عطاء ابن دينار الهذلي مولاهم أبو الريان بالراء '
                       'والتحتانية الثقيلة وقيل أبو طلحة المصري صدوق إلا '
                       'أن روايته عن سعيد ابن جبير من صحيفة من السادسة '
                       'مات سنة ست وعشرين بخ د ت')
        # jarh: printed TK text — the transmitter «علي بن الحسن
        # الهسنجاني: سمعت أحمد بن صالح يقول» and Abu Hatim's «فكتب
        # سعيد بن جبير بهذا التفسير إليه» (R2, verified by the assembler
        # in tkar20_djvu.txt lines ~2360-2390)
        rec['jarh'] = ('قال أبو طالب عن أحمد بن حنبل وأبو داود: ثقة ـ '
                       'وقال علي بن الحسن الهسنجاني: سمعت أحمد بن صالح '
                       'يقول: عطاء بن دينار من ثقات أهل مصر وتفسيره فيما '
                       'يروي عن سعيد بن جبير صحيفة وليست له دلالة على أنه '
                       'سمع من سعيد بن جبير ـ وقال أبو حاتم: صالح الحديث '
                       'إلا أن التفسير أخذه من الديوان فإن عبد الملك بن '
                       'مروان كتب يسأل سعيد بن جبير أن يكتب إليه بتفسير '
                       'القرآن فكتب سعيد بن جبير بهذا التفسير إليه فوجده '
                       'عطاء بن دينار في الديوان فأخذه فأرسله عن سعيد بن '
                       'جبير ـ وقال النسائي: ليس به بأس ـ وذكره ابن حبان '
                       'في كتاب الثقات ـ وقال أبو سعيد بن يونس: مستقيم '
                       'الحديث ثقة معروف بمصر')
    elif e == 4593:
        # full: live Taqrib (Shamela 317) — ضبط «أبو النجاشي» restored
        rec['full'] = ('عطاء ابن صهيب الأنصاري أبو النجاشي بنون وجيم '
                       'خفيفة وبعد الألف معجمة ثقة من الرابعة خ م س ق')
    elif e == 4596:
        # full: live Taqrib (Shamela 318) — ضبط «فروخ» restored
        rec['full'] = ('عطاء ابن فروخ بفتح الفاء وتشديد الراء المضمومة '
                       'وآخره معجمة المدني نزيل البصرة مقبول من الثالثة '
                       'س ق')
        # Uthman: mukhtalaf, not thabit (Ibn al-Madini «لم يلق عثمان»);
        # decided mukhtalaf on the 5271/5272 precedents — see docstring
        for b in rec['shuyukh']:
            if b['name'] == 'عثمان بن عفان':
                b['status'] = 'mukhtalaf'
        add_alert(rec, 'روايته عن عثمان مختلف فيها',
                  'ذكر علي بن المديني في العلل أنه لم يلق عثمان، فسماعه '
                  'منه مختلف فيه لا ثابت، على سابقة نفي السماع في 5271 '
                  'و5272؛ ولم يصف المزي روايته عنه بالمرسل صريحا فلم '
                  'تجعل مرسلة')
    elif e == 4597:
        # full: live Taqrib (Shamela 318) — ضبط «قرة» + drop «ومائة»
        rec['full'] = ('عطاء ابن قرة السلولي بفتح المهملة وضم اللام '
                       'الخفيفة صدوق من السادسة مات سنة اثنتين وثلاثين '
                       'ت ق')
    elif e == 4598:
        # full: live Taqrib (Shamela 318) — drop «ومائة»
        rec['full'] = ('عطاء ابن أبي مروان الأسلمي أبو مصعب المدني نزيل '
                       'الكوفة واسم أبيه سعيد وقيل عبد الرحمن ثقة من '
                       'السادسة مات بعد الثلاثين س')
        # father's name: the scout's «سعد» stands — live IW 4981 reads
        # «واسم أبيه أبي مروان سعد» verbatim; R4's «سعيد» (from garbled
        # printed OCR «سعندج») is REJECTED. The scout alert stays as is.
    elif e == 4599:
        # full: live Taqrib (Shamela 318) — drop «ومائة»
        rec['full'] = ('عطاء ابن مسلم الخفاف أبو مخلد الكوفي نزيل حلب '
                       'صدوق يخطىء كثيرا من الثامنة مات سنة تسعين تم '
                       'س ق')
        # jarh: live IW 4982 — Abu Zur'a's «روى عنه ابن المبارك»
        rec['jarh'] = rec['jarh'].replace(
            'وقال أبو زرعة: كان من أهل الكوفة قدم حلب دفن كتبه',
            'وقال أبو زرعة: كان من أهل الكوفة قدم حلب روى عنه ابن '
            'المبارك دفن كتبه')
    elif e == 4602:
        # full: live Taqrib (Shamela 318) — ضبط «مينا» restored
        rec['full'] = ('عطاء ابن مينا بكسر الميم وسكون التحتانية ثم نون '
                       'المدني أو البصري أبو معاذ صدوق من الثالثة ع')
    elif e == 4603:
        # full: the scout's verbatim Taqrib text «[وقيل: هو ابن عبد الله]»
        # keeps its colon — the clean() above strips ':' everywhere, but
        # colons in `full` are kept literal by precedent (4244, 4254, 5206:
        # verbatim Taqrib, tofu documented, FORBIDDEN_OK/COLON_OK
        # exceptions in validate/verify); the bracket stays too.
        rec['full'] = ('عطاء ابن نافع الكيخاراني بفتح الكاف وسكون '
                       'التحتانية بعدها معجمة ثقة من الرابعة وقيل هو عطاء '
                       'ابن يعقوب الآتي [وقيل: هو ابن عبد الله] بخ د ت')
        # jarh: optional addition from the same printed body (R5) —
        # al-Darimi from Ibn Main «ثقة» + Ibn Hibban in al-Thiqat
        rec['jarh'] = (rec['jarh'] + ' ـ وقال عثمان بن سعيد الدارمي عن '
                       'يحيى بن معين: ثقة ـ وذكره ابن حبان في كتاب الثقات')
    elif e == 4608:
        # hadith: the draft said «بلا نص مستقل» — wrong; the matn is in
        # the printed body verbatim (R6)
        rec['hadith'] = ('حديثه عن ابن عباس في تفسير قوله تعالى يا أيها '
                         'الذين آمنوا لا يحل لكم أن ترثوا النساء كرها: كان '
                         'الرجل إذا مات كان أولياؤه أحق بامرأته إن شاء '
                         'بعضهم تزوجها وإن شاؤوا زوجوها وإن شاؤوا لم '
                         'يزوجوها فهم أحق بها من أهلها فنزلت هذه الآية في '
                         'ذلك، بنصه عند المزي عن أبي إسحاق الشيباني عنه '
                         'مقرونا بعكرمة، رواه البخاري وأبو داود والنسائي')
        # Ibn Abbas: mukhtalaf, not thabit (al-Shaybani «ولا أظنه ذكره
        # إلا عن ابن عباس»); the scout misattributed «أظنه» to Abu Ishaq
        for b in rec['shuyukh']:
            if b['name'] == 'عبد الله بن عباس':
                b['status'] = 'mukhtalaf'
        rec['alerts'] = [a for a in rec['alerts']
                         if a['name'] != 'روايته عن ابن عباس']
        add_alert(rec, 'روايته عن ابن عباس مختلف فيها',
                  'قال الشيباني: وذكره أبو الحسن السوائي، ولا أظنه ذكره '
                  'إلا عن ابن عباس، فسماعه منه مختلف فيه لا ثابت، وأبقاه '
                  'المزي في قائمة روى عن فبقي في الصندوق')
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
    if e == 4584:
        note += '، بعد صفحة الإحالة 4966 وهي الكسر 268'
    if e == 4589:
        note += '، وبينهما صفحة الوهم 4971 وهي الكسر 269، بعد سقوط المدخل 4588 بلا ترجمة'
    if e == 4596:
        note += '، وبينهما صفحة الوهم 4978 وهي الكسر 270، بعد سقوط المدخل 4595 بلا ترجمة'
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

with open(BASE + 'data/full_lists_archive/batch326_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch326.json', 'w', encoding='utf-8') as f:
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

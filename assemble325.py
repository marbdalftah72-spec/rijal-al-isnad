# -*- coding: utf-8 -*-
"""Assemble batch 325 from the scout drafts scout_4539-4570.json
(entries 4567-4570) and scout_4571-4602.json (entries 4571-4583).
16 new narrators (5268-5283) = Taqrib entries 4567-4583 in entry order;
0 covered in range; 1 deferred by name (4577 عزرة بن يحيى #140).
Every head + list + jarh was re-opened LIVE: the four researchers
(R1-R4) read the Taqrib texts on Shamela 8609/315-316 in full and the
printed Tahdhib al-Kamal (vol 20, archive.org tkar20_djvu.txt) where
Islamweb reCAPTCHA blocked browser.open; a live-browser task then read
all 18 Islamweb content/1001 pages 4949-4966 directly (no reCAPTCHA in
the live browser); and the assembler himself re-read the printed
Tahdhib al-Kamal vol 20 text for 4567, 4568, 4572, 4573, 4575, 4576,
4578, 4583 and used it to settle every discrepancy (see audit).
FINDING (assembler, live printed text governs): the live-browser task's
«روى عن / روى عنه» lists for IW 4955 (4573), 4957 (4575) and 4965
(4583) CONTRADICT the printed Tahdhib al-Kamal text, which matches the
scout drafts and the researchers' independent checks exactly; the
browser task's lists for those three pages are therefore REJECTED and
the printed-text lists are used. Its jarh summaries for IW 4959 (4576)
and 4960 (4578) also drop statements present in the printed text
(4576: يعقوب بن سفيان «لا بأس به» + the exact القطان anecdote wording;
4578: ابن معين «ضعيف» + البخاري «عنده مناكير» + النسائي «ليس بالقوي»
+ ابن عدي) and its 4949 claim (أبو حاتم «مجهول» for 4567) and its
4960 claim (أبو زرعة «ثقة» for 4578) and its 4962 claim (ابن معين
«ثقة» alone for 4580, dropping النسائي) are NOT in the printed text;
the printed text governs everywhere, with the browser task's
contributions kept only where they agree with it (break pages 4958 +
4966, TK/IW head numbers, 4953 Ibn Umar NOT a shaykh, 4956 Khalid
al-Hadhdha' first in «روى عنه», 4959 Rashid ibn Hubaysh + spelling
«وقاء بن إياس», 4961 Umayra + أبو الغلباء + الجزري, 4964 spellings).
TK = entry - 656 through 4576, then entry - 657 from 4578 (4577 has no
TK tarjama). IW = TK + 1038 through 4575, then TK + 1039 from 4576
(break 267 = IW 4958 referral page «عزرة بن سعيد» between 4957 and
4959). Break 268 = IW 4966 (referral «عصام بن النعمان») before entry
4584. Next break 269; next name-deferral #141 (4577 is #140, NOT #138
as R3/R4 wrote from a stale PROGRESS — batch 324 already used #138
and #139).
Full untrimmed records are archived to data/full_lists_archive/
batch325_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal») are
replaced with Arabic (visible-field scan forbids Latin)."""
import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4539-4570.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4571-4602.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4567: (3911, 4949, 315), 4568: (3912, 4950, 316),
    4569: (3913, 4951, 316), 4570: (3914, 4952, 316),
    4571: (3915, 4953, 316), 4572: (3916, 4954, 316),
    4573: (3917, 4955, 316), 4574: (3918, 4956, 316),
    4575: (3919, 4957, 316), 4576: (3920, 4959, 316),
    4578: (3921, 4960, 316), 4579: (3922, 4961, 316),
    4580: (3923, 4962, 316), 4581: (3924, 4963, 316),
    4582: (3925, 4964, 316), 4583: (3926, 4965, 316),
}
OFF = {  # entry: (TK offset, IW offset)
    4567: (656, 1038), 4568: (656, 1038), 4569: (656, 1038),
    4570: (656, 1038), 4571: (656, 1038), 4572: (656, 1038),
    4573: (656, 1038), 4574: (656, 1038), 4575: (656, 1038),
    4576: (656, 1039), 4578: (657, 1039), 4579: (657, 1039),
    4580: (657, 1039), 4581: (657, 1039), 4582: (657, 1039),
    4583: (657, 1039),
}
ORDER = [4567, 4568, 4569, 4570, 4571, 4572, 4573, 4574,
         4575, 4576, 4578, 4579, 4580, 4581, 4582, 4583]
N0 = 5268

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4567: {'talamid': ['حنظلة بن أبي سفيان الجمحي',
                    'عبد الرحمن بن يزيد بن جابر',
                    'سماك بن الفضل', 'رجاء بن أبي سلمة الفلسطيني',
                    'إبراهيم بن يزيد النصري الدمشقي',
                    'أبو وائل القاص الصنعاني']},
 4569: {'talamid': ['الحسن البصري', 'عامر الشعبي',
                    'بكر بن عبد الله المزني',
                    'إسماعيل بن محمد بن سعد بن أبي وقاص',
                    'نافع بن جبير بن مطعم',
                    'عباد بن زياد بن أبي سفيان']},
 4575: {'shuyukh': ['ثمامة بن عبد الله بن أنس', 'عمرو بن دينار',
                    'قتادة بن دعامة', 'أبو الزبير المكي',
                    'مطر الوراق', 'علباء بن أحمر اليشكري'],
        'talamid': ['وكيع بن الجراح', 'عبد الله بن المبارك',
                    'عبد الرحمن بن مهدي', 'أبو عاصم الضحاك بن مخلد',
                    'أبو نعيم الفضل بن دكين', 'عبد الوارث بن سعيد']},
 4576: {'shuyukh': ['سعيد بن جبير', 'عامر الشعبي',
                    'عائشة أم المؤمنين', 'جابر بن زيد أبو الشعثاء',
                    'حميد بن عبد الرحمن الحميري',
                    'سعيد بن عبد الرحمن بن أبزى'],
        'talamid': ['قتادة بن دعامة', 'سليمان التيمي',
                    'خالد الحذاء', 'داود بن أبي هند',
                    'عاصم الأحول', 'عبد الكريم بن مالك الجزري']},
 4578: {'talamid': ['شعبة بن الحجاج', 'حماد بن سلمة',
                    'حماد بن زيد', 'سعيد بن أبي عروبة',
                    'وهيب بن خالد', 'روح بن عبادة']},
 4580: {'shuyukh': ['حريز بن عثمان', 'إسماعيل بن عياش',
                    'صفوان بن عمرو', 'عبد الرحمن بن ثابت بن ثوبان',
                    'محمد بن شعيب بن شابور', 'أرطاة بن المنذر'],
        'talamid': ['محمد بن إسماعيل البخاري', 'أحمد بن حنبل',
                    'حميد بن زنجويه', 'محمد بن عوف الطائي',
                    'محمد بن مسلم بن وارة الرازي',
                    'عمران بن بكار البراد']},
 4582: {'shuyukh': ['سليمان الأعمش', 'ثابت البناني',
                    'داود بن أبي هند', 'عطاء بن السائب',
                    'سعيد الجريري', 'عطية العوفي'],
        'talamid': ['الأسود بن عامر شاذان', 'يحيى بن أبي بكير',
                    'بكر بن بكار', 'طالوت بن عباد الصيرفي',
                    'حماد بن يزيد الحنفي',
                    'منصور بن سلمة الخزاعي أبو سلمة']},
 4583: {'talamid': ['وكيع بن الجراح', 'أبو نعيم الفضل بن دكين',
                    'حماد بن أسامة أبو أسامة',
                    'سليمان بن حيان الأحمر أبو خالد',
                    'علي بن مسهر', 'عبد الله بن داود الخريبي']},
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
    # '58 هـ' -> 'ت 58 هـ'; 'غير مذكورة في الترجمة' -> 'غير مذكورة'
    if isinstance(d, str):
        if re.fullmatch(r'\d+ هـ', d.strip()):
            return 'ت ' + d.strip()
        if d.strip() == 'غير مذكورة في الترجمة':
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
    # ---- live-verified corrections (researchers R1-R4 + assembler, printed TK vol 20) ----
    if e == 4568:
        # sahaba tabaqa normalized to the book's ordinal wording
        # (precedent: 5250 in batch 323, 5252/5257/5259 in batch 324)
        rec['tabaqa'] = 'الأولى'
        # live IW 4950 has no Kufa and no Ibn Hibban: city stays unrecorded
    elif e == 4571:
        # jarh from the live IW 4953 page itself (criticism of the hadith,
        # not of the narrator): Abu Dawud «حديث منكر», al-Bukhari «حديث عروة
        # المزني عن عائشة حديث منكر», al-Tirmidhi «حديث حسن صحيح غريب»,
        # plus al-Qattan «هذا الحديث شبه لا شيء» from Tahdhib al-Tahdhib
        rec['jarh'] = ('قال أبو داود: حديث منكر ـ وقال البخاري: حديث عروة '
                       'المزني عن عائشة حديث منكر ـ وقال الترمذي: حديث حسن '
                       'صحيح غريب ـ وقال يحيى بن سعيد القطان: هذا الحديث '
                       'شبه لا شيء')
        # R2 open item settled by live IW 4953: Ibn Umar is NOT a shaykh;
        # he appears inside the hadith's content (Aisha narrating), the only
        # shaykha in the isnad is Aisha
        add_alert(rec, 'ابن عمر ليس شيخا',
                  'ابن عمر ليس شيخا لعروة؛ ذكره في حديث الاعتمار في رجب '
                  'إنما هو في متن الحديث عن عائشة، والشيخة الوحيدة في '
                  'الإسناد عائشة كما في صفحة إسلام ويب 4953 الحية')
    elif e == 4572:
        # full: live Taqrib (Shamela 316) keeps the ضبط phrase the draft dropped
        rec['full'] = ('العريان بضم أوله وسكون الراء بعدها تحتانية ابن '
                       'الهيثم ابن الأسود النخعي الكوفي الأعور مقبول من '
                       'الثالثة بخ س')
        # jarh: printed TK text (vol 20) wording — Ibn Sa'd «كان من رجال
        # مذحج وأشرافهم», Ibn Khirash «جليل من التابعين» (no «أبو بكر»,
        # no «المذكورين» as the draft wrote)
        rec['jarh'] = ('قال ابن سعد: كان من رجال مذحج وأشرافهم ـ وقال ابن '
                       'خراش: جليل من التابعين ـ وذكره ابن حبان في كتاب '
                       'الثقات')
    elif e == 4573:
        # full: live Taqrib (Shamela 316) — both ضبط phrases + brackets
        # around [الهمداني] (verbatim Taqrib, tofu documented, never sanitized)
        rec['full'] = ('عريب بفتح أوله وكسر الراء بعدها تحتانية ثم موحدة '
                       'ابن حميد [الهمداني] أبو عمار الدهني بالضم وسكون '
                       'الهاء ونون كوفي ثقة من الثالثة س ق')
        # jarh: printed TK text — «عن أبي عمار فقالا: اسمه عريب بن حميد،
        # وهو كوفي ثقة» (the draft compressed the attribution)
        rec['jarh'] = ('قال أبو بكر بن أبي خيثمة عن أحمد بن حنبل ويحيى بن '
                       'معين عن أبي عمار فقالا: اسمه عريب بن حميد وهو كوفي '
                       'ثقة ـ وذكره ابن حبان في كتاب الثقات')
        # hadith: live IW 4955 text + printed TK chain — the متن itself
        rec['hadith'] = ('حديثه عن قيس بن سعد بن عبادة في صدقة الفطر: '
                         'أمرنا رسول الله صلى الله عليه وسلم بصدقة الفطر '
                         'قبل أن تنزل الزكاة، فلما نزلت الزكاة لم يأمرنا ولم '
                         'ينهنا ونحن نفعلها، أخرجه النسائي وابن ماجة من طريق '
                         'وكيع عن سفيان عن سلمة بن كهيل عن القاسم بن مخيمرة '
                         'عنه، وزاد فيه النسائي قصة صوم عاشوراء بلا نص مقتبس '
                         'في الترجمة')
    elif e == 4574:
        # full: live Taqrib (Shamela 316) — ضبط phrase + «بصري روى عنه قتادة»
        rec['full'] = ('عزرة بفتح أوله وسكون الزاي وفتح الراء ثم هاء ابن '
                       'تميم بصري روى عنه قتادة مقبول من الثالثة س')
        # city from «بصري» in the live Taqrib text (R2)
        rec['city'] = 'البصرة'
    elif e == 4575:
        # full: live Taqrib (Shamela 316) — «بصري» without the definite article
        rec['full'] = ('عزرة ابن ثابت ابن أبي زيد ابن أخطب الأنصاري بصري '
                       'ثقة من السابعة خ م قد ت س ق')
        # jarh: printed TK text — «قال إسحاق بن منصور عن يحيى بن معين»
        # (the draft dropped the transmitter); NO «ثقة متقن» / Yaqub ibn
        # Sufyan in al-Mizzi's jarh paragraph (live IW 4957 agrees)
        rec['jarh'] = ('قال إسحاق بن منصور عن يحيى بن معين وأبو داود '
                       'والنسائي: ثقة ـ وقال أبو حاتم: ليس به بأس ـ وذكره '
                       'ابن حبان في كتاب الثقات')
    elif e == 4576:
        # full: live Taqrib (Shamela 316) — «شيخ لقتادة أيضا» restored
        rec['full'] = ('عزرة ابن عبد الرحمن ابن زرارة الخزاعي الكوفي '
                       'الأعور شيخ لقتادة أيضا ثقة من السادسة م د ت س')
        # jarh: printed TK text — the القطان anecdote verbatim + Yaqub ibn
        # Sufyan «لا بأس به» (in the printed body; the live-browser summary
        # wrongly rendered القطان as «ثقة» and dropped Yaqub)
        rec['jarh'] = ('قال يحيى بن سعيد القطان لما سئل عنه: بلى والله إني '
                       'أعرفه ـ وقال يعقوب بن سفيان: لا بأس به ـ وقال يحيى '
                       'بن معين: ثقة ـ وقال علي بن المديني: ثقة ولم يسمع من '
                       'البراء بن عازب')
    elif e == 4578:
        # full: live Taqrib (Shamela 316) — ضبط phrase + [بن سفيان] brackets
        rec['full'] = ('عسل بكسر أوله وسكون المهملة وقيل بفتحتين [بن '
                       'سفيان] التميمي أبو قرة البصري ضعيف من السادسة د ت')
        # jarh: printed TK text — عبد الله بن أحمد عن أبيه; إسحاق بن منصور
        # عن ابن معين «ضعيف»; البخاري «عنده مناكير»; النسائي «ليس بالقوي»;
        # أبو حاتم «منكر الحديث»; ابن عدي; ابن حبان «يخطئ ويخالف». The
        # live-browser summary's «أبو زرعة: ثقة» is NOT in the printed text.
        rec['jarh'] = ('قال عبد الله بن أحمد بن حنبل عن أبيه: ليس هو عندي '
                       'قوي الحديث ـ وقال إسحاق بن منصور عن يحيى بن معين: '
                       'ضعيف ـ وقال البخاري: عنده مناكير ـ وقال النسائي: '
                       'ليس بالقوي ـ وقال أبو حاتم: منكر الحديث ـ وقال أبو '
                       'أحمد بن عدي: قليل الحديث وهو مع ضعفه يكتب حديثه ـ '
                       'وذكره ابن حبان في كتاب الثقات وقال: يخطئ ويخالف '
                       'على قلة روايته')
        # hadith: the متن itself (Musnad via R3: Hammad ibn Salama from
        # Asal from Ata from Abu Hurayra)
        rec['hadith'] = ('حديثه عن عطاء بن أبي رباح عن أبي هريرة: نهى رسول '
                         'الله صلى الله عليه وسلم عن السدل في الصلاة، أخرجه '
                         'الترمذي من طريق حماد بن سلمة عنه')
    elif e == 4579:
        # full: live Taqrib (Shamela 316) — ضبط phrase, no «وهو» before معمر
        rec['full'] = ('عصام بكسر أوله وتخفيف المهملة ابن بشير الكعبي '
                       'الحارثي مقبول من الخامسة معمر جاوز المائة س')
        # jarh: live IW 4961 — «وقال غيره: بلغ ست عشرة ومائة سنة» (not
        # «وقيل» as the draft wrote)
        rec['jarh'] = ('قال البخاري: بلغ سنه عشرا ومائة ـ وقال غيره: بلغ '
                       'ست عشرة ومائة سنة ـ وذكره ابن حبان في كتاب الثقات '
                       'وقال: مات وقد زاد على مائة وعشر سنين')
        # city from «الجزري» in the live IW 4961 head (R3 + live browser)
        rec['city'] = 'الجزيرة'
        add_alert(rec, 'لا توثيق صريح',
                  'لم يرد في ترجمته حكم ناقد صريح في عدالته؛ والرتبة مقبول '
                  'من التقريب')
    elif e == 4580:
        # full: live Taqrib (Shamela 316) — no «ومائتين» (the printed edition
        # has it per a marginal note, but the Shamela live text does not)
        rec['full'] = ('عصام ابن خالد الحضرمي أبو إسحاق الحمصي صدوق من '
                       'التاسعة مات سنة أربع عشرة على الصحيح خ')
        # jarh: scout (al-Nasai «ليس به بأس» + Ibn Hibban, verified by R4
        # on the printed text) + Ibn Main «ثقة» from the live IW 4962 page
        rec['jarh'] = ('قال يحيى بن معين: ثقة ـ وقال النسائي: ليس به بأس ـ '
                       'وذكره ابن حبان في كتاب الثقات')
    elif e == 4581:
        # city from «مدني» in the live Taqrib text (R4: places «الحجاز»)
        rec['city'] = 'المدينة'
        # hadith: the verified opening (al-Adab al-Mufrad 644 via R4 +
        # live IW 4963)
        rec['hadith'] = ('حديثه الواحد: عن محمد بن المنكدر عن جابر بن عبد '
                         'الله أن النبي صلى الله عليه وسلم رقى المنبر فلما '
                         'رقى الدرجة الأولى قال آمين ثم رقى الثانية فقال '
                         'آمين ثم رقى الثالثة فقال آمين، رواه البخاري في '
                         'الأدب المفرد من طريق عبد الله بن نافع الصائغ عنه')
    elif e == 4582:
        # full: live Taqrib (Shamela 316) — both ضبط phrases restored
        rec['full'] = ('عصام ابن طليق بفتح أوله وتخفيف اللام الطفاوي بضم '
                       'المهملة بعدها فاء خفيفة ضعيف من السابعة صد')
        # jarh: scout (Ibn Main, Abu Zura, al-Bukhari — confirmed by R4
        # from al-Jarh wa-l-Tadil) + Ibn Hibban in al-Majruhin + al-Uqayli
        # + Ibn Adi (confirmed by R4 from the printed text; the Ibn Adi
        # quote is also in the printed text read by the assembler)
        rec['jarh'] = ('قال يحيى بن معين: ليس بشيء ـ وقال أبو زرعة: ضعيف '
                       'الحديث ـ وقال البخاري: مجهول منكر الحديث ـ وذكره '
                       'ابن حبان في كتاب المجروحين ـ وذكره العقيلي في '
                       'الضعفاء وقال: كان ممن يأتي بالمعضلات عن أقوام ثقات '
                       'ـ وذكره ابن عدي في الكامل وقال: وعصام بن طليق هذا '
                       'قليل الحديث ولا أعرف له حديثا منكرا')
    elif e == 4583:
        # full: live Taqrib (Shamela 316) — «بالجيم» restored
        rec['full'] = ('عصام ابن قدامة البجلي أو الجدلي بالجيم أبو محمد '
                       'الكوفي صدوق من السابعة د س ق')
        # jarh: printed TK text — Abu Dawud «ليس به بأس» is SEPARATE from
        # Abu Zura + Abu Hatim «لا بأس به» (the draft merged them)
        rec['jarh'] = ('قال يحيى بن معين: صالح ـ وقال أبو زرعة وأبو حاتم: '
                       'لا بأس به ـ وقال أبو داود: ليس به بأس ـ وقال '
                       'النسائي: ثقة ـ وذكره ابن حبان في كتاب الثقات')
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
    if e == 4576:
        note += '، وبينهما صفحة الإحالة 4958 وهي الكسر 267'
    if e == 4578:
        note += '، بعد سقوط المدخل 4577 بلا ترجمة'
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

with open(BASE + 'data/full_lists_archive/batch325_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch325.json', 'w', encoding='utf-8') as f:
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

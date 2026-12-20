# -*- coding: utf-8 -*-
"""Assemble batch 332 from scout draft scout_4731-4762.json (entries
4737-4762). 16 new narrators (5380-5395) = Taqrib entries 4737-4762 in
entry order; 5 covered (4741<-1553, 4748<-1041, 4753<-260, 4758<-1175,
4760<-56 - all verified directly by the assembler in their batch files:
name + rank + tabaqa + death match); 5 deferred by name (#161: 4742,
#162: 4743, #163: 4750, #164: 4751, #165: 4752 - all [tamyiz]);
0 new breaks. Next break stays 280; next name-deferral #166.
Resume batch 333 from entry 4763.
Six researchers (R1-R6) read the Taqrib texts on Shamela 8609/327-329
in full and the printed Tahdhib al-Kamal (vol 20, data/tkar20_djvu.txt);
all 16 scout `full` texts match the live Taqrib text verbatim - zero
full-text corrections in this batch.
LIVE HEADS (browser task, IW 5124-5150, 27 pages, new Islamweb library;
old library.islamweb.net gives a certificate error): all 27 pages read
live, TK 4073-4095 in IW 5124-5146, then TK 4096-4098 in IW 5148-5150.
(a) IW 5147 is a PURE SEPARATOR page (one line only, end of vol 20,
between TK 4095 = entry 4759 and TK 4096 = entry 4760) - NOT a break:
no wahm/referral line, so next break stays 280; its only effect is the
IW offset shift to +1052 from entry 4760 onward. The heads-task summary
sentence claiming it is "not between 4759 and 4760" contradicts its own
table (5146 = TK 4095, 5148 = TK 4096) and the scout - the table governs.
(b) IW 5124 CONFLICT: the heads task reported the «روى عن» list opening
with «أحمد بن سليمان الرهاوي، إسحاق بن إبراهيم بن راهويه، إسماعيل بن
إبراهيم» and «روى عنه» opening with «أبو بكر أحمد بن علي بن سعيد القاضي
المروزي، أحمد بن عمير بن يوسف بن جوصا» - NONE of those five names occurs
anywhere in the printed vol 20 text, while the printed body of 4073
begins «روى عن: أحمد بن حنبل، وبشار بن موسى الخفاف، وبشر بن عمر
الزهراني، وجعفر بن عون، وأبي اليمان الحكم بن نافع» and its «روى عنه»
matches the scout/R1 list exactly (24 names). The printed text governs;
the heads-task list-opening for 5124 is a misread, documented in an
alert on 4737 and in the audit. Head/number 4073 itself is confirmed.
(c) The scout's "mixed page" claims for IW 5127 (4740) and IW 5130
(4743, deferred) are REFUTED by the live read: both are normal numbered
tarjamas; the 4740 alert is corrected below.
(d) IW 5129/5137 OCR spellings («الحسن بن علي عفان العامري» dropping
«بن», «أحمد بن منع البغوي») are kept as the scout reads them (the
famous forms «بن عفان» / «ابن منيع») per R2/R4.
TK = entry - 664 throughout. IW = TK + 1051 through entry 4759, then
+ 1052 from entry 4760 (separator 5147).
Full untrimmed records are archived to data/full_lists_archive/
batch332_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; each strip is documented in an alert)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4731-4762.json'

NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4737: (4073, 5124, 327), 4738: (4074, 5125, 327),
    4739: (4075, 5126, 327), 4740: (4076, 5127, 327),
    4744: (4080, 5131, 328), 4745: (4081, 5132, 328),
    4746: (4082, 5133, 328), 4747: (4083, 5134, 328),
    4749: (4085, 5136, 328), 4754: (4090, 5141, 328),
    4755: (4091, 5142, 328), 4756: (4092, 5143, 328),
    4757: (4093, 5144, 328), 4759: (4095, 5146, 329),
    4761: (4097, 5149, 329), 4762: (4098, 5150, 329),
}
OFF = {  # entry: (TK offset, IW offset)
    4737: (664, 1051), 4738: (664, 1051), 4739: (664, 1051),
    4740: (664, 1051), 4744: (664, 1051), 4745: (664, 1051),
    4746: (664, 1051), 4747: (664, 1051), 4749: (664, 1051),
    4754: (664, 1051), 4755: (664, 1051), 4756: (664, 1051),
    4757: (664, 1051), 4759: (664, 1051), 4761: (664, 1052),
    4762: (664, 1052),
}
ORDER = [4737, 4738, 4739, 4740, 4744, 4745, 4746, 4747, 4749, 4754,
         4755, 4756, 4757, 4759, 4761, 4762]
N0 = 5380

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # chain members are always kept
 4737: {'shuyukh': ['أحمد بن حنبل', 'عفان بن مسلم',
                    'يزيد بن هارون', 'أبو عاصم النبيل',
                    'سعيد بن أبي مريم', 'عبد الله بن يوسف التنيسي'],
        'talamid': ['النسائي', 'ابن ماجة في التفسير',
                    'إبراهيم بن أبي طالب',
                    'محمد بن إسحاق الثقفي السراج',
                    'موسى بن هارون الحافظ',
                    'القاسم بن زكريا المطرز']},
 4738: {'shuyukh': ['عبد الله بن المبارك', 'حفص بن غياث',
                    'عبد الله بن إدريس', 'عيسى بن يونس',
                    'محمد بن فضيل بن غزوان',
                    'يحيى بن زكريا بن أبي زائدة'],
        'talamid': ['الترمذي', 'النسائي',
                    'أبو حاتم محمد بن إدريس الرازي',
                    'محمد بن إسحاق بن خزيمة',
                    'يعقوب بن سفيان الفارسي',
                    'يحيى بن محمد بن صاعد']},
 4739: {'shuyukh': ['إسماعيل ابن علية', 'شبابة بن سوار',
                    'وكيع بن الجراح', 'حفص بن غياث',
                    'محمد بن بشر العبدي', 'أبو داود الطيالسي'],
        'talamid': ['ابن ماجة', 'إبراهيم بن أبي طالب',
                    'الحسن بن سفيان', 'محمد بن إسحاق بن خزيمة',
                    'أبو بكر محمد بن النضر الجارودي',
                    'إبراهيم بن محمد بن سفيان الفقيه راوية مسلم']},
 4744: {'talamid': ['حماد بن زيد', 'شعبة بن الحجاج',
                    'روح بن عبادة', 'يحيى بن سعيد القطان',
                    'النضر بن شميل', 'معاذ بن معاذ العنبري']},
 4745: {'shuyukh': ['سفيان بن عيينة', 'هشيم بن بشير',
                    'معن بن عيسى القزاز', 'عبد الله بن نمير',
                    'حجاج بن محمد الأعور', 'أبو النضر هاشم بن القاسم'],
        'talamid': ['النسائي', 'محمد بن جرير الطبري',
                    'عبد الله بن محمد البغوي',
                    'محمد بن إسحاق الثقفي السراج',
                    'يحيى بن محمد بن صاعد',
                    'محمد بن محمد بن سليمان الباغندي']},
 4749: {'shuyukh': ['سليمان الأعمش',
                    'عبد الملك بن عبد العزيز بن جريج',
                    'عمرو بن دينار',
                    'عبد الرحمن بن عمرو الأوزاعي',
                    'محمد بن عبد الرحمن بن أبي ذئب',
                    'عبيد الله بن عمر العمري']},
 4754: {'talamid': ['سفيان الثوري', 'معمر بن راشد',
                    'داود بن أبي هند', 'ثور بن يزيد الرحبي',
                    'حريز بن عثمان الرحبي',
                    'معاوية بن صالح الحضرمي']},
 4756: {'talamid': ['محمد بن إدريس الشافعي', 'علي بن المديني',
                    'يحيى بن معين', 'عثمان بن أبي شيبة',
                    'أبو كريب محمد بن العلاء',
                    'إسحاق بن أبي إسرائيل']},
 4757: {'shuyukh': ['أبو إسحاق السبيعي',
                    'إسماعيل بن عبد الرحمن السدي',
                    'أبان بن تغلب', 'ليث بن أبي سليم',
                    'يزيد بن أبي زياد', 'مسلم الملائي'],
        'talamid': ['إسماعيل بن موسى الفزاري',
                    'عباد بن يعقوب الرواجني',
                    'عبد الله بن وهب المصري',
                    'الحسن بن حماد سجادة',
                    'عبد الله بن عامر بن زرارة',
                    'أبو نعيم ضرار بن صرد الطحان']},
 4761: {'talamid': ['محمد بن مسلم بن شهاب الزهري',
                    'سعد بن إبراهيم بن عبد الرحمن بن عوف',
                    'حبيب بن أبي ثابت', 'منصور بن المعتمر',
                    'داود بن علي بن عبد الله بن عباس',
                    'محمد بن علي بن عبد الله بن عباس']},
 4762: {'talamid': ['أبو الزبير المكي', 'قتادة بن دعامة',
                    'حميد الطويل', 'موسى بن عقبة',
                    'يحيى بن أبي كثير', 'منصور بن المعتمر']},
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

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

def rename(rec, side, old, new, death=None):
    for b in rec[side]:
        if b['name'] == old:
            b['name'] = new
            if death is not None:
                b['death'] = death
            return
    raise AssertionError((side, old))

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
    # ---- live-verified corrections (researchers R1-R6 + heads task) ----
    if e == 4737:
        add_alert(rec, 'فتحة قائمتي الصفحة 5124 الحية',
                  'مهمة الرؤوس الحية أبلغت فتحة قائمتي صفحة إسلام ويب '
                  '5124 بأسماء لا وجود لها في نص المطبوع أصلا، أحمد بن '
                  'سليمان الرهاوي وإسحاق بن إبراهيم بن راهويه وإسماعيل '
                  'بن إبراهيم في الشيوخ وأبو بكر أحمد بن علي بن سعيد '
                  'القاضي المروزي وأحمد بن عمير بن يوسف بن جوصا في '
                  'التلاميذ، بينما نص المطبوع نفسه يفتتح روى عن بأحمد '
                  'بن حنبل وبشار بن موسى الخفاف وبشر بن عمر الزهراني '
                  'وقائمته روى عنه مطابقة للمسودة حرفا، فالمعتمد نص '
                  'المطبوع والقراءة الحية لفتحة القائمتين مردودة')
    elif e == 4740:
        # unify al-Qasim ibn Muhammad's death with the book register
        # (overwhelmingly «ت 106 هـ» in delivered batches; batch 1's
        # «ت 107 هـ» is the lone outlier) - R5 flagged the 106/107 clash
        for b in rec['shuyukh']:
            if b['name'] == 'القاسم بن محمد بن أبي بكر الصديق':
                b['death'] = 'ت 106 هـ'
        # the scout's "mixed page" claim for IW 5127 is refuted by the
        # live read (a normal numbered tarjama) - replace that alert
        rec['alerts'] = [a for a in rec['alerts']
                         if a['name'] != 'الصفحة المخلوطة']
        add_alert(rec, 'صفحة 5127 ليست مخلوطة',
                  'ادعاء المسودة أن صفحة إسلام ويب 5127 مخلوطة وأن متن '
                  'الترجمة في ذيلها بعد فهرس الصفحات مردود بالقراءة '
                  'الحية، فالصفحة ترجمة مرقمة عادية 4076 برأسها وسلسلة '
                  'حديثها الواحد، وكذلك ادعاء المسودة نفسه عن صفحة '
                  '5130 للمؤجل 4743 مردود بالقراءة الحية وهي ترجمة '
                  'مرقمة تمييز عادية')
        add_alert(rec, 'توحيد وفاة القاسم بن محمد',
                  'وفاة شيخه القاسم بن محمد بن أبي بكر الصديق في '
                  'المسودة هنا ت 107 والمسودة نفسها في المدخل 4754 '
                  'أثبتتها ت 106، والمعتمد في سجل الكتاب الموحد ت 106 '
                  'كما في الدفعات المسلمة كلها إلا الدفعة الأولى')
    elif e == 4756:
        for b in rec['talamid']:
            if b['name'] == 'إسحاق بن أبي إسرائيل':
                b['death'] = 'ت 245 هـ'
        add_alert(rec, 'توحيد وفاة إسحاق بن أبي إسرائيل',
                  'وفاة تلميذه إسحاق بن أبي إسرائيل في المسودة هنا ت '
                  '246 والمدخل 4735 في الدفعة المسلمة 331 أثبتها ت 245 '
                  'في صندوق التلاميذ، فالمعتمد ت 245 توحيدا لسجل الكتاب')
    elif e == 4757:
        for b in rec['talamid']:
            if b['name'] == 'علي بن سعيد بن مسروق الكندي':
                b['death'] = 'ت 249 هـ'
        add_alert(rec, 'وفاة علي بن سعيد بن مسروق',
                  'وفاة تلميذه علي بن سعيد بن مسروق الكندي في المسودة '
                  'غير مذكورة، ونص التقريب الحي للمدخل 4738 في هذه '
                  'الدفعة نفسها مات سنة تسع وأربعين فأثبتت ت 249')
    elif e == 4761:
        for a in rec['alerts']:
            if a['name'] == 'القائمتان':
                a['note'] = a['note'].replace('فيهم خمسة من بنيه',
                                              'فيهم ستة من بنيه')
        add_alert(rec, 'بنوه الستة في التلاميذ',
                  'تنبيه المسودة يقول فيهم خمسة من بنيه والصواب ستة من '
                  'بنيه في قائمة التلاميذ، داود وسليمان وصالح وعبد '
                  'الصمد وعيسى ومحمد كلهم بن علي بن عبد الله بن عباس')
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
    if e == 4740:
        note += ('، والمدخل 4741 مغطى سابقا بترجمته 4077، والمدخلان '
                 '4742 و4743 مؤجلان بالاسم 161 و162 تمييز')
    if e == 4744:
        note += ('، والمدخل 4741 مغطى سابقا بترجمته 4077، والمدخلان '
                 '4742 و4743 مؤجلان بالاسم 161 و162 تمييز')
    if e == 4745:
        note += '، والمدخل 4748 مغطى سابقا بترجمته 4084'
    if e == 4746:
        note += '، والمدخل 4748 مغطى سابقا بترجمته 4084'
    if e == 4747:
        note += '، والمدخل 4748 مغطى سابقا بترجمته 4084'
    if e == 4749:
        note += ('، والمداخل 4750 و4751 و4752 مؤجلة بالاسم 163 و164 '
                 'و165 تمييز')
    if e == 4754:
        note += '، والمدخل 4753 مغطى سابقا بترجمته 4089'
    if e == 4755:
        note += '، والمدخل 4753 مغطى سابقا بترجمته 4089'
    if e == 4756:
        note += '، والمدخل 4753 مغطى سابقا بترجمته 4089'
    if e == 4757:
        note += '، والمدخل 4758 مغطى سابقا بترجمته 4094'
    if e == 4759:
        note += ('، والمدخل 4758 مغطى سابقا بترجمته 4094، وبعدها صفحة '
                 'إسلام ويب 5147 فاصلة محضة بلا ترجمة في آخر المجلد '
                 'العشرين بين ترجمتي 4095 و4096 فليست كسرا والكسر '
                 'التالي يبقى 280')
    if e == 4761:
        note += ('، والمدخل 4760 مغطى سابقا بترجمته 4096، وقبلها صفحة '
                 'إسلام ويب 5147 فاصلة محضة بلا ترجمة في آخر المجلد '
                 'العشرين بين ترجمتي 4095 و4096 فليست كسرا والكسر '
                 'التالي يبقى 280')
    if e == 4762:
        note += ('، والمدخل 4760 مغطى سابقا بترجمته 4096، وصفحة إسلام '
                 'ويب 5147 فاصلة محضة بلا ترجمة في آخر المجلد العشرين '
                 'بين ترجمتي 4095 و4096 فليست كسرا والكسر التالي يبقى '
                 '280')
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

with open(BASE + 'data/full_lists_archive/batch332_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch332.json', 'w', encoding='utf-8') as f:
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

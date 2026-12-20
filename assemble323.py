# -*- coding: utf-8 -*-
"""Assemble batch 323 from the scout drafts scout_4507-4538.json
(entries 4524-4538) and scout_4539-4570.json (entries 4539-4543).
16 new narrators (5236-5251) = Taqrib entries 4524-4543 in entry order;
4 covered in range (4525 <- 1288, 4538 <- 695, 4539 <- 731, 4540 <- 298).
Every head + list + jarh field was re-opened LIVE by four independent
researchers (Islamweb content/1001 pages 4904-4925 and Shamela 8609
pages 313-314); the assembler re-checked the researchers' reports
against the scout drafts and applied their corrections below.
TK = entry - 656 throughout. IW = TK + 1036 for entries 4524-4530,
then + 1038 from TK 3875 (entry 4531) after TWO consecutive unnumbered
referral pages: IW 4911 «عثمان الأحلافي، هو ابن حكيم، تقدم» and IW 4912
«عثمان البتي، هو ابن مسلم، تقدم» -- breaks 265 and 266. Next break 267.
No new name-deferrals; next deferral #138.
Full untrimmed records are archived to data/full_lists_archive/
batch323_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson)."""
import json, copy, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4507-4538.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4539-4570.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4524: (3868, 4904, 313), 4526: (3870, 4906, 313),
    4527: (3871, 4907, 313), 4528: (3872, 4908, 313),
    4529: (3873, 4909, 313), 4530: (3874, 4910, 313),
    4531: (3875, 4913, 313), 4532: (3876, 4914, 313),
    4533: (3877, 4915, 313), 4534: (3878, 4916, 313),
    4535: (3879, 4917, 313), 4536: (3880, 4918, 314),
    4537: (3881, 4919, 314), 4541: (3885, 4923, 314),
    4542: (3886, 4924, 314), 4543: (3887, 4925, 314),
}
ORDER = [4524, 4526, 4527, 4528, 4529, 4530, 4531, 4532, 4533, 4534,
         4535, 4536, 4537, 4541, 4542, 4543]
N0 = 5236

NOTE_EXTRA = {e: '' for e in ORDER}
NOTE_EXTRA[4531] = ('، وقبله صفحتا إحالة بلا رقم في إسلام ويب 4911 عثمان '
                    'الأحلافي هو ابن حكيم تقدم و4912 عثمان البتي هو ابن '
                    'مسلم تقدم فصارت الإزاحة زائد 1038 من هنا')

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4526: {'shuyukh': ['محمد بن المنكدر', 'نافع مولى ابن عمر',
                    'نافع بن جبير بن مطعم',
                    'سعيد بن أبي سعيد مولى المهري',
                    'كدام بن عبد الرحمن السلمي', 'موسى بن يسار'],
        'talamid': ['وكيع بن الجراح', 'حفص بن غياث',
                    'أبو معاوية محمد بن خازم الضرير', 'زيد بن الحباب',
                    'عبد الحميد بن عبد الرحمن الحماني',
                    'عبد الرحمن بن محمد المحاربي']},
 4530: {'shuyukh': ['سفيان الثوري', 'موسى بن علي بن رباح',
                    'حفص بن سليمان الغاضري المقرئ',
                    'عبد الله بن المؤمل المكي', 'ربيعة بن صالح',
                    'عبد الرحمن بن بديل بن ميسرة'],
        'talamid': ['محمود بن غيلان المروزي', 'يوسف بن موسى القطان',
                    'أحمد بن إبراهيم الدورقي', 'أبو بشر بكر بن خلف',
                    'سعيد بن يعقوب الطالقاني', 'محمد بن يونس الكديمي']},
 4531: {'talamid': ['يحيى بن سعيد القطان', 'وكيع بن الجراح',
                    'حماد بن زيد', 'إسرائيل بن يونس',
                    'أبو عاصم الضحاك بن مخلد', 'روح بن عبادة']},
 4543: {'talamid': ['أيوب السختياني', 'شعبة بن الحجاج',
                    'حماد بن سلمة', 'الحكم بن عتيبة',
                    'ميمون بن مهران', 'جابر بن زيد الجعفي']},
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def clean(s):
    if not isinstance(s, str):
        return s
    return (s.replace(' ـ ', '، ').replace(':', '')
             .replace('\ufdfa', 'صلى الله عليه وسلم')
             .replace('+', ' زائد ').replace('=', 'يساوي'))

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
    # ---- live-verified corrections (researchers R1-R4, all heads re-opened) ----
    if e == 4524:
        # live Taqrib (Shamela 313): no «وكسر الهاء», no «الفراهيدي»,
        # «القارىء» present -- draft added/dropped all three
        rec['full'] = ('عثمان ابن نهيك بفتح النون الأزدي أبو نهيك البصري '
                       'القارىء مقبول من الرابعة بخ د')
    elif e == 4526:
        # live Taqrib: full nasab, «المدني نزيل البصرة» (draft flipped both)
        rec['full'] = ('عثمان ابن واقد ابن محمد ابن زيد ابن عبد الله ابن '
                       'عمر العمري المدني نزيل البصرة صدوق ربما وهم من '
                       'السابعة د ت')
        rec['name'] = ('عثمان بن واقد بن محمد بن زيد بن عبد الله بن عمر بن '
                       'الخطاب العمري')
        add_alert(rec, 'عدد الرواة عنه',
                  'العدد الحي في «روى عنه» عند المزي 13 اسما، 12 تلميذا '
                  'وقرين واحد، لا 14 كما كتبت المسودة')
    elif e == 4529:
        # fuller live hadith text (R2): the interjection «قال يحيى أحسبه
        # قال», the alternative «أو سجوده أخفض من ركوعه», and the
        # كثير بن زياد link -- all dropped by the draft
        rec['hadith'] = ('عن عمرو بن عثمان بن يعلى عن أبيه عن جده أن النبي '
            'صلى الله عليه وسلم انتهى إلى مضيق هو وأصحابه والسماء قال يحيى '
            'أحسبه قال أو البلة من فوقهم والبلة من أسفل منهم وحضرت الصلاة '
            'فأمر المؤذن فأذن وأقام فتقدم رسول الله صلى الله عليه وسلم على '
            'راحلته فصلى بهم يومئ إيماء يجعل السجود أخفض من الركوع أو سجوده '
            'أخفض من ركوعه، رواه عن يحيى بن موسى البلخي عن شبابة بن سوار '
            'عن عمرو الرماح عن كثير بن زياد عن عمرو، وقال غريب تفرد به '
            'عمر بن الرماح لا نعرفه إلا من حديثه')
    elif e == 4530:
        # live Taqrib: «وتشديد الدال» (not «والتشديد») + «الهروي نزيل مكة»
        rec['full'] = ('عثمان ابن اليمان الحداني بضم المهملة وتشديد الدال '
                       'أبو محمد اللؤلؤي الهروي نزيل مكة مقبول من كبار '
                       'العاشرة س')
    elif e == 4531:
        # live Taqrib: «يقال اسم أبيه ميمون أو عبد الله»
        rec['full'] = ('عثمان الشحام العدوي أبو سلمة البصري يقال اسم أبيه '
                       'ميمون أو عبد الله لا بأس به من السادسة م د ت س')
    elif e == 4532:
        # live Taqrib: «عثيم بصيغة التصغير» + «أو الجهني حجازي وقد ينسب لجده»
        rec['full'] = ('عثيم بصيغة التصغير ابن كثير ابن كليب الحضرمي أو '
                       'الجهني حجازي وقد ينسب لجده مجهول من السادسة د')
        rec['talamid'] = [
            dict(b, name='محمد بن مسلم المعروف بالجوسق مولى بني مخزوم')
            if b['name'] == 'محمد بن مسلم الجوسق مولى بني مخزوم' else b
            for b in rec['talamid']]
    elif e == 4533:
        # live Taqrib: «بكسر النون وسكون المهملة» + «أخو عبيد مولى آل
        # كثير ابن الصلت»
        rec['full'] = ('عثيم ابن نسطاس بكسر النون وسكون المهملة المدني أخو '
                       'عبيد مولى آل كثير ابن الصلت مقبول من السادسة قد')
    elif e == 4534:
        # live Taqrib: «ابن ربيعة» is in al-Mizzi's head, not in Taqrib
        rec['full'] = ('عجلان مولى فاطمة بنت عتبة المدني لا بأس به من '
                       'الرابعة خت م ٤')
    elif e == 4535:
        # live Taqrib: full ضبط + «وتأخر عن الذي قبله» (draft dropped both)
        rec['full'] = ('عجلان المدني مولى المشمعل بضم الميم وسكون المعجمة '
                       'وفتح الميم وكسر المهملة وتشديد اللام لا بأس به من '
                       'الرابعة وتأخر عن الذي قبله س')
    elif e == 4536:
        # live Taqrib, fuller: «بصيغة التصغير»، «ابن المطلب»، «أخو ركانة»،
        # «من مشايخ قريش وكان ممن بعثه عمر لتجديد أعلام الحرم»; the draft's
        # «له حديث في قصة ابنة حمزة» is from al-Mizzi's tail, not Taqrib
        rec['full'] = ('عجير بصيغة التصغير ابن عبد يزيد ابن هاشم ابن '
                       'المطلب المطلبي أخو ركانة صحابي من مشايخ قريش وكان '
                       'ممن بعثه عمر لتجديد أعلام الحرم د')
    elif e == 4537:
        # live Taqrib: no «الكلابي», no «أسلم بعد حنين» (both from al-Mizzi);
        # ضبط + «أسلم هو وأبوه جميعا وتأخرت وفاته إلى بعد المائة»
        rec['full'] = ('العداء بفتح أوله والتشديد وآخره همزة ابن خالد ابن '
                       'هوذة العامري صحابي أسلم هو وأبوه جميعا وتأخرت '
                       'وفاته إلى بعد المائة خت ٤')
        rec['death'] = 'بعد المائة'
    elif e == 4541:
        # live IW 4923: the second talmid is «صالح مولى التوأمة» (no
        # «بن نبهان»); fuller live hadith text
        rec['talamid'] = [
            dict(b, name='صالح مولى التوأمة')
            if b['name'] == 'صالح بن نبهان مولى التوأمة' else b
            for b in rec['talamid']]
        rec['hadith'] = ('عن أم قيس بنت محصن أنها سألت رسول الله صلى الله '
            'عليه وسلم عن دم الحيضة يصيب الثوب فقال اغسليه بماء وسدر '
            'وحكيه بضلع، روى له أبو داود والنسائي وابن ماجه')
    elif e == 4542:
        # tabaqa: R4 «الأولى (الصحابة)» -- normalized to the book's ordinal
        # wording (Taqrib itself gives no number, only «صحابي»)
        rec['tabaqa'] = 'الأولى'
        # the scout's «السماع» alert writes the status word in Latin
        # («mursal») -- the visible-field scan forbids Latin anywhere
        for a in rec['alerts']:
            if a['name'] == 'السماع':
                a['note'] = a['note'].replace(' mursal ', ' مرسلة ')
    elif e == 4543:
        # live IW 4925: the talmid is «جابر بن زيد الجعفي» (the draft wrote
        # «يزيد» after the famous form); the draft's «بلا قطع» claim is
        # false -- 18 talamid, trimmed 6+6 below
        rec['talamid'] = [
            dict(b, name='جابر بن زيد الجعفي')
            if b['name'] == 'جابر بن يزيد الجعفي' else b
            for b in rec['talamid']]
        for a in rec['alerts']:
            if a['name'] == 'رسم الاسم':
                a['note'] = ('كتبت الصفحة الحية عند المزي في قائمة تلاميذه '
                             '«جابر بن زيد الجعفي» فأثبت كما في الصفحة '
                             'الحية، والمشهور في كتب الرجال جابر بن يزيد '
                             'الجعفي')
            if a['name'] == 'السماع':
                # the scout's «السماع» alert writes the status word in Latin
                a['note'] = a['note'].replace(' mursal ', ' مرسلة ')
    # ---- end corrections ----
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
    off_tk = 656
    off_iw = 1036 if e <= 4530 else 1038
    note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي %d '
            'وإسلام ويب %d والشاملة ص %d، فالفرق مدخل التقريب ناقص الترجمة '
            '%d، وإسلام ويب يساوي الترجمة زائد %d%s، وكل الصفحات فتحت حيا عند '
            'التجميع' % (tk, iw, sh, off_tk, off_iw, NOTE_EXTRA[e]))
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

with open(BASE + 'data/full_lists_archive/batch323_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch323.json', 'w', encoding='utf-8') as f:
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

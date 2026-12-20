# -*- coding: utf-8 -*-
"""Assemble batch 324 from the scout draft scout_4539-4570.json
(entries 4544-4566).
16 new narrators (5252-5267) = Taqrib entries 4544-4566 in entry order;
5 covered in range (4549 <- 698, 4550 <- 492, 4558 <- 403, 4560 <- 851,
4561 <- 25); 2 deferred by name (4546 عدي بن الفضل البصري الثاني #138,
4563 عزرة بن سعيد البصري #139).
Every head + list + jarh field was re-opened LIVE by four independent
researchers (Islamweb content/1001 pages 4926-4948 and Shamela 8609
pages 314-315); R3's range (4555-4560) was verified live by the
assembler himself because the spawned R3 stayed stuck in pending_init
with no activity for ~10 minutes. The assembler re-checked the
researchers' reports against the scout draft and applied their
corrections below.
TK = entry - 656 throughout. IW = TK + 1038 throughout (no break in
range). Next break 267; next name-deferral #140.
Full untrimmed records are archived to data/full_lists_archive/
batch324_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal») are
replaced with Arabic (visible-field scan forbids Latin)."""
import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4539-4570.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4544: (3888, 4926, 314), 4545: (3889, 4927, 314),
    4547: (3891, 4929, 314), 4548: (3892, 4930, 314),
    4551: (3895, 4933, 314), 4552: (3896, 4934, 315),
    4553: (3897, 4935, 315), 4554: (3898, 4936, 315),
    4555: (3899, 4937, 315), 4556: (3900, 4938, 315),
    4557: (3901, 4939, 315), 4559: (3903, 4941, 315),
    4562: (3906, 4944, 315), 4564: (3908, 4946, 315),
    4565: (3909, 4947, 315), 4566: (3910, 4948, 315),
}
ORDER = [4544, 4545, 4547, 4548, 4551, 4552, 4553, 4554,
         4555, 4556, 4557, 4559, 4562, 4564, 4565, 4566]
N0 = 5252

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4545: {'shuyukh': ['أيوب السختياني', 'خالد الحذاء',
                    'داود بن أبي هند', 'سعيد الجريري',
                    'عبيد الله بن عمر العمري', 'يونس بن عبيد البصري'],
        'talamid': ['زيد بن الحباب', 'عبد الوهاب بن عطاء الخفاف',
                    'علي بن الجعد', 'مسلم بن إبراهيم',
                    'منصور بن أبي مزاحم', 'أبو عامر العقدي']},
 4548: {'shuyukh': ['إبراهيم بن أبي عبلة المقدسي',
                    'أبوه خالد بن يزيد المري', 'عبد الملك بن أبان',
                    'عثمان بن عطاء الخراساني',
                    'يحيى بن الحارث الذماري',
                    'أبو أمية عبد الرحمن بن السندي مولى عمر بن عبد العزيز'],
        'talamid': ['أبو الوليد أحمد بن عبد الرحمن بن بكار الدمشقي',
                    'عبد الله بن أحمد بن بشير بن ذكوان المقرئ',
                    'مروان بن محمد الطاطري', 'موسى بن عامر المري',
                    'هشام بن عمار', 'أبو الفضل الربيع بن ثعلب المقرئ']},
 4553: {'shuyukh': ['شعبة بن الحجاج', 'هشام بن عروة',
                    'عبد الله بن عون', 'هشام بن أبي عبد الله الدستوائي',
                    'روح بن القاسم', 'محمد بن عمرو بن علقمة'],
        'talamid': ['إسحاق بن راهويه', 'يحيى بن معين',
                    'أبو بكر بن عبد الله بن محمد بن أبي شيبة',
                    'عثمان بن محمد بن أبي شيبة',
                    'أبو موسى محمد بن المثنى', 'عمرو بن علي الفلاس']},
 4559: {'shuyukh': ['عامر الشعبي', 'عبد الرحمن بن أبي ليلى',
                    'القاسم بن محمد بن أبي بكر الصديق',
                    'أبو الضحى مسلم بن صبيح', 'يحيى بن وثاب',
                    'أبو زرعة بن عمرو بن جرير'],
        'talamid': ['جرير بن عبد الحميد', 'سفيان الثوري',
                    'سفيان بن عيينة', 'سليمان الأعمش',
                    'شعبة بن الحجاج', 'أبو إسحاق السبيعي']},
 4565: {'shuyukh': ['عبد الله بن الزبير', 'محمد بن سيرين',
                    'أبو جعفر محمد بن علي بن الحسين',
                    'عبد الله بن أبي مليكة', 'معاوية بن قرة المزني',
                    'عنبسة بن أبي سفيان'],
        'talamid': ['سفيان الثوري', 'زهير بن معاوية',
                    'عبد الرحمن بن محمد بن عبيد الله العرزمي',
                    'أبو يعفور عبد الكريم بن يعفور الجعفي',
                    'عمرو بن شمر الجعفي', 'عنبسة بن سعيد الرازي']},
 4566: {'talamid': ['عبد الله بن أبي مليكة', 'عطاء بن أبي رباح',
                    'عمرو بن دينار', 'سعيد بن حسان المخزومي',
                    'عبد الملك بن عبد العزيز بن جريج',
                    'محمد بن الحارث بن سفيان المخزومي']},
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
    # ---- live-verified corrections (researchers R1-R4 + assembler R3) ----
    if e in (4544, 4552, 4554, 4555):
        # sahaba tabaqa normalized to the book's ordinal wording
        # (precedent: 5250 in batch 323, «الأولى»)
        rec['tabaqa'] = 'الأولى'
    if e == 4544:
        # R1: a third hadith in the tarjama's tail (Ibn Maja, via Adi ibn
        # Adi from his father from al-Urs): «وأمروا النساء في أنفسهن...»
        add_alert(rec, 'حديث ثالث في الذيل',
                  'في ذيل الترجمة حديث ثالث رواه ابن ماجه عن عيسى بن حماد '
                  'عن الليث عن عدي بن عدي عن أبيه عن العرس، وأمروا النساء '
                  'في أنفسهن فإن الثيب تعرب عن نفسها والبكر رضاها صمتها')
    elif e == 4545:
        # R1: full forms of two names
        rec['shuyukh'] = [
            dict(b, name='عمرو بن كردي وهو ابن أبي حكيم الواسطي')
            if b['name'] == 'عمرو بن كردي ابن أبي حكيم الواسطي' else b
            for b in rec['shuyukh']]
        rec['talamid'] = [
            dict(b, name='الحسين بن إبراهيم العامري المعروف بإشكاب')
            if b['name'] == 'الحسين بن إبراهيم إشكاب' else b
            for b in rec['talamid']]
        # R1: Ibn Adi's verdict, live from the tarjama
        rec['jarh'] = (rec['jarh'] + '، وقال ابن عدي، ولعدي بن الفضل '
                       'أحاديث صالحة عن شيوخ البصرة مثل أيوب السختياني '
                       'ويونس بن عبيد وغيرهما مناكير مما لا يحدث به عنهم '
                       'غيره')
    elif e == 4548:
        # R1: «وعن غيره» dropped by the draft from Abu Ali al-Asbahani
        rec['jarh'] = rec['jarh'].replace(
            'وعن أبيه خالد بالضبط عنهم',
            'وعن أبيه خالد وعن غيره بالضبط عنهم')
        # R1: qira'a relationship noted live (Yahya ibn al-Harith and
        # al-Rabi ibn Thalab both read the Quran to him / from him)
        add_alert(rec, 'قراءة القرآن',
                  'قرأ يحيى بن الحارث الذماري عليه القرآن وقرأ عليه '
                  'الربيع بن ثعلب المقرئ كما في الترجمة الحية')
    elif e == 4553:
        # R2: «حصين بن اللجلاج» not «حسين»; full forms of the two
        # Ibn Abi Shaybas and of Ibrahim ibn Muhammad ibn Arara
        rec['hadith'] = rec['hadith'].replace('حسين بن اللجلاج',
                                              'حصين بن اللجلاج')
        rec['talamid'] = [
            dict(b, name='ابن ابنه إبراهيم بن محمد بن عرعرة')
            if b['name'] == 'إبراهيم بن محمد بن عرعرة' else
            dict(b, name='أبو بكر بن عبد الله بن محمد بن أبي شيبة')
            if b['name'] == 'أبو بكر بن أبي شيبة' else
            dict(b, name='عثمان بن محمد بن أبي شيبة')
            if b['name'] == 'عثمان بن أبي شيبة' else b
            for b in rec['talamid']]
    elif e == 4564:
        # R4: Ibn Hajar gave him no tabaqa (Ibn Hibban lists him among
        # the Tabi'in) -- «غير مذكورة» on the 2097/2102 precedent
        rec['tabaqa'] = 'غير مذكورة'
    elif e == 4566:
        # R4: full live wording of the azl hadith (draft compressed
        # «فذهب الرجل فلم يلبث إلا يسيرا ثم جاء» to «ثم جاء»)
        rec['hadith'] = rec['hadith'].replace(
            'ثم جاء فقال أشعرت',
            'فذهب الرجل فلم يلبث إلا يسيرا ثم جاء فقال أشعرت')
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
    off_iw = 1038
    note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي %d '
            'وإسلام ويب %d والشاملة ص %d، فالفرق مدخل التقريب ناقص الترجمة '
            '%d، وإسلام ويب يساوي الترجمة زائد %d، وكل الصفحات فتحت حيا عند '
            'التجميع' % (tk, iw, sh, off_tk, off_iw))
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

with open(BASE + 'data/full_lists_archive/batch324_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch324.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 321 from the wave-2 scout draft scout_4475-4506.json
(entries 4480-4505).
16 new narrators (5204-5219) = Taqrib entries 4480-4505 in entry order;
10 covered in range (4482 <- 470, 4484 <- 806, 4485 <- 356, 4490 <- 1660,
4491 <- 730, 4493 <- 1222, 4494 <- 1221, 4495 <- 1223, 4503 <- 259,
4504 <- 199). Every head + list + jarh field was re-opened LIVE by four
independent researchers (Islamweb content/1001 pages 4859-4885 and Shamela
8609 pages 310-312): TK = entry - 656 throughout; IW = TK + 1035 through
TK 3835, + 1036 from TK 3836. Break 264 = IW 4871 (referral «عثمان بن عبد
الله بن هرمز يأتي», tail of the page carrying the end of tarjama 3835);
next break 265. No new name-deferrals; next deferral #138.
Full untrimmed records are archived to data/full_lists_archive/
batch321_full.json BEFORE the fame-first 6+6 trims.
SCHEMA NOTE: entries 4496-4505 in the scout file use the alternate schema
(chain = list of {name, death, relation} dicts; box items = {name, death,
mursal: bool} with no 'status' key; alerts = plain strings) - normalized
here to the batch schema (string chains, box items with 'status', dict
alerts). From batch 321 the numbering note writes «يساوي» instead of `=`
(batch 320 tofu lesson, AGENTS.md)."""
import json, copy, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4475-4506.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4480: (3824, 4859, 310), 4481: (3825, 4860, 310), 4483: (3827, 4862, 310),
    4486: (3830, 4865, 310), 4487: (3831, 4866, 310), 4488: (3832, 4867, 310),
    4489: (3833, 4868, 310), 4492: (3836, 4872, 311), 4496: (3840, 4876, 311),
    4497: (3841, 4877, 311), 4498: (3842, 4878, 311), 4499: (3843, 4879, 311),
    4500: (3844, 4880, 311), 4501: (3845, 4881, 311), 4502: (3846, 4882, 311),
    4505: (3849, 4885, 312),
}
ORDER = [4480, 4481, 4483, 4486, 4487, 4488, 4489, 4492,
         4496, 4497, 4498, 4499, 4500, 4501, 4502, 4505]
N0 = 5204

# per-entry numbering note suffixes (live offsets; see docstring)
NOTE_EXTRA = {e: '' for e in ORDER}
for e in (4492, 4496, 4497, 4498, 4499, 4500, 4501, 4502, 4505):
    NOTE_EXTRA[e] = ' بعد كسر الإحالة 264 في إسلام ويب 4871'

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4480: {'shuyukh': ['مالك بن أنس', 'الليث بن سعد', 'عبد الله بن وهب',
                    'عبد الله بن لهيعة', 'بكر بن مضر', 'ضمرة بن ربيعة'],
        'talamid': ['البخاري', 'يحيى بن معين', 'محمد بن يحيى الذهلي',
                    'أبو حاتم الرازي', 'يعقوب بن سفيان',
                    'أبو عبيد القاسم بن سلام']},
 4483: {'talamid': ['الوليد بن مسلم', 'صدقة بن خالد',
                    'محمد بن شعيب بن شابور', 'محمد بن يزيد الواسطي',
                    'الوليد بن مزيد', 'الحسن بن يحيى الخشني']},
 4492: {'shuyukh': ['أنس بن مالك', 'ربيعة بن عبد الله بن الهدير التيمي',
                    'عبد الله بن أبي مليكة', 'عبد الرحمن بن عثمان التيمي',
                    'محمد بن أبي بكر الثقفي', 'معاذ بن عبد الرحمن التيمي'],
        'talamid': ['إبراهيم بن محمد بن أبي يحيى الأسلمي',
                    'الضحاك بن عثمان الحزامي',
                    'عبد المجيد بن سهيل بن عبد الرحمن بن عوف',
                    'فليح بن سليمان', 'أبو بكر بن أبي مليكة',
                    'أبو بكر بن المنكدر']},
 4500: {'shuyukh': ['هشام بن عروة', 'زيد بن أسلم',
                    'محمد بن عبد الرحمن بن أبي ذئب',
                    'محمد بن عمرو بن علقمة', 'عمر بن نافع مولى ابن عمر',
                    'علي بن زيد بن جدعان'],
        'talamid': ['أحمد بن حنبل', 'علي بن المديني',
                    'أبو بكر عبد الله بن محمد بن أبي شيبة',
                    'أبو موسى محمد بن المثنى', 'نصر بن علي الجهضمي',
                    'زيد بن أخزم الطائي']},
 4501: {'talamid': ['هشام بن عروة', 'سفيان بن عيينة',
                    'محمد بن إسحاق بن يسار', 'عمارة بن غزية',
                    'أسامة بن زيد الليثي', 'داود بن عبد الرحمن العطار']},
 4502: {'talamid': ['عبد الله بن المبارك', 'عبد الله بن وهب',
                    'الوليد بن مسلم', 'ضمرة بن ربيعة',
                    'حجاج بن محمد المصيصي',
                    'أبو إسحاق إبراهيم بن محمد الفزاري']},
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

# ---- normalize the alternate scout schema (entries 4496-4505) ----
DROP = object()
NAMED_STR = {  # (entry, prefix) -> (name, note) or DROP
    (4496, 'فتح رأس ترجمته حيا'):
        ('رأس ترجمته عند المزي',
         'فتح رأس ترجمته حيا في تهذيب الكمال فإذا هي ترجمة مرقمة مستقلة '
         'برمز مد لم ينسبه المزي بأكثر من عثمان بن عبد الرحمن وحديثه مرسل '
         'عن القاسم مولى عبد الرحمن عن النبي بلا صحابي وسماعه من القاسم '
         'ثابت فكتب راويا جديدا'),
    (4497, 'لم يذكر ابن حجر له طبقة'): DROP,  # FALSE: live Shamela 311
    # says «من التاسعة» - tabaqa corrected below, alert dropped
    (4498, 'رأى الحسن والحسين وابن عمر'):
        ('رؤيته الحسن والحسين وابن عمر',
         'رأى الحسن والحسين وابن عمر كما في رأس ترجمته عند المزي رؤية لا '
         'رواية فلم يدخلوا صندوق الشيوخ لأن قائمة روى عن عند المزي تبدأ '
         'بسالم بن عبد الله بن عمر'),
    (4498, 'القطع 6+6 لا يمس'):
        ('القائمتان',
         'القطع 6 زائد 6 لا يمس هذا الراوي فعدد شيوخه 4 وتلاميذه 5 وكتبت '
         'القائمتان كاملتين كما في تهذيب الكمال'),
    (4501, 'أخوه هشام بن عروة'):
        ('أخوه هشام بن عروة',
         'أخوه هشام بن عروة في قائمة تلاميذه عند المزي وهو أشهر تلاميذه'),
    (4502, 'مولده سنة 88'):
        ('مولده ووفاته',
         'مولده سنة 88 كما سمعه ضمرة بن ربيعة منه ووفاته سنة 155 عند ضمرة '
         'وداود بن عبد الرحمن العطار وغير واحد وقال أبو سعيد بن يونس توفي '
         'بفلسطين سنة 151 وهو قول التقريب الثاني'),
}

def normalize_alert(a, entry):
    if isinstance(a, dict):
        return a
    s = a.strip()
    if s.startswith('ترقيم تراجم المزي والتقريب:'):
        return {'name': 'ترقيم تراجم المزي والتقريب', 'note': '__NUMBERING__'}
    for (e, prefix), val in NAMED_STR.items():
        if e == entry and s.startswith(prefix):
            if val is DROP:
                return None
            return {'name': val[0], 'note': val[1]}
    if ':' in s:
        name, note = s.split(':', 1)
        return {'name': name.strip(), 'note': note.strip()}
    raise AssertionError(('unnamed-string-alert', entry, s[:60]))

def normalize_box(items):
    out = []
    for b in items:
        if 'status' in b:
            st = b['status']
        else:
            st = 'mursal' if b.get('mursal') else 'thabit'
        out.append({'name': b['name'],
                    'death': b.get('death') or 'غير مذكورة',
                    'status': st})
    return out

def rename(rec, side, old, new):
    for b in rec[side]:
        if b['name'] == old:
            b['name'] = new
            return
    raise AssertionError(('rename-miss', rec['name'], side, old))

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
    # normalize alternate schema BEFORE clean
    r['alerts'] = [a for a in (normalize_alert(a, e) for a in r['alerts'])
                   if a is not None]
    r['shuyukh'] = normalize_box(r['shuyukh'])
    r['talamid'] = normalize_box(r['talamid'])
    if isinstance(r['chain'][0], dict):
        names = [c['name'] for c in r['chain']]
        r['chain'] = names
        r['chain_title'] = 'سلسلة روايته عن %s إلى %s' % (names[0], names[-1])
    rec = {k: clean_deep(r[k]) for k in KEYS if k != 'n'}
    rec['n'] = n
    rec['gauge'] = 0
    # ---- live-verified corrections (researchers R1-R4, all heads re-opened) ----
    if e == 4480:
        rec['jarh'] = rec['jarh'].replace(
            'قيل له كان يلقن؟ قال لا قال ما حاله؟ قال شيخ',
            'قيل له كان يلقن؟ قال لا، قال ضاع لي كتاب عن ابن لهيعة، عن أبي '
            'قبيل ثم دللت على صاحب ناطف فاشتريت منه بكذا فلسا، أو قال كذا '
            'حبة، فقيل له ما حاله؟ قال شيخ')
    elif e == 4483:
        # restore the verbatim Taqrib colon inside the bracketed phrase
        # (clean() strips ':' everywhere; the colon in `full` is kept
        # literal on the batches 261/274/280 precedent - render-level tofu)
        rec['full'] = rec['full'].replace('[وقيل خمس وخمسين]',
                                          '[وقيل: خمس وخمسين]')
        rec['jarh'] = rec['jarh'].replace(
            'وقال إبراهيم بن الجنيد عن يحيى عثمان بن أبي العاتكة ليس بشيء',
            'وقال إبراهيم بن الجنيد عن يحيى عفير بن معدان، وأبو مهدي سعيد '
            'بن سنان، وأبو حفص القاص عثمان بن أبي العاتكة هؤلاء ليسوا بشيء، '
            'وقال الغلابي عن يحيى أحاديثه أصح من أحاديث عبيد الله بن زحر، '
            'وقال الجوزجاني رأيت يحيى بن معين لا يحمد حديثه، وقال الدارمي '
            'عن يحيى ليس بشيء')
        rec['jarh'] = rec['jarh'].replace(
            'وقال دحيم ينسبه إلى الصدق ويثني عليه',
            'وقال دحيم ينسبه إلى الصدق ويثني عليه، وقال أبو زرعة الدمشقي '
            'شيخان معناهما واحد عثمان بن أبي العاتكة، ومعان بن رفاعة، '
            'وأخبرني دحيم أن معانا أرفعهما')
        rec['jarh'] = rec['jarh'].replace(
            'وقال أبو مسهر ضعيف الحديث',
            'وقال أبو مسهر ضعيف الحديث، وقال ميمون بن الأصبغ عن أبي مسهر '
            'كان قاصا، فإن كان وهم فهو منه')
    elif e == 4487:
        rec['hadith'] = ('روى له أبو داود وابن ماجه حديثا واحدا عن جده أوس '
            'بن حذيفة قال كنت في الوفد الذين أتوا رسول الله صلى الله عليه '
            'وسلم فأسلموا من ثقيف من بني مالك أنزلنا في قبة له فكان يختلف '
            'إلينا بين بيوته وبين المسجد فإذا صلى العشاء الآخرة انصرف إلينا '
            'فلا يبرح يحدثنا ويشتكي قريشا ويشتكي أهل مكة، ثم يقول لا سواء، '
            'كنا بمكة مستذلين أو مستضعفين فلما خرجنا إلى المدينة كانت سجال، '
            'الحرب علينا ولنا فمكث عنا ليلة لم يأتنا حتى طال ذاك علينا بعد '
            'العشاء قال قلنا ما أمكثك عنا يا رسول الله؟ قال طرأ علي حزبي من '
            'القرآن فأردت أن لا أخرج حتى أقضيه قال فسألنا أصحاب رسول الله '
            'صلى الله عليه وسلم حين أصبحنا، قال قلنا كيف تحزبون القرآن؟ '
            'قالوا نحزبه ثلاث سور، وخمس سور، وسبع سور، وتسع سور، وإحدى عشرة '
            'سورة، وثلاث عشرة سورة، وحزب المفصل من ق حتى يختم')
    elif e == 4489:
        rename(rec, 'talamid', 'أبو المنيب عبيد الله بن عبد الله العتكي',
               'أبو المنيب عبيد الله بن عبد الله العتكي المروزي')
    elif e == 4492:
        add_alert(rec, 'صيغتا اسمين على المشهور',
                  'قراءة إسلام ويب الرقمية عبد الله بن مليكة بلا أبي '
                  'والضحاك بن عثمان الخزاعي، وأثبتت صيغتا المسودة عبد الله '
                  'بن أبي مليكة والضحاك بن عثمان الحزامي على المشهور')
    elif e == 4497:
        rec['full'] = rec['full'].replace(
            'يحتمل أن يكون الطرائفي وإلا فمجهول ق',
            'يحتمل أن يكون الطرائفي وإلا فمجهول من التاسعة ق')
        rec['tabaqa'] = 'من التاسعة'
    elif e == 4498:
        rec['full'] = rec['full'].replace(
            'عثمان ابن عبد الملك المؤذن المكي يقال له مستقيم',
            'عثمان ابن عبد الملك المكي المؤذن يقال له مستقيم')
        rec['name'] = 'عثمان بن عبد الملك المكي المؤذن'
        add_alert(rec, 'لقبه مستقيم',
                  'قال المزي يقال له مستقيم بن عبد الملك، وقال أحمد بن '
                  'حنبل مستقيم لقب')
    elif e == 4499:
        rec['full'] = rec['full'].replace(
            'عثمان ابن عبيد اليحصبي أبو دوس الشامي مقبول',
            'عثمان ابن عبيد اليحصبي [أبو دوس الشامي] مقبول')
    elif e == 4501:
        rec['full'] = rec['full'].replace(
            'عثمان ابن عروة ابن الزبير ابن العوام الأسدي أخو هشام ثقة',
            'عثمان ابن عروة ابن الزبير ابن العوام المدني أخو هشام وكان أصغر '
            'منه لكن مات قبله ثقة')
        rec['jarh'] = rec['jarh'].replace(
            'وقال يعقوب بن شيبة كان من خطباء الناس وعلمائهم من ذوي الأقدار '
            'منهم',
            'وقال يعقوب بن شيبة كان من خطباء الناس وعلمائهم من ذوي الأقدار '
            'منهم، وهو الذي يقول الشكر وإن قل ثمن لكل نوال وإن جل قال وكان '
            'عثمان بن عروة أصغر من هشام بن عروة لكنه مات قبل هشام')
    elif e == 4502:
        rec['full'] = rec['full'].replace(
            'مات سنة خمس وخمسين وقيل إحدى وخمسين خد ق',
            'مات سنة خمس وخمسين وقيل سنة إحدى [وخمسين] خد ق')
        rec['jarh'] = rec['jarh'].replace(
            'سألت يحيى بن معين عن عثمان بن عطاء الخراساني، فقال هو ضعيف '
            'الحديث',
            'سألت يحيى بن معين عن عثمان بن عطاء الخراساني، فقال هو ضعيف '
            'الحديث قلت هو عطاء بن ميسرة الخراساني؟ قال نعم')
        rec['jarh'] = rec['jarh'].replace(
            'وقال عمرو بن علي منكر الحديث',
            'وقال محمد بن إبراهيم بن شعيب الغازي عن عمرو بن علي منكر الحديث')
        rec['jarh'] = rec['jarh'].rstrip('.؟!') + '، وذكره أبو الحسن بن سميع في الطبقة الخامسة'
    elif e == 4505:
        rec['jarh'] = rec['jarh'].rstrip('.؟!') + ('، قال ورأيته قد رجح كلامه في بعض '
            'المواضع وهو على أصل البخاري محتمل')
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
    off_iw = 1035 if e <= 4491 else 1036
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

with open(BASE + 'data/full_lists_archive/batch321_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch321.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 322 from the wave-2/3 scout drafts scout_4475-4506.json
(entry 4506) and scout_4507-4538.json (entries 4507-4523).
16 new narrators (5220-5235) = Taqrib entries 4506-4523 in entry order;
2 covered in range (4513 <- 105, 4518 <- 863). Every head + list + jarh
field was re-opened LIVE by four independent researchers (Islamweb
content/1001 pages 4886-4903 and Shamela 8609 pages 312-313); the assembler
re-opened the Taqrib pages 312-313 in full and the Islamweb heads 4886,
4898, 4901, 4902, 4903 live (4901-4903 were computed by R4, not opened -
re-opened here: 4901 title = 3865 عثمان بن موهب, 4902 = 3866 عثمان بن ناجية,
4903 = 3867 عثمان بن نعيم). TK = entry - 656 throughout; IW = TK + 1036
throughout. No break in range; next break 265. No new name-deferrals;
next deferral #138.
Full untrimmed records are archived to data/full_lists_archive/
batch322_full.json BEFORE the fame-first 6+6 trims.
SCHEMA NOTE: entry 4506 uses the alternate schema (chain = list of
{name, death, relation} dicts; box items = {name, death?, mursal} with no
'status' key; alerts = plain strings) - normalized here to the batch
schema (string chains, box items with 'status', dict alerts).
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson)."""
import json, copy, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4475-4506.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4507-4538.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4506: (3850, 4886, 312), 4507: (3851, 4887, 312), 4508: (3852, 4888, 312),
    4509: (3853, 4889, 312), 4510: (3854, 4890, 312), 4511: (3855, 4891, 312),
    4512: (3856, 4892, 312), 4514: (3858, 4894, 312), 4515: (3859, 4895, 312),
    4516: (3860, 4896, 312), 4517: (3861, 4897, 312), 4519: (3863, 4899, 312),
    4520: (3864, 4900, 313), 4521: (3865, 4901, 313), 4522: (3866, 4902, 313),
    4523: (3867, 4903, 313),
}
ORDER = [4506, 4507, 4508, 4509, 4510, 4511, 4512, 4514, 4515, 4516,
         4517, 4519, 4520, 4521, 4522, 4523]
N0 = 5220

NOTE_EXTRA = {e: '' for e in ORDER}

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4506: {'shuyukh': ['محمد بن مسلم بن شهاب الزهري', 'وهب بن منبه',
                    'جعفر بن محمد الصادق', 'عبد الملك بن جريج',
                    'محمد بن إسحاق بن يسار', 'معمر بن راشد']},
 4507: {'shuyukh': ['أنس بن مالك', 'إبراهيم النخعي', 'زيد بن وهب الجهني',
                    'أبو وائل شقيق بن سلمة الأسدي',
                    'أبو الطفيل عامر بن واثلة الليثي', 'عدي بن ثابت'],
        'talamid': ['سفيان الثوري', 'سليمان الأعمش', 'شعبة بن الحجاج',
                    'شريك بن عبد الله', 'حجاج بن أرطاة', 'ليث بن أبي سليم']},
 4508: {'shuyukh': ['عكرمة مولى ابن عباس', 'عبد الله بن بريدة',
                    'أبو الشعثاء جابر بن زيد', 'عبد الله بن شقيق',
                    'أبو نضرة العبدي', 'أبو نعامة قيس بن عباية الحنفي'],
        'talamid': ['شعبة بن الحجاج', 'يحيى بن سعيد القطان',
                    'عبد الله بن المبارك', 'وكيع بن الجراح',
                    'محمد بن جعفر غندر', 'أبو أسامة حماد بن أسامة']},
 4509: {'shuyukh': ['شعبة بن الحجاج', 'محمد بن إسحاق بن يسار',
                    'جعفر بن برقان', 'عاصم بن رجاء بن حيوة',
                    'إسماعيل بن محمد السهمي', 'معقل بن عبيد الله الجزري']},
 4514: {'talamid': ['أبو داود السجستاني', 'إبراهيم بن إسحاق الحربي',
                    'أبو بكر أحمد بن عمرو بن أبي عاصم',
                    'عبدان بن أحمد الأهوازي',
                    'علي بن الحسين بن الجنيد الرازي',
                    'محمد بن عبد الله بن رسته الأصبهاني']},
 4516: {'shuyukh': ['سعيد المقبري',
                    'عبد الله بن عبد الرحمن بن أبي بكر الصديق',
                    'عكرمة مولى ابن عباس',
                    'القاسم بن محمد بن أبي بكر الصديق',
                    'معاذ بن عبد الله بن خبيب الجهني',
                    'أبو سلمة بن عبد الرحمن بن عوف']},
 4519: {'shuyukh': ['ثابت البناني', 'معمر بن راشد',
                    'محمد بن عبد الرحمن بن أبي ذئب',
                    'علي بن الحكم البناني', 'صخر بن جويرية', 'عامر الأحول'],
        'talamid': ['مسلم بن إبراهيم', 'علي بن الجعد', 'سويد بن سعيد',
                    'سريج بن يونس', 'عبد الرحمن بن محمد المحاربي',
                    'سعيد بن سليمان الواسطي']},
 4520: {'shuyukh': ['مجاهد بن جبر المكي', 'سعيد بن جبير',
                    'زيد بن وهب الجهني',
                    'أبو عبد الرحمن عبد الله بن حبيب السلمي',
                    'سالم بن أبي الجعد', 'ماهان الحنفي'],
        'talamid': ['سفيان الثوري', 'شعبة بن الحجاج', 'شريك بن عبد الله',
                    'مسعر بن كدام', 'إسرائيل بن يونس',
                    'أبو عوانة الوضاح بن عبد الله']},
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

# ---- normalize the alternate scout schema (entry 4506) ----
DROP = object()
NAMED_STR = {  # (entry, prefix) -> (name, note) or DROP
    (4506, 'الزهري ووهب بن منبه'):
        ('الزهري ووهب بن منبه مرسلان',
         'في قائمة شيوخه عند المزي مرسلان بنص المزي نفسه فعلما مرسلين في القائمة'),
    (4506, 'روى بحر بن كنيز'):
        ('رواية بحر بن كنيز عن سعيد بن جبير',
         'روى بحر بن كنيز السقاء عن عثمان بن ساج عن سعيد بن جبير فقال المزي '
         'لا أدري هو هذا أو عم له فإن كان هذا فإن روايته عن سعيد بن جبير '
         'مرسلة وسعيد بن جبير ليس في قائمة روى عن عند المزي فلم يدخل صندوق الشيوخ'),
    (4506, 'معتمر بن سليمان'):
        ('معتمر بن سليمان قرين لا تلميذ',
         'قال المزي في الرواة عنه ومعتمر بن سليمان التيمي وهو من أقرانه '
         'فأثبت قرينا لا تلميذا'),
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
    if e == 4506:
        # live Taqrib (Shamela 312): full text as read live, fuller than draft
        rec['full'] = ('عثمان ابن عمرو ابن ساج بمهملة وآخره جيم الجزري مولى '
                       'بني أمية وقد ينسب إلى جده فيه ضعف من التاسعة س')
        # معتمر بن سليمان is a qarin, not a talmid (live IW 4886:
        # «ومعتمر بن سليمان التيمي وهو من أقرانه»)
        rec['talamid'] = [b for b in rec['talamid']
                          if b['name'] != 'معتمر بن سليمان التيمي']
        rec['aqran'] = ['معتمر بن سليمان التيمي']
        add_alert(rec, 'أبو عروبة الحراني',
                  'ذكره أبو عروبة الحراني في الطبقة الثالثة من التابعين من '
                  'أهل الجزيرة، كان ينزل حران وكان قاصا')
    elif e == 4507:
        # restore Shu'ba's full wording live (draft abbreviated it)
        rec['jarh'] = rec['jarh'].replace(
            'سمعت شعبة يقول كان عثمان بن عمير يغلو في التشيع',
            'سمعت شعبة يقول كان عثمان بن عمير صديقا للحكم بن عتيبة، والحكم '
            'دلهم عليه، وكان عثمان بن عمير يغلو في التشيع')
        add_alert(rec, 'خروجه في الفتنة',
                  'خرج أبو اليقظان في الفتنة مع إبراهيم بن عبد الله بن حسن، '
                  'وكانت الهزيمة سنة خمس وأربعين ومائة')
    elif e == 4510:
        add_alert(rec, 'كنيته',
                  'الرأس الحي في تهذيب الكمال أبو معاذ، ويقال أبو عبد الله')
    elif e == 4511:
        # bracketed phrase verbatim from live Taqrib (Shamela 312)
        rec['full'] = rec['full'].replace(
            'وهو في طبقة الذي قبله يعني من الثامنة',
            'وهو في طبقة الذي قبله [يعني من الثامنة]')
    elif e == 4514:
        add_alert(rec, 'كنيته',
                  'الرأس الحي في تهذيب الكمال يضيف صيغة ويقال أبو عمرو')
    elif e == 4517:
        rec['hadith'] = rec['hadith'] + ('، وقال المزي وقد كتبناه في ترجمة '
            'النبي صلى الله عليه وسلم بعلو')
    elif e == 4519:
        # Ibn Adi's verdict, missing from the draft (live IW 4899 body)
        rec['jarh'] = rec['jarh'] + ('، وقال أبو أحمد بن عدي حدثنا محمد بن '
            'أحمد بن عيسى، قال حدثنا عبد الله بن سالم الباجدائي، قال حدثنا '
            'عثمان بن مطر الرهاوي وكان حافظا للحديث')
        add_alert(rec, 'صيغة اسم إضافية',
                  'قال سعيد بن سليمان حدثنا عثمان بن عبد الله المطري')
    elif e == 4523:
        # bracketed nisba verbatim from live Taqrib (Shamela 313)
        rec['full'] = rec['full'].replace(
            'الرعيني الذبحاني المصري',
            'الرعيني [الذبحاني] المصري')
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
    off_iw = 1036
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

with open(BASE + 'data/full_lists_archive/batch322_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch322.json', 'w', encoding='utf-8') as f:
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

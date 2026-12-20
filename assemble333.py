# -*- coding: utf-8 -*-
"""Assemble batch 333 from scout draft scout_4763-4794.json (entries
4763-4794). 16 new narrators (5396-5411) = Taqrib entries 4763, 4764,
4766, 4767, 4770, 4771, 4772, 4773, 4774, 4775, 4776, 4777, 4778, 4780,
4783, 4785 in entry order; 6 covered (4765<-1642 batch102, 4768<-1363
batch85, 4769<-1643 batch102, 4779<-1309 batch81, 4784<-1125 batch70,
4791<-1472 batch91 - all verified directly by the assembler in their
batch files: name + rank + tabaqa + death match); 3 deferred by name
(#166: 4781, #167: 4782, #168: 4789 - all [tamyiz]); 1 new break.
Next break 281; next name-deferral #169. Resume batch 334 from entry
4786 (7 new already researched: 4786, 4787, 4788, 4790, 4792, 4793, 4794).
Six researchers (R1-R6) read the Taqrib texts on Shamela 8609/329-331
in full and the printed Tahdhib al-Kamal (vol 20, data/tkar20_djvu.txt);
all 16 scout `full` texts match the live Taqrib text verbatim - zero
full-text corrections in this batch. The two suspected mojibakes were
checked byte by byte and are CLEAN in the scout JSON: 4771 «العلاء بن
برد بن سنان» and 4783 «الأحوص بن حكيم الشامي» (the «��» seen in an
earlier terminal dump was a rendering artifact, not the data).
LIVE HEADS (browser task, IW 5151-5184, 34 pages, new Islamweb library;
old library.islamweb.net gives a certificate error): all 34 pages read
live, TK 4099-4131 in IW 5151-5184.
(a) TK 4103 / IW 5155 is an EXTRA numbered tarjama (علي بن عبد العزيز)
with NO Taqrib entry - not a break (331 precedent: IW 5120 / TK 4069);
its only effect is the TK offset shift to entry - 663 from entry 4767.
(b) TK 4106/4107 INVERTED vs Taqrib order, confirmed live: 4770 (البصري)
is TK 4106 / IW 5158 and 4769 (النفيلي) is TK 4107 / IW 5159, although
Taqrib lists 4769 before 4770; both are new/covered on independent
numbered tarjamas (4770 new by the أحمد بن خلاد rule, 4769 covered by
1643), so no merge.
(c) BREAK 280 = IW 5175 (unnumbered wahm page): «ومن الأوهام: [وهم] -
(ق): علي بن القاسم، عن همام، عن قتادة، عن الحسن عن سمرة: أمرنا أن نسلم
على أئمتنا... والصواب عبد الأعلى بن القاسم. وقد تقدم.» - next break 281.
(d) TK 4101 / IW 5153 for entry 4765 confirmed live (resolves record
1642's «رقم الترجمة غير محرر يقينًا» note). IW 5170/5171/5184
(previously 429) confirmed live.
(e) The three referral lines on Shamela 329 after 4766 before 4767 and
the referral line between 4783 and 4784 are referral lines inside
Taqrib's own text - NOT breaks (331 precedent).
TK = entry - 664 through entry 4766, then - 663 from entry 4767.
IW = TK + 1052 through IW 5174, then + 1053 from IW 5176 (wahm 5175).
4783 DUAL TARJAMAS: TK 4103 (علي بن عبد العزيز) and TK 4120 (علي بن
غراب); the record adopts 4120 (famous name, fuller lists/jarh); the
4103 extra names are documented by name in the scout alert «أسماء زائدة
في الترجمة 4103» and are NOT added to the boxes (assembler decision:
the 4120 lists are the adopted complete lists; the 4103 names belong to
the same man under his other name and are preserved in the alert).
4770 HI FIX (assembler): the scout gives hi=1 for a 2-node chain
[name, النسائي] - the narrator is chain[0], so hi is corrected to 0
(otherwise the render would highlight النسائي and the hi check fails);
the same shape recurs at 4794 in batch 334.
Full untrimmed records are archived to data/full_lists_archive/
batch333_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; no such prefix occurs in this batch's lists)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4763-4794.json'

NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4763: (4099, 5151, 329), 4764: (4100, 5152, 329),
    4766: (4102, 5154, 329), 4767: (4104, 5156, 329),
    4770: (4106, 5158, 329), 4771: (4108, 5160, 329),
    4772: (4109, 5161, 330), 4773: (4110, 5162, 330),
    4774: (4111, 5163, 330), 4775: (4112, 5164, 330),
    4776: (4113, 5165, 330), 4777: (4114, 5166, 330),
    4778: (4115, 5167, 330), 4780: (4117, 5169, 330),
    4783: (4120, 5172, 330), 4785: (4122, 5174, 330),
}
OFF = {  # entry: (TK offset, IW offset)
    4763: (664, 1052), 4764: (664, 1052), 4766: (664, 1052),
    4767: (663, 1052), 4770: (663, 1052), 4771: (663, 1052),
    4772: (663, 1052), 4773: (663, 1052), 4774: (663, 1052),
    4775: (663, 1052), 4776: (663, 1052), 4777: (663, 1052),
    4778: (663, 1052), 4780: (663, 1052), 4783: (663, 1052),
    4785: (663, 1052),
}
ORDER = [4763, 4764, 4766, 4767, 4770, 4771, 4772, 4773, 4774, 4775,
         4776, 4777, 4778, 4780, 4783, 4785]
N0 = 5396

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # chain members are always kept
 4763: {'talamid': ['هشيم بن بشير', 'زهير بن معاوية',
                    'إبراهيم بن طهمان', 'شجاع بن الوليد أبو بدر',
                    'عمرو بن أبي قيس الرازي', 'هارون بن المغيرة']},
 4764: {'shuyukh': ['حماد بن سلمة', 'زهير بن معاوية',
                    'سليمان بن المغيرة', 'شريك بن عبد الله النخعي',
                    'عبد الرحيم بن سليمان',
                    'عبد العزيز بن الماجشون'],
        'talamid': ['البخاري', 'عباس بن محمد الدوري',
                    'عبد الله بن عبد الرحمن الدارمي',
                    'محمد بن سعد كاتب الواقدي',
                    'يعقوب بن سفيان الفارسي', 'أبو حاتم الرازي']},
 4771: {'shuyukh': ['سعيد بن أبي سعيد المقبري',
                    'عطاء بن أبي رباح',
                    'عبد الملك بن عبد العزيز بن جريج',
                    'محمد بن مسلم بن شهاب الزهري',
                    'محمد بن المنكدر', 'ميمون بن مهران'],
        'talamid': ['إبراهيم بن أعين', 'خالد بن حيان الرقي',
                    'شهاب بن خراش الحوشبي',
                    'عثمان بن عبد الرحمن الطرائفي',
                    'العلاء بن برد بن سنان',
                    'مبشر بن إسماعيل الحلبي']},
 4773: {'talamid': ['جعفر بن سليمان الضبعي', 'سفيان الثوري',
                    'عبد الله بن المبارك', 'عفان بن مسلم',
                    'أبو نعيم الفضل بن دكين', 'وكيع بن الجراح']},
 4775: {'talamid': ['إبراهيم بن علي الرافعي',
                    'جعفر بن إبراهيم بن محمد بن علي',
                    'حسين بن زيد بن علي',
                    'عمر بن محمد بن عمر بن علي',
                    'محمد بن إسماعيل بن أبي فديك',
                    'يزيد بن عبد الله بن الهاد']},
 4776: {'shuyukh': ['إسماعيل بن علية', 'سفيان بن عيينة',
                    'عبد الملك بن قريب الأصمعي',
                    'محمد بن أبي عدي', 'يحيى بن سعيد الأموي',
                    'أبو معاوية الضرير'],
        'talamid': ['ابن ماجه', 'أحمد بن يحيى بن زهير التستري',
                    'عبد الرحمن بن أبي حاتم الرازي',
                    'علي بن حسنويه القطان',
                    'محمد بن مخلد الدوري',
                    'محمد بن هارون الحضرمي أبو حامد']},
 4780: {'shuyukh': ['روح بن عبادة', 'سعيد بن منصور',
                    'شبابة بن سوار', 'سويد بن سعيد',
                    'أبو عاصم الضحاك بن مخلد',
                    'محمد بن عمر الواقدي'],
        'talamid': ['الترمذي',
                    'إبراهيم بن عبد الله بن أيوب المخرمي',
                    'الحسين بن إسماعيل المحاملي',
                    'عبد الله بن محمد بن أبي الدنيا',
                    'محمد بن إسحاق بن خزيمة',
                    'محمد بن عبد الرحمن السامي الهروي']},
 4783: {'shuyukh': ['إسماعيل بن أبي خالد', 'سفيان الثوري',
                    'سليمان الأعمش',
                    'عبد الملك بن عبد العزيز بن جريج',
                    'عبيد الله بن عمر العمري', 'هشام بن عروة'],
        'talamid': ['إبراهيم بن موسى الرازي', 'أحمد بن حنبل',
                    'زياد بن أيوب الطوسي',
                    'محمد بن عبد الله بن عمار الموصلي',
                    'مروان بن معاوية الفزاري',
                    'يحيى بن أيوب المقابري']},
 4785: {'shuyukh': ['سعيد بن أبي عروبة', 'سفيان الثوري',
                    'سليمان الأعمش', 'شريك بن عبد الله النخعي',
                    'شعبة بن الحجاج', 'مسعر بن كدام'],
        'talamid': ['عباس بن محمد الدوري',
                    'أبو بكر عبد الله بن محمد بن أبي شيبة',
                    'عثمان بن محمد بن أبي شيبة',
                    'محمد بن عوف الطائي',
                    'يعقوب بن سفيان الفسوي',
                    'أبو كريب محمد بن العلاء']},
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
    if e == 4770:
        # 2-node chain [name, النسائي]: the narrator is chain[0], not
        # chain[1] - the scout's hi=1 would highlight النسائي and fail
        # the hi check; corrected here (same shape recurs at 4794, 334)
        assert rec['chain'][0] == rec['name'], (e, rec['chain'])
        rec['hi'] = 0
        add_alert(rec, 'تصحيح موضع الراوي في السلسلة',
                  'سلسلته عقدتان فقط هو والنسائي فموضعه فيها الأول لا '
                  'الثاني، والمسودة وضعت موضعه ثانيا فصحح عند التجميع')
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
    if e == 4763:
        note += '، والمدخل 4765 مغطى سابقا بترجمته 4101'
    if e == 4764:
        note += '، والمدخل 4765 مغطى سابقا بترجمته 4101'
    if e == 4766:
        note += ('، وبعدها ترجمة المزي 4103 بلا مدخل في التقريب فليست '
                 'كسرا، ومن المدخل التالي يصير الفرق مدخل التقريب ناقص '
                 'الترجمة 663')
    if e == 4767:
        note += ('، وقبلها ترجمة المزي 4103 بلا مدخل في التقريب فليست '
                 'كسرا، والمدخل 4768 مغطى سابقا بترجمته 4105، والمدخل '
                 '4769 مغطى سابقا بترجمته 4107')
    if e == 4770:
        note += ('، والمدخل 4769 مغطى سابقا بترجمته 4107، وقدم المزي '
                 'هذه الترجمة 4106 على ترجمة النفيلي 4107 عكس ترتيب '
                 'التقريب')
    if e == 4778:
        note += '، والمدخل 4779 مغطى سابقا بترجمته 4116'
    if e == 4780:
        note += ('، والمدخل 4779 مغطى سابقا بترجمته 4116، والمدخلان '
                 '4781 و4782 مؤجلان بالاسم 166 و167 تمييز')
    if e == 4783:
        note += ('، والمدخلان 4781 و4782 مؤجلان بالاسم 166 و167 تمييز، '
                 'والمدخل 4784 مغطى سابقا بترجمته 4121')
    if e == 4785:
        note += ('، والمدخل 4784 مغطى سابقا بترجمته 4121، وبعدها صفحة '
                 'إسلام ويب 5175 وهم بلا ترجمة فهي الكسر 280 والكسر '
                 'التالي 281')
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

with open(BASE + 'data/full_lists_archive/batch333_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch333.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 336 from scout draft scout_4827-4858.json (entries
4831-4851). 16 new narrators (5444-5459) = Taqrib entries 4831, 4832,
4834, 4837, 4838, 4839, 4840, 4841, 4842, 4844, 4845, 4847, 4848, 4849,
4850, 4851 in entry order; in range 4831-4851: 3 covered (4833 عمار بن
معاوية الدهني <- 850 batch53, 4836 عمار بن ياسر <- 268 batch17, 4843
عمارة بن أبي حفصة <- 852 batch53 - all three verified by the assembler
directly in their batch files: name + rank + tabaqa + death match) + 2
deferred by name (#172: 4835 عمار بن هارون المستملي [تمييز], live head
TK 4173 / IW 5226; #173: 4846 عمارة بن رويبة الآخر - see (g) below)
+ breaks 281/282/283 (see (f) below); next break 284; next
name-deferral #174. Resume batch 337 from entry 4852.
CORRECTED LIVE-HEADS MAP (two browser tasks, new Islamweb library
islamweb.net/ar/library/content/1001/ - CONFIRMED, scout's computed IW
numbers NOT used): IW 5222 = TK 4169 (4831), 5223 = 4170 (4832), 5224
= 4171 (4833 covered), 5225 = 4172 (4834), 5226 = 4173 [تمييز] (4835
deferred #172), 5227 = 4174 (4836 covered), IW = TK + 1053 here;
IW 5228 = referral page, NO numbered tarjama («عمار مولى بني الحارث
بن نوفل، هو: عمار بن أبي عمار. تقدم.» - entry 4829, record 5442);
IW 5229 = referral page, NO numbered tarjama («عمار أبو نملة
الأنصاري. يأتي في الكنى.»); IW 5230 = TK 4175 (4837), 5231 = 4176
(4838), 5232 = 4177 (4839), 5233 = 4178 (4840), 5234 = 4179 (4841),
5235 = 4180 (4842), 5236 = 4181 (4843 covered), 5237 = 4182 (4844),
5238 = 4183 (4845), 5239 = 4184 (4847), 5240 = 4185 (4848),
IW = TK + 1055 here; IW 5241 = WAHM page, NO numbered tarjama («ومن
الأوهام: [وهم] عمارة بن السمط... والصواب: عامر بن السمط»); IW 5242 =
TK 4186 (4849), 5243 = 4187 (4850), 5244 = 4188 (4851), 5245 = 4189
(4852), 5246 = 4190 (4853), IW = TK + 1056 from 5242 onward.
TK = entry - 662 through 4845, then - 663 from 4847 (4846 has no
numbered tarjama).
DECISIONS (assembler):
(a) hi FIX (scout error, caught by validate_batch.py's chain[hi]==name
rule): the scout wrote hi=0 for the three Sahaba whose chains start
with the Prophet (4845, 4848, 4849) - chain[0] is «النبي محمد» while
the narrator sits at index 1. Set hi=1 for all three (precedent: 5405
and 5407 in batch 333, hi=1 with the Prophet as chain head).
(b) Prophet NOT added to the shuyukh boxes: the scout deliberately
left 4848's box empty with an explanatory alert and 4845's box with
only Ali ibn Abi Talib; precedent exists for both (5108 عبيد بن خالد
السلمي البهزي: empty box, chain from the Prophet; 4 أنس بن مالك: box
without the Prophet, chain from the Prophet). For 4849 the omission
is also the accurate one (al-Tirmidhi: «لا نعرف لعمارة سماعا من
النبي»). Boxes kept as scouted; 4849 gets a «شيوخه» alert mirroring
4848's, since its empty box was unexplained.
(c) Box-death normalization: 4850's talmid بقية بن الوليد «غير
مذكورة» -> «ت 197 هـ» (the book's unified register: 227 box
occurrences say ت 197 هـ against 1 «غير مذكورة»; 4834 in this same
batch already says ت 197 هـ).
(d) Tabaqa «يقال له رؤية» (4842) kept as scouted - precedent 1790
إبراهيم بن أبي موسى has tabaqa «له رؤية».
(e) `full` fields: ZERO brackets, ZERO colons in this batch (tofu 0)
- no FORBIDDEN_OK exception needed; verify336 checks all 16 against
the norm dump.
(f) BREAKS (project precedents: break 279 = referral page IW 5115,
break 280 = wahm page IW 5175; separator 5147 is NOT a break): the
referral pages IW 5228 and IW 5229 are breaks 281 and 282 in order,
and the wahm page IW 5241 is break 283; next break 284. The TK
offset shift at 4846 is an offset shift only (precedent 4819), NOT a
break. Batch 335 is unaffected (its range ends at IW 5221). The two
scout «كسور إسلام ويب» alerts (4837, 4849) are rewritten to name the
break numbers with their texts (bracket/colon-free in the alert; the
verbatim texts are recorded in the audit log).
(g) DEFERRAL #173 restated basis: 4846 عمارة بن رويبة (الآخر) has NO
live [تمييز] head anywhere in IW 5228-5246, and the FULL tail of IW
5238 (TK 4183, only four paragraphs) contains no second عمارة بن
رويبة and no [تمييز] marker. So #173's basis is: «لا ترجمة له في
تهذيب الكمال أصلا» (no numbered head, no tail note) - on the
«بخ»/«كن» ruling precedent (entries with no independent TK tarjama
are deferred by name). The scout's Taqrib-only [تمييز] claim is NOT
recorded as a live head; the difference is documented explicitly here,
in the audit log, and in PROGRESS.md. The 4847 «انكسار الإزاحة» alert
is rewritten to state this basis.
(h) FAME-FIRST trims: chain members and mursal/mukhtalaf relations
are always kept (all relations in this batch are thabit - no
non-thabit relation is dropped by any trim): 4832 سفيان الثوري +
أحمد بن حنبل; 4834 عبد الله بن المبارك + أبو حاتم الرازي; 4840 أبو
سعيد الخدري + سفيان الثوري; 4844 خزيمة بن ثابت + الزهري; 4847 ثابت
البناني + يزيد بن هارون. Dropped names are all documented by name in
the cut alerts.
Full untrimmed records are archived to data/full_lists_archive/
batch336_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; no such prefix occurs in this batch's lists)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4827-4858.json'

NUM = {  # entry: (TK, IW, Shamela printed page) -- corrected live-heads map
    4831: (4169, 5222, 334), 4832: (4170, 5223, 334),
    4834: (4172, 5225, 334),
    4837: (4175, 5230, 334), 4838: (4176, 5231, 334),
    4839: (4177, 5232, 334), 4840: (4178, 5233, 334),
    4841: (4179, 5234, 334), 4842: (4180, 5235, 334),
    4844: (4182, 5237, 335), 4845: (4183, 5238, 335),
    4847: (4184, 5239, 335), 4848: (4185, 5240, 335),
    4849: (4186, 5242, 335), 4850: (4187, 5243, 335),
    4851: (4188, 5244, 335),
}
OFF = {  # entry: (TK offset, IW offset)
    4831: (662, 1053), 4832: (662, 1053), 4834: (662, 1053),
    4837: (662, 1055), 4838: (662, 1055), 4839: (662, 1055),
    4840: (662, 1055), 4841: (662, 1055), 4842: (662, 1055),
    4844: (662, 1055), 4845: (662, 1055),
    4847: (663, 1055), 4848: (663, 1055),
    4849: (663, 1056), 4850: (663, 1056), 4851: (663, 1056),
}
ORDER = [4831, 4832, 4834, 4837, 4838, 4839, 4840, 4841, 4842, 4844,
         4845, 4847, 4848, 4849, 4850, 4851]
N0 = 5444

HI_FIX = {4845: 1, 4848: 1, 4849: 1}  # scout hi=0 wrong; narrator at index 1

BOX_DEATH_FIX = {  # (entry, side, name): death -- unified register value
    (4850, 'talamid', 'بقية بن الوليد'): 'ت 197 هـ',
}

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # chain members + mursal/mukhtalaf are always kept
 4832: {'shuyukh': ['سفيان الثوري', 'سليمان الأعمش',
                    'منصور بن المعتمر', 'عطاء بن السائب',
                    'ليث بن أبي سليم', 'محمد بن السائب الكلبي'],
        'talamid': ['أحمد بن حنبل', 'أبو عبيد القاسم بن سلام',
                    'أبو كريب محمد بن العلاء', 'علي بن حجر السعدي',
                    'الحسن بن عرفة', 'عمرو بن محمد الناقد']},
 4834: {'shuyukh': ['عبد الله بن المبارك', 'سفيان بن عيينة',
                    'وكيع بن الجراح', 'عبد الرزاق بن همام الصنعاني',
                    'جرير بن عبد الحميد', 'بقية بن الوليد'],
        'talamid': ['أبو حاتم محمد بن إدريس الرازي',
                    'عبد الله بن محمد بن عبد العزيز البغوي',
                    'عبد الله بن محمد بن أبي الدنيا',
                    'أبو يعلى أحمد بن علي بن المثنى الموصلي',
                    'صالح بن محمد الأسدي جزرة',
                    'إبراهيم بن عبد الله بن الجنيد الختلي']},
 4840: {'talamid': ['سفيان الثوري', 'حماد بن سلمة', 'حماد بن زيد',
                    'شريك بن عبد الله النخعي', 'هشيم بن بشير',
                    'معمر بن راشد']},
 4844: {'shuyukh': ['خزيمة بن ثابت', 'عمرو بن العاص',
                    'عثمان بن حنيف الأنصاري', 'سبرة بن الفاكه',
                    'عبد الرحمن بن أبي قراد', 'كثير بن السائب'],
        'talamid': ['محمد بن مسلم بن شهاب الزهري',
                    'يزيد بن عبد الله بن الهاد',
                    'صالح بن محمد بن زائدة أبو واقد الليثي',
                    'محمد بن عمارة بن خزيمة بن ثابت',
                    'أبو جعفر الخطمي',
                    'يحيى بن عبد الله بن عبد الرحمن بن سعد بن زرارة']},
 4847: {'shuyukh': ['ثابت البناني', 'الحسن البصري',
                    'مكحول الأزدي البصري', 'علي بن الحكم البناني',
                    'زياد النميري', 'يزيد الرقاشي'],
        'talamid': ['يزيد بن هارون', 'موسى بن إسماعيل',
                    'أبو الوليد الطيالسي', 'حبان بن هلال',
                    'أسود بن عامر شاذان', 'عبد الله بن نمير']},
}

# alerts to add
ALERTS_ADD = {
 4849: [{'name': 'شيوخه',
         'note': 'لم يرو عند المزي إلا عن النبي صلى الله عليه وسلم '
                 'فصندوق شيوخه فارغ والسلسلة تبدأ بالنبي صلى الله عليه '
                 'وسلم، وسماعه منه غير معروف عند الترمذي'}],
}

# alerts to rewrite by name (break numbering + #173 restated basis)
ALERTS_REWRITE = {
 4837: {'كسور إسلام ويب':
        'قبل هذا المدخل صفحتا إحالة بلا أرقام تراجم في إسلام ويب فهما '
        'الكسران 281 و282، الأولى 5228 عمار مولى بني الحارث بن نوفل هو '
        'عمار بن أبي عمار تقدم، والثانية 5229 عمار أبو نملة الأنصاري '
        'يأتي في الكنى، فصارت إسلام ويب تساوي الترجمة زائد 1055 بعد أن '
        'كانت زائد 1053'},
 4847: {'انكسار الإزاحة':
        'من هنا الترجمة تساوي المدخل ناقص 663 لأن المدخل 4846 عمارة بن '
        'رويبة الآخر بلا ترجمة مرقمة عند المزي أصلا، ووسم التمييز فيه '
        'من التقريب وحده لا من رأس حي عند المزي، فأجل بالاسم 173'},
 4849: {'كسور إسلام ويب':
        'بين زعكرة وإسلام ويب 5240 وهذا المدخل صفحة وهم بلا رقم ترجمة '
        'وهي الكسر 283، 5241 ومن الأوهام وهم عمارة بن السمط والصواب '
        'عامر بن السمط، فصارت إسلام ويب تساوي الترجمة زائد 1056'},
}

# numbering-note suffixes (adjacent covered/deferred in range)
NOTE_SUFFIX = {
 4831: '، والمدخل 4833 مغطى بالسجل 850، والمدخل 4835 مؤجل بالاسم 172 '
       'تمييز، والمدخل 4836 مغطى بالسجل 268',
 4832: '، والمدخل 4833 مغطى بالسجل 850، والمدخل 4835 مؤجل بالاسم 172 '
       'تمييز، والمدخل 4836 مغطى بالسجل 268',
 4834: '، والمدخل 4833 مغطى بالسجل 850، والمدخل 4835 مؤجل بالاسم 172 '
       'تمييز، والمدخل 4836 مغطى بالسجل 268',
 4837: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4838: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4839: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4840: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4841: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4842: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4844: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4845: '، والمدخل 4843 مغطى بالسجل 852، والمدخل 4846 مؤجل بالاسم 173 '
       'بلا ترجمة مرقمة عند المزي',
 4847: '، وبعدها المداخل 4852 و4853 و4854 و4855 و4856 و4857 مادة الدفعة '
       '337 والمدخل 4858 مغطى بالسجل 853',
 4848: '، وبعدها المداخل 4852 و4853 و4854 و4855 و4856 و4857 مادة الدفعة '
       '337 والمدخل 4858 مغطى بالسجل 853',
 4849: '، وبعدها المداخل 4852 و4853 و4854 و4855 و4856 و4857 مادة الدفعة '
       '337 والمدخل 4858 مغطى بالسجل 853',
 4850: '، وبعدها المداخل 4852 و4853 و4854 و4855 و4856 و4857 مادة الدفعة '
       '337 والمدخل 4858 مغطى بالسجل 853',
 4851: '، وبعدها المداخل 4852 و4853 و4854 و4855 و4856 و4857 مادة الدفعة '
       '337 والمدخل 4858 مغطى بالسجل 853',
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

def clean(s, strip_colon=True):
    if not isinstance(s, str):
        return s
    if strip_colon:
        # brackets in OUR OWN text (alerts/jarh/hadith) are rephrased away:
        # they would render as tofu AND fail the visible-field scan (batch
        # 334 decision (c)); brackets in `full` are Taqrib-verbatim and are
        # kept (strip_colon=False path never reaches here)
        s = s.replace(':', '').replace('[', '').replace(']', '')
    s = (s.replace(' ـ ', '، ')
          .replace('\ufdfa', 'صلى الله عليه وسلم')
          .replace('+', ' زائد ').replace('=', 'يساوي')
          .replace('(', ' ').replace(')', ' '))
    return re.sub(r'\s+', ' ', s).strip()

def clean_deep(x, strip_colon=True):
    if isinstance(x, str):
        return clean(x, strip_colon)
    if isinstance(x, list):
        return [clean_deep(v, strip_colon) for v in x]
    if isinstance(x, dict):
        return {k: clean_deep(v, strip_colon) for k, v in x.items()}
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
    # `full` keeps its colon (verbatim Taqrib); every other field is
    # cleaned as in batch 335
    rec = {}
    for k in KEYS:
        if k == 'n':
            continue
        rec[k] = clean_deep(r[k], strip_colon=(k != 'full'))
    rec['n'] = n
    rec['gauge'] = 0
    # hi fix for the three Sahaba (scout hi=0 wrong; narrator at index 1)
    if e in HI_FIX:
        rec['hi'] = HI_FIX[e]
    # Latin status words in alert notes -> Arabic (scan forbids Latin)
    for a in rec['alerts']:
        a['note'] = (a['note'].replace('mukhtalaf', 'مختلف فيه')
                              .replace('mursal', 'مرسلة')
                              .replace('thabit', 'ثابت'))
    # normalize bare box deaths ('58 هـ' -> 'ت 58 هـ')
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
    # unified-register box-death fix
    for (ee, side, nm), dd in BOX_DEATH_FIX.items():
        if ee == e:
            for b in rec[side]:
                if b['name'] == nm:
                    b['death'] = dd
    # ---- assembler corrections ----
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    for aname, nnote in ALERTS_REWRITE.get(e, {}).items():
        for a in rec['alerts']:
            if a['name'] == aname:
                a['note'] = nnote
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
    note += NOTE_SUFFIX[e]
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
                         and 'القطع' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch336_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch336.json', 'w', encoding='utf-8') as f:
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

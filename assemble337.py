# -*- coding: utf-8 -*-
"""Assemble batch 337 from scout drafts scout_4827-4858.json (entries
4852-4857) and scout_4859-4890.json (entries 4860-4870). 16 new narrators
(5460-5475) = Taqrib entries 4852, 4853, 4854, 4855, 4856, 4857, 4860,
4861, 4863, 4864, 4865, 4866, 4867, 4868, 4869, 4870 in entry order; in
range 4852-4870: 3 covered (4858 عمارة بن غزية <- 853 batch53, 4859 عمارة
بن القعقاع <- 854 batch53, 4862 عمر بن إبراهيم بن سليمان البغدادي أبو
الآذان <- 1676 batch104 - all three verified by the assembler directly
in their batch files: name + rank + tabaqa + death match) + 0 deferred by
name + break 284 (see (f) below); next break 285; next name-deferral
#174. Resume batch 338 from entry 4871.
CORRECTED LIVE-HEADS MAP (browser task, new Islamweb library
islamweb.net/ar/library/content/1001/ pages 5251-5265, 12:13-12:17 EET,
no block/captcha/rate-limit on any page; CONFIRMED, scout's computed IW
numbers NOT used): IW 5251 = TK 4195 (4858 covered); IW 5252 = WAHM page,
NO numbered tarjama (see (f)); IW 5253 = TK 4196 (4859 covered), 5254 =
4197 (4860), 5255 = 4198 (4861), 5256 = 4199 (4862 covered), 5257 = 4200
(4863), 5258 = 4201 (4864), 5259 = 4202 (4865), 5260 = 4203 (4866), 5261
= 4204 (4867), 5262 = 4205 (4868), 5263 = 4206 (4869), 5264 = 4207
(4870), 5265 = 4208 (4871), IW = TK + 1057 here. TK = entry - 663
throughout this batch. Shamela book/8609 pp. 335-336 confirm the entry
sequence 4852-4871 in order (printed 409-410).
DECISIONS (assembler):
(a) SCOUT .md NAME ERRORS (scout_4859-4890.md is WRONG on names; the
JSON records govern): the .md calls 4861 «عمار بن نصر السعدي» (that is
entry 4834, already in batch 336), 4862 «الهاشمي», 4863 «اليشكري», 4864
«عمر بن أحمد بن عثمان الواعظ ابن شاهين», 4865 «ابن يسار المطلبي» - all
refuted by the JSON records AND the norm file AND the live headers (IW
5255 header is «عمارة بن ميمون» TK 4198; IW 5256 «عمر إبراهيم بن
سليمان البغدادي أبو الآذان» TK 4199; IW 5257 «عمر بن إبراهيم العبدي
صاحب الهروي» TK 4200). The .md's TK/IW map (5253-5265 = 4859-4871)
and its descriptive notes track the JSON records; only its pasted names
are wrong. The audit log records this explicitly; verify337.py step 7
measures every `full` against the norm dump.
(b) SHAMELA p.336 SUMMARY ERROR (browser task's own summary, NOT the
live pages): the browser task's prose summary of Shamela p. 336 gave
wrong ranks/tabaqa for 4860 («ثقة عابد من السادسة»), 4861 («مقبول» +
«ابن كامل أبو سلمة»), 4863 («مقبول من الحادية عشرة»), 4864 («ثقة من
الرابعة»), 4866 («ضعيف»), 4867 («صدوق من العاشرة»), 4868 («ثقة عابد
من كبار العاشرة»), 4869 («صدوق له أوهام من الثامنة»), 4870 («ثقة من
كبار العاشرة»), 4871 («ثقة من السادسة»). The assembler re-fetched
Shamela 8609/336 directly (browser.open text fetch, crawled 10:20 UTC):
every entry 4860-4871 matches the norm file and the scout JSON
verbatim (4860 «لا بأس به عابد من السابعة», 4861 «مجهول من السادسة»,
4863 «صدوق في حديثه عن قتادة ضعف من السابعة», 4864 «مجهول الحال من
السابعة», 4866 «متروك من صغار العاشرة», 4867 «صدوق له أوهام من
التاسعة», 4868 «مقبول من السادسة», 4869 «مقبول من السادسة», 4870
«ثقة من الثالثة», 4871 «مقبول من السابعة»). The browser task's IW
table (not its Shamela prose) is corroborated independently: its TK
numbers match the scout JSON alerts entry by entry, and its 5252
quote fits the arithmetic gap + the Taqrib referral line on Shamela
p. 335 («عمارة ابن أبي فروة في عمار», also in the norm file). A direct
text fetch of IW 5252 itself hits reCAPTCHA, so the live-browser read
stands as the evidence for that one page.
(c) `full` fields: ZERO brackets, ZERO colons in this batch (tofu 0) -
no FORBIDDEN_OK exception needed; verify337 checks all 16 against the
norm dump. 4870's `full` carries the Arabic-Indic digit 4 (renders
fine, batch-257 precedent).
(d) hi=1 for all 16 (scout correct; chain[1] is the narrator in every
record; the assembler still replaces chain[hi] with the full name as
in batch 336, because 4863/4867/4868 chain[1] use abbreviated names).
(e) No Prophet in any chain head here; 4857's chain head is Aisha via
his unnamed aunt (scout's documented design, «السلسلة» alert kept);
4864's chain head is «أمه» (his mother, unnamed by al-Mizzi - alert
«شيخه أمه» kept).
(f) BREAK 284 (project precedents: break 280 = wahm page IW 5175,
break 283 = wahm page IW 5241; separator 5147 is NOT a break): IW
5252 is an unnumbered wahm note between TK 4195 (4858) and TK 4196
(4859): «ومن الأوهام: وهم عمارة بن أبي فروة. روى عن الزهري. روى عنه
يزيد بن أبي حبيب. روى له ابن ماجه. هكذا قال، والصواب عمار، وقد تقدم.»
- so it is break 284, and the IW offset rises from +1056 to +1057
after it. The Taqrib referral line on Shamela p. 335 («عمارة ابن أبي
فروة في عمار») is the same item, not a second break. Next break 285.
The scout's later candidates (IW 5266 عمر بن جاوان إحالة، 5271 وهم،
5280 وهم، 5284 إحالة، 5285 إحالة) lie beyond this batch's range
(ends IW 5265) and are left for batch 338+ to renumber at assembly
(336 PROGRESS note: scout-front breaks collide with assembly-front
breaks - the assembler renumbers).
(g) FAME-FIRST trims: chain members always kept; all relations in
this batch are thabit - no non-thabit relation is dropped by any
trim: 4856 الأسود بن يزيد النخعي + سليمان الأعمش; 4860 ثابت البناني
+ عبد الرحمن بن مهدي; 4866 أبو معاوية الضرير + الترمذي; 4867 إبراهيم
بن نافع المكي + داود بن رشيد; 4870 أبو أيوب الأنصاري + سعد بن سعيد
الأنصاري. Dropped names are all documented by name in the cut
alerts. Full untrimmed records are archived to
data/full_lists_archive/batch337_full.json BEFORE the fame-first 6+6
trims.
(h) 4874 (next batch's range) verified in its file for the suffix:
عمر بن حبيب بن محمد العدوي القاضي البصري <- 1243 batch77 (ضعيف، من
التاسعة، ت 207 هـ - matches the scout «مغطى ← 1243»).
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; the unnamed relatives «أمه» / «عمة له» are the scout's
documented names for unnamed shuyukh, kept as scouted)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4827-4858.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4859-4890.json'

NUM = {  # entry: (TK, IW, Shamela page) -- corrected live-heads map
    4852: (4189, 5245, 335), 4853: (4190, 5246, 335),
    4854: (4191, 5247, 335), 4855: (4192, 5248, 335),
    4856: (4193, 5249, 335), 4857: (4194, 5250, 335),
    4860: (4197, 5254, 336), 4861: (4198, 5255, 336),
    4863: (4200, 5257, 336), 4864: (4201, 5258, 336),
    4865: (4202, 5259, 336), 4866: (4203, 5260, 336),
    4867: (4204, 5261, 336), 4868: (4205, 5262, 336),
    4869: (4206, 5263, 336), 4870: (4207, 5264, 336),
}
OFF = {  # entry: (TK offset, IW offset)
    4852: (663, 1056), 4853: (663, 1056), 4854: (663, 1056),
    4855: (663, 1056), 4856: (663, 1056), 4857: (663, 1056),
    4860: (663, 1057), 4861: (663, 1057), 4863: (663, 1057),
    4864: (663, 1057), 4865: (663, 1057), 4866: (663, 1057),
    4867: (663, 1057), 4868: (663, 1057), 4869: (663, 1057),
    4870: (663, 1057),
}
ORDER = [4852, 4853, 4854, 4855, 4856, 4857, 4860, 4861, 4863, 4864,
         4865, 4866, 4867, 4868, 4869, 4870]
N0 = 5460

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # chain members always kept
 4856: {'shuyukh': ['الأسود بن يزيد النخعي', 'علقمة بن قيس',
                    'مسروق بن الأجدع', 'شريح بن الحارث القاضي',
                    'عبد الرحمن بن يزيد النخعي',
                    'أبو ميسرة عمرو بن شرحبيل'],
        'talamid': ['إبراهيم النخعي', 'سليمان الأعمش',
                    'منصور بن المعتمر', 'الحكم بن عتيبة',
                    'حبيب بن أبي ثابت', 'زبيد اليامي']},
 4860: {'talamid': ['عبد الرحمن بن مهدي', 'سليمان بن حرب',
                    'أبو داود سليمان بن داود الطيالسي',
                    'معتمر بن سليمان', 'حماد بن بشير الجهضمي',
                    'عمرو بن عاصم']},
 4866: {'shuyukh': ['أبو معاوية الضرير', 'حفص بن غياث',
                    'محمد بن فضيل بن غزوان', 'محمد بن عبيد الطنافسي',
                    'معتمر بن سليمان', 'إسماعيل بن مجالد بن سعيد'],
        'talamid': ['الترمذي', 'محمد بن جرير الطبري',
                    'عبد الله بن محمد بن أبي الدنيا',
                    'أبو الأزهر أحمد بن الأزهر النيسابوري',
                    'عبدان الأهوازي',
                    'محمد بن عبد الله الحضرمي مطين']},
 4867: {'shuyukh': ['إبراهيم بن نافع المكي', 'سفيان الثوري',
                    'شريك بن عبد الله', 'جعفر بن برقان',
                    'الحسن بن صالح بن حي', 'أبو عوانة'],
        'talamid': ['أحمد بن حنبل', 'يحيى بن معين', 'داود بن رشيد',
                    'أبو بكر عبد الله بن محمد بن أبي شيبة',
                    'علي بن حرب الطائي',
                    'محمد بن عبد الله بن عمار الموصلي']},
 4870: {'talamid': ['سعد بن سعيد الأنصاري', 'مالك بن أنس',
                    'محمد بن مسلم بن شهاب الزهري',
                    'يحيى بن سعيد الأنصاري', 'صالح بن كيسان',
                    'صفوان بن سليم']},
}

# alerts to add
ALERTS_ADD = {
 4860: [{'name': 'كسور إسلام ويب',
         'note': 'قبل هذا المدخل صفحة وهم بلا رقم ترجمة في إسلام ويب '
                 'وهي الكسر 284، 5252 ومن الأوهام وهم عمارة بن أبي '
                 'فروة والصواب عمار وقد تقدم، فصارت إسلام ويب تساوي '
                 'الترجمة زائد 1057 بعد أن كانت زائد 1056'}],
}

# numbering-note suffixes (adjacent covered/deferred in range)
NOTE_SUFFIX = {
 4852: '، والمدخل 4858 مغطى بالسجل 853، وبعدها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4859 مغطى بالسجل 854',
 4853: '، والمدخل 4858 مغطى بالسجل 853، وبعدها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4859 مغطى بالسجل 854',
 4854: '، والمدخل 4858 مغطى بالسجل 853، وبعدها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4859 مغطى بالسجل 854',
 4855: '، والمدخل 4858 مغطى بالسجل 853، وبعدها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4859 مغطى بالسجل 854',
 4856: '، والمدخل 4858 مغطى بالسجل 853، وبعدها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4859 مغطى بالسجل 854',
 4857: '، والمدخل 4858 مغطى بالسجل 853، وبعدها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4859 مغطى بالسجل 854',
 4860: '، والمدخل 4859 مغطى بالسجل 854، وقبلها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4862 مغطى بالسجل 1676',
 4861: '، والمدخل 4859 مغطى بالسجل 854، وقبلها صفحة الوهم 5252 وهي '
       'الكسر 284، والمدخل 4862 مغطى بالسجل 1676',
 4863: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4864: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4865: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4866: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4867: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4868: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4869: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
 4870: '، والمدخل 4862 مغطى بالسجل 1676، وبعدها المداخل 4871 و4872 '
       'و4873 و4875 مادة الدفعة 338 والمدخل 4874 مغطى بالسجل 1243',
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

scout = json.load(open(SCOUT1, encoding='utf-8')) + json.load(open(SCOUT2, encoding='utf-8'))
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
    # cleaned as in batch 336
    rec = {}
    for k in KEYS:
        if k == 'n':
            continue
        rec[k] = clean_deep(r[k], strip_colon=(k != 'full'))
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
    # ---- assembler corrections ----
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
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

with open(BASE + 'data/full_lists_archive/batch337_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch337.json', 'w', encoding='utf-8') as f:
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

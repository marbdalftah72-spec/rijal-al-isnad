# -*- coding: utf-8 -*-
"""Assemble batch 334 from scout drafts scout_4763-4794.json (entries
4786-4794) and scout_4795-4826.json (entries 4795-4812). 16 new narrators
(5412-5427) = Taqrib entries 4786, 4787, 4788, 4790, 4792, 4793, 4794,
4795, 4796, 4798, 4803, 4805, 4806, 4809, 4811, 4812 in entry order;
9 covered in range (4791<-1472 batch91, 4799<-1488 batch92, 4800<-1132
batch70, 4801<-1372 batch85, 4802<-1373 batch85, 4804<-1205 batch75,
4807<-1529 batch95, 4808<-1530 batch95, 4810<-1110 batch69 - all verified
directly by the coordinator in their batch files: name + rank + tabaqa +
death match); 4 deferred by name (#168: 4789, #169: 4797, #170: 4822,
#171: 4825 - all [tamyiz]); 0 confirmed breaks in range. Next break 281;
next name-deferral #172. Resume batch 335 from entry 4813 (12 new already
researched: 4813, 4814, 4815, 4816, 4817, 4818, 4819, 4820, 4821, 4823,
4824, 4826).
Six researchers (R5/R6 of batch 333 for 4786-4794; R1-R4 of batch 334 for
4795-4812) read the Taqrib texts on Shamela 8609/330-332 in full; the
scout `full` texts match the live Taqrib text verbatim except ONE
correction (4812, below). LIVE HEADS (browser task, IW 5151-5184 for
batch 333 + IW 5185-5217 for this batch, 33 pages, new Islamweb library):
all pages read live, TK 4123-4131 in IW 5176-5184 and TK 4132-4164 in IW
5185-5217, IW = TK + 1053 throughout; NO break 281 in this range; [tamyiz]
confirmed live at TK 4134 (IW 5187, 4797), TK 4160 (IW 5213, 4822),
TK 4163 (IW 5216, 4825) - so deferrals #169-#171 are live-confirmed, not
claimed; IW 5185 tail has no hadith (ends «وذكره ابن حبان في كتاب
الثقات، وقال: قدم واسط فحدثهم بها») - so 4795 hadith is «بلا نص»,
confirmed, and the scout «ذيل الصفحة» alert is dropped; TK 4156 in IW
5209 «علي، غير منسوب» is numbered - the offset break to entry - 662 at
4819 is confirmed, not claimed (affects batch 335, not this one).
TK = entry - 663, IW = TK + 1053 for all 16 entries in this batch.
BREAK 280 = IW 5175 (wahm page, no numbered tarjama) is SETTLED (audit
333): the R5 question «كسر أم ملحق وهم؟» is answered - a break on the
project definition, and the next break stays 281.
DECISIONS (assembler, live-verified where stated):
(a) 4812 `full`: the scout writes «واسمه عبيد الله» but THREE witnesses
omit it - the norm dump (tmp/taqrib_norm.txt line 9291: «علي ابن أبي هاشم
عبيد االله ابن طبراخ بكسر المهملة...»), the live Shamela 332 crawl (R4
section 8), and the independent printed witness (مدرسة الفقاهة، تقريب
ج 1 ص 406, matching the live crawl حرفا) - so «واسمه» is DROPPED; R4
section 5's corrected-full quote that keeps it is the researcher's own
slip (its own diff list names only the two deletions). The two deletions
(«الطاء» before «المهملة», «البغدادي» after «معجمة») stand; «البغدادي»
stays in the name and the city.
(b) 4790 `full` keeps the verbatim brackets «[ومائة]» (Taqrib text, live
Shamela 331) - tofu in the header, fix at render level (batches 257/261);
verify334.py carries the BRACKET_OK exception for (5415, full).
(c) 4786 wahm alert: the report's note quotes the wahm line with its
brackets «[كذا وقع عنده]» - brackets in an ALERT note would render as
tofu AND fail the visible-field scan, and the alert is our own text, not
Taqrib verbatim, so it is REPHRASED without brackets (meaning kept).
(d) FAME-FIRST trims: extractors A/B computed keeps from scout order
(per the extraction brief), which drops famous names for obscure ones;
the assembler re-orders by fame (PLAN.md: القطع 6+6 الأشهر أولا):
4787 shuyukh keeps هشام بن عروة instead of الحسن بن مسلم العبدي;
4787 talamid keeps عبد الله بن المبارك ووكيع بن الجراح وأبو نعيم الفضل
بن دكين ومسلم بن إبراهيم instead of زيد بن الحسن الأنماطي وأبي زيد سعيد
بن الربيع وسفيان بن حبيب وأبي قتيبة سلم بن قتيبة; 4788 shuyukh keeps
عبيد الله بن موسى ومعاوية بن هشام القصار instead of عاصم بن عامر البجلي
وعبد الرحمن بن أبي حماد المقرئ; 4788 talamid keeps عبد الله بن أبي داود
instead of إبراهيم بن محمد بن علي بن بقيرة; 4790 shuyukh keeps مسعر بن
كدام وحجاج بن أرطاة ويونس بن أبي إسحاق instead of إبراهيم بن إسماعيل بن
مجمع والجراح بن الضحاك والجعد بن أبي الجعد (سفيان الثوري chain, جرير
aqran/both sides, محمد بن إسحاق mukhtalaf stay protected); 4790 talamid
keeps محمد بن حميد الرازي ومحمد بن عيسى ابن الطباع ويحيى بن المغيرة
الرازي instead of أبي موسى إسحاق بن إبراهيم الهروي والحسين بن عيسى بن
ميسرة وسليمان بن صالح سلمويه. All other keeps are the researchers'
explicit lists.
(e) 4794 hi=0: 2-node chain [name, النسائي], narrator is chain[0] (same
shape as 4770 in batch 333; scout and R6 both wrote hi=1 - not followed).
(f) 4795: kunya «أبو الحسن» from the Taqrib page-head rule (scout left it
empty); hadith fixed to «بلا نص» wording (see heads task above).
(g) 4812: kunya «أبو الحسن» (scout empty); أبو حاتم wrote about him but
did not narrate from him, so he is NOT in the talamid (already absent
from the scout list - no exclusion needed; his statement stays in jarh).
(h) 4786: عمر بن الخطاب stays mursal in the shuyukh box; 4788: النسائي
stays mukhtalaf in the talamid box; 4790: ابن إسحاق stays mukhtalaf in
the shuyukh box; 4823/4824/4826 mursal/mukhtalaf notes belong to batch
335, not this one.
Full untrimmed records are archived to data/full_lists_archive/
batch334_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; no such prefix occurs in this batch's lists)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4763-4794.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4795-4826.json'

NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4786: (4123, 5176, 330), 4787: (4124, 5177, 330),
    4788: (4125, 5178, 331), 4790: (4127, 5180, 331),
    4792: (4129, 5182, 331), 4793: (4130, 5183, 331),
    4794: (4131, 5184, 331), 4795: (4132, 5185, 331),
    4796: (4133, 5186, 331), 4798: (4135, 5188, 331),
    4803: (4140, 5193, 331), 4805: (4142, 5195, 331),
    4806: (4143, 5196, 331), 4809: (4146, 5199, 332),
    4811: (4148, 5201, 332), 4812: (4149, 5202, 332),
}
OFF = {e: (663, 1053) for e in NUM}  # TK = entry - 663, IW = TK + 1053
ORDER = [4786, 4787, 4788, 4790, 4792, 4793, 4794, 4795, 4796, 4798,
         4803, 4805, 4806, 4809, 4811, 4812]
N0 = 5412

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
          # chain members are always kept
 4787: {'shuyukh': ['أيوب السختياني', 'حسين بن ذكوان المعلم',
                    'عبد العزيز بن صهيب', 'محمد بن واسع',
                    'هشام بن عروة', 'يحيى بن أبي كثير'],
        'talamid': ['عبد الله بن المبارك', 'وكيع بن الجراح',
                    'أبو نعيم الفضل بن دكين', 'إسماعيل ابن علية',
                    'يحيى بن سعيد القطان', 'مسلم بن إبراهيم']},
 4788: {'shuyukh': ['سويد بن عمرو الكلبي', 'زيد بن الحباب',
                    'إسماعيل بن أبي أويس', 'عبيد الله بن موسى',
                    'معاوية بن هشام القصار', 'الحسن بن عطية القرشي'],
        'talamid': ['النسائي', 'عبد الله بن أبي داود',
                    'إبراهيم بن السري', 'إبراهيم بن محمد بن الحارث',
                    'أحمد بن جعفر بن أصرم البجلي',
                    'أحمد بن هارون بن روح البرديجي']},
 4790: {'shuyukh': ['سفيان الثوري', 'جرير بن عبد الحميد',
                    'محمد بن إسحاق بن يسار', 'مسعر بن كدام',
                    'حجاج بن أرطاة', 'يونس بن أبي إسحاق'],
        'talamid': ['أحمد بن حنبل', 'جرير بن عبد الحميد',
                    'محمد بن حميد الرازي', 'زياد بن أيوب الطوسي',
                    'محمد بن عيسى ابن الطباع', 'يحيى بن المغيرة الرازي']},
 4792: {'talamid': ['ابن ماجه',
                    'إبراهيم بن محمد بن الحسن بن متويه الأصبهاني',
                    'أبو العباس أحمد بن سالم الشافعي',
                    'أحمد بن هارون بن روح البرديجي',
                    'أبو بكر عبد الله بن أبي داود',
                    'عبد الرحمن بن أبي حاتم الرازي']},
 4795: {'shuyukh': ['أحمد بن حنبل', 'أبو اليمان الحكم بن نافع',
                    'خلف بن تميم', 'الهيثم بن جميل',
                    'ذو النون المصري الزاهد', 'عبدة بن سليمان المروزي'],
        'talamid': ['النسائي',
                    'محمد بن عبد الله بن سليمان الحضرمي مطين',
                    'أبو بكر أحمد بن محمد بن صدقة البغدادي',
                    'سعيد بن عمرو البرذعي',
                    'أبو طالب عبد الله بن أحمد بن سوادة',
                    'محمد بن المنذر بن سعيد الهروي شكر']},
 4798: {'talamid': ['زيد بن الحباب', 'أبو داود الطيالسي',
                    'عبد الله بن المبارك', 'عبد الرحمن بن مهدي',
                    'يحيى بن سعيد القطان', 'بهز بن أسد']},
 4803: {'shuyukh': ['وكيع بن الجراح', 'سفيان بن عيينة',
                    'أبو نعيم الفضل بن دكين', 'عبد الله بن نمير',
                    'عبيد الله بن موسى',
                    'أبو غسان مالك بن إسماعيل النهدي'],
        'talamid': ['الترمذي', 'النسائي', 'ابن ماجه',
                    'عبد الله بن أبي داود',
                    'عبد الله بن محمد بن أبي الدنيا',
                    'عبد الرحمن بن أبي حاتم الرازي']},
 4805: {'shuyukh': ['سفيان بن عيينة', 'أبو معاوية محمد بن خازم الضرير',
                    'حفص بن غياث', 'عبد الله بن يزيد المقرئ',
                    'معن بن عيسى القزاز', 'بشر بن السري'],
        'talamid': ['النسائي', 'ابن ماجه', 'أبو زرعة الرازي',
                    'أبو حاتم الرازي', 'بقي بن مخلد الأندلسي',
                    'عبدان بن أحمد الأهوازي']},
 4811: {'shuyukh': ['هشيم بن بشير', 'عباد بن العوام',
                    'عبد الوهاب بن عطاء الخفاف', 'أبو بكر بن عياش',
                    'سلمة بن الفضل الرازي', 'علي بن غراب'],
        'talamid': ['ابن ماجه', 'أبو حاتم محمد بن إدريس الرازي',
                    'أحمد بن علي الأبار البغدادي',
                    'أحمد بن جعفر بن نصر الجمال الرازي',
                    'الحسن بن العباس', 'عبد الرحمن بن محمد بن سلم']},
 4812: {'shuyukh': ['هشيم بن بشير', 'سفيان بن عيينة', 'حماد بن زيد',
                    'إسماعيل ابن علية', 'إبراهيم بن سعد',
                    'شريك بن عبد الله النخعي'],
        'talamid': ['البخاري', 'يعقوب بن شيبة السدوسي',
                    'محمد بن غالب تمتام', 'إسحاق بن الحسن الحربي',
                    'أحمد بن الخليل القومسي', 'أحمد بن علي الخزاز']},
}

# `full` overrides (verbatim Taqrib, see decision (a) above)
FULL_OVERRIDES = {
 4812: 'علي ابن أبي هاشم عبيد الله ابن طبراخ بكسر المهملة وسكون الموحدة '
       'وآخره معجمة صدوق تكلم فيه للوقف في القرآن من العاشرة خ',
}

# field overrides vs the scout (see decisions (e), (f), (g))
FIELD_OVERRIDES = {
 4794: {'hi': 0},
 4795: {'kunya': 'أبو الحسن',
         'hadith': 'روى له النسائي ولم يرد في ترجمته عند المزي حديث بنصه'},
 4812: {'kunya': 'أبو الحسن'},
}

# alerts to add (extractor texts, verbatim except 4786 rephrased - decision (c))
ALERTS_ADD = {
 4786: [{'name': 'سطر الوهم الملاصق له',
         'note': 'يسبقه مباشرة في ص 330 سطر علي ابن قاسم كذا وقع عنده '
                 'صوابه عبد الأعلى، وهو سطر الوهم نفسه في صفحة إسلام '
                 'ويب 5175 فلا يخلط السطر بالمدخل 4786 ولا يحتسب مدخلا'}],
 4803: [{'name': 'اسمه عند المزي',
         'note': 'اسمه عند المزي: علي بن المنذر بن زيد الأودي ويقال '
                 'الأسدي، المعروف بالطريقي'}],
 4812: [{'name': 'أبوه شيخه',
         'note': 'أبو هاشم عبيد الله بن طبراخ أبوه، وهو في قائمة شيوخه '
                 'عند المزي'}],
}

# alerts to drop by name
ALERTS_DROP = {
 4795: ['ذيل الصفحة'],  # heads task settled it: IW 5185 tail has no hadith
}

# numbering-note suffixes (adjacent covered/deferred in range)
NOTE_SUFFIX = {
 4786: '، وقبلها صفحة إسلام ويب 5175 وهم بلا ترجمة فهي الكسر 280 '
       'والكسر التالي 281، والمدخل 4789 مؤجل بالاسم 168 تمييز، والمدخل '
       '4791 مغطى سابقا بترجمته 1472',
 4787: '، والمدخل 4789 مؤجل بالاسم 168 تمييز، والمدخل 4791 مغطى سابقا '
       'بترجمته 1472',
 4788: '، والمدخل 4791 مغطى سابقا بترجمته 1472',
 4790: '، والمدخل 4789 مؤجل بالاسم 168 تمييز، والمدخل 4791 مغطى سابقا '
       'بترجمته 1472',
 4792: '، والمدخل 4791 مغطى سابقا بترجمته 1472',
 4793: '، والمدخل 4791 مغطى سابقا بترجمته 1472',
 4794: '، والمدخل 4791 مغطى سابقا بترجمته 1472',
 4795: '، والمدخل 4797 مؤجل بالاسم 169 تمييز، والمدخل 4799 مغطى سابقا '
       'بترجمته 1488',
 4796: '، والمدخل 4797 مؤجل بالاسم 169 تمييز، والمدخل 4799 مغطى سابقا '
       'بترجمته 1488',
 4798: '، والمدخل 4799 مغطى سابقا بترجمته 1488',
 4803: '، والمداخل 4800 و4801 و4802 و4804 مغطاة سابقا بترجماتها 1132 '
       'و1372 و1373 و1205',
 4805: '، والمدخلان 4807 و4808 مغطيان سابقا بترجمتيهما 1529 و1530',
 4806: '، والمدخلان 4807 و4808 مغطيان سابقا بترجمتيهما 1529 و1530',
 4809: '، والمدخل 4810 مغطى سابقا بترجمته 1110',
 4811: '، والمدخل 4810 مغطى سابقا بترجمته 1110',
 4812: '، والمدخل 4810 مغطى سابقا بترجمته 1110، وبعدها المداخل 4813 '
       'و4814 مادة الدفعة 335',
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

scout = []
for path in (SCOUT1, SCOUT2):
    scout.extend(json.load(open(path, encoding='utf-8')))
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
    if e in FULL_OVERRIDES:
        rec['full'] = FULL_OVERRIDES[e]
    for k, v in FIELD_OVERRIDES.get(e, {}).items():
        rec[k] = v
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    if e == 4794:
        # 2-node chain [name, النسائي]: the narrator is chain[0], not
        # chain[1] - the scout's hi=1 would highlight النسائي and fail
        # the hi check; corrected here (same shape as 4770, batch 333)
        assert rec['chain'][0] == rec['name'], (e, rec['chain'])
        assert rec['hi'] == 0, (e, rec['hi'])
        add_alert(rec, 'تصحيح موضع الراوي في السلسلة',
                  'سلسلته عقدتان فقط هو والنسائي فموضعه فيها الأول لا '
                  'الثاني، والمسودة وضعت موضعه ثانيا فصحح عند التجميع')
    # ---- end corrections ----
    rec['jarh'] = clean(rec['jarh'])
    rec['hadith'] = clean(rec['hadith'])
    for a in rec['alerts']:
        a['note'] = clean(a['note'])
    # drop resolved alerts by name
    for drop_name in ALERTS_DROP.get(e, []):
        rec['alerts'] = [a for a in rec['alerts'] if a['name'] != drop_name]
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

with open(BASE + 'data/full_lists_archive/batch334_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch334.json', 'w', encoding='utf-8') as f:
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

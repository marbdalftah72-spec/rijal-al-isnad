# -*- coding: utf-8 -*-
"""Assemble batch 331 from scout drafts scout_4699-4730.json (entries
4704-4730) and scout_4731-4762.json (entries 4731-4736).
16 new narrators (5364-5379) = Taqrib entries 4704-4736 in entry order;
12 covered (4706<-1311, 4707<-1617, 4713<-1593, 4714<-1681, 4715<-627,
4717<-1289, 4729<-1499, 4730<-1644, 4731<-685, 4732<-709, 4733<-644,
4734<-743 - all verified directly by the researchers in their batch
files: name + rank + tabaqa + death match); 5 deferred by name
(#156: 4710, #157: 4711, #158: 4724, #159: 4725, #160: 4726 - all
[tamyiz]); 1 break in this batch's scan (279 = IW 5115 referral page
«علي بن أبي الخصيب، هو: علي بن محمد بن أبي الخصيب يأتي», between
TK 4064 and 4065, confirmed live by the heads task).
CRITICAL (live heads task, IW 5090-5123, 34 pages all read live):
IW 5120 is NOT break 280 - the live page is NUMBERED 4069 «علي بن
زياد اليمامي», a numbered tarjama at al-Mizzi with no Taqrib entry
(batch-326 precedent: not a break); its only effect is the offset
shift TK = entry - 664 from 4734 onward. Next break stays 280.
Every head + list + jarh was re-opened LIVE: six researchers (R1-R6)
read the Taqrib texts on Shamela 8609/325-327 in full and the printed
Tahdhib al-Kamal (vol 20, tkar20_djvu.txt); a live-browser heads task
read all Islamweb content/1001 heads IW 5090-5123 directly (no
reCAPTCHA in the live browser), confirming every IW number and break
279, and settling the disputed readings below - see the flags.
LIVE-HEADS CORRECTIONS (PROGRESS.md, binding, override the reports):
(a) IW 5104: «حريز» with ha, Abu Dawud's tail «قال: فوجدت يزيد أروى
منه», Hanbal's saying completed verbatim about Khalid's hadith, and
«في سبيل الله» is NOT in Khalid's hadith as on the page.
(b) IW 5107: Abu Dawud «أروى الناس عنه حماد بن سلمة» not «أوثق»,
and Abu Talib's first saying «ليس به بأس».
(c) IW 5109: «الفرغاني» with fa (Jabhan ibn Abi al-Hasan).
(d) IW 5112: «أبو قبيل المعافري المصري» is a SHAYKH not a talamid
(in «روى عن»), and the «روى عنه» list begins «أبو توبة الربيع بن
نافع الحلبي، وأحمد بن أبي الحواري، وإسماعيل بن عبد الله، وأبو زهير
عبد الرحمن بن مغراء، والربيع بن بدر، وعبد الله بن معاوية...» -
matched against R5's list.
(e) IW 5122: «في حديثه نظر» is IN THE MATN as al-Bukhari's saying,
and the shaykh is «أبو عبد الله الشقري» with qaf.
(f) IW 5097: the seal «ذكرناهما للتمييز بينهم» not «بينهما».
(g) IW 5093: head 4707 in full «علي بن الحسن بن موسى بن ميسرة
الهلالي، أبو الحسن بن أبي عيسى النيسابوري الدرابجردي».
R5 FULL-TEXT CORRECTIONS (entries 4723-4728, live Shamela 326,
printed p. 400): all six scout `full` texts are replaced by the live
Taqrib text verbatim - the scout mixed al-Mizzi's head (kunya/nisba)
into Taqrib and took rank/tabaqa from the matn. 4724 «صدوق عابد» not
«ثقة عابد»; 4725 «مجهول من السابعة»; 4726 «مجهول من التاسعة» (drop
«بصري», add «بفتح الجيم وسكون المهملة»); 4727 «لا بأس به من الثامنة»;
4728 «صدوق» with the full tail «يروي عن أبي هريرة... وقيل هما اثنان»
and drop «الدؤلي»; 4723 add «بمعجمة بعدها موحدة ساكنة ثم تحتانية»
and drop «أبو الحسن».
TK = entry - 664 through 4713, then - 665 from 4715 through 4733
(entry 4714 has no TK tarjama at all - an Ibn Hajar istidrak in a
hashiya, so it consumes no number), then - 664 from 4734 (IW 5120 /
TK 4069, a numbered tarjama with no Taqrib entry). IW = TK + 1050
through 5114, then + 1051 from 5116. Next break 280; next
name-deferral #161. Resume batch 332 from entry 4737.
Full untrimmed records are archived to data/full_lists_archive/
batch331_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه»/«ابن أخيه» prefix (batch-328
convention; each strip is documented in an alert)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4699-4730.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4731-4762.json'

# ---- live-heads confirmations (IW 5090-5123, heads task 06:32 EET)
# All 34 heads read live with no error; corrections (a)-(g) above are
# already applied in the per-entry blocks below. The two names the
# researchers flagged as OCR-garbled in the printed text (4716 talamid
# «النسائي» and «أحمد بن يحيى بن حيب التمار») are kept as the scout
# reads them (the readings match the context and the known narrators);
# they are documented in an alert, not dropped.
ABU_QUBAYL_SHAYKH = True  # IW 5112 live: Abu Qubayl is in «روى عن»
ABU_SALAM_MAMTUR = True   # al-Kashif verbatim: «أبي سلام ممطور»

NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4704: (4040, 5090, 325), 4705: (4041, 5091, 325),
    4708: (4044, 5094, 325), 4709: (4045, 5095, 325),
    4712: (4048, 5098, 325), 4716: (4051, 5101, 326),
    4718: (4053, 5103, 326), 4719: (4054, 5104, 326),
    4720: (4055, 5105, 326), 4721: (4056, 5106, 326),
    4722: (4057, 5107, 326), 4723: (4058, 5108, 326),
    4727: (4062, 5112, 326), 4728: (4063, 5113, 326),
    4735: (4071, 5122, 327), 4736: (4072, 5123, 327),
}
OFF = {  # entry: (TK offset, IW offset)
    4704: (664, 1050), 4705: (664, 1050),
    4708: (664, 1050), 4709: (664, 1050), 4712: (664, 1050),
    4716: (665, 1050), 4718: (665, 1050), 4719: (665, 1050),
    4720: (665, 1050), 4721: (665, 1050), 4722: (665, 1050),
    4723: (665, 1050), 4727: (665, 1050), 4728: (665, 1050),
    4735: (664, 1051), 4736: (664, 1051),
}
ORDER = [4704, 4705, 4708, 4709, 4712, 4716, 4718, 4719, 4720, 4721,
         4722, 4723, 4727, 4728, 4735, 4736]
N0 = 5364

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4705: {'shuyukh': ['وكيع بن الجراح', 'أبو بكر بن عياش',
                    'عبد الله بن إدريس', 'عيسى بن يونس',
                    'محمد بن بشر العبدي', 'أبو أسامة حماد بن أسامة'],
        'talamid': ['مسلم بن الحجاج', 'عبد الله بن أحمد بن حنبل',
                    'أبو زرعة عبيد الله بن عبد الكريم الرازي',
                    'بقي بن مخلد الأندلسي',
                    'الحسن بن سفيان الشيباني',
                    'أحمد بن سنان القطان الواسطي']},
 4716: {'shuyukh': ['وكيع بن الجراح', 'أبو عاصم الضحاك بن مخلد',
                    'خالد بن الحارث', 'معتمر بن سليمان',
                    'محمد بن عبيد الطنافسي',
                    'عبد الأعلى بن عبد الأعلى'],
        'talamid': ['أبو داود', 'النسائي',
                    'أبو بكر محمد بن إسحاق بن خزيمة',
                    'أبو حاتم محمد بن إدريس الرازي',
                    'عبد الله بن محمد بن أبي الدنيا',
                    'عبدان بن أحمد الأهوازي']},
 4719: {'shuyukh': ['شعبة بن الحجاج', 'سفيان الثوري',
                    'حفص بن غياث', 'عكرمة بن عمار اليمامي',
                    'ورقاء بن عمر اليشكري', 'يحيى بن يمان'],
        'talamid': ['أحمد بن حنبل', 'أبو خيثمة زهير بن حرب',
                    'أبو بكر عبد الله بن محمد بن أبي شيبة',
                    'محمد بن إسحاق الصاغاني',
                    'محمد بن رافع النيسابوري',
                    'يعقوب بن شيبة السدوسي']},
 4721: {'shuyukh': ['عبد الله بن المبارك', 'جرير بن حازم',
                    'الحكم بن ظبيان', 'سلام أبو المنذر القارئ',
                    'مبارك بن فضالة', 'أبو عوانة'],
        'talamid': ['البخاري', 'أحمد بن سيار المروزي',
                    'محمد بن عبد الوهاب الفراء',
                    'محمد بن عبد العزيز بن أبي رزمة',
                    'علي بن الحسن الذهلي الأفطس',
                    'محمد بن الليث القزاز المروزي']},
 4722: {'shuyukh': ['أنس بن مالك', 'إبراهيم النخعي',
                    'عطاء بن أبي رباح', 'نافع مولى ابن عمر',
                    'ميمون بن مهران', 'عمرو بن شعيب'],
        'talamid': ['حماد بن سلمة', 'شعبة بن الحجاج',
                    'حماد بن زيد', 'سعيد بن أبي عروبة',
                    'معمر بن راشد', 'هشام الدستوائي']},
 4723: {'shuyukh': ['سفيان بن عيينة', 'شريك بن عبد الله النخعي',
                    'وكيع بن الجراح', 'عبد الله بن المبارك',
                    'حفص بن غياث', 'عبد الله بن إدريس'],
        'talamid': ['مسلم بن الحجاج', 'البخاري في الأدب',
                    'عبد الله بن أحمد بن حنبل',
                    'جعفر بن محمد الفريابي',
                    'محمد بن عبد الله بن سليمان الحضرمي مطين',
                    'يعقوب بن سفيان الفارسي']},
 4735: {'talamid': ['إسحاق بن أبي إسرائيل',
                    'عبد الله بن عبد الوهاب الحجبي',
                    'عمرو بن الحصين',
                    'محمد بن أبي بكر المقدمي',
                    'موسى بن إسماعيل التبوذكي',
                    'النضر بن طاهر']},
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
    if e == 4704:
        rename(rec, 'talamid', 'الحسن بن علي بن الحسن البراد',
               'أبو علي الحسن بن علي بن الحسن بن أبي الحسن')
        rec['chain_title'] = ('سلسلة روايته عن الزبير بن المنذر بن أبي '
                              'أسيد الساعدي إلى صفوان بن سليم')
        add_alert(rec, 'اسم التلميذ',
                  'تلميذه في المتن ابنه أبو علي الحسن بن علي بن الحسن '
                  'بن أبي الحسن فأثبت في الصندوق باسمه الكامل مجردا من '
                  'ابنه')
    elif e == 4705:
        rec['death'] = 'مات سنة بضع وثلاثين'
        for a in rec['alerts']:
            if a['name'] == 'وفاته':
                a['note'] = ('المعتمد نص التقريب الحي مات سنة بضع '
                             'وثلاثين، وقول بحشل توفي في آخر سنة ست '
                             'وثلاثين ومائتين وقول غيره مات سنة سبع '
                             'وثلاثين ومائتين موثقان هنا ولا يغيران '
                             'المعتمد')
        add_alert(rec, 'كوفيته والحضرمي',
                  'التقريب واسطي الأصل كوفي والرأس الحي على إسلام ويب '
                  '5091 أبو الحسن ويقال أبو الحسين الواسطي ويقال الكوفي، '
                  'فأثبتت واسط موطنا مع ذكر الكوفي رواية، وحاشية المطبوع '
                  'تعقب أن الحضرمي وهم عند المزي فلا يغير الاسم، ودعوى '
                  'رواية الترمذي عنه وهم والترمذي إنما روى عن علي بن '
                  'الحسن الكوفي 4709')
    elif e == 4709:
        rec['chain_title'] = ('سلسلة روايته عن أبي يحيى إسماعيل بن '
                              'إبراهيم التيمي إلى الترمذي')
    elif e == 4712:
        for b in rec['shuyukh']:
            if b['name'] == 'سعيد بن سليمان الواسطي':
                b['death'] = 'ت 225 هـ'
        add_alert(rec, 'وفاة سعيد بن سليمان',
                  'وفاة سعيد بن سليمان الواسطي في المسودة ت 235 والصواب '
                  'ت 225 من متن الترجمة مات سنة خمس وعشرين ومائتين')
    elif e == 4716:
        rec['full'] = ('علي ابن الحسين ابن مطر الدرهمي البصري صدوق من '
                       'كبار الحادية عشرة مات سنة ثلاث وخمسين د س')
        rec['tabaqa'] = 'كبار الحادية عشرة'
        rename(rec, 'talamid', 'إبراهيم بن محمد الكندي الصيرفي',
               'أبو إسحاق إبراهيم بن محمد بن إبراهيم الكندي الصيرفي')
        rename(rec, 'talamid', 'أبو بكر أحمد بن محمد الكندي الصيرفي',
               'أبو بكر أحمد بن محمد بن إبراهيم الكندي الصيرفي')
        rename(rec, 'talamid', 'القاسم بن موسى الأشيب',
               'القاسم بن موسى بن الحسن الأشيب')
        rename(rec, 'talamid', 'محمد بن إسحاق بن خزيمة',
               'أبو بكر محمد بن إسحاق بن خزيمة')
        rename(rec, 'talamid', 'محمد بن عبد الله بن رستة',
               'محمد بن عبد الله بن رستة الأصبهاني')
        add_alert(rec, 'تصحيحات الأسماء والطبقة',
                  'الطبقة المعتمدة كبار الحادية عشرة من نص التقريب الحي '
                  'لا العاشرة كما في المسودة، وأسماء التلاميذ الخمسة '
                  'بالصيغ الحية من المطبوع، أبو إسحاق إبراهيم بن محمد '
                  'الكندي الصيرفي وأبو بكر أحمد بن محمد بن إبراهيم '
                  'الكندي الصيرفي والقاسم بن موسى بن الحسن الأشيب وأبو '
                  'بكر محمد بن إسحاق بن خزيمة ومحمد بن عبد الله بن رستة '
                  'الأصبهاني، واسما النسائي وأحمد بن يحيى بن حيب التمار '
                  'مشوشان في المسح الضوئي للمطبوع وقراءتا المسودة لهما '
                  'موافقتان للسياق والمعروف من الرواة')
    elif e == 4718:
        rec['full'] = ('علي ابن الحسين الرقي صدوق من الحادية عشرة مات '
                       'سنة خمسين د')
        rec['rank'] = 'صدوق'
        rec['death'] = 'ت 250 هـ'
    elif e == 4719:
        rec['full'] = ('علي ابن حفص المدائني نزيل بغداد صدوق من '
                       'التاسعة م د ت س')
        rec['rank'] = 'صدوق'
        rec['tabaqa'] = 'التاسعة'
        rec['jarh'] = ('قال أبو بكر المروذي عن أحمد بن حنبل: علي بن '
                       'حفص أحب إلي من شبابة ـ وقال أبو داود: قال لي '
                       'الحسن بن علي: قال لي أحمد بن حنبل: اكتب عن علي '
                       'بن حفص حديث حريز، قال: فوجدت يزيد أروى منه ـ '
                       'وقال محمد بن عبيد الله بن المنادي: حدثنا علي بن '
                       'حفص، وكان أحمد يحبه حبا شديدا ـ وقال إبراهيم بن '
                       'عبد الله بن الجنيد عن يحيى بن معين: شبابة وعلي '
                       'بن حفص: ثقتان ـ وقال عثمان بن سعيد، عن يحيى بن '
                       'معين: ليس به بأس، وكذلك قال النسائي ـ وقال علي '
                       'بن المديني، وأبو بكر بن أبي شيبة، وأبو داود: ثقة '
                       'ـ وقال حنبل بن إسحاق عن أحمد بن حنبل: قال علي '
                       'بن حفص في حديث: وأما خالد فإنكم تظلمون خالدا قد '
                       'احتبس أدراعه وأعتاده أخطأ فيه وصحف، إنما هو: '
                       'وأعبده')
        rec['hadith'] = ('في حديث: وأما خالد فإنكم تظلمون خالدا قد '
                         'احتبس أدراعه وأعتاده أخطأ فيه علي بن حفص وصحف '
                         'إنما هو: وأعبده، روى له مسلم وأبو داود '
                         'والترمذي والنسائي')
        add_alert(rec, 'استكمال الجرح من الحي',
                  'الجرح استكمل من متن الترجمة بثلاثة أقوال أسقطتها '
                  'المسودة، قول أبي داود عن الحسن بن علي عن أحمد اكتب '
                  'عن علي بن حفص حديث حريز وذيله قال فوجدت يزيد أروى '
                  'منه، وقول محمد بن عبيد الله بن المنادي حدثنا علي بن '
                  'حفص وكان أحمد يحبه حبا شديدا، وقول حنبل بن إسحاق عن '
                  'أحمد قال علي بن حفص في حديث وأما خالد فإنكم تظلمون '
                  'خالدا قد احتبس أدراعه وأعتاده أخطأ فيه وصحف إنما هو '
                  'وأعبده، وكلها مؤكدة على صفحة إسلام ويب 5104 الحية، '
                  'وحريز بالحاء لا خريز، وعبارة في سبيل الله ليست في '
                  'حديث خالد كما في الصفحة فحذفت من حقل الحديث')
    elif e == 4720:
        rec['full'] = ('علي ابن حفص المروزي نزيل عسقلان قال البخاري '
                       'لقيته بعسقلان سنة سبع عشرة وتعقبه أبو حاتم بأنه '
                       'علي ابن الحسن ابن نشيط بفتح النون وكسر المعجمة '
                       'وأنه لقيه بعسقلان في تلك السنة وإنه مقبول وهو من '
                       'صغار العاشرة خ')
        rec['rank'] = 'مقبول'
        rec['tabaqa'] = 'صغار العاشرة'
        add_alert(rec, 'سنة اللقاء',
                  'حاشية المطبوع تعقب على سنة اللقاء كان فيه سنة تسع '
                  'عشرة وإنما هو سنة سبع عشرة، فالمعتمد 217 لا 219')
    elif e == 4721:
        rec['full'] = ('علي ابن الحكم ابن ظبيان بفتح المعجمة وسكون '
                       'الموحدة بعدها تحتانية الأنصاري المروزي المؤدب '
                       'ثقة يغرب من صغار التاسعة مات سنة ست وعشرين وقيل '
                       'عشرين خ س')
        rec['rank'] = 'ثقة يغرب'
        rec['jarh'] = 'ذكره ابن حبان في كتاب الثقات'
        rename(rec, 'shuyukh', 'أبوه الحكم بن ظبيان', 'الحكم بن ظبيان')
        rename(rec, 'talamid', 'أبو علي محمد بن يحيى اليشكري المروزي',
               'أبو علي محمد بن يحيى بن عبد العزيز اليشكري المروزي')
        add_alert(rec, 'تجريد أبوه وتصحيح الجرح',
                  'شيخه في المتن وأبيه الحكم بن ظبيان فأثبت في الصندوق '
                  'باسمه المجرد الحكم بن ظبيان، ووصف المسودة الجرح غير '
                  'مذكور خطأ فالجرح مصوغ بذكر ابن حبان في كتاب الثقات '
                  'وحده، وتلميذه أبو علي محمد بن يحيى بن عبد العزيز '
                  'اليشكري المروزي باسمه الكامل من المتن')
    elif e == 4722:
        rec['full'] = ('علي ابن الحكم البناني بضم الموحدة وبنونين '
                       'الأولى خفيفة أبو الحكم البصري ثقة ضعفه الأزدي '
                       'بلا حجة من الخامسة مات سنة إحدى وثلاثين ومائة '
                       'خ ٤')
        rec['rank'] = 'ثقة ضعفه الأزدي بلا حجة'
        rec['jarh'] = ('قال أبو طالب عن أحمد بن حنبل: ليس به بأس ـ '
                       'وقال أبو حاتم: لا بأس به، صالح الحديث ـ وقال أبو '
                       'داود والنسائي: ثقة ـ وقال أبو داود في موضع آخر: '
                       'أروى الناس عنه حماد بن سلمة ـ وذكره ابن حبان في '
                       'كتاب الثقات ـ وقال محمد بن سعد: علي بن الحكم '
                       'البناني من أنفسهم، وكان ثقة، وله أحاديث، توفي '
                       'سنة إحدى وثلاثين ومئة')
        add_alert(rec, 'قول أبي داود المستكمل',
                  'قول أبي داود في موضع آخر أروى الناس عنه حماد بن سلمة '
                  'أسقطته المسودة كلها، وأكده التجميع على صفحة إسلام '
                  'ويب 5107 الحية بلفظ أروى لا أوثق، وقول أبي طالب الأول '
                  'ليس به بأس مؤكد حرفيا')
    elif e == 4723:
        rec['full'] = ('علي ابن حكيم ابن ذبيان بمعجمة بعدها موحدة '
                       'ساكنة ثم تحتانية الأودي الكوفي ثقة من العاشرة '
                       'مات سنة إحدى وثلاثين ومائتين بخ م س')
        rec['chain_title'] = ('سلسلة روايته عن شريك بن عبد الله '
                              'النخعي إلى مسلم بن الحجاج')
        rename(rec, 'talamid', 'أبو حازم إبراهيم بن محمد الحضرمي',
               'أبو حازم إبراهيم بن محمد بن عبد الله الحضرمي')
        rename(rec, 'talamid', 'ابن أخيه أحمد بن عثمان بن حكيم الأودي',
               'أحمد بن عثمان بن حكيم الأودي')
        rename(rec, 'talamid', 'أبو بكر أحمد بن محمد الأبلي العطار',
               'أبو بكر أحمد بن محمد بن إبراهيم الأبلي العطار')
        rename(rec, 'talamid', 'عبد الله بن غنام النخعي',
               'عبد الله بن غنام بن حفص بن غياث النخعي')
        rename(rec, 'talamid', 'علي بن عبد الرحمن المخزومي علان',
               'علي بن عبد الرحمن بن محمد بن المغيرة المخزومي',
               death='غير مذكورة')
        rename(rec, 'talamid', 'الفضل بن محمد البيهقي الشعراني',
               'الفضل بن محمد بن المسيب البيهقي الشعراني')
        rename(rec, 'talamid', 'أبو الحسن محمد بن أحمد البغدادي',
               'أبو الحسن محمد بن أحمد بن إبراهيم البغدادي ابن بنت '
               'محمد بن حاتم بن ميمون')
        rename(rec, 'talamid', 'محمد بن عبد الله المسروقي',
               'محمد بن عبد الله بن عبد الرحمن المسروقي')
        rename(rec, 'talamid', 'أبو عمر محمد بن عثمان الضرير',
               'أبو عمر محمد بن عثمان بن سعيد الضرير')
        rename(rec, 'talamid', 'موسى بن إسحاق الأنصاري',
               'موسى بن إسحاق بن موسى الأنصاري')
        add_alert(rec, 'أسماء التلاميذ الموسعة وتجريد ابن أخيه',
                  'أسماء التلاميذ بالصيغ الحية على صفحة إسلام ويب 5108، '
                  'أبو حازم إبراهيم بن محمد بن عبد الله الحضرمي وأبو '
                  'بكر أحمد بن محمد بن إبراهيم الأبلي العطار وعبد الله '
                  'بن غنام بن حفص بن غياث النخعي وهو عبيد بن غنام وعلي '
                  'بن عبد الرحمن بن محمد بن المغيرة المخزومي بلا علان '
                  'والفضل بن محمد بن المسيب البيهقي الشعراني وأبو الحسن '
                  'محمد بن أحمد بن إبراهيم البغدادي ابن بنت محمد بن '
                  'حاتم بن ميمون ومحمد بن عبد الله بن عبد الرحمن '
                  'المسروقي وأبو عمر محمد بن عثمان بن سعيد الضرير وموسى '
                  'بن إسحاق بن موسى الأنصاري، وتلميذه ابن أخيه أحمد بن '
                  'عثمان بن حكيم الأودي أثبت باسمه المجرد أحمد بن عثمان '
                  'بن حكيم الأودي')
        add_alert(rec, 'إضافتا المتن ليستا جرحا',
                  'يلي الجرح في المتن الحي بعد فاصل الصفحة زاد الحضرمي '
                  'وكان لا يخضب وزاد غيرهما في رمضان، فالأولى وصف جسدي '
                  'لا قول نقد والثانية تقييد للوفاة مات في رمضان 231 لا '
                  'جرح، فأثبتا هنا لا في حقل الجرح، وبقيت الوفاة ت 231 هـ')
    elif e == 4727:
        rec['full'] = ('علي ابن حوشب بالمهملة ثم المعجمة وزن جعفر أبو '
                       'سليمان الدمشقي لا بأس به من الثامنة د')
        rec['rank'] = 'لا بأس به'
        rec['tabaqa'] = 'الثامنة'
        rename(rec, 'shuyukh', 'أبوه حوشب', 'حوشب')
        rename(rec, 'shuyukh', 'أبو سلام الأسود', 'أبو سلام ممطور')
        if not ABU_QUBAYL_SHAYKH:
            rec['shuyukh'] = [b for b in rec['shuyukh']
                              if b['name'] != 'أبو قبيل المعافري المصري']
            add_alert(rec, 'أبو قبيل',
                      'أبو قبيل المعافري المصري عند المسودة فقط ولم يظهر '
                      'في نص المطبوع المقروء ولا في الكاشف ولم يؤكد على '
                      'صفحة إسلام ويب 5112 الحية فأسقط من قائمة الشيوخ')
        add_alert(rec, 'تجريد أبوه وتصحيحا الاسمين',
                  'شيخه في المتن أبوه حوشب فأثبت في الصندوق باسمه المجرد '
                  'حوشب وهو حوشب بن عقيل أبو دحية البصري التقريب 1592، '
                  'وشيخه أبو سلام ممطور لا الأسود بدليل كاشف الذهبي حرفا '
                  'عن أبيه وأبي سلام ممطور وجمع، وشيخه أبو قبيل المعافري '
                  'المصري مؤكد شيخا لا تلميذا على صفحة إسلام ويب 5112 '
                  'الحية فهو في قائمة روى عن وغائب من قائمة روى عنه' if
                  ABU_QUBAYL_SHAYKH else
                  'شيخه في المتن أبوه حوشب فأثبت في الصندوق باسمه المجرد '
                  'حوشب وهو حوشب بن عقيل أبو دحية البصري التقريب 1592، '
                  'وشيخه أبو سلام ممطور لا الأسود بدليل كاشف الذهبي حرفا '
                  'عن أبيه وأبي سلام ممطور وجمع')
    elif e == 4728:
        rec['full'] = ('علي ابن خالد المدني صدوق من الثالثة يروي عن '
                       'أبي هريرة وأبي أمامة وعنه الضحاك ابن عثمان '
                       'وسعيد ابن أبي هلال وقيل هما اثنان س')
        rec['rank'] = 'صدوق'
        rec['chain_title'] = ('سلسلة حديث الأذان عن النضر بن سفيان '
                              'الدؤلي عن أبي هريرة')
        for b in rec['talamid']:
            if b['name'] == 'بكير بن عبد الله الأشج':
                b['death'] = 'ت 120 هـ'
            if b['name'] == 'سعيد بن أبي هلال':
                b['death'] = 'ت بعد 130 هـ'
        add_alert(rec, 'وقيل هما اثنان ووفتا التلميذين',
                  'التقريب الحي يختم المدخل وقيل هما اثنان أي قيل إن علي '
                  'بن خالد الراوي عن أبي هريرة وأبي أمامة غير علي بن خالد '
                  'الراوي عن النضر، والمزي أفردهما ترجمة واحدة 4063 فلا '
                  'تقسيم يبنى عليه، ووفاة بكير بن عبد الله الأشج ت 120 '
                  'لا 117 بدليل التقريب نفسه مات سنة عشرين وقيل بعدها، '
                  'ووفاة سعيد بن أبي هلال ت بعد 130 لا ت 130 بدليل '
                  'التقريب نفسه مات بعد الثلاثين وقيل قبلها وقيل قبل '
                  'الخمسين بسنة')
    elif e == 4735:
        add_alert(rec, 'قول البخاري في المتن',
                  'قول البخاري في حديثه نظر في متن الترجمة قولا للبخاري '
                  'مؤكد حيا على صفحة إسلام ويب 5122، والشيخ أبو عبد الله '
                  'الشقري بالقاف لا الننوى كما في المسح الضوئي للمطبوع، '
                  'وأقوال ابن شاهين وابن الجارود في جملة الضعفاء من '
                  'إكمال تهذيب الكمال لا من متن المزي وقول الذهبي متروك '
                  'من الكاشف فلا يدخلان الجرح على سابقة الدفعة 328')
    elif e == 4736:
        rec['chain'][2] = 'إسرائيل بن يونس بن أبي إسحاق السبيعي'
        rec['chain_title'] = ('سلسلة روايته عن علي بن زيد بن جدعان إلى '
                              'إسرائيل بن يونس بن أبي إسحاق السبيعي')
        add_alert(rec, 'أقوال الحاشية المستبعدة',
                  'أقوال الحاشية فقط مستبعدة من الجرح على سابقة الدفعة '
                  '328، ابن طهمان عن يحيى بن معين ليس بشيء والعقيلي لا '
                  'يتابع على حديثه وابن عدي يعرف بهذا الحديث ولا أعلم '
                  'له غيره، فالجرح قولان من المتن وحدهما البخاري لا '
                  'يتابع في حديثه وذكر ابن حبان في كتاب الثقات')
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
    if e == 4704:
        note += '، والمدخلان 4706 و4707 مغطيان سابقا بترجمتيهما 4042 و4043'
    if e == 4705:
        note += '، والمدخلان 4706 و4707 مغطيان سابقا بترجمتيهما 4042 و4043'
    if e == 4708:
        note += ('، والمدخل 4707 مغطى سابقا بترجمته 4043، والمدخلان 4710 '
                 'و4711 مؤجلان بالاسم 156 و157 تمييز')
    if e == 4709:
        note += ('، والمدخل 4707 مغطى سابقا بترجمته 4043، والمدخلان 4710 '
                 'و4711 مؤجلان بالاسم 156 و157 تمييز')
    if e == 4712:
        note += ('، والمدخلان 4710 و4711 مؤجلان بالاسم 156 و157 تمييز، '
                 'والمدخل 4713 مغطى سابقا بترجمته 4049')
    if e == 4716:
        note += ('، والمدخل 4714 مغطى سابقا بلا ترجمة في تهذيب الكمال، '
                 'والمدخلان 4715 و4717 مغطيان سابقا بترجمتيهما 4050 و4052')
    if e == 4718:
        note += '، والمدخل 4717 مغطى سابقا بترجمته 4052'
    if e == 4723:
        note += '، والمداخل 4724 و4725 و4726 مؤجلة بالاسم 158 و159 و160 تمييز'
    if e == 4727:
        note += '، والمداخل 4724 و4725 و4726 مؤجلة بالاسم 158 و159 و160 تمييز'
    if e == 4728:
        note += ('، والمداخل 4724 و4725 و4726 مؤجلة بالاسم 158 و159 و160 '
                 'تمييز، وبعدها صفحة الإحالة 5115 وهي الكسر 279')
    if e == 4735:
        note += ('، وقبلها صفحة الإحالة 5115 وهي الكسر 279، والمداخل '
                 '4729 و4730 و4731 و4732 و4733 و4734 مغطاة سابقا '
                 'بترجماتها 4064 و4065 و4066 و4067 و4068 و4070، وصفحة '
                 '5120 ترجمة مرقمة عند المزي بلا مدخل في التقريب فليست '
                 'كسرا والكسر التالي يبقى 280')
    if e == 4736:
        note += ('، والمدخل 4734 مغطى سابقا بترجمته 4070، وصفحة 5120 '
                 'ترجمة مرقمة عند المزي بلا مدخل في التقريب فليست كسرا '
                 'والكسر التالي يبقى 280')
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

with open(BASE + 'data/full_lists_archive/batch331_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch331.json', 'w', encoding='utf-8') as f:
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

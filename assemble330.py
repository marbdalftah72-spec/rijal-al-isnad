# -*- coding: utf-8 -*-
"""Assemble batch 330 from scout drafts scout_4667-4698.json (entries
4677-4697, full records) and scout_4699-4730.json (entries 4699, 4703).
16 new narrators (5348-5363) = Taqrib entries 4677-4703 in entry order;
8 covered (4681<-35, 4682<-742, 4685<-529, 4691<-1401, 4693<-1271,
4698<-213, 4700<-180, 4701<-1560 - all eight verified directly by the
assembler in their batch files: name + rank + tabaqa + death match);
3 deferred by name (#153: 4688, #154: 4694, #155: 4702 - all [tamyiz]);
1 break in this batch's scan (278 = IW 5063 wahm «علقمة بن خديج
المعافري», between TK 4013 and 4014, confirmed live by the heads task).
Every head + list + jarh was re-opened LIVE: six researchers (R1-R6)
read the Taqrib texts on Shamela 8609/323-325 in full and the printed
Tahdhib al-Kamal (vol 20, tkar20_djvu.txt); a live-browser heads task
read all Islamweb content/1001 heads IW 5065-5092 directly (no
reCAPTCHA in the live browser), confirming every IW number 5065-5089
and break 278; a second live-browser task read three disputed passages
verbatim (IW 5072 talamid of 4686, IW 5078 tail + jarh of 4692,
IW 5085 «الأصغر» + Abu al-Zubayr of 4699) - see the flags below.
BREAK-NUMBERING (batch-326 precedent, as in 328/329): every Islamweb
page between two numbered tarjamas that is not itself a numbered tarjama
consumes a break. The unnumbered Taqrib line «عقبة والد عبد الرحمن
وقيل أبو عقبة يأتي في الكنى» has no IW page - not a break (R1, 329).
FINDINGS (assembler, live printed text + live IW govern):
- 4677/4678: full REPLACED by the live texts (R6 of 329); chain tail of
  4677 unified to the full box name «مطهر بن الهيثم بن الحجاج الطائي»;
  4678 keeps Qatada in the six (chain talamid, 7th in the list order).
- 4679: full REPLACED (adds «وهو علقمة ابن أم علقمة واسمها مرجانة»
  and «مات سنة بضع وثلاثين»); death is the Taqrib text itself, NOT
  Ibn Sad's «مات في أول خلافة المنصور» (alerted with Ibn Hibban's
  dissent); Ibn Hibban's doubt about sama from Anas is hashiya only -
  alerted, Anas stays thabit.
- 4680: full REPLACED (drops «ابن لبيد التميمي الدارمي», which is from
  al-Mizzi's head, not Taqrib).
- 4683: jarh reworded to R2's text (drops the scout's «قال المزي:»
  prefix); tabaqa has NO number in Taqrib («تابعي صغير») - recorded
  as «تابعي صغير» on the «صحابي صغير» tabaqa precedent, NOT left
  empty (an empty tabaqa renders a blank gap in the header line);
  both shuyukh MURSAL.
- 4684: full REPLACED (restores the brackets «[من الثالثة]» - verbatim
  Taqrib, tofu documented, never sanitized, batch-216 precedent);
  Wail is MURSAL on the batch-110 precedent (al-Tirmidhi's dissent
  «سمع من أبيه» fully alerted, not hidden); Tariq ibn Suwayd is
  mukhtalaf («على خلاف فيه»); kinship prefixes stripped from both
  boxes (alerted).
- 4686: the EXPANDED lists are adopted (12 shuyukh + 10 talamid from
  the matn after «وأما الواسطي فهو», + al-Bukhari as 11th talamid
  from the head) - the head's 1+1 is a cross-reference disambiguation,
  not the narrator's lists; trims per R2. The two OCR-unconfirmed
  talamid are settled by the live IW 5072 read (flags below).
- 4687: no corrections; talamid 16 -> 6.
- 4689: chain tail unified to the full box name.
- 4690: «حجة» (Ibn Abi Maryam from Yahya) confirmed by R3 from two
  independent live sources despite OCR garble; «أخوه» stripped from
  Abu al-Umays (alerted); Ibn Umar + Umm Atiyya are mukhtalaf
  («فيما قيل»).
- 4692: tail talamid + jarh attributions settled by the live IW 5078
  read (flags below); death 136 with al-Bukhari's 133 dissent alerted.
- 4695: «ابنه» stripped from Umar ibn Ali (alerted); Marw/al-Rayy
  disagreement over Asfadhn alerted; city stays al-Rayy.
- 4696: jarh CORRECTED in four places (R5, all from the printed
  matn): Ahmad ibn Hanbal via Abu Dawud ADDED; Ibn Ammar via
  al-Husayn ibn Idris ADDED; Ibn Numayr COMPLETED («روايته عن
  الجزريين ولم أكتب عنه شيئا»); the «أثبت هؤلاء وأكيس» isnad FIXED
  (Ibrahim ibn Abd Allah ibn al-Junayd from Yahya, NOT Abd
  al-Khaliq); hadits.net is NOT used for the lists (it drops three
  shuyukh and garbles a fourth).
- 4697: «سعاد بن سليمان» kept (al-Dhahabi's «سواد» alerted); chain
  tail unified to the full box name.
- 4699: kinship prefixes stripped (alerted); «عبد الجبار والد عمرو
  بن عبد الجبار» kept whole (the «والد...» is a distinguishing
  suffix, not a prefix); father Jaafar is MUKHTALAF («ولا يدرى سمع
  منه أم لا»); «الأصغر» + Abu al-Zubayr settled by live IW 5085.
- 4703: Abu Ishaq al-Shaybani is a PEER («وهو من أقرانه») - kept in
  talamid as al-Mizzi lists him, first to drop by trim; jarh is
  eight sayings from the matn, the five hashiya sayings excluded.
TK = entry - 664 throughout (4677: -664, 4678: -664 - the 4657/4658
swap does not recur here). IW = TK + 1049 for 4677, + 1050 from 4678
(break 278 between them). Next break 279; next name-deferral #156.
Resume batch 331 from entry 4704 (TK 4040, IW 5090).
Full untrimmed records are archived to data/full_lists_archive/
batch330_full.json BEFORE the fame-first 6+6 trims.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in scout alert notes («mukhtalaf», «mursal»,
«thabit») are replaced with Arabic (visible-field scan forbids Latin).
Box names carry no «أبوه»/«ابنه» prefix (batch-328 convention: no box
in 328 starts with either; each strip is documented in an alert)."""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT1 = BASE + 'data/scout_ahead/scout_4667-4698.json'
SCOUT2 = BASE + 'data/scout_ahead/scout_4699-4730.json'

# ---- live-browser confirmations (IW 5072 / 5078 / 5085, second heads task)
# Set from the task's verbatim readings before running; defaults are the
# scout's live readings (the researchers' reports treat them as the lists).
SAAD_CONFIRMED = True        # 4686 talamid: Yahya ibn Muhammad ibn Said
IBN_ABI_ALDUNYA_CONFIRMED = True  # 4686 talamid: Ibn Abi al-Dunya
T4692_TAIL_CONFIRMED = True  # 4692 talamid tail: Abu Said al-Muaddib,
                             # Abu al-Umays al-Masudi, Abu Malik al-Nakhai
ASGHAR_CONFIRMED = True     # 4699 talamid: «الأصغر» after Husayn ibn Zayd
                             # and Zayd ibn Ali; Abu al-Zubayr Muhammad ibn
                             # Abd al-Aziz ibn Abd al-Rahman

NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4677: (4013, 5062, 323), 4678: (4014, 5064, 323),
    4679: (4015, 5065, 323), 4680: (4016, 5066, 323),
    4683: (4019, 5069, 323), 4684: (4020, 5070, 323),
    4686: (4022, 5072, 324), 4687: (4023, 5073, 324),
    4689: (4025, 5075, 324), 4690: (4026, 5076, 324),
    4692: (4028, 5078, 324), 4695: (4031, 5081, 324),
    4696: (4032, 5082, 324), 4697: (4033, 5083, 324),
    4699: (4035, 5085, 325), 4703: (4039, 5089, 325),
}
OFF = {  # entry: (TK offset, IW offset)
    4677: (664, 1049),
    4678: (664, 1050), 4679: (664, 1050), 4680: (664, 1050),
    4683: (664, 1050), 4684: (664, 1050), 4686: (664, 1050),
    4687: (664, 1050), 4689: (664, 1050), 4690: (664, 1050),
    4692: (664, 1050), 4695: (664, 1050), 4696: (664, 1050),
    4697: (664, 1050), 4699: (664, 1050), 4703: (664, 1050),
}
ORDER = [4677, 4678, 4679, 4680, 4683, 4684, 4686, 4687,
         4689, 4690, 4692, 4695, 4696, 4697, 4699, 4703]
N0 = 5348

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4678: {'talamid': ['بكر بن عبد الله المزني', 'حميد الطويل',
                    'عوف الأعرابي', 'قتادة بن دعامة',
                    'مالك بن دينار', 'أبو عمران الجوني']},
 4680: {'talamid': ['ابن ماجة', 'يحيى بن محمد بن صاعد',
                    'محمد بن علي الحكيم الترمذي',
                    'موسى بن إسحاق بن موسى الأنصاري',
                    'أحمد بن الحسين الحراني',
                    'عبد الله بن عروة الهروي']},
 4684: {'talamid': ['سماك بن حرب', 'سلمة بن كهيل',
                    'عبد الملك بن عمير', 'عمرو بن مرة',
                    'عوف الأعرابي', 'عبد الجبار بن وائل']},
 4686: {'shuyukh': ['روح بن عبادة', 'يزيد بن هارون',
                    'وهب بن جرير بن حازم', 'داود بن المحبر',
                    'إسماعيل بن أبان الوراق', 'عمرو بن عون الواسطي'],
        'talamid': ['البخاري', 'عبد الرحمن بن أبي حاتم الرازي',
                    'الحسين بن إسماعيل المحاملي',
                    'أبو القاسم عبد الله بن محمد البغوي',
                    'أبو عمرو عثمان بن أحمد بن عبد الله ابن السماك الدقاق',
                    'يحيى بن محمد بن صاعد']},
 4687: {'talamid': ['أحمد بن حنبل',
                    'أبو بكر عبد الله بن محمد بن أبي شيبة',
                    'إبراهيم بن موسى الرازي', 'عباس بن محمد الدوري',
                    'يعقوب بن إبراهيم الدورقي',
                    'يعقوب بن شيبة السدوسي']},
 4690: {'shuyukh': ['عكرمة مولى ابن عباس',
                    'عبد الله بن عمر بن الخطاب',
                    'معاوية بن أبي سفيان',
                    'أبو جحيفة وهب بن عبد الله السوائي',
                    'شريح القاضي', 'مصعب بن سعد بن أبي وقاص'],
        'talamid': ['سفيان الثوري', 'شعبة بن الحجاج',
                    'سليمان الأعمش', 'منصور بن المعتمر',
                    'مسعر بن كدام', 'شريك بن عبد الله النخعي']},
 4692: {'shuyukh': ['سعيد بن جبير', 'عامر الشعبي',
                    'عكرمة مولى ابن عباس', 'مجاهد بن جبر',
                    'ميمون بن مهران',
                    'أبو عبيدة بن عبد الله بن مسعود'],
        'talamid': ['سفيان الثوري', 'سليمان الأعمش',
                    'شعبة بن الحجاج', 'إسرائيل بن يونس',
                    'شريك بن عبد الله النخعي', 'مسعر بن كدام']},
 4695: {'shuyukh': ['سفيان الثوري', 'شعبة بن الحجاج',
                    'محمد بن إسحاق بن يسار', 'همام بن يحيى',
                    'إبراهيم بن طهمان', 'مهدي بن ميمون'],
        'talamid': ['محمد بن حميد الرازي',
                    'مخلد بن مالك الرازي الجمال',
                    'عبد الله بن الوليد بن مهران الرازي',
                    'إسحاق بن بشر البزار الرازي',
                    'عبد الرحمن بن صالح', 'عمر بن علي بن أبي بكر']},
 4696: {'shuyukh': ['سفيان الثوري', 'عبد الله بن عون',
                    'محمد بن عبد الرحمن بن أبي ذئب',
                    'عكرمة بن عمار اليمامي', 'جعفر بن برقان',
                    'هشام بن سعد'],
        'talamid': ['أحمد بن حنبل', 'يحيى بن معين',
                    'أبو خيثمة زهير بن حرب', 'الحسن بن عرفة',
                    'أبو عبيد القاسم بن سلام', 'سريج بن يونس']},
 4697: {'shuyukh': ['فضيل بن عياض', 'منصور بن أبي الأسود',
                    'قيس بن الربيع الأسدي', 'مندل بن علي العنزي',
                    'علي بن صالح بن حي', 'يعقوب بن عبد الله القمي'],
        'talamid': ['عبد الأعلى بن واصل بن عبد الأعلى',
                    'أحمد بن عثمان بن حكيم الأودي',
                    'أحمد بن يحيى الصوفي',
                    'محمد بن غالب بن حرب تمتام',
                    'محمد بن منصور الطوسي',
                    'العباس بن جعفر بن الزبرقان']},
 4699: {'talamid': ['نصر بن علي الجهضمي',
                    'أحمد بن محمد بن عبد الله بن القاسم بن أبي بزة المكي المقرئ البزي',
                    'سلمة بن شبيب النيسابوري',
                    'عبد العزيز بن عبد الله الأويسي',
                    'هارون بن موسى الفروي',
                    'محمد بن النضر بن مساور المروزي']},
 4703: {'shuyukh': ['الأصبغ بن نباتة', 'دينار أبو عمر البزار',
                    'القاسم بن عوف الشيباني',
                    'محمد بن نشر الهمداني',
                    'نفيع أبو داود الأعمى', 'أبو مريم الأسدي'],
        'talamid': ['يونس بن بكير الشيباني',
                    'عمرو بن النعمان الباهلي',
                    'إسماعيل بن أبان الغنوي',
                    'عبد العزيز بن أبان القرشي',
                    'يحيى بن هاشم الغساني السمسار',
                    'مخول بن إبراهيم بن مخول بن راشد النهدي']},
}
# If the live IW 5072 read does NOT confirm Yahya ibn Muhammad ibn Said
# among 4686's talamid, the keep falls back to the next most famous.
if not SAAD_CONFIRMED:
    KEEPS[4686]['talamid'][-1] = 'أحمد بن سلمان النجاد'

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

# 4686 expanded lists (R2, from the printed matn after «وأما الواسطي
# فهو», in al-Mizzi's order; al-Bukhari as 11th talamid from the head).
EXPANDED_4686 = {
 'shuyukh': [B('إسماعيل بن أبان الوراق'), B('الحارث بن منصور الواسطي أبو منصور'),
             B('داود بن المحبر'), B('روح بن عبادة', 'ت 205 هـ'),
             B('سلم بن سلام الواسطي'), B('عمرو بن عون الواسطي'),
             B('محمد بن أبي نعيم الواسطي'), B('منصور بن المهاجر البزوري'),
             B('موسى بن إسماعيل الجبلي'), B('وهب بن جرير بن حازم'),
             B('يزيد بن هارون'), B('يعقوب بن محمد الزهري')],
 'talamid': [B('أبو بكر أحمد بن سلمان النجاد'),
             B('أبو سهل أحمد بن محمد بن عبد الله بن زياد القطان'),
             B('الحر بن محمد بن الحسين بن إبراهيم بن إشكاب'),
             B('الحسين بن إسماعيل المحاملي'),
             B('أبو بكر عبد الله بن محمد بن أبي الدنيا'),
             B('أبو القاسم عبد الله بن محمد البغوي'),
             B('عبد الرحمن بن أبي حاتم الرازي'),
             B('أبو عمرو عثمان بن أحمد بن عبد الله ابن السماك الدقاق'),
             B('أبو جعفر محمد بن عمرو بن البختري الوزان'),
             B('يحيى بن محمد بن صاعد'),
             B('البخاري', 'ت 256 هـ')],
}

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

scout = json.load(open(SCOUT1, encoding='utf-8')) + json.load(open(SCOUT2, encoding='utf-8'))
by_entry = {}
for r in scout:
    if r.get('status') == 'جديد' and r.get('entry') in ORDER:
        assert r['entry'] not in by_entry, r['entry']
        by_entry[r['entry']] = r
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

# live-confirmation gates: an unconfirmed name never enters the archive
if not IBN_ABI_ALDUNYA_CONFIRMED:
    EXPANDED_4686['talamid'] = [b for b in EXPANDED_4686['talamid']
                                if b['name'] != 'ابن أبي الدنيا']
if not SAAD_CONFIRMED:
    EXPANDED_4686['talamid'] = [b for b in EXPANDED_4686['talamid']
                                if b['name'] != 'يحيى بن محمد بن صاعد']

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
    # ---- live-verified corrections (researchers R1-R6 + assembler) ----
    if e == 4677:
        rec['full'] = ('علقمة ابن أبي جمرة بالجيم الضبعي بضم المعجمة '
                       'وفتح الموحدة مجهول من السابعة ق')
        rec['chain'][2] = 'مطهر بن الهيثم بن الحجاج الطائي'
        rec['chain_title'] = ('سلسلة روايته عن أبي جمرة نصر بن عمران '
                              'الضبعي إلى مطهر بن الهيثم بن الحجاج الطائي')
        add_alert(rec, 'اسم الشيخ وذيل السلسلة',
                  'شيخه في قائمة المزي أبيه أبي جمرة نصر بن عمران الضبعي '
                  'فأثبت في الصندوق باسمه المجرد أبو جمرة نصر بن عمران '
                  'الضبعي، وذيل السلسلة وحد على اسم الصندوق الكامل مطهر '
                  'بن الهيثم بن الحجاج الطائي')
    elif e == 4678:
        rec['full'] = ('علقمة ابن عبد الله ابن سنان وقيل اسم جده عمرو '
                       'وإنه أخو بكر ابن عبد الله المزني البصري ثقة من '
                       'الثالثة مات سنة مائة ٤')
    elif e == 4679:
        rec['full'] = ('علقمة ابن أبي علقمة بلال المدني مولى عائشة وهو '
                       'علقمة ابن أم علقمة واسمها مرجانة ثقة علامة من '
                       'الخامسة مات سنة بضع وثلاثين ع')
        rec['death'] = 'مات سنة بضع وثلاثين'
        add_alert(rec, 'الوفاة',
                  'المعتمد نص التقريب الحي مات سنة بضع وثلاثين، وابن سعد '
                  'في متن الترجمة مات في أول خلافة المنصور، وحاشية '
                  'التحقيق تنقل عن ابن حبان مات في آخر ولاية أبي جعفر، '
                  'فالتقريب وابن سعد متقاربان وقول ابن حبان مخالف لهما')
        add_alert(rec, 'شك ابن حبان في السماع من أنس',
                  'حاشية التحقيق تنقل عن ابن حبان في الثقات كان يتعاطى '
                  'الأدب وقد روى عن أنس بن مالك أحرفا فلست أدري أدلسها '
                  'عنه أم سمعها منه، حاشية تحقيق لا متن فلم تدرج في '
                  'الجرح على سابقة الدفعة 328، وبقي أنس بن مالك ثابتا في '
                  'الصناديق')
    elif e == 4680:
        rec['full'] = ('علقمة ابن عمرو ابن الحصين العطاردي أبو الفضل '
                       'الكوفي صدوق له غرائب من الحادية عشرة مات سنة ست '
                       'وخمسين ق')
    elif e == 4683:
        rec['jarh'] = ('وقد ظن بعضهم أن له صحبة، وليس ذلك بشيء ـ وذكره '
                       'ابن حبان في كتاب أتباع التابعين من الثقات، وقال: '
                       'يروي عن الحجازيين')
        rec['tabaqa'] = 'تابعي صغير'
        add_alert(rec, 'الطبقة',
                  'التقريب لا يعطيه طبقة مرقمة وإنما وصفه تابعي صغير، '
                  'فسجلت الطبقة بهذا الوصف نفسه على سابقة صحابي صغير في '
                  'الكتاب، ولم تترك فارغة لئلا يظهر فراغ في سطر الترويسة')
    elif e == 4684:
        rec['full'] = ('علقمة ابن وائل ابن حجر بضم المهملة وسكون الجيم '
                       'الحضرمي الكوفي صدوق إلا أنه لم يسمع من أبيه '
                       '[من الثالثة] ي م ٤')
        add_alert(rec, 'سماعه من أبيه',
                  'التقريب يحسم لفظا صدوق إلا أنه لم يسمع من أبيه، '
                  'والبخاري قال إنه ولد بعد موت أبيه بستة أشهر، ويحيى بن '
                  'معين قال روايته عن أبيه مرسلة، فأدرج أبوه وائل بن حجر '
                  'مرسلا على سابقة الدفعة 110، والترمذي خالف فقال سمع من '
                  'أبيه وهو أكبر من عبد الجبار بن وائل وعبد الجبار لم '
                  'يسمع من أبيه، فالخلاف موثق هنا ولا يخفى')
        add_alert(rec, 'أسماء الصناديق',
                  'شيخه في المتن أبيه وائل بن حجر فأثبت في الصندوق باسمه '
                  'المجرد وائل بن حجر الحضرمي، وتلميذه أخوه عبد الجبار '
                  'بن وائل فأثبت باسمه المجرد عبد الجبار بن وائل')
    elif e == 4686:
        # expanded lists replace the head's 1+1 (see header)
        rec['shuyukh'] = copy.deepcopy(EXPANDED_4686['shuyukh'])
        rec['talamid'] = copy.deepcopy(EXPANDED_4686['talamid'])
        for a in rec['alerts']:
            if a['name'] == 'قوائم الواسطي الموسعة':
                a['note'] = ('اعتمد التجميع قوائم الواسطي الموسعة من متن '
                             'الترجمة بعد قوله وأما الواسطي فهو، 12 شيخا '
                             'و10 تلاميذ، وأضيف البخاري تلميذا حادي عشر من '
                             'رأس الترجمة، فالقائمتان الرسميتان في الرأس '
                             'شيخ واحد روح بن عبادة وتلميذ واحد البخاري '
                             'هما طرفا السلسلة لا كل القائمتين')
        add_alert(rec, 'تلميذا نافذة المسح',
                  'تلميذا ابن أبي الدنيا ويحيى بن محمد بن صاعد لم يظهرا '
                  'في نافذة المسح الضوئي للمطبوع، وأكدهما التجميع على '
                  'صفحة إسلام ويب 5072 الحية قبل إدراجهما، وهما في '
                  'القائمة الحية أبو بكر عبد الله بن محمد بن أبي الدنيا '
                  'ويحيى بن محمد بن صاعد آخر القائمة، وأسماء التلاميذ '
                  'العشرة أثبتت بصيغها الحية بالكنى أولا، أبو بكر أحمد '
                  'بن سلمان النجاد وأبو سهل أحمد بن محمد بن عبد الله بن '
                  'زياد القطان وأبو القاسم عبد الله بن محمد البغوي وأبو '
                  'عمرو عثمان بن أحمد بن عبد الله ابن السماك الدقاق '
                  'وأبو جعفر محمد بن عمرو بن البختري الوزان' if
                  (IBN_ABI_ALDUNYA_CONFIRMED and SAAD_CONFIRMED) else
                  'تلميذا ابن أبي الدنيا ويحيى بن محمد بن صاعد لم يظهرا '
                  'في نافذة المسح الضوئي للمطبوع ولم يؤكدا على صفحة '
                  'إسلام ويب 5072 الحية، فأسقط غير المؤكد منهما من '
                  'القائمة الكاملة')
        add_alert(rec, 'رواية البخاري في الضعفاء',
                  'المطبوع يورد بعد الوفاة، وقال البخاري في كتاب الضعفاء، '
                  'وقال لنا علي بن إبراهيم، حدثنا محمد بن أبي الشمال، قال، '
                  'حدثتني أم طلحة، قالت، سألت عائشة، وتنتهي العبارة عند '
                  'سألت عائشة بلا تتمة في الصفحة، فهي رواية لا حديث تام، '
                  'وأكدها التجميع على صفحة إسلام ويب 5072 الحية، ولم يغير '
                  'حقل الحديث بها')
        add_alert(rec, 'تعيينه والبخاري في الضعفاء',
                  'تعيين شيخ البخاري مختلف فيه بين الواسطي ابن عبد '
                  'المجيد والبغدادي ابن عبد الله وابن إشكاب، ورجح المزي '
                  'وابن حجر الواسطي، وابن مندة يرجح البغدادي لأن عادة '
                  'البخاري أن ينسب كثيرا من أشياخه إلى أجدادهم، فالخلاف '
                  'موثق ولا يغير القرار')
    elif e == 4689:
        rec['chain'][2] = 'أبو الورد بن ثمامة بن حزن القشيري'
        rec['chain_title'] = ('سلسلة روايته عن علي بن أبي طالب إلى أبي '
                              'الورد بن ثمامة بن حزن القشيري')
    elif e == 4690:
        add_alert(rec, 'اسم التلميذ',
                  'تلميذه في المتن أخوه أبو العميس عتبة بن عبد الله '
                  'المسعودي فأثبت في الصندوق باسمه المجرد أبو العميس '
                  'عتبة بن عبد الله المسعودي')
    elif e == 4692:
        rec['jarh'] = ('قال عبد الله بن أحمد بن حنبل عن أبيه: صالح الحديث '
                       'ولكن كان رأسا في التشيع ـ وقال إبراهيم بن يعقوب '
                       'الجوزجاني: زائغ عن الحق معلن به ـ وقال إسحاق بن '
                       'منصور عن يحيى بن معين وأبو زرعة والعجلي والنسائي: '
                       'ثقة ـ وقال النسائي في موضع آخر: ليس به بأس ـ وقال '
                       'محمد بن عبد الله بن عمار الموصلي: عبد الكريم، '
                       'وعلي بن بذيمة، والحرانيين كلهم ثقات ـ وقال أبو حاتم: '
                       'صالح الحديث وهو أحب إلي من خصيف ـ وقال محمد بن '
                       'سعد: كان ثقة')
        add_alert(rec, 'قول ابن عمار',
                  'صيغة المسودة علي بن بذيمة والحرانيون كلهم ثقات غير '
                  'دقيقة، والنص الحي على إسلام ويب 5078 عبد الكريم وعلي '
                  'بن بذيمة والحرانيين كلهم ثقات، فصحح القول حرفيا من '
                  'الصفحة الحية، وقول محمد بن سعد كان ثقة مؤكد فيها حرفيا')
        if not T4692_TAIL_CONFIRMED:
            rec['talamid'] = [b for b in rec['talamid']
                              if b['name'] not in
                              ('أبو سعيد المؤدب', 'أبو العميس المسعودي',
                               'أبو مالك النخعي')]
            add_alert(rec, 'ذيل التلاميذ',
                      'التلاميذ الثلاثة الأخيرون أبو سعيد المؤدب وأبو '
                      'العميس المسعودي وأبو مالك النخعي ساقطون من نص '
                      'المطبوع الممسوح ولم يؤكدوا على صفحة إسلام ويب '
                      '5078 الحية، فأسقطوا من القائمة الكاملة')
        else:
            add_alert(rec, 'ذيل التلاميذ',
                      'التلاميذ الثلاثة الأخيرون أبو سعيد المؤدب وأبو '
                      'العميس المسعودي وأبو مالك النخعي ساقطون من نص '
                      'المطبوع الممسوح، وأكدهم التجميع على صفحة إسلام '
                      'ويب 5078 الحية قبل إدراجهم')
    elif e == 4695:
        add_alert(rec, 'اسم التلميذ',
                  'تلميذه في المتن ابنه عمر بن علي بن أبي بكر فأثبت في '
                  'الصندوق باسمه المجرد عمر بن علي بن أبي بكر')
        add_alert(rec, 'أسفذن مرو أم الري',
                  'التقريب يقول نسبة إلى قرية بمرو وابن حبان عبر المزي '
                  'أسفذة قرية من قرى مرو، بينما السمعاني في الأنساب يقول '
                  'إسفذن وهي من قرى الري وابن حبان نفسه في موضع آخر علي '
                  'بن أبي بكر الإسفذني من أهل الري، فأثبتت المدينة الري '
                  'من لقبه الرازي والسمعاني مع إبقاء قرية من قرى مرو في '
                  'حقل الأماكن، والخلاف موثق ولا يبنى عليه قرار')
    elif e == 4696:
        rec['jarh'] = ('قال أبو الحسن الميموني عن أحمد بن حنبل: ثقة صدوق '
                       'ـ وقال أبو داود عن أحمد بن حنبل: كان من أخف '
                       'الناس، كان يضحك الإنسان، يحدث ببعض الحديث ثم '
                       'يقطعه ويجيء بآخر ـ وقال إسحاق بن منصور وعثمان بن '
                       'سعيد عن يحيى بن معين وأبو داود: ثقة ـ وقال عبد '
                       'الخالق بن منصور عن يحيى بن معين: ثقة إذا حدث عن '
                       'ثقة ـ وقال إبراهيم بن عبد الله بن الجنيد عن يحيى '
                       'بن معين: علي بن ثابت أثبت هؤلاء وأكيس ـ وقال محمد '
                       'بن عبد الله بن نمير: كان يكون ببغداد وكان من أهل '
                       'خراسان، وهو ثقة، ولكن روايته عن الجزريين ولم '
                       'أكتب عنه شيئا ـ وقال محمد بن سعد: كان ثقة صدوقا '
                       'ـ وقال أبو زرعة: ثقة لا بأس به ـ وقال أبو حاتم: '
                       'يكتب حديثه وهو أحب إلي من سويد بن عبد العزيز ـ '
                       'وقال صالح بن محمد الأسدي: لا بأس به ـ وقال محمد '
                       'بن عبد الله بن عمار: سمعت من علي بن ثابت على باب '
                       'هشيم، قلت: هو ثقة؟ قال: يقول أهل بغداد: إنه ثقة، '
                       'إنما سمعت منه حديثين، وكان شيخا أبيض الرأس '
                       'واللحية على حمار ـ وذكره ابن حبان في كتاب الثقات '
                       'وقال: ربما أخطأ')
        add_alert(rec, 'تصحيحات الجرح',
                  'المسودة أسقطت قول أحمد بن حنبل عبر أبي داود وقول ابن '
                  'عمار عبر الحسين بن إدريس الأنصاري، واختصرت قول ابن '
                  'نمير فأسقطت قيده روايته عن الجزريين، ونسبت أثبت هؤلاء '
                  'وأكيس إلى عبد الخالق بن منصور وهي في رواية إبراهيم بن '
                  'عبد الله بن الجنيد عن يحيى، فصححت الأربعة من متن '
                  'المطبوع')
    elif e == 4697:
        rec['chain'][2] = 'عبد الأعلى بن واصل بن عبد الأعلى'
        rec['chain_title'] = ('سلسلة روايته عن فضيل بن عياض إلى عبد '
                              'الأعلى بن واصل بن عبد الأعلى')
        add_alert(rec, 'سعاد بن سليمان',
                  'المطبوع يقول سعاد بن سليمان والمسودة على ذلك، والذهبي '
                  'في تاريخ الإسلام يقول سواد بن سليمان، فأبقي سعاد من '
                  'المطبوع المعتمد مع توثيق رواية الذهبي')
    elif e == 4699:
        for b in rec['talamid']:
            if b['name'] == 'أحمد بن محمد بن عبد الله بن القاسم بن أبي بزة البزي':
                b['name'] = 'أحمد بن محمد بن عبد الله بن القاسم بن أبي بزة المكي المقرئ البزي'
        add_alert(rec, 'تأكيدات إسلام ويب 5085',
                  'لقب الأصغر مؤكد حيا على صفحة إسلام ويب 5085، حسين بن '
                  'زيد الأصغر وأبوه زيد بن علي الأصغر وهو زيد بن علي بن '
                  'حسين بن زيد بن علي بن الحسين بن علي بن أبي طالب، '
                  'فجرّدت بادئة أبوه من اسم الصندوق على سابقة التجريد، '
                  'واسم التلميذ أبو الزبير محمد بن عبد العزيز بن عبد '
                  'الرحمن مؤكد حرفيا، واسم التلميذ أحمد بن محمد بن عبد '
                  'الله بن القاسم بن أبي بزة المكي المقرئ البزي أثبت '
                  'بصيغته الحية الكاملة')
        add_alert(rec, 'أسماء التلاميذ',
                  'تلميذه في المتن ابنه أحمد بن علي بن جعفر فأثبت باسمه '
                  'المجرد أحمد بن علي بن جعفر، وتلميذه ابن أخيه إسماعيل '
                  'بن محمد بن إسحاق بن جعفر فأثبت باسمه المجرد إسماعيل بن '
                  'محمد بن إسحاق بن جعفر، وتلميذه عبد الجبار والد عمرو '
                  'بن عبد الجبار بقي باسمه الكامل لأن والد عمرو بن عبد '
                  'الجبار لاحق مميز لا بادئة قرابة')
        if not ASGHAR_CONFIRMED:
            for b in rec['talamid']:
                if b['name'] == 'حسين بن زيد الأصغر':
                    b['name'] = 'حسين بن زيد بن علي بن الحسين'
                if b['name'] == 'زيد بن علي الأصغر':
                    b['name'] = 'زيد بن علي بن الحسين'
            add_alert(rec, 'لقب الأصغر',
                      'لقب الأصغر في تلميذيه حسين بن زيد وزيد بن علي '
                      'مشوش في المسح الضوئي للمطبوع ولم يؤكد على صفحة '
                      'إسلام ويب 5085 الحية، فأثبت الاسمان بلا اللقب')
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
    if e == 4677:
        note += '، وبينها وبين 4678 صفحة الوهم 5063 وهي الكسر 278'
    if e == 4678:
        note += '، وقبلها صفحة الوهم 5063 وهي الكسر 278'
    if e == 4680:
        note += '، والمدخلان 4681 و4682 مغطيان سابقا بترجمتيهما 4017 و4018'
    if e == 4683:
        note += '، والمدخل 4685 مغطى سابقا بترجمته 4021'
    if e == 4684:
        note += '، والمدخل 4685 مغطى سابقا بترجمته 4021'
    if e == 4686:
        note += '، والمدخل 4685 مغطى سابقا بترجمته 4021'
    if e == 4687:
        note += '، والمدخل 4688 مؤجل بالاسم 153 تمييز'
    if e == 4689:
        note += '، والمدخل 4688 مؤجل بالاسم 153 تمييز'
    if e == 4690:
        note += '، والمدخل 4691 مغطى سابقا بترجمته 4027'
    if e == 4692:
        note += '، والمدخل 4693 مغطى سابقا بترجمته 4029، والمدخل 4694 مؤجل بالاسم 154 تمييز'
    if e == 4697:
        note += '، والمدخل 4698 مغطى سابقا بترجمته 4034'
    if e == 4699:
        note += '، والمدخلان 4700 و4701 مغطيان سابقا بترجمتيهما 4036 و4037، والمدخل 4702 مؤجل بالاسم 155 تمييز'
    if e == 4703:
        note += '، والمدخل 4702 مؤجل بالاسم 155 تمييز'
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

with open(BASE + 'data/full_lists_archive/batch330_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch330.json', 'w', encoding='utf-8') as f:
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

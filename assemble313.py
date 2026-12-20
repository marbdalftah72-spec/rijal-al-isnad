#!/usr/bin/env python3
"""Assemble batch 313 (narrators 5076-5091, Taqrib entries 4329-4350) from the
scout_ahead drafts, after the assembler re-verified every head and body live
(Islamweb content/1001 pages 4683-4710 ALL read live, and Shamela 8609 pages
299/300/301 read live, 2026-12-04). Writes
data/full_lists_archive/batch313_full.json (complete lists) and
data/batch313.json (6+6 fame-first trim, al-Mizzi order preserved).

Live-verification summary (assembler, 2026-12-04): 22 entries scanned
(4329-4350) = 16 new + 4 covered (4334<-1361 batch 85, 4340<-4515 batch 278,
4341<-1451 batch 90, 4345<-121 batch 8 - all four re-checked directly in
their batch files) + 2 deferred by name: 4330 -> #131 and 4335 -> #132, both
because their TK tarjamas (3674 on IW 4684, 3679 on IW 4690) are headed
[تمييز] in Tahdhib al-Kamal itself and their whole body is the distinction
note «ذكرناه للتمييز بينهما», with no Six Books symbol in Taqrib - unlike
the written precedents 4271/4376/4377 whose tarjamas are ordinary-headed
full narration tarjamas. The scout's claim that 4335 has NO numbered
tarjama is wrong on the live page (IW 4690 tail: «3679 - [تمييز]»).
Breaks: 246 = IW 4688 (pure referral, Ubayd ibn Muhsin), 247 = IW 4694
(pure referral, Ubayd Allah ibn Muhammad), 248 = IW 4695 (extra NUMBERED
tarjama TK 3683, Ubayd Allah ibn Muslim al-Qurashi - Taqrib has him only
as an unnumbered «يأتي» referral), 249 = IW 4697 (pure referral, entry
4340's page), 250 = IW 4699 (pure referral, Ubayd Allah ibn Mu'iyya),
251 = IW 4705 (pure referral, Ubayd Allah ibn Abi Nuhayk). Wahm page
IW 4707 (ibn al-Haytham) is an appendage, NOT a break. TK offset: entry
- 656 throughout (3673-3694); IW offset: TK + 1010 through TK 3677, + 1011
from TK 3678 (referral 4688), + 1012 from TK 3683 (referral 4694), + 1013
from TK 3685 (referral 4697), + 1014 from TK 3686 (referral 4699), + 1015
from TK 3691 (referral 4705), + 1016 from TK 3692 (wahm 4707). No new
mixed pages (mixed cumulative stays 163). The scout range 4331-4346's
TK/IW numbers were computed from anchors and are wrong from entry 4336
onward; the live map above governs (documented per record in the audit).
"""
import json, copy

ROOT = '/home/hatch/workspace/rijal_isnad'
KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']
ORDER = [4329, 4331, 4332, 4333, 4336, 4337, 4338, 4339, 4342, 4343, 4344,
         4346, 4347, 4348, 4349, 4350]
# live numbering table: entry -> (TK, IW, Shamela page, IW - TK)
NUM = {4329: (3673, 4683, 299, 1010), 4331: (3675, 4685, 299, 1010),
       4332: (3676, 4686, 299, 1010), 4333: (3677, 4687, 300, 1010),
       4336: (3680, 4691, 300, 1011), 4337: (3681, 4692, 300, 1011),
       4338: (3682, 4693, 300, 1011), 4339: (3684, 4696, 300, 1012),
       4342: (3686, 4700, 300, 1014), 4343: (3687, 4701, 300, 1014),
       4344: (3688, 4702, 300, 1014), 4346: (3690, 4704, 301, 1014),
       4347: (3691, 4706, 301, 1015), 4348: (3692, 4708, 301, 1016),
       4349: (3693, 4709, 301, 1016), 4350: (3694, 4710, 301, 1016)}

# ---- load scout drafts ----
recs = {}
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4315-4330.json', encoding='utf-8'))
for it in d:
    if it.get('status') == 'new' and it['entry'] in ORDER:
        recs[it['entry']] = dict(it['record'])
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4331-4346.json', encoding='utf-8'))
for it in d['entries']:
    if it.get('status') == 'new' and it['entry'] in ORDER:
        recs[it['entry']] = dict(it['record'])
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4347-4362.json', encoding='utf-8'))
for it in d:
    if it.get('status') == 'new' and it['entry'] in ORDER:
        recs[it['entry']] = {k: it[k] for k in KEYS if k != 'n' and k in it}
assert sorted(recs) == sorted(ORDER), sorted(recs)

def rel(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

# ---- live fixes ----
# 4329: rebuild the COMPLETE 22-shaykh list from the live IW 4683 (read at
# assembly); the draft holds only the trimmed box of 6. Deaths of the kept
# six from the draft; the rest are not stated on the page -> «غير مذكورة»
# (batch-312 reconstruction pattern). Box (keep-set below) = the draft's 6.
box329 = {x['name']: x for x in recs[4329]['shuyukh']}
def from329(name):
    x = box329[name]
    return rel(x['name'], x['death'], x['status'])
recs[4329]['shuyukh'] = [
    rel('أحمد بن خالد الوهبي'), from329('إسحاق بن راهويه'),
    rel('الحسين بن الوليد النيسابوري'), from329('أبو اليمان الحكم بن نافع'),
    rel('سريج بن النعمان الجوهري'), rel('سليمان بن داود الهاشمي'),
    from329('عبد الله بن الزبير الحميدي'),
    rel('أبو صالح عبد الله بن صالح المصري'),
    rel('أبو معمر عبد الله بن عمرو المنقري'), rel('عبد الله بن يزيد المقرئ'),
    from329('عبد الرزاق بن همام'), rel('علي بن قادم'),
    rel('عيسى بن منصور النيسابوري'), rel('محمد بن عبد الله الأنصاري'),
    rel('محمد بن المبارك الصوري'), rel('محمد بن يوسف الفريابي'),
    rel('مسلم بن إبراهيم'), rel('موسى بن إسماعيل'),
    rel('يحيى بن عبد الحميد الحماني'), from329('يحيى بن يحيى النيسابوري'),
    from329('يزيد بن هارون'), rel('أبو حذيفة الصغاني')]
assert len(recs[4329]['shuyukh']) == 22

# 4331: draft alert typo «كان يقلب المهاجر» -> «كان يلقب المهاجر» (the
# alert's own title is «يلقب المهاجر»; Darqutni's laqab note).
for a in recs[4331]['alerts']:
    if a['name'] == 'يلقب المهاجر':
        assert 'يقلب' in a['note']
        a['note'] = a['note'].replace('كان يقلب المهاجر', 'كان يلقب المهاجر')

# 4333: the third shaykh is CONFIRMED live on IW 4687 at assembly:
# «موسى بن أنس بن مالك» - replace the scout's open alert with the closure.
recs[4333]['alerts'] = [a for a in recs[4333]['alerts'] if a['name'] != 'الشيخ الثالث']
recs[4333]['alerts'].append({'name': 'الشيخ الثالث مثبت حيا',
    'note': 'اسم الشيخ الثالث موسى بن أنس بن مالك قاضي البصرة أثبت عند التجميع من صفحة إسلام ويب 4687 الحية بعد أن كان مشوشا في نسخة الكشاف'})

# 4337: rebuild the talamid from the live IW 4692 (read verbatim at
# assembly): SEVEN names - the draft dropped «عبد الله بن المبارك» and
# «الفضيل بن سليمان النميري». Deaths: draft's where present; Ibn
# al-Mubarak's is the universally transmitted 181; al-Fudayl's is not
# stated on the page -> «غير مذكورة».
box337 = {x['name']: x for x in recs[4337]['talamid']}
def from337(name):
    x = box337[name]
    return rel(x['name'], x['death'], x['status'])
recs[4337]['talamid'] = [
    from337('حجاج بن أرطاة'), from337('حسين بن زيد بن علي بن الحسين'),
    rel('حفص بن عمر بن ميمون الأبلي'), from337('خالد بن عبد الله الواسطي'),
    rel('عبد الله بن المبارك', 'ت 181 هـ'), rel('الفضيل بن سليمان النميري'),
    from337('أبو يوسف يعقوب بن إبراهيم الأنصاري')]
recs[4337]['alerts'].append({'name': 'تلميذان مستدركان من الصفحة الحية',
    'note': 'استدرك عبد الله بن المبارك والفضيل بن سليمان النميري في تلاميذه من صفحة إسلام ويب 4692 الحية وكانت مسودة الكشاف أسقطتهما فالتلاميذ سبعة لا خمسة'})

# 4338: `full` set to the LIVE Shamela 300 text - it contains the bracketed
# gloss «[بالخاء]» which the draft stripped (verbatim Taqrib; BRACKET_OK in
# verify313). The live IW 4693 gives TWO shuyukh - the draft dropped the
# first, «إسماعيل بن أبي أويس». And the draft's sixth talmid «إسحاق بن
# إبراهيم السراج» is a different man: live reads «محمد بن إسحاق الثقفي
# السراج».
recs[4338]['full'] = 'عبيد الله ابن محمد ابن يزيد ابن خنيس [بالخاء] بالمعجمة والنون والمهملة مصغر المخزومي أبو يحيى أو أبو بكر المكي مقبول من الحادية عشرة مات سنة اثنتين وخمسين م'
recs[4338]['shuyukh'] = [rel('إسماعيل بن أبي أويس'),
                         rel('محمد بن يزيد بن خنيس')]
for x in recs[4338]['talamid']:
    if x['name'] == 'إسحاق بن إبراهيم السراج':
        x['name'] = 'محمد بن إسحاق الثقفي السراج'
recs[4338]['alerts'].append({'name': 'شيخه الأول مستدرك من الصفحة الحية',
    'note': 'أثبت إسماعيل بن أبي أويس أول شيوخه من صفحة إسلام ويب 4693 الحية وكانت مسودة الكشاف أسقطته فشيوخه اثنان لا واحد'})

# 4339: `full` set to the LIVE Shamela 300 text - bracketed «[ويقال: عبد
# الله]» with brackets AND colon (verbatim Taqrib; BRACKET_OK + COLON_OK
# in verify313). Talamid box corrected to al-Mizzi's «روى عنه» list on the
# live IW 4696: Qays ibn Muslim (mukhtalaf - the sound route is via Abu
# Ramla) and Yahya ibn Abd Allah al-Jabir al-Taymi (thabit). The draft
# boxed Husayn ibn Abd al-Rahman instead of Yahya - but Husayn is NOT in
# the «روى عنه» list; al-Mizzi mentions his route separately and doubts
# it is even this man («فلا أدري هو هذا أو غيره») - documented, not boxed
# (same principle the scout himself applied to Bilal ibn Abi Burda at
# entry 4348).
recs[4339]['full'] = 'عبيد الله [ويقال: عبد الله] ابن مسلم أو ابن أبي مسلم الحضرمي صحابي له حديثان ويقال تابعي ق'
recs[4339]['talamid'] = [rel('قيس بن مسلم', 'ت 120 هـ', 'mukhtalaf'),
                         rel('يحيى بن عبد الله الجابر التيمي')]
for a in recs[4339]['alerts']:
    if a['name'] == 'التمييز عن القرشي':
        a['note'] = a['note'].replace('الترجمة 3682', 'الترجمة 3683')
    if a['name'] == 'طريق قيس بن مسلم':
        a['note'] = 'روى عنه عند المزي قيس بن مسلم ويحيى بن عبد الله الجابر التيمي والصحيح في طريق قيس أن بينه وبينه أبا رملة فجعلت علاقة قيس مختلفا فيها وذكر المزي في آخر الترجمة أن حصين بن عبد الرحمن روى عن عبيد الله بن مسلم الحضرمي عن النبي صلى الله عليه وسلم وقال فلا أدري هو هذا أو غيره فلم يثبت حصين في صندوق التلاميذ لأنه ليس في قائمة روى عنه عند المزي ولأن المزي شك في أنه هذا الرجل وكانت مسودة الكشاف أثبتته وأسقطت يحيى الجابر فصحح عند التجميع على الصفحة الحية 4696'

# 4342: hadith wording corrected to the live IW 4700 text (the draft's
# OCR paraphrase misread «لو أتيتم» and «اعتزلتموه»); the colon of the
# live text is dropped per the hadith-colon deletion precedent (b272+).
recs[4342]['hadith'] = 'روى له ابن ماجة حديثا واحدا من طريق الوليد بن مسلم عن أبي شيبة يحيى بن عبد الرحمن الكندي عنه عن ابن عباس سمعه يقول قال رسول الله صلى الله عليه وسلم سيكون قوم بعدي من أمتي يقرءون القرآن ويتفقهون في الدين يأتيهم الشيطان فيقول لو أتيتم السلطان فأصلح من دنياكم واعتزلتموه بدينكم ولا يكون ذلك كما لا يجتنى من القتاد إلا الشوك كذلك لا يجتنى من قربهم إلا الخطايا'

# 4343: jarh - Abu Hatim's «صدوق» restored from the live IW 4701 (the
# scout's OCR dropped it; his own alert flagged it); hadith - the live
# page gives the text (the smile hadith), the draft paraphrased it away;
# lists rebuilt COMPLETE from the live page (draft: 9 of 12 shuyukh,
# 7 of 8 talamid - it dropped Hakim ibn Abd Allah ibn Qays, Abu
# al-Haytham al-Utawari, Abu Salama ibn Abd al-Rahman, Amr ibn al-Harith).
recs[4343]['jarh'] = 'قال أبو حاتم صدوق ـ وقال أبو سعيد بن يونس قرأت في بعض الكتب القديمة توفي عبيد الله بن المغيرة سنة إحدى وثلاثين ومئة'
recs[4343]['hadith'] = 'روى له الترمذي وابن ماجة وحديثه عند المزي بنصه من طريق ابن لهيعة عن عبد الله بن المغيرة عن عبد الله بن الحارث بن جزء الزبيدي قال ما رأيت أحدا أكثر تبسما من رسول الله صلى الله عليه وسلم ونبه المزي على أن المحفوظ في اسمه عبيد الله لا عبد الله كما وقع في هذه الرواية'
box343s = {x['name']: x for x in recs[4343]['shuyukh']}
box343t = {x['name']: x for x in recs[4343]['talamid']}
def from343s(name):
    x = box343s[name]
    return rel(x['name'], x['death'], x['status'])
def from343t(name):
    x = box343t[name]
    return rel(x['name'], x['death'], x['status'])
recs[4343]['shuyukh'] = [
    rel('حكيم بن عبد الله بن قيس بن مخرمة'), from343s('دراج أبو السمح'),
    from343s('سالم أبو النضر'), rel('أبو الهيثم سليمان بن عمرو بن عبد العتواري'),
    from343s('عبد الله بن الحارث بن جزء الزبيدي'),
    from343s('عبيد الله بن عدي بن الخيار'), from343s('عمرو بن سليم الزرقي'),
    from343s('منقذ بن قيس المصري'), from343s('ناعم مولى أم سلمة'),
    from343s('أبو الزبير المكي'), rel('أبو سلمة بن عبد الرحمن'),
    from343s('أبو فراس مولى عبد الله بن عمرو')]
assert len(recs[4343]['shuyukh']) == 12
recs[4343]['talamid'] = [
    from343t('بكر بن مضر'), from343t('عبد الله بن لهيعة'),
    rel('أبو شريح عبد الرحمن بن شريح', 'ت 167 هـ'),
    from343t('عبيد الله بن أبي جعفر'), rel('عمرو بن الحارث'),
    rel('محمد بن إسحاق بن يسار', 'ت 151 هـ'), from343t('نافع بن يزيد'),
    from343t('يحيى بن أيوب المصري')]
assert len(recs[4343]['talamid']) == 8
recs[4343]['alerts'] = [a for a in recs[4343]['alerts'] if a['name'] != 'قول أبي حاتم']
# the draft's lists alert carries Latin «OCR» (forbidden in visible fields,
# archive included) and is stale - replace it in the base record so the
# archive is clean; the trimmed file's regeneration replaces it again.
for a in recs[4343]['alerts']:
    if 'قائمت' in a['name']:
        a['name'] = 'القائمتان الكاملتان'
        a['note'] = 'عند المزي 12 شيخا و8 تلاميذ أثبتت قائمتاه الكاملتان في أرشيف القوائم الكاملة وبنيتا من صفحة إسلام ويب 4701 الحية'
recs[4343]['alerts'].append({'name': 'قول أبي حاتم مثبت من الصفحة الحية',
    'note': 'لفظ أبي حاتم صدوق سقط من نسخة الكشاف المشوشة فأثبت عند التجميع من صفحة إسلام ويب 4701 الحية وبنيت قائمتاه الكاملتان منها اثنا عشر شيخا وثمانية تلاميذ'})

# 4344: jarh - the live IW 4702 adds «زاد أبو حاتم: لا بأس به» (colon
# dropped per the jarh-colon precedent); the mawla alert corrected to the
# live head wording.
recs[4344]['jarh'] = 'قال أبو زرعة وأبو حاتم وأبو داود والنسائي ثقة زاد أبو حاتم لا بأس به ـ وذكره ابن حبان في كتاب الثقات'
for a in recs[4344]['alerts']:
    if a['name'] == 'مولى ابن أبي نمر':
        a['note'] = 'قال المزي في رأس الترجمة مولى ابن أبي نمر ويقال مولى أبي نمر'

# 4346: jarh - the draft's Thiqat clause is NOT on the live IW 4704 page
# (the page ends with Abu Dawud's single hadith); live governs. Talamid
# rebuilt from the live page: SEVEN names - the draft listed eight,
# including two names absent from the live text («عبيد الله بن عبد
# المجيد الحنفي», «مسلم بن إبراهيم») and missing the live form of Abu
# Salama Musa ibn Isma'il.
recs[4346]['jarh'] = 'قال إسحاق بن منصور عن يحيى بن معين ثقة ـ وقال أبو حاتم لا بأس به'
recs[4346]['talamid'] = [
    rel('حرمي بن عمارة', 'ت 201 هـ'), rel('زيد بن الحباب', 'ت 203 هـ'),
    rel('أبو عاصم الضحاك بن مخلد', 'ت 212 هـ'),
    rel('عبد الله بن المبارك', 'ت 181 هـ'),
    rel('عبد الرحمن بن مهدي', 'ت 198 هـ'),
    rel('أبو سلمة موسى بن إسماعيل', 'ت 223 هـ'),
    rel('يونس بن محمد المؤدب', 'ت 207 هـ')]
recs[4346]['alerts'].append({'name': 'ضبط قائمة التلاميذ على الصفحة الحية',
    'note': 'ضبطت قائمة تلاميذه على صفحة إسلام ويب 4704 الحية فهي سبعة وأسقط منها اسمان أثبتهما مسودة الكشاف ولا وجود لهما في متن المزي الحي وحذفت من جرحه نسبة ذكره لابن حبان في الثقات لأنها ليست على الصفحة الحية'})

# 4347: name set to the full live head form (both live heads agree);
# chain node and chain title follow.
recs[4347]['name'] = 'عبيد الله بن هرير بن عبد الرحمن بن رافع بن خديج الأنصاري'
recs[4347]['chain'][recs[4347]['hi']] = recs[4347]['name']
recs[4347]['chain_title'] = 'سلسلة روايته عن أبيه هرير بن عبد الرحمن بن رافع بن خديج إلى ابن أبي فديك'

# 4348: the unnamed shaykh's box name carries forbidden parentheses -
# rewrite without them (the alert already explains the indirect route).
for lst in ('shuyukh',):
    for x in recs[4348][lst]:
        if x['name'] == 'شيخ من بني مرة (مبهم)':
            x['name'] = 'شيخ من بني مرة'

# 4350: rebuild the COMPLETE lists from the live IW 4710 (the draft holds
# only the trimmed boxes; its alert says 21 talamid - the live count is
# 20). Keep-sets = the draft boxes (fame-first, chain members kept).
box350s = {x['name']: x for x in recs[4350]['shuyukh']}
box350t = {x['name']: x for x in recs[4350]['talamid']}
def from350(d, name):
    x = d[name]
    return rel(x['name'], x['death'], x['status'])
recs[4350]['shuyukh'] = [
    rel('إبراهيم بن عبيد الله بن عبادة بن الصامت'), rel('أبو معشر زياد بن كليب'),
    from350(box350s, 'طاوس بن كيسان'), rel('عبد الله بن حسن بن حسن'),
    from350(box350s, 'عبد الله بن عبيد بن عمير'),
    from350(box350s, 'عطاء بن أبي رباح'), from350(box350s, 'عطية العوفي'),
    rel('العوام بن جويرية'), rel('الفضيل بن مسلم'),
    from350(box350s, 'محارب بن دثار'), rel('محمد بن سوقة'),
    from350(box350s, 'أبو جعفر محمد بن علي بن الحسين الباقر'),
    rel('المنهال بن عمرو'), rel('يحيى بن هانئ بن عروة')]
assert len(recs[4350]['shuyukh']) == 14
recs[4350]['talamid'] = [
    rel('حسان بن إبراهيم الكرماني'), rel('الحكم بن بشير بن سلمان'),
    rel('سعيد بن عبيد الله بن الوليد الوصافي'), rel('سعيد بن يحيى اللخمي سعدان'),
    from350(box350t, 'سفيان الثوري'), rel('عبد الحميد بن عبد الرحمن الحماني'),
    rel('عبد الرحمن بن محمد المحاربي'), rel('علي بن غراب'),
    rel('علي بن هاشم بن البريد'), from350(box350t, 'عيسى بن يونس'),
    rel('القاسم بن الحكم العرني'), rel('قرة بن عيسى'),
    from350(box350t, 'أبو معاوية محمد بن خازم الضرير'),
    rel('محمد بن خالد الوهبي'), rel('محمد بن عيينة'),
    from350(box350t, 'محمد بن فضيل'), rel('المسيب بن شريك'),
    rel('هارون بن المغيرة'), from350(box350t, 'وكيع بن الجراح'),
    from350(box350t, 'يعلى بن عبيد الطنافسي')]
assert len(recs[4350]['talamid']) == 20

# ---- numbering alerts: regenerated with the LIVE numbers for all 16 ----
for e in ORDER:
    tk, iw, sh, off = NUM[e]
    note = (f'رقم ترجمته في تهذيب الكمال {tk} ومدخله في التقريب {e} '
            f'وصفحة إسلام ويب {iw} وصفحة الشاملة {sh} والترجمة تساوي '
            f'المدخل ناقص 656 وإسلام ويب تساوي الترجمة زائد {off} '
            f'وأعيد فتح رأسه حيا عند تجميع الدفعة 313')
    done = False
    for a in recs[e]['alerts']:
        if a['name'] == 'ترقيم تراجم المزي والتقريب':
            a['note'] = note
            done = True
    if not done:
        recs[e]['alerts'].insert(0, {'name': 'ترقيم تراجم المزي والتقريب', 'note': note})
    # drop any scout-draft marker alerts (audit documents the scout origin)
    recs[e]['alerts'] = [a for a in recs[e]['alerts'] if a['name'] != 'مسودة كشاف']

# ---- full records (archive) ----
full = []
for i, e in enumerate(ORDER):
    r = recs[e]
    rec = {k: copy.deepcopy(r[k]) for k in KEYS if k != 'n'}
    rec = {'n': 5076 + i, **rec}
    full.append(rec)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch313_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# ---- trims: keep-sets by exact archive name (fame-first; non-thabit and
# chain members always kept); box order = al-Mizzi's order in the archive.
KEEP = {
    (4329, 'shuyukh'): ['إسحاق بن راهويه', 'عبد الرزاق بن همام', 'يزيد بن هارون',
                        'أبو اليمان الحكم بن نافع', 'عبد الله بن الزبير الحميدي',
                        'يحيى بن يحيى النيسابوري'],
    (4337, 'talamid'): ['حجاج بن أرطاة', 'حسين بن زيد بن علي بن الحسين',
                        'خالد بن عبد الله الواسطي', 'عبد الله بن المبارك',
                        'الفضيل بن سليمان النميري', 'أبو يوسف يعقوب بن إبراهيم الأنصاري'],
    (4343, 'shuyukh'): ['دراج أبو السمح', 'سالم أبو النضر',
                        'عبد الله بن الحارث بن جزء الزبيدي', 'عمرو بن سليم الزرقي',
                        'أبو الزبير المكي', 'أبو سلمة بن عبد الرحمن'],
    (4343, 'talamid'): ['بكر بن مضر', 'عبد الله بن لهيعة', 'عبيد الله بن أبي جعفر',
                        'عمرو بن الحارث', 'محمد بن إسحاق بن يسار', 'يحيى بن أيوب المصري'],
    (4344, 'talamid'): ['إسحاق بن عبد الله بن أبي طلحة', 'بكير بن عبد الله بن الأشج',
                        'سلمة بن دينار أبو حازم', 'سهيل بن أبي صالح',
                        'محمد بن عجلان', 'يحيى بن أبي كثير'],
    (4346, 'talamid'): ['حرمي بن عمارة', 'زيد بن الحباب', 'أبو عاصم الضحاك بن مخلد',
                        'عبد الله بن المبارك', 'عبد الرحمن بن مهدي',
                        'أبو سلمة موسى بن إسماعيل'],
    (4350, 'shuyukh'): ['طاوس بن كيسان', 'عبد الله بن عبيد بن عمير',
                        'عطاء بن أبي رباح', 'عطية العوفي', 'محارب بن دثار',
                        'أبو جعفر محمد بن علي بن الحسين الباقر'],
    (4350, 'talamid'): ['سفيان الثوري', 'عيسى بن يونس',
                        'أبو معاوية محمد بن خازم الضرير', 'محمد بن فضيل',
                        'وكيع بن الجراح', 'يعلى بن عبيد الطنافسي'],
}
def cnt(n, one, two, few, many):
    if n == 1:
        return one
    if n == 2:
        return two
    if n <= 10:
        return f'{n} {few}'
    return f'{n} {many}'
def join_names(names):
    return ' و'.join(names)

trimmed = []
for i, e in enumerate(ORDER):
    rec = copy.deepcopy(full[i])
    drops = {}
    for kind in ('shuyukh', 'talamid'):
        keep = KEEP.get((e, kind))
        if keep is None:
            continue
        names = [x['name'] for x in rec[kind]]
        for k in keep:
            assert k in names, (e, kind, 'keep name not in full list', k)
        box = [x for x in rec[kind] if x['name'] in keep]
        assert len(box) == 6, (e, kind, len(box))
        drops[kind] = [x['name'] for x in rec[kind] if x['name'] not in keep]
        rec[kind] = box
    nsh_f, nta_f = len(full[i]['shuyukh']), len(full[i]['talamid'])
    sh_txt = cnt(nsh_f, 'شيخ واحد', 'شيخان', 'شيوخ', 'شيخا')
    ta_txt = cnt(nta_f, 'تلميذ واحد', 'تلميذان', 'تلاميذ', 'تلميذا')
    rec['alerts'] = [a for a in rec['alerts'] if 'قائمت' not in a['name']]
    if drops:
        parts = [f'{sh_txt} و{ta_txt} عند المزي']
        if 'shuyukh' in drops and 'talamid' in drops:
            parts.append('فأدرج 6 و6 بالشهرة أولا')
        elif 'talamid' in drops:
            parts.append('فأدرج الشيوخ كلهم بلا قطع وأدرج من التلاميذ 6 بالشهرة أولا')
        else:
            parts.append('فأدرج التلاميذ كلهم بلا قطع وأدرج من الشيوخ 6 بالشهرة أولا')
        if 'shuyukh' in drops:
            parts.append('وأسقط من الشيوخ ' + join_names(drops['shuyukh']))
        if 'talamid' in drops:
            parts.append('وأسقط من التلاميذ ' + join_names(drops['talamid']))
        rec['alerts'].insert(1, {'name': 'القائمتان وقطعهما', 'note': ' '.join(parts)})
    else:
        if (nsh_f, nta_f) == (1, 1):
            note = 'شيخ واحد وتلميذ واحد عند المزي فأدرجا كلاهما بلا قطع'
        else:
            note = f'{sh_txt} و{ta_txt} عند المزي فأدرجوا كلهم بلا قطع'
        rec['alerts'].insert(1, {'name': 'القائمتان كاملتان بلا قطع', 'note': note})
    if not any('وفيات' in a['name'] for a in rec['alerts']):
        rec['alerts'].append({'name': 'وفيات الصناديق',
                              'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'})
    trimmed.append(rec)

json.dump(trimmed, open(f'{ROOT}/data/batch313.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch313 assembled: 16 narrators 5076-5091; full relations {nf}; box {nt}; dropped {nf - nt}')
for r in trimmed:
    print(r['n'], r['name'], f"box {len(r['shuyukh'])}+{len(r['talamid'])}")

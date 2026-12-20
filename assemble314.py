#!/usr/bin/env python3
"""Assemble batch 314 (narrators 5092-5107, Taqrib entries 4351-4367) from
the scout_ahead drafts, after the assembler re-verified every head and body
live (Islamweb content/1001 pages 4711-4732 ALL read live, and Shamela 8609
pages 301/302 read live, 2026-12-04). Writes
data/full_lists_archive/batch314_full.json (complete lists) and
data/batch314.json (6+6 fame-first trim, al-Mizzi order preserved).

Live-verification summary (assembler, 2026-12-04): 17 entries scanned
(4351-4367) = 16 new + 1 covered (4353 Ubayd Allah ibn Abi Yazid al-Makki
<- narrator 759, batch 47; the live IW 4713 head TK 3697 gives his death
per Sufyan ibn Uyayna «مات سنة ست وعشرين ومائة وله ست وثمانون سنة»,
matching narrator 759's record «مات سنة 126 هـ وله ست وثمانون سنة» -
re-checked directly in data/batch47.json). No deferrals. Breaks in range:
252 = IW 4717 (pure referral, Ubayd Allah Abu Yahya al-Taymi = ibn
Mawhab), 253 = IW 4718 (pure referral, Ubayd Allah al-Khawlani = ibn
al-Aswad); wahm pages IW 4719 (mawla Abi Rahm) and IW 4720 (ibn al-Abah
at the head of the Ubayd section) are appendages, NOT breaks - each
shifts IW by +1. Order swap at the end of the Ubayd Allah section
CONFIRMED live: al-Mizzi has TK 3699 (entry 4356, mawla Umar ibn Muslim)
BEFORE TK 3700 (entry 4355, ghayr mansub), Taqrib the reverse - so
4355 = entry - 655 and 4356 = entry - 657; all other entries - 656.
IW offset: TK + 1016 through TK 3700 (IW 4716), TK + 1020 from TK 3701
(IW 4721) after the two referrals and two wahm pages. Boundary confirmed
live: IW 4732 = TK 3712 (entry 4368, Ubayd ibn Hunayn) is covered <- 681,
so batch 315 resumes at entry 4369; next break 254.

SCOUT-DRAFT DEVIATIONS corrected at assembly (all documented in the
audit): (1) the first crawl of IW 4714 returned a corrupted mixed body
(lists of another tarjama); the page was re-opened live and its true
body matches the scout's 33+24 lists for entry 4354 exactly (corroborated
independently by al-Dhahabi's Tadhhib al-Tahdhib: «عن علي بن عابس ووكيع
ويحيى القطان وروح بن عطاء بن أبي ميمونة» / «وعنه ابن خزيمة وابن صاعد
وابن أبي داود وأبو عروبة») - the live second read governs. Islamweb's
digitized text splits «حماد بن عيسى الجهني» as «حماد وعيسى الجهني» and
reads «محمد بن إسحاق بن زيمة» for Ibn Khuzayma - both restored to the
printed forms, documented in 5094's alerts/audit. (2) `full` fields of
4359/4360/4361/4362 set to the LIVE Shamela 302 texts (the drafts had
shortened/different wordings; the norm dump agrees with the live page
token-for-token for all 16 entries, so no LIVE_ENTRIES exception is
needed in verify314). 4360's live full carries the bracketed gloss
«[الطنافسي]» - verbatim Taqrib, BRACKET_OK in verify314 (tofu is a
render-level defect). (3) 4354's talamid keep-set swaps Ibn Khuzayma in
for Harb al-Kirmani (fame-first). (4) 4365/4367 talamid trimmed at
assembly (the drafts carried the full 8/12 untrimmed). (5) jarh
separators « ـ » normalized in 4365/4367. (6) the drafts' list-alert
names for 4363/4364/4366 said «وقطعهما» though their lists are complete
- regenerated as «كاملتان بلا قطع» by the trim machinery below.
"""
import json, copy, re, unicodedata

ROOT = '/home/hatch/workspace/rijal_isnad'
KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']
ORDER = [4351, 4352, 4354, 4355, 4356, 4357, 4358, 4359, 4360, 4361, 4362,
         4363, 4364, 4365, 4366, 4367]
# live numbering table: entry -> (TK, IW, Shamela page, IW - TK)
NUM = {4351: (3695, 4711, 301, 1016), 4352: (3696, 4712, 301, 1016),
       4354: (3698, 4714, 301, 1016), 4355: (3700, 4716, 301, 1016),
       4356: (3699, 4715, 301, 1016), 4357: (3701, 4721, 302, 1020),
       4358: (3702, 4722, 302, 1020), 4359: (3703, 4723, 302, 1020),
       4360: (3704, 4724, 302, 1020), 4361: (3705, 4725, 302, 1020),
       4362: (3706, 4726, 302, 1020), 4363: (3707, 4727, 302, 1020),
       4364: (3708, 4728, 302, 1020), 4365: (3709, 4729, 302, 1020),
       4366: (3710, 4730, 302, 1020), 4367: (3711, 4731, 302, 1020)}

# ---- load scout drafts ----
recs = {}
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4347-4362.json', encoding='utf-8'))
for it in d:
    if it.get('status') == 'new' and it['entry'] in ORDER:
        recs[it['entry']] = {k: it[k] for k in KEYS if k != 'n' and k in it}
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4363-4378.json', encoding='utf-8'))
for it in d:
    if it['entry'] in ORDER and it.get('name'):
        recs[it['entry']] = {k: it[k] for k in KEYS if k != 'n' and k in it}
assert sorted(recs) == sorted(ORDER), sorted(recs)

def rel(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

def _normname(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    return re.sub(r'\s+', ' ', x).strip()
def _subseq(short, long_):
    it = iter(long_)
    return all(any(t == s for t in it) for s in short)
def same_person(a, b):
    ta, tb = _normname(a).split(), _normname(b).split()
    return ta == tb or _subseq(ta, tb) or _subseq(tb, ta)

# death/status harvest from the scout items (kept members carry the
# famous death years; dropped members not in the draft default to
# «غير مذكورة» - the batch-313 reconstruction pattern)
def harvest(e):
    m = {}
    for kind in ('shuyukh', 'talamid'):
        for x in recs[e][kind]:
            m[x['name']] = (x['death'], x['status'])
    return m
def build(e, names, overrides=None):
    m = harvest(e)
    out = []
    for nm in names:
        death, status = 'غير مذكورة', 'thabit'
        for k, v in m.items():
            if same_person(nm, k):
                death, status = v
                break
        if overrides and nm in overrides:
            death = overrides[nm]
        out.append(rel(nm, death, status))
    return out

# ---- live `full` fixes (Shamela 302 read live; norm dump agrees) ----
recs[4359]['full'] = 'عبيد ابن إسماعيل القرشي الهباري بفتح الهاء وبالموحدة الثقيلة ويقال اسمه عبيد الله ثقة من العاشرة مات سنة خمسين خ'
recs[4360]['full'] = 'عبيد ابن أبي أمية [الطنافسي] الحنفي أو الإيادي أبو الفضل اللحام الكوفي والد يعلى وأخويه صدوق من السادسة بخ ت'
recs[4361]['full'] = 'عبيد ابن البراء ابن عازب الأنصاري الحارثي الكوفي ثقة من الرابعة م د س ق'
recs[4362]['full'] = 'عبيد ابن تعلى بكسر المثناة الفوقانية الطائي الفلسطيني صدوق من الثالثة د'

# ---- jarh separator normalization (4365/4367 drafts use « ـ ») ----
for e in (4365, 4367):
    recs[e]['jarh'] = recs[e]['jarh'].replace(' ـ ', '، ')

# ---- complete lists rebuilt from the LIVE pages (al-Mizzi order) ----
# 4351 (IW 4711 live): 12 shuyukh + 1 talmid; draft held only the box of 6.
recs[4351]['shuyukh'] = build(4351, [
    'حديج بن معاوية الجعفي', 'حماد بن شعيب الحماني', 'خليد بن دعلج',
    'سابق بن عبد الله الرقي البربري', 'سليمان بن أبي داود الحراني',
    'عبد الله بن جابر', 'عبد الله بن حدير', 'عبيد الله بن عمرو الرقي',
    'أبو ساج عثمان بن عمرو بن ساج', 'محمد بن عبد الله العمي',
    'معقل بن عبيد الله الجزري', 'الوليد بن عمرو بن ساج'])
assert len(recs[4351]['shuyukh']) == 12

# 4354 (IW 4714 re-read live after the corrupted first crawl): 33 + 24.
recs[4354]['shuyukh'] = build(4354, [
    'إبراهيم بن سليمان الزيات', 'أرطاة أبو حاتم بن أشعث',
    'أبو إسحاق إسماعيل بن عبد الملك الربعي',
    'بشر بن إبراهيم الأنصاري الدمشقي المفلوج', 'حكيم بن معاوية الزيادي',
    'حماد بن عيسى الجهني', 'روح بن عطاء بن أبي ميمونة',
    'زياد بن عبيد الله الزيادي', 'سالم بن نوح', 'أبو زياد سهل بن زياد',
    'عاصم بن هلال البارقي', 'عبد الله بن داود الخريبي',
    'أبو بحر عبد الرحمن بن عثمان البكراوي',
    'أبو بشر عبد الملك بن موسى الطويل', 'عبيد بن واقد القيسي',
    'علي بن عابس', 'عمر بن الحسن الراسبي', 'أبو حفص عمر بن رباح الضرير',
    'عمر بن عبد العزيز الذارع', 'الفضل بن العلاء',
    'فطر بن حماد بن واقد الصفار', 'قيس بن محمد الكندي',
    'محمد بن عبد الله الأنصاري', 'محمد بن عمر العودي',
    'محمد بن كثير السلمي', 'محمد بن مروان العجلي', 'معان أبو صالح',
    'أبو إبراهيم ميمون بن زيد السقاء', 'نوح بن قيس الحداني',
    'وكيع بن الجراح', 'يحيى بن سعيد القطان', 'يزيد بن أبان',
    'يوسف بن يعقوب السدوسي'],
    overrides={'حرب بن إسماعيل الكرماني': 'ت 280 هـ'})
assert len(recs[4354]['shuyukh']) == 33
recs[4354]['talamid'] = build(4354, [
    'ابن ماجه', 'أحمد بن الحسين بن إسحاق الصوفي الصغير',
    'أحمد بن عبد الله البزاز التستري', 'أحمد بن محمد بن بلبل التستري',
    'أبو بكر أحمد بن محمد بن صدقة البغدادي',
    'أبو يعقوب إسحاق بن إبراهيم بن نصر الكندي',
    'أبو القاسم جعفر بن محمد بن المغلس البغدادي',
    'حرب بن إسماعيل الكرماني', 'أبو عروبة الحسين بن محمد الحراني',
    'سلم بن عصام الأصبهاني', 'العباس بن إبراهيم القراطيسي',
    'أبو بكر عبد الله بن أبي داود', 'عبد الله بن عروة الهروي',
    'عبد الله بن محمد بن بشر بن صالح', 'عبد الله بن محمد بن ناجية',
    'عبد الله بن محمد بن وهب الدينوري',
    'عبد الرحمن بن محمد بن حماد الطهراني',
    'علي بن الحسن بن سليمان القطيعي',
    'أبو الحسن علي بن روح الدقاق ابن روحان',
    'محمد بن أحمد بن سعيد بن كسا الواسطي', 'محمد بن إسحاق بن خزيمة',
    'محمد بن إسحاق الصاغاني', 'يحيى بن محمد بن صاعد', 'أبو العباس الهروي'],
    overrides={'محمد بن إسحاق بن خزيمة': 'ت 311 هـ',
               'حرب بن إسماعيل الكرماني': 'ت 280 هـ'})
assert len(recs[4354]['talamid']) == 24
recs[4354]['alerts'].append({'name': 'قائمتا الجبيري على الصفحة الحية',
    'note': 'أظهر أول فتح لصفحة إسلام ويب 4714 نسخة مشوشة خلطت متن ترجمة أخرى فلم يعتمد وأعيد فتح الصفحة حيا عند التجميع فجاءت قائمتاه 33 شيخا و24 تلميذا مطابقة لما في تذهيب تهذيب الكمال للذهبي وفي متن الصفحة الحية يقرأ حماد وعيسى الجهني مفصولين وهو حماد بن عيسى الجهني ويقرأ محمد بن إسحاق بن زيمة وهو ابن خزيمة صاحب الصحيح فأثبتا على الصواب ووثق'})

# 4357 (IW 4721 live): shuyukh reordered to al-Mizzi's order; talamid
# rebuilt complete (17) - the draft held only the box of 6.
m = harvest(4357)
recs[4357]['shuyukh'] = build(4357, [
    'آدم بن أبي إياس (أبوه)', 'سلم بن عبد الصمد الخراساني',
    'محمد بن يوسف الفريابي'])
recs[4357]['talamid'] = build(4357, [
    'النسائي', 'إبراهيم بن محمد بن الحسن ابن متويه الأصبهاني',
    'أبو الطيب أحمد بن الممتنع القرشي الأيلي', 'بشران بن عبد الملك الموصلي',
    'سلامة بن محمود بن عيسى بن قزعة العسقلاني',
    'أبو الفضل العباس بن محمد بن الحسن بن قتيبة العسقلاني',
    'عبد الله بن أبي سفيان الموصلي', 'أبو زرعة عبيد الله بن عبد الكريم الرازي',
    'علي بن سراج المصري الحافظ', 'علي بن شهمردان بن عبد الرحمن الزاهد',
    'الفضل بن عبد الله بن سليمان', 'أبو بشر محمد بن أحمد الدولابي',
    'أبو حاتم محمد بن إدريس الرازي', 'محمد بن إسحاق بن إدريس التنيسي',
    'محمد بن عبد الرحيم التريكي حمش', 'محمد بن عبيد بن آدم (ابنه)',
    'هارون بن عقيل بن عمير الكناني العسقلاني'])
assert len(recs[4357]['talamid']) == 17

# 4358 (IW 4722 live): shuyukh reordered; talamid rebuilt complete (8).
recs[4358]['shuyukh'] = build(4358, [
    'أسباط بن محمد القرشي (أبوه)', 'سفيان بن عقبة السوائي',
    'عبد الله بن إدريس', 'عبيد بن سعيد الأموي', 'يحيى بن يمان'])
recs[4358]['talamid'] = build(4358, [
    'البخاري', 'الترمذي', 'ابن ماجه',
    'إبراهيم بن محمد بن الحسن ابن متويه الأصبهاني',
    'أبو حاتم محمد بن إدريس الرازي', 'محمد بن عبد الله الحضرمي مطين',
    'محمد بن علي الحكيم الترمذي', 'محمد بن يحيى بن منده الأصبهاني'])
assert len(recs[4358]['talamid']) == 8

# 4359 (IW 4723 live): shuyukh rebuilt complete (7), talamid complete (9).
recs[4359]['shuyukh'] = build(4359, [
    'جميع بن عمر بن عبد الرحمن العجلي', 'أبو أسامة حماد بن أسامة',
    'سفيان بن عيينة', 'عبد الله بن إدريس',
    'عبد الرحمن بن محمد المحاربي', 'عيسى بن يونس',
    'أبو معاوية محمد بن خازم الضرير'])
recs[4359]['talamid'] = build(4359, [
    'البخاري', 'أحمد بن علي الخزاز', 'عبد الله بن زيدان البجلي',
    'علي بن العباس البجلي المقانعي', 'عمر بن محمد بن بجير البجيري',
    'أبو حاتم محمد بن إدريس الرازي',
    'محمد بن الحسين بن حفص الخثعمي الأشناني الكوفي',
    'محمد بن العباس الأخرم الأصبهاني', 'محمد بن عبد الله الحضرمي مطين'])
assert len(recs[4359]['shuyukh']) == 7 and len(recs[4359]['talamid']) == 9

# 4360 (IW 4724 live): shuyukh rebuilt complete (10); talamid reordered.
recs[4360]['shuyukh'] = build(4360, [
    'إسماعيل بن عبد الرحمن السدي', 'حبيب بن أبي ثابت', 'الحكم بن عتيبة',
    'حماد بن أبي سليمان', 'سعيد بن عمرو بن أشوع', 'عامر الشعبي',
    'نفيع أبو داود الأعمى', 'أبو مرة يعلى بن مرة الكوفي',
    'أبو بردة بن أبي موسى الأشعري', 'أبو بكر بن أبي موسى الأشعري'])
recs[4360]['talamid'] = build(4360, [
    'إسماعيل بن زكريا', 'سفيان الثوري', 'أبو زهير عبد الرحمن بن مغراء',
    'عمر بن عبيد الطنافسي (ابنه)', 'يعلى بن عبيد الطنافسي (ابنه)'])
assert len(recs[4360]['shuyukh']) == 10 and len(recs[4360]['talamid']) == 5

# 4365 (IW 4729 live): talamid already complete (8) in the draft, order
# matches al-Mizzi - kept as the archive list; trimmed by KEEP below.
# 4367 (IW 4731 live): talamid already complete (12) in the draft - same.

# ---- وفيات alert for 4354: corrected for the Ibn Khuzayma keep-swap ----
for a in recs[4354]['alerts']:
    if 'وفيات' in a['name']:
        a['note'] = ('سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة '
                     'لا نص المزي في كل موضع وفاة يحيى بن سعيد القطان سنة 198 هـ ووكيع بن '
                     'الجراح سنة 197 هـ وعبد الله بن داود الخريبي سنة 213 هـ ومحمد بن عبد '
                     'الله الأنصاري سنة 215 هـ ونوح بن قيس الحداني سنة 183 هـ وسالم بن نوح '
                     'سنة 200 هـ وابن ماجه سنة 273 هـ وأبي بكر بن أبي داود سنة 316 هـ ويحيى '
                     'بن محمد بن صاعد سنة 318 هـ وأبي عروبة الحراني سنة 318 هـ ومحمد بن '
                     'إسحاق الصاغاني سنة 270 هـ ومحمد بن إسحاق بن خزيمة سنة 311 هـ')

# ---- archive lists alerts: normalize the stale scout-draft ones ----
for e in (4365, 4367):
    ns = len(recs[e]['shuyukh']); nt = len(recs[e]['talamid'])
    for a in recs[e]['alerts']:
        if 'قائمت' in a['name']:
            a['name'] = 'القائمتان الكاملتان'
            a['note'] = (f'عند المزي {ns} من الشيوخ و{nt} من التلاميذ أثبتت قائمتاه '
                         f'الكاملتان في أرشيف القوائم الكاملة والقطع 6 و6 بالشهرة أولا '
                         f'في متن الدفعة')
for e in (4363, 4364, 4366):
    for a in recs[e]['alerts']:
        if a['name'] == 'القائمتان وقطعهما':
            a['name'] = 'القائمتان كاملتان بلا قطع'

# ---- strip forbidden parentheses from member names (validate rule;
# batch-313 precedent at entry 4348): the kinship is stated in the
# chains and alerts (4357 «عن أبيه آدم», 4360 «والد الطنافسيين»...)
for e in ORDER:
    for kind in ('shuyukh', 'talamid'):
        for x in recs[e][kind]:
            x['name'] = x['name'].replace(' (أبوه)', '').replace(' (ابنه)', '')
            assert '(' not in x['name'] and ')' not in x['name'], (e, x['name'])

# ---- numbering alerts: regenerated with the LIVE numbers for all 16 ----
for e in ORDER:
    tk, iw, sh, off = NUM[e]
    note = (f'رقم ترجمته في تهذيب الكمال {tk} ومدخله في التقريب {e} '
            f'وصفحة إسلام ويب {iw} وصفحة الشاملة {sh} والترجمة تساوي '
            f'المدخل ناقص {e - tk} وإسلام ويب تساوي الترجمة زائد {off} '
            f'وأعيد فتح رأسه حيا عند تجميع الدفعة 314')
    done = False
    for a in recs[e]['alerts']:
        if a['name'] == 'ترقيم تراجم المزي والتقريب':
            a['note'] = note
            done = True
    if not done:
        recs[e]['alerts'].insert(0, {'name': 'ترقيم تراجم المزي والتقريب', 'note': note})
    recs[e]['alerts'] = [a for a in recs[e]['alerts'] if a['name'] != 'مسودة كشاف']

# ---- full records (archive) ----
full = []
for i, e in enumerate(ORDER):
    r = recs[e]
    rec = {k: copy.deepcopy(r[k]) for k in KEYS if k != 'n'}
    rec = {'n': 5092 + i, **rec}
    full.append(rec)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch314_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# ---- trims: keep-sets by exact archive name (fame-first; non-thabit and
# chain members always kept); box order = al-Mizzi's order in the archive.
KEEP = {
    (4351, 'shuyukh'): ['معقل بن عبيد الله الجزري', 'عبيد الله بن عمرو الرقي',
                        'خليد بن دعلج', 'حديج بن معاوية الجعفي',
                        'سابق بن عبد الله الرقي البربري', 'حماد بن شعيب الحماني'],
    (4354, 'shuyukh'): ['يحيى بن سعيد القطان', 'وكيع بن الجراح',
                        'عبد الله بن داود الخريبي', 'محمد بن عبد الله الأنصاري',
                        'نوح بن قيس الحداني', 'سالم بن نوح'],
    (4354, 'talamid'): ['ابن ماجه', 'أبو بكر عبد الله بن أبي داود',
                        'يحيى بن محمد بن صاعد', 'أبو عروبة الحسين بن محمد الحراني',
                        'محمد بن إسحاق الصاغاني', 'محمد بن إسحاق بن خزيمة'],
    (4357, 'talamid'): ['النسائي', 'أبو حاتم محمد بن إدريس الرازي',
                        'أبو زرعة عبيد الله بن عبد الكريم الرازي',
                        'أبو بشر محمد بن أحمد الدولابي',
                        'علي بن سراج المصري الحافظ', 'محمد بن عبيد بن آدم'],
    (4358, 'talamid'): ['البخاري', 'الترمذي', 'ابن ماجه',
                        'أبو حاتم محمد بن إدريس الرازي',
                        'محمد بن عبد الله الحضرمي مطين',
                        'محمد بن يحيى بن منده الأصبهاني'],
    (4359, 'shuyukh'): ['سفيان بن عيينة', 'أبو أسامة حماد بن أسامة',
                        'عيسى بن يونس', 'أبو معاوية محمد بن خازم الضرير',
                        'عبد الله بن إدريس', 'عبد الرحمن بن محمد المحاربي'],
    (4359, 'talamid'): ['البخاري', 'أبو حاتم محمد بن إدريس الرازي',
                        'محمد بن عبد الله الحضرمي مطين',
                        'عمر بن محمد بن بجير البجيري',
                        'محمد بن العباس الأخرم الأصبهاني',
                        'عبد الله بن زيدان البجلي'],
    (4360, 'shuyukh'): ['عامر الشعبي', 'الحكم بن عتيبة', 'حبيب بن أبي ثابت',
                        'حماد بن أبي سليمان', 'إسماعيل بن عبد الرحمن السدي',
                        'أبو بردة بن أبي موسى الأشعري'],
    (4365, 'talamid'): ['زيد بن أسلم', 'سعيد بن أبي سعيد المقبري',
                        'سليمان بن موسى الدمشقي', 'عبد الله بن عمر العمري',
                        'يزيد بن أبي حبيب', 'يزيد بن عبد الله بن قسيط'],
    (4367, 'talamid'): ['سفيان الثوري', 'سليمان الأعمش', 'شعبة بن الحجاج',
                        'قيس بن الربيع', 'مسعر بن كدام', 'منصور بن المعتمر'],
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
    if e in (4365, 4367) and not any('وفيات' in a['name'] for a in rec['alerts']):
        parts = ['سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع']
        for x in rec['shuyukh'] + rec['talamid']:
            mm = re.search(r'(\d+)', x['death'])
            if mm:
                parts.append(f"وفاة {x['name']} سنة {mm.group(1)} هـ")
        rec['alerts'].append({'name': 'وفيات الصناديق', 'note': ' '.join(parts)})
    if not any('وفيات' in a['name'] for a in rec['alerts']):
        rec['alerts'].append({'name': 'وفيات الصناديق',
                              'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'})
    trimmed.append(rec)

json.dump(trimmed, open(f'{ROOT}/data/batch314.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch314 assembled: 16 narrators 5092-5107; full relations {nf}; box {nt}; dropped {nf - nt}')
for r in trimmed:
    print(r['n'], r['name'], f"box {len(r['shuyukh'])}+{len(r['talamid'])}")

#!/usr/bin/env python3
"""Assemble batch 316 (narrators 5124-5139, Taqrib entries 4386-4404) from
the scout_ahead drafts, after the assembler re-verified EVERY head and body
live (Islamweb content/1001 pages 4753-4773 read live in full, and Shamela
8609 pages 303/304/305 read live in full, 2026-12-04). Writes
data/full_lists_archive/batch316_full.json (complete lists) and
data/batch316.json (6+6 fame-first trim, al-Mizzi order preserved).

Live-verification summary (assembler, 2026-12-04): 20 items scanned
(entries 4386-4404, with 4391 duplicated in the printed Taqrib) = 16 new
+ 3 deferred by name + 1 covered:
- 4387 Ubayd ibn Umayr al-Asbahi = deferral #133: NO numbered TK tarjama
  (numbering jumps TK 3731 on IW 4753 straight to TK 3732 on IW 4754,
  both read live; the tail of 3731 read live contains no mention of him);
  Taqrib symbol is «تمييز» only (live Shamela 303).
- 4391-b Ubayd ibn Mu'adh = deferral #134: NO numbered TK tarjama
  between TK 3735 (IW 4757) and TK 3736 (IW 4760) - the intervening
  pages are the pure referral IW 4758 and the wahm page IW 4759, both
  read live (live Shamela 304).
- 4396 Ubayd ibn Nastas al-Madani = deferral #135, DECIDED LIVE: his
  numbered tarjama TK 3740 (IW 4764, tail read live) is headed
  «3740 - [تمييز]» in TK itself and its WHOLE body is the tamyiz note
  («ذكرناه للتمييز بينهما») - identification + short distinguishing
  يروي عن/يروي عنه only, no critics' statements, no hadith, no «روى
  له»; Taqrib symbol «تمييز» only. Batch-313 rule applies (4330/4335);
  the written precedents 5115/5116/5119 are full narration tarjamas.
  His complete data is preserved in the scout file and the audit.
- 4403 Ubayd ibn Ya'ish al-Mahamali is covered <- narrator 1471; his
  head TK 3747 on IW 4772 was read live (death 228 per Ibn Hibban,
  229 per Ibn Manjuwayh).
Breaks in range (both read live): 255 = IW 4758 (pure referral line
«عبيد بن المغيرة، أبو المغيرة البجلي، يأتي في الكنى») and 256 =
IW 4768 (pure referral line «عبيد بن أبي الوزر ويقال: عبيد الله بن
أبي الوزير الحلبي، تقدم»). IW 4759 («ومن الأوهام: عبيد بن مقسم») is
an appendage, NOT a break. TK offset: entry - 655 at entry 4386 only,
entry - 656 from entry 4388 (the 4387 deferral consumes no tarjama).
IW offset: TK + 1022 through TK 3735 (IW 4757), + 1024 from TK 3736
(IW 4760) after referral 4758 + wahm 4759, + 1025 from TK 3744
(IW 4769) after referral 4768. Next break 257; resume batch 317 at
entry 4405; deferrals after 316: 19 numbers + 133 names, next #136.

SCOUT-DRAFT DEVIATIONS corrected at assembly (all documented in the
audit): (1) five `full` fields replaced by the LIVE Shamela texts read
at assembly - 4388 (draft added «ثم»), 4389 (draft wrote «التيمي» and
dropped «الكوفي يقال هو»), 4390 (draft appended «النحاس», which
al-Mizzi gives to the narrator's SON Muhammad), 4392 (draft added the
dabt gloss «بضم الميم وسكون الكاف وكسر المثناة»), 4394 (draft dropped
«مولاهم» and «المقرئ»). (2) entries 4389 and 4392: the drafts carried
only the trimmed 6+6 boxes, so their complete lists were rebuilt from
the LIVE IW 4755 / IW 4760 bodies in al-Mizzi's order (batch-315
precedent for 4384). (3) chain[hi] set to the exact `name` field for
the five records whose draft chains used a shortened form of the
narrator's name (4395, 4397, 4400, 4402, 4404). (4) empty-string
fields in the flat scout records (death/city/kunya/birth/age/places)
normalized to «غير مذكورة». (5) jarh separators « ـ » normalized to
«، » and colons deleted from jarh/hadith/alert texts (documented
colon-deletion precedent, batches 272/279); `full` fields stay
verbatim. (6) the scout's list alert for 4399 claims 18 talamid -
the live IW 4767 body and the draft's own list both give 17; the
regenerated alert uses the true counts.
"""
import json, copy, re

ROOT = '/home/hatch/workspace/rijal_isnad'
KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']
ORDER = [4386, 4388, 4389, 4390, 4391, 4392, 4393, 4394,
         4395, 4397, 4398, 4399, 4400, 4401, 4402, 4404]
# live numbering table: entry -> (TK, IW, Shamela page, IW - TK)
NUM = {4386: (3731, 4753, 303, 1022), 4388: (3732, 4754, 304, 1022),
       4389: (3733, 4755, 304, 1022), 4390: (3734, 4756, 304, 1022),
       4391: (3735, 4757, 304, 1022), 4392: (3736, 4760, 304, 1024),
       4393: (3737, 4761, 304, 1024), 4394: (3738, 4762, 304, 1024),
       4395: (3739, 4763, 304, 1024), 4397: (3741, 4765, 304, 1024),
       4398: (3742, 4766, 304, 1024), 4399: (3743, 4767, 304, 1024),
       4400: (3744, 4769, 304, 1025), 4401: (3745, 4770, 304, 1025),
       4402: (3746, 4771, 304, 1025), 4404: (3748, 4773, 305, 1025)}

# ---- load scout drafts ----
recs = {}
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4379-4394.json', encoding='utf-8'))
for it in d:
    if it.get('entry') in ORDER and it.get('record'):
        r = it['record']
        recs[it['entry']] = {k: r[k] for k in KEYS if k != 'n' and k in r}
d = json.load(open(f'{ROOT}/data/scout_ahead/scout_4395-4410.json', encoding='utf-8'))
for it in d:
    if it.get('entry') in ORDER and it.get('status') == 'جديد':
        recs[it['entry']] = {k: it[k] for k in KEYS if k != 'n' and k in it}
assert sorted(recs) == sorted(ORDER), sorted(recs)
for e in ORDER:
    for k in KEYS:
        if k == 'n':
            continue
        if k not in recs[e]:
            recs[e][k] = 0 if k == 'gauge' else ([] if k in ('aqran', 'alerts', 'shuyukh', 'talamid', 'chain') else 'غير مذكورة')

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

# ---- empty-string normalization (flat scout records) ----
for e in ORDER:
    for k in ('birth', 'age', 'death', 'city', 'kunya', 'places'):
        if recs[e].get(k) == '':
            recs[e][k] = 'غير مذكورة'

# ---- `full` overrides: the LIVE Shamela texts govern (see header) ----
FULL_LIVE = {
    4388: 'عبيد ابن فيروز الشيباني مولاهم أبو الضحاك الكوفي نزل الجزيرة ثقة من الثالثة ٤',
    4389: 'عبيد ابن القاسم الأسدي الكوفي يقال هو ابن أخت الثوري متروك كذبه ابن معين واتهمه أبو داود بالوضع من التاسعة ق',
    4390: 'عبيد ابن محمد المحاربي مولاهم الكوفي ضعيف من كبار العاشرة س',
    4392: 'عبيد ابن مهران الكوفي المكتب ثقة من الخامسة م خد س',
    4394: 'عبيد ابن ميمون التيمي مولاهم أبو عباد المدني المقرئ مستور من السابعة ق',
}
for e, f in FULL_LIVE.items():
    recs[e]['full'] = f

# ---- chain[hi] must equal the exact `name` field (draft chains of
# 4395/4397/4400/4402/4404 used a shortened form of the name) ----
for e in ORDER:
    r = recs[e]
    if r['chain'][r['hi']] != r['name']:
        assert same_person(r['chain'][r['hi']], r['name']), (e, r['chain'], r['name'])
        r['chain'][r['hi']] = r['name']

# ---- text normalization: « ـ » -> «، » in jarh/hadith/alerts, and
# colons deleted outside `full` (batches 272/279 precedent) ----
def clean(s):
    return s.replace(' ـ ', '، ').replace(':', '')
for e in ORDER:
    r = recs[e]
    r['jarh'] = clean(r['jarh'])
    r['hadith'] = clean(r['hadith'])
    r['chain_title'] = clean(r['chain_title'])
    for a in r['alerts']:
        a['note'] = clean(a['note'])
        a['name'] = clean(a['name'])

# ---- 4389: complete talamid list rebuilt from the LIVE IW 4755 body
# (al-Mizzi order; the draft carried only its kept 6 + the dropped 6
# named in its trim alert, which the live body confirms exactly) ----
recs[4389]['talamid'] = build(4389, [
    'أحمد بن حنبل', 'أحمد بن المقدام العجلي', 'خطاب بن عثمان الفوزي',
    'داود بن رشيد', 'سريج بن يونس', 'الصلت بن مسعود الجحدري',
    'عبادة بن زياد الأسدي', 'عبد الرحمن بن شبيب بن شيبة',
    'عبيد الله بن عمر القواريري', 'محمد بن عيسى بن الطباع',
    'المنهال بن حماد', 'يحيى بن معين'])
assert len(recs[4389]['talamid']) == 12
recs[4389]['alerts'].append({'name': 'قائمة التلاميذ الكاملة من الصفحة الحية',
    'note': 'حملت مسودة الكشاف صندوق التلاميذ الستة المحفوظين فقط فأعيد بناء القائمة الكاملة 12 تلميذا من متن صفحة إسلام ويب 4755 الحية بترتيب المزي عند التجميع وأثبتت في أرشيف القوائم الكاملة وتنبيه القطع المولد يسمي المسقطين الستة كلهم'})

# ---- 4392: complete lists rebuilt from the LIVE IW 4760 body
# (al-Mizzi order; the draft carried only its kept 6+6) ----
recs[4392]['shuyukh'] = build(4392, [
    'إبراهيم النخعي', 'أبو جهمة زياد بن حصين', 'سعيد بن جبير',
    'أبو الطفيل عامر بن واثلة الليثي', 'عامر الشعبي',
    'فضيل بن عمرو الفقيمي', 'مجاهد بن جبر المكي', 'أبو رزين الأسدي'])
assert len(recs[4392]['shuyukh']) == 8
recs[4392]['talamid'] = build(4392, [
    'جرير بن عبد الحميد', 'داود بن عيسى الكوفي', 'سفيان الثوري',
    'سفيان بن عيينة', 'شريك بن عبد الله', 'عبد الله بن عبد القدوس',
    'عبد الواحد بن زياد', 'فضيل بن عياض', 'قيس بن الربيع',
    'أبو الحسن محمد بن الحكم الجشمي', 'المسيب بن شريك'])
assert len(recs[4392]['talamid']) == 11
recs[4392]['alerts'].append({'name': 'قائمتاه الكاملتان من الصفحة الحية',
    'note': 'حملت مسودة الكشاف صندوقيه 6 و6 فقط فأعيد بناء قائمتيه الكاملتين 8 شيوخ و11 تلميذا من متن صفحة إسلام ويب 4760 الحية بترتيب المزي عند التجميع وأثبتتا في أرشيف القوائم الكاملة وتنبيه القطع المولد يسمي المسقطين السبعة كلهم'})

# ---- strip forbidden parentheses from member names (validate rule) ----
for e in ORDER:
    for kind in ('shuyukh', 'talamid'):
        for x in recs[e][kind]:
            assert '(' not in x['name'] and ')' not in x['name'], (e, x['name'])

# ---- numbering alerts: regenerated with the LIVE numbers for all 16 ----
for e in ORDER:
    tk, iw, sh, off = NUM[e]
    note = (f'رقم ترجمته في تهذيب الكمال {tk} ومدخله في التقريب {e} '
            f'وصفحة إسلام ويب {iw} وصفحة الشاملة {sh} والترجمة تساوي '
            f'المدخل ناقص {e - tk} وإسلام ويب تساوي الترجمة زائد {off} '
            f'وأعيد فتح رأسه حيا عند تجميع الدفعة 316')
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
    rec = {'n': 5124 + i, **rec}
    full.append(rec)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch316_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# ---- trims: keep-sets by exact archive name (fame-first; non-thabit and
# chain members always kept); box order = al-Mizzi's order in the archive.
KEEP = {
    (4389, 'talamid'): ['أحمد بن حنبل', 'أحمد بن المقدام العجلي',
                        'داود بن رشيد', 'سريج بن يونس',
                        'عبيد الله بن عمر القواريري', 'يحيى بن معين'],
    (4392, 'shuyukh'): ['إبراهيم النخعي', 'سعيد بن جبير',
                        'أبو الطفيل عامر بن واثلة الليثي', 'عامر الشعبي',
                        'فضيل بن عمرو الفقيمي', 'مجاهد بن جبر المكي'],
    (4392, 'talamid'): ['جرير بن عبد الحميد', 'سفيان الثوري',
                        'سفيان بن عيينة', 'شريك بن عبد الله',
                        'عبد الواحد بن زياد', 'فضيل بن عياض'],
    (4398, 'shuyukh'): ['سفيان بن عيينة', 'عبد الله بن المبارك',
                        'مالك بن أنس', 'أبو مسهر عبد الأعلى بن مسهر الغساني',
                        'عيسى بن يونس', 'عبيد الله بن عمرو الرقي'],
    (4398, 'talamid'): ['أبو داود السجستاني', 'بقي بن مخلد الأندلسي',
                        'جعفر بن محمد الفريابي',
                        'الحسن بن سفيان الشيباني النسوي',
                        'أبو زرعة عبيد الله بن عبد الكريم الرازي',
                        'أبو حاتم محمد بن إدريس الرازي'],
    (4399, 'shuyukh'): ['أشعث بن عبد الملك الحمراني', 'زربي أبو يحيى',
                        'سعيد بن عطية الليثي', 'عبد الجليل بن عطية',
                        'عمار بن عمارة الأزدي أبو هاشم صاحب الزعفراني',
                        'محمد بن عيسى بن كيسان الهذلي'],
    (4399, 'talamid'): ['عبد الله بن عمر بن أبان مشتكدانة',
                        'عمر بن شبة النميري', 'عمرو بن علي الصيرفي الفلاس',
                        'أبو موسى محمد بن المثنى', 'محمد بن مرزوق البصري',
                        'نصر بن علي الجهضمي'],
    (4400, 'talamid'): ['إسحاق بن منصور السلولي', 'جبارة بن مغلس',
                        'سويد بن سعيد الحدثاني', 'أبو نعيم الفضل بن دكين',
                        'وكيع بن الجراح', 'يحيى بن عبد الحميد الحماني'],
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
        if (nsh_f, nta_f) == (0, 0):
            note = 'لا شيوخ ولا تلاميذ له عند المزي بصيغة روى عن وروى عنه فالصندوقان فارغان'
        elif nsh_f == 0:
            note = f'لا شيوخ له في الصندوق و{ta_txt} عند المزي فأدرجوا كلهم بلا قطع'
        elif (nsh_f, nta_f) == (1, 1):
            note = 'شيخ واحد وتلميذ واحد عند المزي فأدرجا كلاهما بلا قطع'
        else:
            note = f'{sh_txt} و{ta_txt} عند المزي فأدرجوا كلهم بلا قطع'
        rec['alerts'].insert(1, {'name': 'القائمتان كاملتان بلا قطع', 'note': note})
    if not any('وفيات' in a['name'] for a in rec['alerts']):
        rec['alerts'].append({'name': 'وفيات الصناديق',
                              'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'})
    trimmed.append(rec)

json.dump(trimmed, open(f'{ROOT}/data/batch316.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch316 assembled: 16 narrators 5124-5139; full relations {nf}; box {nt}; dropped {nf - nt}')
for r in trimmed:
    print(r['n'], r['name'], f"box {len(r['shuyukh'])}+{len(r['talamid'])}")

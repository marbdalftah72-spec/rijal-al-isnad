# -*- coding: utf-8 -*-
"""تجميع الدفعة 317: الرواة 5140-5155 من مداخل التقريب 4405-4421 (17 مدخلا: 16 جديدا + مدخل مغطى 4408←1134).
المصدر: مسودتا الكشاف scout_4395-4410 (المداخل 4405-4410) وscout_4411-4442 (المداخل 4411-4421) —
بعد إعادة فتح كل رأس حيا عند التجميع (إسلام ويب content/1001 + الشاملة 8609):
شاملة 305 و306 قُرئتا كاملتين، وصفحات إسلام ويب 4774-4795 قُرئت كاملة، وكل نصوص التقريب
مطابقة للمسودات حرفيا. TK = المدخل - 656 في الدفعة كلها؛ الكسور 257 (IW 4776) و258 (IW 4777)
و259 (IW 4778) صفحات إحالة صرفة، وصفحتا الأوهام IW 4779 و4782 ملحقتان لا كسران.
قراران موثقان عند التجميع:
(أ) الراوي 5151: سلسلة المسودة تسميه «عبيس بن ميمون التيمي» (اسمه عند المزي) بينما اسمه في
    الكتاب من التقريب «عبيدة بن ميمون التيمي الخزاز» — يُضبط موضع الراوي في السلسلة على الاسم
    المعتمد (سابقة انحراف الدفعة 316 رقم 3)، والتنبيه «اسمه عند المزي» يوثق المسألة.
(ب) الراوي 5152 (عتاب بن أسيد): مسودة الكشاف تركت الجرح «غير مذكور»، لكن متن تهذيب الكمال
    يحمل قول محمد بن سلام «كان عتاب رجلا صالحا خيرا فاضلا» بنصه — يُثبت ملفوظا بسوابق الكتاب
    (قول ابن ماكولا «كان فاضلا» في 5117، و«كان من خيار الناس» في 4870 و4974).
"""
import json, copy, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
ORDER = [4405, 4406, 4407, 4409, 4410, 4411, 4412, 4413, 4414, 4415,
         4416, 4417, 4418, 4419, 4420, 4421]
N0 = 5140
NUM = {  # entry: (TK, IW, Shamela) — كلها من رؤوس فتحت حيا عند التجميع
 4405: (3749, 4774, 305), 4406: (3750, 4775, 305), 4407: (3751, 4780, 305),
 4409: (3753, 4783, 305), 4410: (3754, 4784, 305), 4411: (3755, 4785, 305),
 4412: (3756, 4786, 305), 4413: (3757, 4787, 305), 4414: (3758, 4788, 305),
 4415: (3759, 4789, 305), 4416: (3760, 4790, 305), 4417: (3761, 4791, 305),
 4418: (3762, 4792, 306), 4419: (3763, 4793, 306), 4420: (3764, 4794, 306),
 4421: (3765, 4795, 306),
}
KEYS = ['n','name','full','rank','tabaqa','birth','age','death','city','kunya',
        'places','gauge','hi','aqran','chain','chain_title','jarh','hadith',
        'alerts','shuyukh','talamid']

src = {}
for f in ('data/scout_ahead/scout_4395-4410.json', 'data/scout_ahead/scout_4411-4442.json'):
    for it in json.load(open(BASE + f, encoding='utf-8')):
        if it.get('status') == 'جديد':
            src[it['entry']] = {k: it[k] for k in KEYS if k in it}
assert set(ORDER) <= set(src), [e for e in ORDER if e not in src]

def clean(s):
    if isinstance(s, str):
        return s.replace(' ـ ', '، ').replace(':', '')
    return s

def trim_list(items, keep_names):
    keep = set(keep_names)
    assert all(any(it['name'] == k for it in items) for k in keep), 'keep name not in list'
    return [it for it in items if it['name'] in keep]

# الإبقاء بالشهرة (6+6) — كل مختلف فيه ومرسل وعضو سلسلة مُبقى
KEEP = {
 (4409, 'shuyukh'): ['عاصم بن أبي النجود', 'عبد الرحمن بن زياد', 'عبد الملك بن عمير',
                     'محمد بن المنكدر', 'مصعب بن سليم', 'معاوية بن إسحاق بن طلحة بن عبيد الله'],
 (4409, 'talamid'): ['إبراهيم بن سعد الزهري', 'عفان بن مسلم', 'أبو نعيم الفضل بن دكين',
                     'أبو سلمة موسى بن إسماعيل التبوذكي', 'يزيد بن هارون', 'يعقوب بن إبراهيم بن سعد'],
 (4412, 'talamid'): ['إبراهيم النخعي', 'عامر الشعبي', 'محمد بن سيرين', 'أبو إسحاق السبيعي',
                     'أبو البختري الطائي', 'أبو حصين الأسدي'],
 (4416, 'shuyukh'): ['إبراهيم النخعي', 'حبيب بن أبي ثابت', 'أبو وائل شقيق بن سلمة الأسدي',
                     'عاصم بن بهدلة', 'عامر الشعبي', 'أبو مالك الأنصاري'],
 (4416, 'talamid'): ['جرير بن عبد الحميد', 'سفيان الثوري', 'شعبة بن الحجاج',
                     'عبد الله بن نمير', 'هشيم بن بشير', 'وكيع بن الجراح'],
 (4417, 'shuyukh'): ['بكر بن عبد الله المزني', 'ثابت البناني', 'حميد الطويل',
                     'عون بن أبي شداد العقيلي', 'القاسم بن محمد بن أبي بكر الصديق', 'يحيى بن أبي كثير'],
 (4417, 'talamid'): ['سعيد بن منصور', 'أبو داود سليمان بن داود الطيالسي', 'أبو عاصم الضحاك بن مخلد',
                     'قتيبة بن سعيد', 'المستمر العروقي', 'مسلم بن إبراهيم'],
 (4419, 'shuyukh'): ['إسحاق بن راشد الجزري', 'خصيف بن عبد الرحمن الجزري', 'عبد الرحمن بن عمرو الأوزاعي',
                     'عبيد الله بن أبي زياد القداح', 'عثمان بن الأسود', 'علي بن بذيمة'],
 (4419, 'talamid'): ['إسحاق بن راهويه', 'حجاج بن إبراهيم الأزرق', 'روح بن عبادة',
                     'عبد الله بن محمد النفيلي', 'علي بن حجر المروزي', 'محمد بن سلام البيكندي'],
 (4421, 'talamid'): ['أحمد بن حنبل', 'الحسين بن الجنيد الدامغاني', 'أبو حاتم محمد بن إدريس الرازي',
                     'محمد بن سعد كاتب الواقدي', 'يحيى بن معين', 'يعقوب بن إبراهيم الدورقي'],
}

full_archive = []
out = []
for i, e in enumerate(ORDER):
    rec = copy.deepcopy(src[e])
    rec['n'] = N0 + i
    rec.setdefault('gauge', 0)
    assert rec['gauge'] == 0
    # تطبيع الحقول الفارغة في مسودات 4405-4410 (سلاسل فارغة)
    for f in ('birth', 'age', 'death', 'city', 'kunya'):
        if rec.get(f) == '':
            rec[f] = 'غير مذكورة'
    if isinstance(rec.get('places'), str):
        rec['places'] = [] if rec['places'] == '' else [rec['places']]
    # ضبط موضع الراوي في السلسلة على الاسم المعتمد (قرار 5151 الموثق أعلاه للمدخل 4417)
    hi = rec['hi']
    if rec['chain'][hi] != rec['name']:
        rec['chain'][hi] = rec['name']
    # قرار 5152 الموثق: قول محمد بن سلام ملفوظا
    if e == 4418:
        assert rec['jarh'] == 'غير مذكور'
        rec['jarh'] = 'قال محمد بن سلام كان عتاب رجلا صالحا خيرا فاضلا'
        rec['alerts'].append({'name': 'قول محمد بن سلام',
            'note': 'تركت مسودة الكشاف الجرح غير مذكور، وفي متن تهذيب الكمال قول محمد بن سلام بنصه كان عتاب رجلا صالحا خيرا فاضلا فأثبت ملفوظا بسوابق الكتاب في أمثاله كقول ابن ماكولا كان فاضلا في الراوي 5117'})
    rec['jarh'] = clean(rec['jarh']); rec['hadith'] = clean(rec['hadith'])
    rec['chain_title'] = clean(rec['chain_title'])
    rec['alerts'] = [{'name': clean(a['name']), 'note': clean(a['note'])} for a in rec['alerts']]
    # تنبيه «اسمه عند المزي» في مسودة 4417 يقتبس قوسي التقريب «عبيدة [عبيس]» حرفيا داخل نص
    # التنبيه — والقوسان محظوران في الحقول الظاهرة خارج full (يظهران توفو) — فيحذفان من نص
    # التنبيه وحده ويبقى المعنى، وتبقى القوسان في full حرفيا كما في التقريب
    if e == 4417:
        for a in rec['alerts']:
            a['note'] = a['note'].replace('[', '').replace(']', '')
    rec['alerts'] = [a for a in rec['alerts'] if a['name'] != 'مسودة كشاف']
    tk, iw, sh = NUM[e]
    numnote = (f'رقم ترجمته في تهذيب الكمال {tk} ومدخله في التقريب {e} وصفحة إسلام ويب {iw} '
               f'وصفحة الشاملة {sh} والترجمة تساوي المدخل ناقص 656 وإسلام ويب تساوي الترجمة '
               f'زائد {iw - tk} وكل الصفحات فتحت حيا عند التجميع')
    done = False
    for a in rec['alerts']:
        if a['name'] == 'ترقيم تراجم المزي والتقريب':
            a['note'] = numnote; done = True
    if not done:
        rec['alerts'].insert(0, {'name': 'ترقيم تراجم المزي والتقريب', 'note': numnote})
    if not any(a['name'] == 'وفيات الصناديق' for a in rec['alerts']):
        rec['alerts'].append({'name': 'وفيات الصناديق',
            'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'})
    arc = copy.deepcopy(rec); arc['entry'] = e
    full_archive.append(arc)
    # القطع 6+6 مع حذف تنبيه الاكتمال من المقطوعين وإضافة تنبيه القطع الموثق
    trimmed = []
    for side in ('shuyukh', 'talamid'):
        if (e, side) in KEEP:
            before = [it['name'] for it in rec[side]]
            rec[side] = trim_list(rec[side], KEEP[(e, side)])
            dropped = [nm for nm in before if nm not in {it['name'] for it in rec[side]}]
            trimmed.append((side, len(before), dropped))
    if trimmed:
        rec['alerts'] = [a for a in rec['alerts'] if not a['name'].startswith('القائمتان')]
        parts = []
        for side, total, dropped in trimmed:
            lab = 'الشيوخ' if side == 'shuyukh' else 'التلاميذ'
            parts.append(f'قائمة {lab} كاملة عند المزي {total} فأبقي الأشهر 6 وأسقط {len(dropped)} وهم '
                         + ' و'.join(dropped))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) + '، وكل مسقط ثابت وموثق هنا بالاسم'})
    out.append({k: rec[k] for k in KEYS})

json.dump(full_archive, open(BASE + 'data/full_lists_archive/batch317_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(out, open(BASE + 'data/batch317.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot_full = sum(len(r['shuyukh']) + len(r['talamid']) for r in full_archive)
tot_box = sum(len(r['shuyukh']) + len(r['talamid']) for r in out)
print('records:', len(out), 'n:', out[0]['n'], '-', out[-1]['n'])
print('full relations:', tot_full, 'box relations:', tot_box, 'dropped:', tot_full - tot_box)

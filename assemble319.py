# -*- coding: utf-8 -*-
"""Assemble batch 319 from the wave-2 scout draft scout_4443-4474.json.
16 new narrators (5172-5187) = Taqrib entries 4445-4461 in entry order,
entry 4451 covered (narrator 922). Every head + list + jarh field was
re-opened LIVE by the assembler (Islamweb content/1001 pages 4821-4837
and Shamela 8609 pages 307-309): TK = entry - 657 throughout,
IW = TK + 1033 throughout, no new break inside this range.
Full untrimmed records are archived to data/full_lists_archive/
batch319_full.json BEFORE the fame-first 6+6 trims."""
import json, copy, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
SCOUT = BASE + 'data/scout_ahead/scout_4443-4474.json'
NUM = {  # entry: (TK, IW, Shamela printed page) -- all confirmed live
    4445: (3788, 4821, 307), 4446: (3789, 4822, 307), 4447: (3790, 4823, 308),
    4448: (3791, 4824, 308), 4449: (3792, 4825, 308), 4450: (3793, 4826, 308),
    4452: (3795, 4828, 308), 4453: (3796, 4829, 308), 4454: (3797, 4830, 308),
    4455: (3798, 4831, 308), 4456: (3799, 4832, 308), 4457: (3800, 4833, 308),
    4458: (3801, 4834, 308), 4459: (3802, 4835, 308), 4460: (3803, 4836, 308),
    4461: (3804, 4837, 309),
}
ORDER = [4445, 4446, 4447, 4448, 4449, 4450, 4452, 4453, 4454, 4455, 4456,
         4457, 4458, 4459, 4460, 4461]
N0 = 5172

KEEPS = {  # fame-first 6+6 trims; names as in the archived full lists
 4448: {'shuyukh': ['إبراهيم بن يزيد النخعي', 'إسماعيل بن أبي خالد', 'سفيان الثوري',
                    'سليمان الأعمش', 'هشام بن عروة', 'يونس بن أبي إسحاق'],
        'talamid': ['أبو بكر عبد الله بن محمد بن أبي شيبة', 'خليفة بن خياط',
                    'مسدد بن مسرهد', 'محمد بن عبد الله بن نمير',
                    'أبو كريب محمد بن العلاء', 'نصر بن علي الجهضمي']},
 4450: {'talamid': ['ابن ماجه', 'الحسن بن سفيان', 'الحسين بن إدريس الأنصاري الهروي',
                    'محمد بن خريم بن مروان العقيلي',
                    'محمد بن هارون بن محمد بن بكار بن بلال العاملي',
                    'محمد بن الوزير الدمشقي']},
 4452: {'shuyukh': ['سفيان الثوري', 'شعبة بن الحجاج', 'عبد الله بن المبارك',
                    'عبد العزيز بن أبي رواد', 'علي بن المبارك الهنائي',
                    'قرة بن خالد السدوسي']},
 4457: {'talamid': ['إسماعيل بن أمية القرشي', 'الخليل بن أحمد النحوي',
                    'زياد بن سعد', 'زمعة بن صالح', 'عمرو بن ميمون بن مهران',
                    'محمد بن إسحاق بن يسار']},
 4458: {'shuyukh': ['ثور بن يزيد الحمصي', 'زهير بن محمد التميمي', 'زيد بن واقد',
                    'سعيد بن عبد العزيز', 'عبد الرحمن بن عمرو الأوزاعي',
                    'العلاء بن الحارث'],
        'talamid': ['الحكم بن موسى القنطري', 'علي بن حجر المروزي',
                    'مروان بن محمد الطاطري', 'هشام بن عمار', 'الوليد بن مسلم',
                    'أبو مسهر عبد الأعلى بن مسهر']},
 4459: {'shuyukh': ['عبد الله بن لهيعة', 'عبد الملك بن جريج', 'عبيد الله بن عمر',
                    'موسى بن عقبة', 'يحيى بن سعيد الأنصاري', 'يونس بن يزيد الأيلي']},
 4461: {'shuyukh': ['إسحاق بن عبد الله بن أبي طلحة', 'أبو أمامة أسعد بن سهل بن حنيف',
                    'سعيد بن المسيب', 'سعيد بن جبير', 'عكرمة مولى ابن عباس',
                    'محمد بن المنكدر'],
        'talamid': ['زهير بن معاوية', 'سفيان الثوري', 'عبد الله بن نمير',
                    'عبد الواحد بن زياد', 'عيسى بن يونس', 'هشيم بن بشير']},
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def clean(s):
    if not isinstance(s, str):
        return s
    return (s.replace(' ـ ', '، ').replace(':', '')
             .replace('\ufdfa', 'صلى الله عليه وسلم')
             .replace('+', ' زائد '))

def clean_deep(x):
    if isinstance(x, str):
        return clean(x)
    if isinstance(x, list):
        return [clean_deep(v) for v in x]
    if isinstance(x, dict):
        return {k: clean_deep(v) for k, v in x.items()}
    return x

scout = json.load(open(SCOUT, encoding='utf-8'))
by_entry = {}
for r in scout:
    if r['status'] == 'جديد':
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
    note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي %d '
            'وإسلام ويب %d والشاملة ص %d، فالفرق مدخل التقريب ناقص الترجمة '
            '657 وثابت في هذا المدى، وإسلام ويب = الترجمة زائد 1033، '
            'وكل الصفحات فتحت حيا عند التجميع' % (tk, iw, sh))
    new_alerts = []
    for a in rec['alerts']:
        if a['name'] == 'ترقيم تراجم المزي والتقريب':
            new_alerts.append({'name': a['name'], 'note': note})
        elif a['name'] == 'مسودة كشاف':
            continue
        else:
            new_alerts.append(a)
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
        rec['alerts'] = [a for a in rec['alerts'] if 'القائمتان' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch319_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch319.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=1)

tot_s = sum(len(r['shuyukh']) for r in records)
tot_t = sum(len(r['talamid']) for r in records)
print('records:', len(records), 'n:', records[0]['n'], '-', records[-1]['n'])
print('box relations total:', tot_s + tot_t, '(shuyukh', tot_s, '+ talamid', tot_t, ')')
for r in records:
    print(r['n'], len(r['shuyukh']), len(r['talamid']), len(r['alerts']), r['name'])

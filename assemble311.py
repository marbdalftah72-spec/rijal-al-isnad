#!/usr/bin/env python3
"""Assemble batch 311 (narrators 5044-5059, Taqrib entries 4286-4304) from the
scout_ahead drafts, after the coordinator re-verified every head and body live
(Islamweb content/1001 pages 4632-4653 + Shamela 8609 pages 296-298, 2026-12-04).
Writes data/full_lists_archive/batch311_full.json (complete lists) and
data/batch311.json (6+6 fame-first trim, al-Mizzi order preserved)."""
import json, copy

ROOT = '/home/hatch/workspace/rijal_isnad'
KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']
ORDER = [4286, 4287, 4288, 4290, 4291, 4292, 4293, 4294, 4295, 4297, 4298,
         4299, 4300, 4301, 4302, 4304]

# ---- load scout drafts ----
recs = {}
d1 = json.load(open(f'{ROOT}/data/scout_ahead/scout_4283-4298.json', encoding='utf-8'))
for it in d1:
    if it['scout_status'] == 'new':
        recs[it['entry']] = it
d2 = json.load(open(f'{ROOT}/data/scout_ahead/scout_4299-4314.json', encoding='utf-8'))
for it in d2:
    if it.get('status') == 'new' and it.get('record') and it['entry'] in ORDER:
        r = dict(it['record']); r['entry'] = it['entry']
        recs[it['entry']] = r
assert sorted(recs) == sorted(ORDER), sorted(recs)

# ---- coordinator fixes verified live ----
# 4302/4304: chain middle node must be the record name verbatim (verify step 3)
recs[4302]['chain'][1] = recs[4302]['name']
recs[4304]['chain'][1] = recs[4304]['name']
# 4294: age in Taqrib's own words («وله خمس وسبعون سنة», Shamela 297)
recs[4294]['age'] = 'خمس وسبعون سنة'

REVERIFY = 'وأعيد فتح رؤوسها حيا عند تجميع الدفعة 311'
def fix_alerts(r, entry):
    out = []
    for a in r['alerts']:
        if a['name'] == 'مسودة كشاف':
            continue  # draft marker; the audit log documents the scout origin
        a = dict(a)
        if 'ترقيم' in a['name']:
            a['note'] = a['note'].replace('وكل الصفحات فتحت حيا في جولة الكشاف',
                                          f'وكل الصفحات فتحت حيا في جولة الكشاف {REVERIFY}')
            a['note'] = a['note'].replace('وكل الصفحات فتحت حيا في هذا الجزء',
                                          f'وكل الصفحات فتحت حيا في جولة الكشاف {REVERIFY}')
        out.append(a)
    r['alerts'] = out

for e in ORDER:
    fix_alerts(recs[e], e)

# ---- full records (archive) ----
full = []
for i, e in enumerate(ORDER):
    r = recs[e]
    rec = {k: copy.deepcopy(r[k]) for k in KEYS if k != 'n'}
    rec = {'n': 5044 + i, **rec}
    full.append(rec)
json.dump(full, open(f'{ROOT}/data/full_lists_archive/batch311_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# ---- trims: keep-sets by exact full-list name (fame-first; non-thabit and
# chain members always kept); box order = al-Mizzi's order in the full lists ----
KEEP = {
    (4288, 'talamid'): ['جعفر بن محمد بن علي بن الحسين', 'الحسن بن محمد ابن الحنفية',
                        'علي بن الحسين بن علي زين العابدين', 'أبو جعفر محمد بن علي بن الحسين',
                        'محمد بن مسلم بن شهاب الزهري', 'محمد بن المنكدر'],
    (4290, 'shuyukh'): ['خالد بن أبي عمران', 'سليمان الأعمش', 'علي بن يزيد الألهاني',
                        'أبو إسحاق السبيعي', 'أبو أمامة الباهلي', 'أبو العالية الرياحي'],
    (4290, 'talamid'): ['بكر بن مضر', 'رقبة بن مصقلة', 'ليث بن أبي سليم',
                        'مفضل بن فضالة', 'يحيى بن أيوب المصري', 'يحيى بن سعيد الأنصاري'],
    (4292, 'shuyukh'): ['سعيد بن جبير', 'شهر بن حوشب', 'أبو الطفيل عامر بن واثلة',
                        'عطاء بن أبي رباح', 'القاسم بن محمد بن أبي بكر الصديق', 'مجاهد بن جبر المكي'],
    (4292, 'talamid'): ['سفيان الثوري', 'أبو عاصم الضحاك بن مخلد', 'عيسى بن يونس',
                        'أبو حنيفة النعمان بن ثابت', 'وكيع بن الجراح', 'يحيى بن سعيد القطان'],
    (4294, 'shuyukh'): ['إبراهيم بن سعد الزهري', 'روح بن عبادة', 'سعد بن إبراهيم الزهري',
                        'يزيد بن هارون', 'يعقوب بن إبراهيم بن سعد', 'يونس بن محمد المؤدب'],
    (4294, 'talamid'): ['محمد بن إسماعيل البخاري', 'سليمان بن الأشعث أبو داود',
                        'محمد بن عيسى الترمذي', 'أحمد بن شعيب النسائي',
                        'عبد الرحمن بن أبي حاتم الرازي', 'أبو بكر محمد بن إسحاق بن خزيمة'],
    (4295, 'talamid'): ['إبراهيم بن أيوب الأصبهاني البرساني', 'الحسين بن حفص الأصبهاني',
                        'خلاد بن يزيد الجعفي', 'عبد الله بن نمير',
                        'عمرو بن عثمان بن سعيد الجعفي', 'يحيى بن أبي بكير الكرماني'],
    (4301, 'shuyukh'): ['الأخضر بن عجلان', 'أيوب السختياني', 'شميط بن عجلان',
                        'عتبة الغلام', 'عثمان البتي', 'محمد بن عمرو بن علقمة بن وقاص'],
    (4301, 'talamid'): ['حميد بن مسعدة', 'سليمان بن حرب', 'سيار بن حاتم',
                        'عبد الله بن المبارك المروزي', 'عبدان بن عثمان المروزي',
                        'محمد بن أبي بكر المقدمي'],
}
NUMW = {1: 'واحد', 2: 'اثنان', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9',
        10: '10', 13: '13', 14: '14', 17: '17', 24: '24', 31: '31'}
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
    # lists alert: replace the scout draft alert (or add for scout-2 records)
    rec['alerts'] = [a for a in rec['alerts'] if 'قائمت' not in a['name']]
    if drops:
        parts = [f'{nsh_f} شيخا و{nta_f} تلميذا عند المزي']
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
        rec['alerts'].insert(1, {'name': 'القائمتان كاملتان بلا قطع',
                                 'note': f'{nsh_f} شيوخ و{nta_f} تلاميذ عند المزي فأدرجوا كلهم بلا قطع'
                                         if (nsh_f, nta_f) != (1, 1) else
                                         'شيخ واحد وتلميذ واحد عند المزي فأدرجا كلاهما بلا قطع'})
    # scout-2 records lack the box-deaths alert; add the standard one
    if not any('وفيات' in a['name'] for a in rec['alerts']):
        rec['alerts'].append({'name': 'وفيات الصناديق',
                              'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'})
    trimmed.append(rec)

json.dump(trimmed, open(f'{ROOT}/data/batch311.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch311 assembled: 16 narrators 5044-5059; full relations {nf}; box {nt}; dropped {nf - nt}')
for r in trimmed:
    print(r['n'], r['name'], f"box {len(r['shuyukh'])}+{len(r['talamid'])}")

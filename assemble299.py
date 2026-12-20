#!/usr/bin/env python3
"""Assemble batch 299: trim part files (full lists) to 6+6 fame-first,
fix numbering alerts, write batch299.json (trimmed) + full archive.
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
parts = []
for f in ['data/batch299_partA.json', 'data/batch299_partB.json',
          'data/batch299_partC.json', 'data/batch299_partD.json',
          'data/batch299_partD2.json']:
    parts += json.load(open(f'{root}/{f}', encoding='utf-8'))
parts.sort(key=lambda r: r['n'])
assert [r['n'] for r in parts] == list(range(4851, 4867)), [r['n'] for r in parts]

# Fame-first trim: keep these names (all others in that side are dropped).
KEEP = {
    4852: {'talamid': {'جعفر بن ربيعة', 'زيد بن أسلم', 'القعقاع بن حكيم',
                       'أبو الخير مرثد بن عبد الله اليزني', 'يحيى بن سعيد الأنصاري',
                       'يزيد بن حديدة الأزدي'}},
    4855: {'shuyukh': {'عبد الله بن عباس', 'عبد الله بن عمر بن الخطاب',
                       'يعقوب مولى الحرقة', 'أبو سعيد الخدري',
                       'أبو سلمة بن عبد الرحمن', 'أبو هريرة'}},
    4857: {'shuyukh': {'سفيان بن عيينة', 'إسماعيل ابن علية',
                       'محمد بن فضيل بن غزوان', 'يزيد بن هارون',
                       'حاتم بن إسماعيل', 'عبد الله بن إدريس'},
            'talamid': {'البخاري', 'محمد بن سعد كاتب الواقدي',
                       'عبيد الله بن عبد الكريم الرازي', 'محمد بن إدريس الرازي',
                       'حنبل بن إسحاق بن حنبل', 'عباس بن محمد الدوري'}},
    4858: {'shuyukh': {'سفيان بن عيينة', 'بقية بن الوليد', 'الوليد بن مسلم',
                       'أبو بكر بن عياش', 'عبد الله بن إدريس', 'عيسى بن يونس'},
            'talamid': {'يحيى بن محمد بن صاعد', 'الحسين بن إسماعيل المحاملي',
                       'زكريا بن يحيى الساجي', 'محمد بن محمد بن سليمان الباغندي',
                       'عبد الله بن محمد بن ناجية', 'محمد بن هارون الروياني'}},
    4864: {'talamid': {'البخاري', 'أحمد بن إبراهيم الدورقي',
                       'عبد الله بن محمد بن أبي شيبة', 'عبد بن حميد',
                       'محمد بن عبد الله بن نمير', 'أبو كريب محمد بن العلاء'}},
    4865: {'shuyukh': {'وكيع بن الجراح', 'عيسى بن يونس', 'يزيد بن زريع',
                       'إبراهيم بن محمد الفزاري', 'عبيد الله بن عمرو الرقي',
                       'عمرو بن محمد العنقزي'},
            'talamid': {'أبو داود', 'أبو زرعة عبيد الله بن عبد الكريم الرازي',
                       'أبو حاتم محمد بن إدريس الرازي',
                       'عبد الله بن محمد بن أبي الدنيا', 'أحمد بن أبي خيثمة',
                       'أحمد بن عمرو بن أبي عاصم'}},
}
# (coordinator): 4863's numbering alert in part D is WRONG (says TK 4004,
# calling the live header 3405 a misprint). Live header governs: TK 3405.
for r in parts:
    for a in r['alerts']:
        if r['n'] == 4863 and a['name'] == 'ترقيم تراجم المزي والتقريب':
            a['note'] = ('رقم ترجمته في تهذيب الكمال 3405 ومدخله في التقريب 4054 '
                         'وصفحة إسلام ويب 4380 وصفحة الشاملة 280 والمدخل ناقص '
                         'الترجمة 649 وإسلام ويب ناقص الترجمة 975 بعد الكسور 218 '
                         'و219 و220 و221 وهي صفحات الإحالة 4376 و4377 و4378 و4379 '
                         'وكل الصفحات فتحت حيا في هذا التشغيل')
        if r['n'] == 4863 and a['name'] == 'صفحات الإحالة الجديدة':
            a['note'] = ('صفحة إسلام ويب 4376 وهي الكسر 218 رأسها عبد الرحمن السراج '
                         'هو ابن عبد الله تقدم وصفحة 4377 وهي الكسر 219 رأسها عبد '
                         'الرحمن ابن فلان عن أبي بردة هو ابن جابر تقدم وصفحة 4378 '
                         'وهي الكسر 220 رأسها عبد الرحمن المليكي هو ابن أبي بكر ابن '
                         'عبيد الله ابن أبي مليكة تقدم وصفحة 4379 وهي الكسر 221 '
                         'رأسها عبد الرحمن عن غالب ابن أبجر هو ابن معقل تقدم')
        if r['n'] == 4860 and a['name'] == 'ترقيم تراجم المزي والتقريب':
            # (coordinator): part C called the al-Asamm referral break 216;
            # it is 217 (216 is IW 4365, Ibn Yasar).
            a['note'] = a['note'].replace('وهي الكسر 216', 'وهي الكسر 217')

# (coordinator): 4856's chain used «عبد الرحمن بن يعمر الديلي» while the
# name field is «عبد الرحمن بن يعمر» — the chain must carry the name
# exactly (hi check; batch-8 precedent: unify the chain name with `name`).
for r in parts:
    if r['n'] == 4856 and r['chain'][0] == 'عبد الرحمن بن يعمر الديلي':
        r['chain'][0] = 'عبد الرحمن بن يعمر'

full = copy.deepcopy(parts)
trimmed = copy.deepcopy(parts)
for t, f in zip(trimmed, full):
    dropped = {}
    for kind in ('shuyukh', 'talamid'):
        keep = KEEP.get(t['n'], {}).get(kind)
        if keep is None:
            assert len(f[kind]) <= 6, (t['n'], kind, len(f[kind]))
            dropped[kind] = []
            continue
        assert set(keep) <= {x['name'] for x in f[kind]}, (t['n'], kind, 'keep not in full')
        dropped[kind] = [x['name'] for x in f[kind] if x['name'] not in keep]
        t[kind] = [x for x in f[kind] if x['name'] in keep]
        # preserve full-list order in the trimmed boxes
        order = {x['name']: i for i, x in enumerate(f[kind])}
        t[kind].sort(key=lambda x: order[x['name']])
        assert len(t[kind]) == 6, (t['n'], kind, len(t[kind]))
    # rewrite the trim alert in the TRIMMED record
    ns, nt = len(f['shuyukh']), len(f['talamid'])
    bits = []
    if dropped['shuyukh']:
        bits.append('قطعنا من الشيوخ ' + ' و'.join(dropped['shuyukh']))
    if dropped['talamid']:
        bits.append('قطعنا من التلاميذ ' + ' و'.join(dropped['talamid']))
    if bits:
        note = (f'{ns} شيخا و{nt} تلميذا عند المزي فأدرجنا {len(t["shuyukh"])} '
                f'و{len(t["talamid"])} و' + ' و'.join(bits))
    else:
        if ns == 0:
            note = f'لا شيخ مسمى في قائمة المزي وتلميذ واحد أدرج كاملا بلا قطع'
        else:
            note = f'{ns} شيخا و{nt} تلميذا عند المزي فأدرجوا كلهم بلا قطع'
    # replace any existing trim alert, else append
    t['alerts'] = [a for a in t['alerts'] if a['name'] not in
                   ('القائمتان وقطعهما', 'القائمتان')]
    t['alerts'].insert(1, {'name': 'القائمتان وقطعهما', 'note': note})
    # sanity: no non-thabit dropped; chain members kept (or documented exempt)
    for x in f['shuyukh'] + f['talamid']:
        if x['status'] != 'thabit':
            assert x['name'] in {y['name'] for y in t['shuyukh'] + t['talamid']}, \
                (t['n'], 'dropped non-thabit', x)
    boxes = {y['name'] for y in t['shuyukh'] + t['talamid']} | {t['name']}
    outside = [c for c in t['chain'] if c not in boxes]
    if outside:
        print(f"  {t['n']}: chain outside boxes (exempt, documented in alerts): {outside}")

json.dump(full, open(f'{root}/data/full_lists_archive/batch299_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(trimmed, open(f'{root}/data/batch299.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf - nt}; alerts {na}')
for t in trimmed:
    print(t['n'], t['name'], 'sh:', len(t['shuyukh']), 'ta:', len(t['talamid']),
          'chain:', len(t['chain']), 'hi:', t['hi'], 'aqran:', len(t.get('aqran', [])),
          'alerts:', len(t['alerts']))
print('ASSEMBLE299 OK')

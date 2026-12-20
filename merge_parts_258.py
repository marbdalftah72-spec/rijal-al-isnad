#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 258 parts A-D into data/batch258.json with 6+6 fame-first trim.
- Full (untrimmed) lists archived FIRST to data/full_lists_archive/batch258_full.json
- Trim selections (fame-first; chain members + the one mukhtalaf talmid always kept)
- «القائمتان كاملتان بلا قطع» alerts replaced by «القطع 6 زائد 6» alerts for
  trimmed narrators, with kept + dropped names spelled out
- «وفيات الصناديق» alerts regenerated from the TRIMMED lists (except 4204,
  whose alert already matches its kept selection exactly, incl. «وقيل 96»)
Usage: python3 merge_parts_258.py
"""
import json, copy, os

root = os.path.expanduser('~/workspace/rijal_isnad')
parts = []
for p in 'ABCD':
    parts += json.load(open(f'{root}/data/batch258_part{p}.json', encoding='utf-8'))
assert [r['n'] for r in parts] == list(range(4195, 4211)), [r['n'] for r in parts]

full = copy.deepcopy(parts)
json.dump(full, open(f'{root}/data/full_lists_archive/batch258_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
print('full archive written:', sum(len(r['shuyukh']) + len(r['talamid']) for r in full), 'relations')

# ---- fame-first trim selections (names, in box order) ----
KEEP = {
 4195: {'shuyukh': ['جويرية بن أسماء', 'حماد بن سلمة', 'داود بن نصير الطائي',
                    'شريك بن عبد الله النخعي', 'عبد الله بن المبارك', 'فضيل بن عياض'],
         'talamid': ['إسحاق بن موسى الأنصاري', 'الحسن بن علي بن عفان العامري',
                    'زكريا بن عدي', 'علي بن محمد الطنافسي',
                    'محمد بن إسماعيل بن سمرة الأحمسي', 'أبو كريب محمد بن العلاء']},
 4197: {'talamid': ['حبيب بن أبي ثابت', 'عبد الله بن أبي عمار', 'عمرو بن دينار',
                    'قتادة', 'محمد بن عبد الرحمن بن أبي ليلى', 'أبو الزبير المكي']},
 4198: {'shuyukh': ['بجير بن حمران', 'الحسن البصري', 'سيار مولى بني أمية',
                    'عباس الجريري', 'معاوية بن قرة', 'يزيد بن عبد الله بن الشخير'],
         'talamid': ['بشر بن المفضل', 'عبد الله بن المبارك', 'عبد الصمد بن عبد الوارث',
                    'موسى بن إسماعيل', 'أبو داود الطيالسي', 'أبو الوليد الطيالسي']},
 4200: {'shuyukh': ['طلق بن علي الحنفي', 'عبد الله بن عباس', 'عبد الله بن عمر بن الخطاب',
                    'عبد الرحمن بن علي بن شيبان', 'قيس بن طلق', 'محمد بن كعب القرظي'],
         'talamid': ['أيوب بن عتبة', 'جهضم بن عبد الله القيسي', 'عكرمة بن عمار',
                    'عمر بن جابر الحنفي', 'محمد بن جابر', 'ملازم بن عمرو']},
 4201: {'talamid': ['زيد بن الحباب', 'عبد الرحمن بن مهدي', 'عبيد بن عقيل الهلالي',
                    'أبو بكر الحنفي', 'أبو داود الطيالسي', 'أبو عامر العقدي']},
 4203: {'shuyukh': ['حماد بن أسامة', 'زياد بن الحسن بن فرات القزاز', 'عبد الله بن إدريس',
                    'محمد بن فضيل بن غزوان', 'محمد بن القاسم الأسدي', 'موسى بن عيسى القارئ الحناط'],
         'talamid': ['البخاري', 'مسلم بن الحجاج', 'الحسن بن سفيان',
                    'عبيد الله بن عبد الكريم الرازي', 'محمد بن عبد الله الحضرمي',
                    'موسى بن هارون الحافظ']},
 4204: {'shuyukh': ['بسر', 'خالد بن معدان', 'أبو أمامة صدي بن عجلان الباهلي',
                    'عبد الله بن بسر المازني', 'عمر بن عبد العزيز', 'أبو كبشة الأنماري'],
         'talamid': ['إسماعيل بن زكريا', 'إسماعيل بن عياش', 'أشعث بن سعيد السمان',
                    'صفوان بن عمرو', 'عبد الواحد بن واصل الحداد', 'يوسف بن خالد السمتي']},
 4205: {'shuyukh': ['حميد الطويل', 'سليمان الأعمش', 'عاصم بن بهدلة',
                    'محمد بن مسلم بن شهاب الزهري', 'يحيى بن أبي كثير', 'أبو إسحاق السبيعي']},
 4208: {'shuyukh': ['حميد الطويل', 'سعيد بن أبي عروبة', 'عبد الله بن عون',
                    'مبارك بن فضالة', 'هشام بن حسان', 'هشام الدستوائي'],
         'talamid': ['أحمد بن حنبل', 'إسحاق بن منصور الكوسج', 'الحسن بن عرفة',
                    'عبد الله بن محمد بن أبي شيبة', 'علي ابن المديني', 'قتيبة بن سعيد']},
 4209: {'shuyukh': ['بكر بن عبد الله المزني', 'الحسن البصري', 'حميد بن هلال',
                    'عبيد الله بن العيزار', 'عطاء بن أبي ميمونة', 'محمد بن سيرين'],
         'talamid': ['بهز بن أسد', 'حبان بن هلال', 'عبد الرحمن بن مهدي',
                    'عفان بن مسلم', 'مسلم بن إبراهيم', 'موسى بن إسماعيل']},
}

WORDS = {1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة', 6: 'ستة',
         7: 'سبعة', 9: 'تسعة', 10: 'عشرة', 11: 'أحد عشر', 12: 'اثنا عشر',
         15: 'خمسة عشر', 17: 'سبعة عشر', 18: 'ثمانية عشر', 23: 'ثلاثة وعشرون',
         41: 'واحد وأربعون', 47: 'سبعة وأربعون'}
def w(n):
    return WORDS[n]

def join_names(names):
    return ' و'.join(names)

def trim_alert(r, f):
    """Build the «القطع 6 زائد 6» alert note from full vs trimmed lists."""
    bits = []
    for kind, label_s, label_p in (('shuyukh', 'شيخا', 'شيوخ'), ('talamid', 'تلميذا', 'تلاميذ')):
        fn = [x['name'] for x in f[kind]]
        tn = [x['name'] for x in r[kind]]
        if len(fn) <= 6:
            bits.append(f'{w(len(fn))} {label_s} وهم {join_names(tn)} أدرجوا كاملين بلا قطع')
        else:
            dropped = [x for x in fn if x not in tn]
            bits.append(f'{w(len(fn))} {label_s} قطعت قائمتهم إلى ستة بالأشهر وهم {join_names(tn)}، والمسقطون {w(len(dropped))} وهم {join_names(dropped)}')
    return '، و'.join(bits)

PREFIX = 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'
def deaths_note(r):
    parts = []
    for x in r['shuyukh'] + r['talamid']:
        d = x['death']
        if d.startswith('ت '):
            d = d[2:]
        parts.append(f"وفاة {x['name']} {d}")
    return PREFIX + '، و' + '، و'.join(parts)

trimmed = copy.deepcopy(parts)
for t, f in zip(trimmed, full):
    keep = KEEP.get(t['n'], {})
    for kind in ('shuyukh', 'talamid'):
        if kind in keep:
            wanted = keep[kind]
            assert len(wanted) == 6, (t['n'], kind, len(wanted))
            by_name = {x['name']: x for x in f[kind]}
            assert set(wanted) <= set(by_name), (t['n'], kind, set(wanted) - set(by_name))
            t[kind] = [by_name[nm] for nm in wanted]
            # chain members + non-thabit must survive the trim
            for c in t['chain']:
                if c in {x['name'] for x in f[kind]}:
                    assert c in wanted, (t['n'], 'chain member dropped', c)
            for x in f[kind]:
                if x['status'] != 'thabit':
                    assert x['name'] in wanted, (t['n'], 'non-thabit dropped', x['name'])
    # replace the «القائمتان كاملتان بلا قطع» alert when any trim happened
    if keep:
        new_note = trim_alert(t, f)
        replaced = False
        for a in t['alerts']:
            if a['name'] == 'القائمتان كاملتان بلا قطع':
                a['name'] = 'القطع 6 زائد 6'
                a['note'] = new_note
                replaced = True
        assert replaced, (t['n'], 'no full-lists alert to replace')
        # regenerate deaths alert from trimmed lists (4204 already matches; keep it verbatim incl. «وقيل 96»)
        if t['n'] != 4204:
            for a in t['alerts']:
                if a['name'] == 'وفيات الصناديق':
                    if t['n'] == 4205:
                        # جعفر بن برقان: death disputed (150 vs 154) — keep the researcher's note
                        kept = [x for x in t['shuyukh'] + t['talamid'] if x['name'] != 'جعفر بن برقان']
                        pp = []
                        for x in kept:
                            d = x['death'][2:] if x['death'].startswith('ت ') else x['death']
                            pp.append(f"وفاة {x['name']} {d}")
                        a['note'] = PREFIX + '، و' + '، و'.join(pp) + '، ووفاة جعفر بن برقان غير مذكورة لخلاف 150 مقابل 154'
                    else:
                        a['note'] = deaths_note(t)
    # 4195: fix the talamid-count alert wording (was «أدرجوا كاملين بلا قطع»)
    if t['n'] == 4195:
        for a in t['alerts']:
            if a['name'] == 'عدد التلاميذ 18 لا 19':
                a['note'] = a['note'].replace('فأدرجوا ثمانية عشر كاملين بلا قطع',
                                              'فأدرجوا ثمانية عشر في القائمة الكاملة قبل القطع إلى ستة بالأشهر')
    # 4209: peer clause lives in its own alert; trim alert above already replaced the full-lists one

json.dump(trimmed, open(f'{root}/data/batch258.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch258.json written: 16 narrators; full {nf} -> trimmed {nt}; dropped {nf - nt}')
for t, f in zip(trimmed, full):
    print(t['n'], 'S', len(f['shuyukh']), '->', len(t['shuyukh']), '| T', len(f['talamid']), '->', len(t['talamid']))
print('MERGE258 DONE')

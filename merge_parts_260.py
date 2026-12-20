#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 260 parts A-E into data/batch260.json with 6+6 fame-first trim.
- Full (untrimmed) lists archived FIRST to data/full_lists_archive/batch260_full.json
- Trim selections (fame-first; chain members always kept; all statuses thabit
  except the documented non-thabit, which are always kept)
- «القائمتان كاملتان بلا قطع» alerts replaced by «القطع 6 زائد 6» alerts for
  trimmed narrators, with kept + dropped names spelled out
- «وفيات الصناديق» alerts regenerated from the TRIMMED lists
- Coordinator notes: 4230 live count is 19+15 (scout said 21+17 from the
  header summary; the live page governs); 4231 has 8 talamid (scout missed
  محمد بن يعقوب الزبيري); 4238's «والبصريون» is a group label, dropped by trim.
Usage: python3 merge_parts_260.py
"""
import json, copy, os

root = os.path.expanduser('~/workspace/rijal_isnad')
parts = []
for p in 'ABCDE':
    parts += json.load(open(f'{root}/data/batch260_part{p}.json', encoding='utf-8'))
assert [r['n'] for r in parts] == list(range(4227, 4243)), [r['n'] for r in parts]

full = copy.deepcopy(parts)
json.dump(full, open(f'{root}/data/full_lists_archive/batch260_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
print('full archive written:', sum(len(r['shuyukh']) + len(r['talamid']) for r in full), 'relations')

# ---- fame-first trim selections (names, in box order) ----
KEEP = {
 4227: {'shuyukh': ['جرير بن عبد الحميد', 'عبد الله بن المبارك',
                    'يحيى بن الضريس', 'حكام بن سلم الرازي',
                    'أبو تميلة يحيى بن واضح', 'عكرمة بن إبراهيم'],
         'talamid': ['يوسف بن موسى القطان', 'أحمد بن أبي سريج',
                    'علي بن شهاب', 'محمد بن بكير',
                    'أبو هارون محمد بن خالد', 'موسى بن سفيان']},
 4230: {'shuyukh': ['عبد الملك بن جريج', 'عبد الله بن عبد الله بن إنسان',
                    'عبيد الله بن عمر العمري', 'يونس بن يزيد',
                    'ثور بن يزيد', 'موسى بن عبيدة'],
         'talamid': ['أحمد بن حنبل', 'محمد بن إدريس الشافعي',
                    'إسحاق بن راهويه', 'قتيبة بن سعيد',
                    'عبد الله بن الزبير الحميدي', 'أبو قدامة عبيد الله بن سعيد']},
 4231: {'talamid': ['وكيع بن الجراح', 'نعيم بن حماد',
                    'هشام بن عمار', 'إبراهيم بن موسى الفراء',
                    'عبد الله بن الزبير الحميدي', 'محمد بن مهران']},
 4232: {'shuyukh': ['عبد الله بن عباس', 'عبد الله بن مسعود',
                    'المطلب بن أبي وداعة', 'عمر بن الخطاب',
                    'عثمان بن عفان', 'علي بن أبي طالب'],
         'talamid': ['عمر بن عبد العزيز', 'محمد بن مسلم بن شهاب الزهري',
                    'سليمان بن يسار', 'أبو سلمة بن عبد الرحمن',
                    'أبو إسحاق عمرو بن عبد الله السبيعي', 'عبد الملك بن عمير']},
 4233: {'shuyukh': ['أنس بن مالك', 'عبد الله بن عباس',
                    'عبد الله بن عمر بن الخطاب', 'أبو هريرة',
                    'عائشة', 'زيد بن أرقم'],
         'talamid': ['أيوب السختياني', 'خالد الحذاء',
                    'عاصم الأحول', 'يوسف بن عبد الله بن الحارث',
                    'المنهال بن عمرو الأسدي', 'يحيى بن أبي إسحاق الحضرمي']},
 4235: {'shuyukh': ['عبد الله بن مسعود', 'عبد الله بن عمرو',
                    'جندب بن عبد الله', 'طليق بن قيس',
                    'زهير بن الأقمر', 'أبو كثير الزبيدي']},
 4237: {'shuyukh': ['سعيد بن جبير', 'عامر الشعبي',
                    'طاوس بن كيسان', 'عطاء بن أبي رباح',
                    'أبو جعفر محمد بن علي بن الحسين', 'حبيب بن أبي ثابت'],
         'talamid': ['سفيان الثوري', 'عبد الله بن المبارك',
                    'وكيع بن الجراح', 'أبو نعيم الفضل بن دكين',
                    'عبد الله بن نمير', 'قبيصة بن عقبة']},
 4238: {'talamid': ['عفان بن مسلم', 'أبو داود الطيالسي',
                    'موسى بن إسماعيل', 'عبد الله بن رجاء الغداني',
                    'عبيد الله بن محمد بن عائشة', 'أبو عبد الرحمن المقرئ']},
 4239: {'shuyukh': ['الحسن بن الحسن بن علي بن أبي طالب',
                    'عبد الله بن جعفر بن أبي طالب',
                    'عكرمة مولى ابن عباس',
                    'فاطمة بنت الحسين بن علي بن أبي طالب',
                    'إبراهيم بن محمد بن طلحة بن عبيد الله',
                    'أبو بكر بن محمد بن عمرو بن حزم'],
         'talamid': ['مالك بن أنس', 'سفيان الثوري',
                    'إسماعيل بن علية',
                    'أبو بكر بن حفص بن عمر بن سعد بن أبي وقاص',
                    'عبد العزيز بن محمد الدراوردي', 'ليث بن أبي سليم']},
 4241: {'shuyukh': ['الحسن البصري', 'إبراهيم النخعي',
                    'عامر الشعبي', 'سعيد بن جبير',
                    'أبو إسحاق السبيعي', 'الحكم بن عتيبة']},
 4242: {'shuyukh': ['عبد الله بن حسن بن حسن بن علي بن أبي طالب',
                    'أنس بن مالك', 'عبد الله بن عمر بن الخطاب',
                    'عروة بن الزبير', 'محمد بن مسلم بن شهاب الزهري',
                    'أبو سلمة بن عبد الرحمن'],
         'talamid': ['شعبة بن الحجاج', 'عبد الملك بن جريج',
                    'مسعر بن كدام', 'منصور بن المعتمر',
                    'زيد بن أبي أنيسة', 'عبد الرحمن بن عبد الله المسعودي']},
}

WORDS = {1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة', 6: 'ستة',
         7: 'سبعة', 8: 'ثمانية', 9: 'تسعة', 10: 'عشرة', 11: 'أحد عشر',
         12: 'اثنا عشر', 13: 'ثلاثة عشر', 14: 'أربعة عشر', 15: 'خمسة عشر',
         16: 'ستة عشر', 17: 'سبعة عشر', 18: 'ثمانية عشر', 19: 'تسعة عشر',
         22: 'اثنان وعشرون', 23: 'ثلاثة وعشرون', 24: 'أربعة وعشرون',
         29: 'تسعة وعشرون', 30: 'ثلاثون', 34: 'أربعة وثلاثون',
         36: 'ستة وثلاثون', 40: 'أربعون', 41: 'واحد وأربعون',
         47: 'سبعة وأربعون'}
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
        for a in t['alerts']:
            if a['name'] == 'وفيات الصناديق':
                a['note'] = deaths_note(t)

json.dump(trimmed, open(f'{root}/data/batch260.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch260.json written: 16 narrators; full {nf} -> trimmed {nt}; dropped {nf - nt}')
for t, f in zip(trimmed, full):
    print(t['n'], 'S', len(f['shuyukh']), '->', len(t['shuyukh']), '| T', len(f['talamid']), '->', len(t['talamid']))
print('MERGE260 DONE')

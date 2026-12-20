#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge batch 259 parts A-E into data/batch259.json with 6+6 fame-first trim.
- Full (untrimmed) lists archived FIRST to data/full_lists_archive/batch259_full.json
- Trim selections (fame-first; chain members always kept; all statuses thabit)
- «القائمتان كاملتان بلا قطع» alerts replaced by «القطع 6 زائد 6» alerts for
  trimmed narrators, with kept + dropped names spelled out
- «وفيات الصناديق» alerts regenerated from the TRIMMED lists
- Coordinator fix 1: 4211 chain[0] unified to the full box name
  «أمية بن عبد الله بن خالد بن أسيد» (researcher wrote the short form in the
  chain; the box holds the full name) — chain_title unified likewise.
Usage: python3 merge_parts_259.py
"""
import json, copy, os

root = os.path.expanduser('~/workspace/rijal_isnad')
parts = []
for p in 'ABCDE':
    parts += json.load(open(f'{root}/data/batch259_part{p}.json', encoding='utf-8'))
assert [r['n'] for r in parts] == list(range(4211, 4227)), [r['n'] for r in parts]

full = copy.deepcopy(parts)
json.dump(full, open(f'{root}/data/full_lists_archive/batch259_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
print('full archive written:', sum(len(r['shuyukh']) + len(r['talamid']) for r in full), 'relations')

# ---- fame-first trim selections (names, in box order) ----
KEEP = {
 4215: {'shuyukh': ['جابر بن زيد', 'الحسن البصري', 'عطية العوفي',
                    'عمر بن عبد العزيز', 'قتادة بن دعامة', 'نافع مولى ابن عمر']},
 4219: {'shuyukh': ['سفيان بن عيينة', 'مالك بن أنس', 'عبد الله بن المبارك',
                    'عبد الله بن بكر السهمي', 'حماد بن زيد', 'هشيم بن بشير'],
         'talamid': ['أبو حاتم محمد بن إدريس الرازي', 'أبو زرعة عبيد الله بن عبد الكريم الرازي',
                    'الحسن بن سفيان', 'محمد بن إسحاق الثقفي السراج',
                    'محمد بن عبد الوهاب بن حبيب الفراء', 'محمد بن أيوب بن يحيى بن الضريس']},
 4222: {'shuyukh': ['عبد الله بن المبارك', 'سفيان بن عيينة', 'عيسى بن يونس',
                    'إسماعيل بن عياش', 'عبيد الله بن عمرو الرقي', 'معتمر بن سليمان'],
         'talamid': ['أبو حاتم محمد بن إدريس الرازي', 'محمد بن يحيى الذهلي',
                    'عبد الله بن عبد الرحمن الدارمي', 'أبو زرعة عبد الرحمن بن عمرو الدمشقي',
                    'محمد بن إسحاق الصاغاني', 'إبراهيم بن يعقوب الجوزجاني']},
 4224: {'shuyukh': ['سفيان بن عيينة', 'وكيع بن الجراح', 'عبد الله بن نمير',
                    'معن بن عيسى', 'عقبة بن خالد السكوني', 'إسحاق بن يوسف الأزرق'],
         'talamid': ['مسلم', 'أبو داود', 'أحمد بن عمرو بن عبد الخالق البزار',
                    'جعفر بن محمد الفريابي', 'علي بن الحسين بن الجنيد الرازي',
                    'القاسم بن زكريا المطرز']},
 4225: {'shuyukh': ['شعبة بن الحجاج', 'أبو جعفر الرازي', 'عبد الملك بن جريج',
                    'عكرمة بن عمار اليمامي', 'قيس بن الربيع',
                    'عبد الرحمن بن عبد الله المسعودي'],
         'talamid': ['محمد بن عيسى بن الطباع', 'إبراهيم بن موسى الفراء',
                    'إسماعيل بن إبراهيم الهذلي', 'علي بن مهران',
                    'يحيى بن المغيرة الرازي', 'محمد بن عبد الله بن أبي جعفر الرازي']},
}

WORDS = {1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة', 6: 'ستة',
         7: 'سبعة', 8: 'ثمانية', 9: 'تسعة', 10: 'عشرة', 11: 'أحد عشر',
         12: 'اثنا عشر', 13: 'ثلاثة عشر', 14: 'أربعة عشر', 15: 'خمسة عشر',
         16: 'ستة عشر', 17: 'سبعة عشر', 18: 'ثمانية عشر', 19: 'تسعة عشر',
         22: 'اثنان وعشرون', 23: 'ثلاثة وعشرون', 29: 'تسعة وعشرون',
         30: 'ثلاثون', 36: 'ستة وثلاثون', 41: 'واحد وأربعون', 47: 'سبعة وأربعون'}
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
    # Coordinator fix 1: 4211 chain member name unified to the full box name
    if t['n'] == 4211:
        assert t['chain'][0] == 'أمية بن عبد الله بن خالد'
        t['chain'][0] = 'أمية بن عبد الله بن خالد بن أسيد'
        t['chain_title'] = t['chain_title'].replace(
            'أمية بن عبد الله بن خالد إلى', 'أمية بن عبد الله بن خالد بن أسيد إلى')

json.dump(trimmed, open(f'{root}/data/batch259.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1, sort_keys=True)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'batch259.json written: 16 narrators; full {nf} -> trimmed {nt}; dropped {nf - nt}')
for t, f in zip(trimmed, full):
    print(t['n'], 'S', len(f['shuyukh']), '->', len(t['shuyukh']), '| T', len(f['talamid']), '->', len(t['talamid']))
print('MERGE259 DONE')

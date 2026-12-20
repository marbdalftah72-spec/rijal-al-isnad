#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild batch 359 on the CORRECTED composition (coordinator's correction,
2026-12-06 ~04:55 EET): 16 new 5812-5827; entry 5329 WRITTEN as 5825 (ruling
04:55 EET); old 5825-5826 shift +1 to 5826-5827; old 5827 (entry 5333) REMOVED
to batch 360 (first new 5828). Deferral #196 FREED; next deferral stays #196;
active name-deferrals 193. Merged pair stays _5827; total 11,490 pp / 5,743.

Reads data/batch359.json + data/full_lists_archive/batch359_full.json,
writes them back with the same dump style (ensure_ascii=False, indent=1).
Also prints the recomputed counts for the audit rewrite.
"""
import json, sys

ROOT = '/home/hatch/workspace/rijal_isnad'

def load(p):
    return json.load(open(p, encoding='utf-8'))

trimmed = load(f'{ROOT}/data/batch359.json')
full = load(f'{ROOT}/data/full_lists_archive/batch359_full.json')

# --- sanity: old state ---
assert [r['n'] for r in trimmed] == list(range(5812, 5828)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(5812, 5828))
fmap = {r['n']: r for r in full}
assert fmap[5827]['entry'] == 5333
assert fmap[5825]['entry'] == 5330
assert fmap[5826]['entry'] == 5332
assert fmap[5824]['entry'] == 5328
old5827 = [r for r in trimmed if r['n'] == 5827][0]
assert old5827['name'] == 'عيسى بن موسى المدني'
assert fmap[5812]['entry'] == 5314

# --- 5329 record (built from tmp/359/body_5770.txt, read live by the
# coordinator; Shamela 367 line 3; norm text line 10276; box deaths from the
# book's register: إبراهيم التيمي ت 92 هـ (24 uses), عامر الشعبي ت 103 هـ
# (302 uses, dominant), عمر بن عبد العزيز ت 101 هـ (190 uses),
# سفيان الثوري ت 161 هـ (1115 uses)) ---
rec5329 = {
    'n': 5825,
    'name': 'عيسى بن المغيرة التميمي الحراني أبو شهاب الكوفي',
    'full': 'عيسى ابن المغيرة التميمي الحراني بفتح المهملة وبراء ثقيلة كوفي يكنى أبا شهاب مقبول من السادسة تمييز',
    'rank': 'مقبول',
    'tabaqa': 'السادسة',
    'birth': 'غير مذكورة',
    'age': 'غير مذكورة',
    'death': 'غير مذكورة',
    'city': 'الكوفة',
    'kunya': 'أبو شهاب',
    'places': ['الكوفة، بلده'],
    'gauge': 0,
    'hi': 1,
    'aqran': [],
    'chain': ['إبراهيم التيمي', 'عيسى بن المغيرة التميمي الحراني أبو شهاب الكوفي', 'سفيان الثوري'],
    'chain_title': 'سلسلة روايته عن إبراهيم التيمي إلى سفيان الثوري',
    'jarh': 'ذكره ابن حبان في كتاب الثقات',
    'hadith': 'لا رواية له في الكتب الستة ولم يرد في ترجمته عند المزي حديث بنصه',
    'alerts': [
        {'name': 'كتب جديدا رغم تصريح رأس ترجمته بالتمييز',
         'note': 'رأس ترجمته 4660 عند المزي مصرح فيه بلفظ تمييز ويختمها بقوله ذكرناه للتمييز بينهما ولا رمز له في الكتب الستة ورمز التقريب له تمييز فقط، لكن المنسق فتح الرأس والمتن حيا على إسلام ويب 5770 فإذا المتن يحمل قائمتي الرواية معا ثلاثة شيوخ وتلميذا وذكر ابن حبان في الثقات، ومدخله في التقريب يعطي الرتبة والطبقة مقبول من السادسة، فالاختبار الحاسم في حكم المنسق للدفعة 355، وجود قائمتي الرواية معا، متحقق هنا على سابقة 5236 كتب على 1 زائد 1 وسابقة 5299 كتب على 2 زائد 1، فكتب جديدا ولا يؤجل، وانشقاق الهجاء موثق فالمزي يكتبها الحرامي بالراء المهملة والتقريب الحراني'},
        {'name': 'ترقيم تراجم المزي والتقريب',
         'note': 'ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي 4660 وإسلام ويب 5770 والشاملة ص 367، فالفرق مدخل التقريب ناقص الترجمة 669، وإسلام ويب يساوي الترجمة زائد 1110، وقبله المدخل 5328 مادة هذه الدفعة، وبعده المدخل 5330 مادة هذه الدفعة، وكل الصفحات فتحت حيا عند التجميع'},
        {'name': 'القائمتان',
         'note': 'القائمتان عند المزي 3 من الشيوخ و1 من التلاميذ فأدرجوا جميعا بلا قطع'},
        {'name': 'وفيات الصناديق',
         'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'},
    ],
    'shuyukh': [
        {'name': 'إبراهيم التيمي', 'death': 'ت 92 هـ', 'status': 'thabit'},
        {'name': 'عامر الشعبي', 'death': 'ت 103 هـ', 'status': 'thabit'},
        {'name': 'عمر بن عبد العزيز', 'death': 'ت 101 هـ', 'status': 'thabit'},
    ],
    'talamid': [
        {'name': 'سفيان الثوري', 'death': 'ت 161 هـ', 'status': 'thabit'},
    ],
}

def num_alert(rec, name):
    for a in rec['alerts']:
        if a['name'] == name:
            return a
    raise KeyError((rec['n'], name))

# numbering-alert fixes (same text in trimmed and full files — assert first)
FIXES = [
    (5824, 'المدخل 5329 مؤجل بالاسم 196', 'المدخل 5329 مادة هذه الدفعة'),
    (5825, 'المدخل 5329 مؤجل بالاسم 196', 'المدخل 5329 مادة هذه الدفعة'),
    (5826, 'المدخل 5333 مادة هذه الدفعة', 'المدخل 5333 مادة الدفعة 360'),
]
for n, old, new in FIXES:
    for dataset in (trimmed, full):
        rec = [r for r in dataset if r['n'] == n][0]
        a = num_alert(rec, 'ترقيم تراجم المزي والتقريب')
        assert a['note'].count(old) == 1, (n, old, a['note'])
        a['note'] = a['note'].replace(old, new)
    # trimmed and full numbering alerts must stay identical
    ta = num_alert([r for r in trimmed if r['n'] == n][0], 'ترقيم تراجم المزي والتقريب')
    fa = num_alert([r for r in full if r['n'] == n][0], 'ترقيم تراجم المزي والتقريب')
    assert ta['note'] == fa['note'], n

def rebuild(dataset, is_full):
    out = []
    for r in dataset:
        if r['n'] == 5827:
            continue  # entry 5333 -> batch 360
        if r['n'] >= 5825:
            r = dict(r)
            r['n'] = r['n'] + 1
        out.append(r)
    rec = dict(rec5329)
    if is_full:
        # full-archive records keep keys in alphabetical order, with 'entry'
        # after 'death' (same order as the 358 rebuild's new record)
        keys = sorted(list(rec5329.keys()) + ['entry'])
        rec = {k: (5329 if k == 'entry' else rec5329[k]) for k in keys}
    out.append(rec)
    out.sort(key=lambda x: x['n'])
    assert [x['n'] for x in out] == list(range(5812, 5828)), [x['n'] for x in out]
    return out

new_trimmed = rebuild(trimmed, False)
new_full = rebuild(full, True)

# full-archive records keep their 'entry' values (unchanged by renumbering)
assert [x['entry'] for x in new_full] == [5314, 5316, 5317, 5318, 5319, 5320, 5322, 5323, 5324, 5325, 5326, 5327, 5328, 5329, 5330, 5332]

json.dump(new_trimmed, open(f'{ROOT}/data/batch359.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(new_full, open(f'{ROOT}/data/full_lists_archive/batch359_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# --- recomputed counts (printed for the audit; jarh/hadith classified
# by reading the fields, not copied) ---
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in new_full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in new_trimmed)
na = sum(len(r['alerts']) for r in new_trimmed)
def status_split(recs):
    from collections import Counter
    c = Counter()
    for r in recs:
        for x in r['shuyukh'] + r['talamid']:
            c[x['status']] += 1
    return dict(c)
print('full relations:', nf)
print('box relations:', nt, status_split(new_trimmed))
print('dropped:', nf - nt)
print('alerts:', na)
print('trim (full->box) per record:')
for t, f in zip(new_trimmed, new_full):
    print(' ', t['n'], 'shuyukh', len(f['shuyukh']), '->', len(t['shuyukh']),
          '| talamid', len(f['talamid']), '->', len(t['talamid']))
print('jarh fields:')
for r in new_trimmed:
    print(' ', r['n'], '|', r['jarh'][:60])
print('hadith fields:')
for r in new_trimmed:
    print(' ', r['n'], '|', r['hadith'][:70])
print('deaths:', [(r['n'], r['death']) for r in new_trimmed if r['death'] != 'غير مذكورة'])
from collections import Counter
print('cities:', Counter(r['city'] for r in new_trimmed))
print('kunyas:', [(r['n'], r['kunya']) for r in new_trimmed if r['kunya'] != 'غير مذكورة'])
print('REBUILD359 OK')

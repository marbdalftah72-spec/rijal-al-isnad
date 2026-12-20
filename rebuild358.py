#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild batch 358 on the CORRECTED composition (coordinator's correction,
2026-12-06 ~04:05 EET): 16 new 5796-5811; entry 5299 WRITTEN as 5799 (ruling
03:56 EET); old 5799-5810 shift +1 to 5800-5811; old 5811 (entry 5314) REMOVED
to batch 359 (first new 5812). Deferral #196 FREED; next deferral stays #196;
active name-deferrals 193. Merged pair stays _5811; total 11,458 pp / 5,727.

Reads data/batch358.json + data/full_lists_archive/batch358_full.json,
writes them back with the same dump style (ensure_ascii=False, indent=1).
Also prints the recomputed counts for the audit rewrite.
"""
import json, sys

ROOT = '/home/hatch/workspace/rijal_isnad'

def load(p):
    return json.load(open(p, encoding='utf-8'))

trimmed = load(f'{ROOT}/data/batch358.json')
full = load(f'{ROOT}/data/full_lists_archive/batch358_full.json')

# --- sanity: old state ---
assert [r['n'] for r in trimmed] == list(range(5796, 5812)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(5796, 5812))
fmap = {r['n']: r for r in full}
assert fmap[5811]['entry'] == 5314
assert fmap[5799]['entry'] == 5301
assert fmap[5810]['entry'] == 5313
old5811 = [r for r in trimmed if r['n'] == 5811][0]
assert old5811['name'] == 'عيسى بن عمر الأسدي الهمداني أبو عمر الكوفي القارئ'
assert fmap[5798]['entry'] == 5298

# --- 5299 record (built from tmp/358/body_5736.txt, read live by the
# coordinator; Shamela 365 line 4; box deaths from the book's unified
# register: السائب بن يزيد ت 91 هـ, فليح الشماسي غير مذكورة,
# إبراهيم بن المنذر الحزامي ت 236 هـ) ---
rec5299 = {
    'n': 5799,
    'name': 'عيسى بن شعيب بن ثوبان الديلي المدني',
    'full': 'عيسى ابن شعيب ابن ثوبان الديلي بكسر الدال بعدها تحتانية المدني فيه لين من الخامسة تمييز',
    'rank': 'فيه لين',
    'tabaqa': 'الخامسة',
    'birth': 'غير مذكورة',
    'age': 'غير مذكورة',
    'death': 'غير مذكورة',
    'city': 'المدينة',
    'kunya': 'غير مذكورة',
    'places': [],
    'gauge': 0,
    'hi': 1,
    'aqran': [],
    'chain': ['السائب بن يزيد', 'عيسى بن شعيب بن ثوبان الديلي المدني', 'إبراهيم بن المنذر الحزامي'],
    'chain_title': 'سلسلة روايته عن السائب بن يزيد إلى إبراهيم بن المنذر الحزامي',
    'jarh': 'ذكره ابن حبان في كتاب الثقات',
    'hadith': 'لا رواية له في الكتب الستة ولم يرد في ترجمته عند المزي حديث بنصه',
    'alerts': [
        {'name': 'كتب جديدا رغم تصريح رأس ترجمته بالتمييز',
         'note': 'رأس ترجمته 4630 عند المزي مصرح فيه بلفظ تمييز ويختمها بقوله ذكرناه للتمييز بينهما ولا رمز له في الكتب الستة ورمز التقريب له تمييز فقط، لكن المنسق فتح الرأس والمتن حيا على إسلام ويب 5736 فإذا المتن يحمل قائمتي الرواية معا شيخين وتلميذا وذكر ابن حبان في الثقات، ومدخله في التقريب يعطي الرتبة والطبقة فيه لين من الخامسة، فالاختبار الحاسم في حكم المنسق للدفعة 355، وجود قائمتي الرواية معا، متحقق هنا على سابقة 5236 كتب على 1 زائد 1، فكتب جديدا ولا يؤجل'},
        {'name': 'ترقيم تراجم المزي والتقريب',
         'note': 'ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي 4630 وإسلام ويب 5736 والشاملة ص 365، فالفرق مدخل التقريب ناقص الترجمة 669، وإسلام ويب يساوي الترجمة زائد 1106، وقبله المدخل 5298 مادة هذه الدفعة، وبعده المدخل 5300 مغطى بالسجل 617، وكل الصفحات فتحت حيا عند التجميع'},
        {'name': 'القائمتان',
         'note': 'القائمتان عند المزي 2 من الشيوخ و1 من التلاميذ فأدرجوا جميعا بلا قطع'},
        {'name': 'وفيات الصناديق',
         'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'},
    ],
    'shuyukh': [
        {'name': 'السائب بن يزيد', 'death': 'ت 91 هـ', 'status': 'thabit'},
        {'name': 'فليح الشماسي', 'death': 'غير مذكورة', 'status': 'thabit'},
    ],
    'talamid': [
        {'name': 'إبراهيم بن المنذر الحزامي', 'death': 'ت 236 هـ', 'status': 'thabit'},
    ],
}

def num_alert(rec, name):
    for a in rec['alerts']:
        if a['name'] == name:
            return a
    raise KeyError((rec['n'], name))

# numbering-alert fixes (same text in trimmed and full files — assert first)
FIXES = [
    (5798, 'المدخل 5299 مؤجل بالاسم 196', 'المدخل 5299 مادة هذه الدفعة'),
    (5799, 'المدخل 5299 المؤجل بالاسم 196', 'المدخل 5299 مادة هذه الدفعة'),
    (5810, 'المدخل 5314 مادة هذه الدفعة', 'المدخل 5314 مادة الدفعة 359'),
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
        if r['n'] == 5811:
            continue  # entry 5314 -> batch 359
        if r['n'] >= 5799:
            r = dict(r)
            r['n'] = r['n'] + 1
        out.append(r)
    rec = dict(rec5299)
    if is_full:
        # full-archive records keep keys in alphabetical order, with 'entry'
        # after 'death' (same order as the other 15 full records)
        keys = sorted(list(rec5299.keys()) + ['entry'])
        rec = {k: (5299 if k == 'entry' else rec5299[k]) for k in keys}
    out.append(rec)
    out.sort(key=lambda x: x['n'])
    assert [x['n'] for x in out] == list(range(5796, 5812)), [x['n'] for x in out]
    return out

new_trimmed = rebuild(trimmed, False)
new_full = rebuild(full, True)

# full-archive records keep their 'entry' values (unchanged by renumbering)
assert [x['entry'] for x in new_full] == [5295, 5296, 5298, 5299, 5301, 5302, 5303, 5304, 5305, 5306, 5307, 5308, 5309, 5310, 5311, 5313]

json.dump(new_trimmed, open(f'{ROOT}/data/batch358.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(new_full, open(f'{ROOT}/data/full_lists_archive/batch358_full.json', 'w', encoding='utf-8'),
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
print('REBUILD358 OK')

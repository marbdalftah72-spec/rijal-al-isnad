#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild batch 364 on the CORRECTED composition (coordinator's ruling,
2026-12-06 08:15 EET, at the end of PROGRESS.md): entries 5415 and 5424
WRITTEN as new (5899 and 5907) on the two-lists test (ruling 355/359);
deferrals #196/#197 FREED; next deferral stays #196; active
name-deferrals 193. Old 5899-5905 shift +1; old 5906 (entry 5425) and
old 5907 (entry 5427) REMOVE to batch 365 (seed file written here).
Break #345 (TK 4757, IW 5869, after entry 5425) stays OUTSIDE this
batch - no numbering note in 364 mentions it.

Reads data/batch364.json + data/full_lists_archive/batch364_full.json,
writes them back with the same dump style (ensure_ascii=False, indent=1).
Backs the old composition up first to tmp/364/batch364_old_composition.json
and writes the two outgoing records to tmp/364/batch365_seed_5425_5427.json.
"""
import json, os

ROOT = '/home/hatch/workspace/rijal_isnad'

def load(p):
    return json.load(open(p, encoding='utf-8'))

trimmed = load(f'{ROOT}/data/batch364.json')
full = load(f'{ROOT}/data/full_lists_archive/batch364_full.json')

# --- sanity: old state ---
assert [r['n'] for r in trimmed] == list(range(5892, 5908)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(5892, 5908))
fmap = {r['n']: r for r in full}
assert [r['entry'] for r in full] == [5408, 5409, 5410, 5411, 5412, 5413, 5414,
                                      5416, 5417, 5418, 5420, 5421, 5422, 5423,
                                      5425, 5427]
assert fmap[5906]['name'] == 'فضة أبو مودود البصري'
assert fmap[5907]['name'] == 'فضيل بن سليمان النميري البصري'
assert fmap[5898]['entry'] == 5414
assert fmap[5899]['entry'] == 5416
assert fmap[5905]['entry'] == 5423

# --- 0) backup old composition + seed for batch 365 (before any write) ---
def atomic_write(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)

atomic_write(f'{ROOT}/tmp/364/batch364_old_composition.json',
             {'batch364': trimmed, 'batch364_full': full})
out_trimmed = [dict(r) for r in trimmed if r['n'] in (5906, 5907)]
out_full = [dict(r) for r in full if r['n'] in (5906, 5907)]
atomic_write(f'{ROOT}/tmp/364/batch365_seed_5425_5427.json', {
    'note': 'Outgoing records of batch 364 (old composition), first two new of batch 365. '
            'Old n 5906/5907 - the 365 assembler renumbers from its own N0. '
            'Break #345 (tamyiz TK 4757, IW 5869, Abu Mawdud Bahr ibn Musa) sits AFTER entry 5425: '
            '5425 numbering note records it, 5427 carries the dedicated break alert; '
            'TK offset becomes entry - 668 from entry 5426; IW = TK + 1112 throughout.',
    'numbering': {
        '5425': {'tk': 4756, 'iw': 5868, 'shamela': 373},
        '5427': {'tk': 4759, 'iw': 5871, 'shamela': 373},
    },
    'records': out_trimmed,
    'full': out_full,
})

# --- 5415 record (built from tmp/364/body_5858.txt, read live by the
# coordinator; Shamela 373 line 1; box deaths from the book's own data:
# Abd al-Wahid ibn Ziyad d. 176 (dominant), Yahya ibn Yaman d. 189
# (unanimous), Ya'qub ibn Ibrahim ibn Sa'd d. 208 (unanimous),
# Abu Bakr ibn Ayyash d. 193 (dominant); Asim ibn Bakkar, Ibrahim ibn
# Fahd al-Saji, Hisham ibn Ali al-Sirafi not established in the book -
# al-Saji is d. 279 in ONE record (4143) vs 'not mentioned' in three
# (1403, 1427, 5680), so 'not mentioned' per the box-deaths rule) ---
rec5415 = {
    'n': 5899,
    'name': 'الفضل بن الفضل بن الفضل السعدي أبو عبيدة ابن أبي سويد السقطي البصري',
    'full': 'الفضل ابن الفضل ابن الفضل السعدي أبو عبيدة ابن أبي سويد السقطي البصري لين الحديث من العاشرة تمييز',
    'rank': 'لين الحديث',
    'tabaqa': 'العاشرة',
    'birth': 'غير مذكورة',
    'age': 'غير مذكورة',
    'death': 'غير مذكورة',
    'city': 'البصرة',
    'kunya': 'أبو عبيدة',
    'places': ['البصرة، بلده'],
    'gauge': 0,
    'hi': 1,
    'aqran': [],
    'chain': ['أبو بكر بن عياش', 'الفضل بن الفضل بن الفضل السعدي أبو عبيدة ابن أبي سويد السقطي البصري', 'إبراهيم بن فهد بن حكيم الساجي'],
    'chain_title': 'سلسلة روايته عن أبي بكر بن عياش إلى إبراهيم بن فهد بن حكيم الساجي',
    'jarh': 'ذكره ابن أبي حاتم في كتابه وقال روى عنه أبي وأبو زرعة سألت أبي عنه فقال ليس هو بذاك شيخ يكتب حديثه',
    'hadith': 'لا رواية له في الكتب الستة ولم يرد في ترجمته عند المزي حديث بنصه',
    'alerts': [
        {'name': 'كتب جديدا رغم تصريح رأس ترجمته بالتمييز',
         'note': 'رأس ترجمته 4746 عند المزي مصرح فيه بلفظ تمييز ويختمها بقوله ذكرناه للتمييز بينهما ولا رمز له في الكتب الستة ورمز التقريب له تمييز فقط، لكن المنسق فتح الرأس والمتن حيا على إسلام ويب 5858 فإذا المتن يحمل قائمتي الرواية معا خمسة شيوخ وتلميذين وقول ابن أبي حاتم المنقول، ومدخله في التقريب يعطي الرتبة والطبقة لين الحديث من العاشرة، فالاختبار الحاسم في حكم المنسق للدفعة 355، وجود قائمتي الرواية معا، متحقق هنا على سابقة 5236 كتب على 1 زائد 1 وسابقة 5299 كتب على 2 زائد 1، فكتب جديدا ولا يؤجل'},
        {'name': 'ترقيم تراجم المزي والتقريب',
         'note': 'ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي 4746 وإسلام ويب 5858 والشاملة ص 373، فالفرق مدخل التقريب ناقص الترجمة 669، وإسلام ويب يساوي الترجمة زائد 1112، وقبله المدخل 5414 مادة هذه الدفعة، وبعده المدخل 5416 مادة هذه الدفعة، وكل الصفحات فتحت حيا عند التجميع'},
        {'name': 'القائمتان',
         'note': 'القائمتان كاملتان عند المزي، 5 من الشيوخ وتلميذان، فأدرجوا جميعا بلا قطع'},
        {'name': 'وفيات الصناديق',
         'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'},
    ],
    'shuyukh': [
        {'name': 'عاصم بن بكار الليثي', 'death': 'غير مذكورة', 'status': 'thabit'},
        {'name': 'عبد الواحد بن زياد', 'death': 'ت 176 هـ', 'status': 'thabit'},
        {'name': 'يحيى بن يمان', 'death': 'ت 189 هـ', 'status': 'thabit'},
        {'name': 'يعقوب بن إبراهيم بن سعد', 'death': 'ت 208 هـ', 'status': 'thabit'},
        {'name': 'أبو بكر بن عياش', 'death': 'ت 193 هـ', 'status': 'thabit'},
    ],
    'talamid': [
        {'name': 'إبراهيم بن فهد بن حكيم الساجي', 'death': 'غير مذكورة', 'status': 'thabit'},
        {'name': 'هشام بن علي السيرافي', 'death': 'غير مذكورة', 'status': 'thabit'},
    ],
}

# --- 5424 record (built from tmp/364/body_5867.txt, read live by the
# coordinator; Shamela 373; jarh is the al-Hakim mention alone, same
# class as 5825's Ibn Hibban mention; 'وكناه' is a verb, not a third
# talmid, on the 301 precedent; Muhammad ibn Ja'far is described in
# the head as a shaykh narrating from Yahya ibn Musa al-Ta'ifi;
# no box death established in the book for any of the four) ---
rec5424 = {
    'n': 5907,
    'name': 'الفضل بن يعقوب الجعفي الكوفي أبو العباس',
    'full': 'الفضل ابن يعقوب الجعفي الكوفي أبو العباس صدوق من الثانية عشرة تمييز',
    'rank': 'صدوق',
    'tabaqa': 'الثانية عشرة',
    'birth': 'غير مذكورة',
    'age': 'غير مذكورة',
    'death': 'غير مذكورة',
    'city': 'الكوفة',
    'kunya': 'أبو العباس',
    'places': ['الكوفة، بلده'],
    'gauge': 0,
    'hi': 1,
    'aqran': [],
    'chain': ['الحسن بن صابر الهاشمي الكسائي', 'الفضل بن يعقوب الجعفي الكوفي أبو العباس', 'الحسين بن علي بن الحسين الدهان'],
    'chain_title': 'سلسلة روايته عن الحسن بن صابر الهاشمي الكسائي إلى الحسين بن علي بن الحسين الدهان',
    'jarh': 'ذكره الحاكم أبو أحمد في كتاب الكنى',
    'hadith': 'لا رواية له في الكتب الستة ولم يرد في ترجمته عند المزي حديث بنصه',
    'alerts': [
        {'name': 'كتب جديدا رغم تصريح رأس ترجمته بالتمييز',
         'note': 'رأس ترجمته 4755 عند المزي مصرح فيه بلفظ تمييز ويختمها بقوله ذكرناه للتمييز بينهم ولا رمز له في الكتب الستة ورمز التقريب له تمييز فقط، لكن المنسق فتح الرأس والمتن حيا على إسلام ويب 5867 فإذا المتن يحمل قائمتي الرواية معا شيخين وتلميذين وذكر الحاكم أبي أحمد في الكنى، ومدخله في التقريب يعطي الرتبة والطبقة صدوق من الثانية عشرة، فالاختبار الحاسم في حكم المنسق للدفعة 355، وجود قائمتي الرواية معا، متحقق هنا على سابقة 5236 كتب على 1 زائد 1 وسابقة 5299 كتب على 2 زائد 1، فكتب جديدا ولا يؤجل'},
        {'name': 'ترقيم تراجم المزي والتقريب',
         'note': 'ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي 4755 وإسلام ويب 5867 والشاملة ص 373، فالفرق مدخل التقريب ناقص الترجمة 669، وإسلام ويب يساوي الترجمة زائد 1112، وقبله المدخل 5423 مادة هذه الدفعة، وبعده المدخل 5425 مادة الدفعة 365، وكل الصفحات فتحت حيا عند التجميع'},
        {'name': 'القائمتان',
         'note': 'القائمتان كاملتان عند المزي، شيخان وتلميذان، فأدرجوا جميعا بلا قطع'},
        {'name': 'وكناه ليست تلميذا',
         'note': 'قال المزي في قائمة ويروي عنه الحسين بن علي بن الحسين الدهان وأبو عمران موسى بن العباس الجويني وكناه أي أن أحدهما كناه أبا العباس فليست وكناه اسما ثالثا في التلاميذ'},
        {'name': 'وصف شيخه محمد بن جعفر',
         'note': 'وصفه المزي في رأس ترجمته بأنه شيخ يروي عن يحيى بن موسى الطائفي فأثبت اسمه وحده في صندوق الشيوخ ووثق الوصف هنا'},
        {'name': 'وفيات الصناديق',
         'note': 'سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة'},
    ],
    'shuyukh': [
        {'name': 'الحسن بن صابر الهاشمي الكسائي', 'death': 'غير مذكورة', 'status': 'thabit'},
        {'name': 'محمد بن جعفر', 'death': 'غير مذكورة', 'status': 'thabit'},
    ],
    'talamid': [
        {'name': 'الحسين بن علي بن الحسين الدهان', 'death': 'غير مذكورة', 'status': 'thabit'},
        {'name': 'أبو عمران موسى بن العباس الجويني', 'death': 'غير مذكورة', 'status': 'thabit'},
    ],
}

def num_alert(rec, name):
    for a in rec['alerts']:
        if a['name'] == name:
            return a
    raise KeyError((rec['n'], name))

# numbering-alert fixes (same text in trimmed and full files - assert first)
FIXES = [
    (5898, 'المدخل 5415 مؤجل بالاسم 196', 'المدخل 5415 مادة هذه الدفعة'),
    (5899, 'المدخل 5415 مؤجل بالاسم 196', 'المدخل 5415 مادة هذه الدفعة'),
    (5905, 'المدخل 5424 مؤجل بالاسم 197', 'المدخل 5424 مادة هذه الدفعة'),
]
for n, old, new in FIXES:
    for dataset in (trimmed, full):
        rec = [r for r in dataset if r['n'] == n][0]
        a = num_alert(rec, 'ترقيم تراجم المزي والتقريب')
        assert a['note'].count(old) == 1, (n, old, a['note'])
        a['note'] = a['note'].replace(old, new)
    ta = num_alert([r for r in trimmed if r['n'] == n][0], 'ترقيم تراجم المزي والتقريب')
    fa = num_alert([r for r in full if r['n'] == n][0], 'ترقيم تراجم المزي والتقريب')
    assert ta['note'] == fa['note'], n

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']
FULL_KEYS = ['name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
             'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
             'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid', 'n', 'entry']

def rebuild(dataset, is_full):
    out = []
    for r in dataset:
        if r['n'] in (5906, 5907):
            continue  # entries 5425/5427 -> batch 365
        if r['n'] >= 5899:
            r = dict(r)
            r['n'] = r['n'] + 1
        out.append(r)
    for rec, entry in ((rec5415, 5415), (rec5424, 5424)):
        r = dict(rec)
        if is_full:
            r = {k: r[k] for k in FULL_KEYS if k != 'entry'}
            r['entry'] = entry
        out.append(r)
    out.sort(key=lambda x: x['n'])
    assert [x['n'] for x in out] == list(range(5892, 5908)), [x['n'] for x in out]
    return out

new_trimmed = rebuild(trimmed, False)
new_full = rebuild(full, True)

# full-archive records keep their 'entry' values (unchanged by renumbering)
assert [x['entry'] for x in new_full] == [5408, 5409, 5410, 5411, 5412, 5413, 5414,
                                          5415, 5416, 5417, 5418, 5420, 5421, 5422,
                                          5423, 5424]
# numbering alerts identical between trimmed and full for every record
for t, f in zip(new_trimmed, new_full):
    assert t['n'] == f['n']
    tn = num_alert(t, 'ترقيم تراجم المزي والتقريب')['note']
    fn = num_alert(f, 'ترقيم تراجم المزي والتقريب')['note']
    assert tn == fn, t['n']
    # chain position carries the narrator's own name; head/tail are box members
    # (chain head may be the relation-prefix-stripped box form, 5408 precedent:
    # 'أبو رافع مولى النبي' vs box 'جده أبو رافع مولى النبي')
    assert t['chain'][t['hi']] == t['name'], t['n']
    REL_PREFIXES = ('ابن ابن أخيه ', 'ابن أخيه ', 'ابن أخيها ',
                    'أبوه ', 'جده ', 'عمه ', 'عم جده ', 'خاله ', 'ابنه ')
    def strip_rel(name):
        for p in REL_PREFIXES:
            if name.startswith(p):
                return name[len(p):]
        return name
    box = [strip_rel(x['name']) for x in t['shuyukh'] + t['talamid']]
    def _subseq(short, long_):
        it = iter(long_)
        return all(any(tok == s for tok in it) for s in short)
    def same_person(a, b):
        ta, tb = a.split(), b.split()
        return ta == tb or _subseq(ta, tb) or _subseq(tb, ta)
    assert any(same_person(t['chain'][0], b) for b in box), (t['n'], 'chain head')
    assert any(same_person(t['chain'][-1], b) for b in box), (t['n'], 'chain tail')
    assert t['gauge'] == 0 and t['hi'] == 1, t['n']
# no deferral and no break #345 left anywhere in the new batch
blob = json.dumps(new_trimmed, ensure_ascii=False)
assert 'مؤجل بالاسم' not in blob, 'deferral text left in batch'
assert '345' not in blob and 'الكسر' not in blob, 'break text left in batch'
assert '5427' not in blob, 'entry 5427 left in batch'
assert blob.count('5425') == 1 and 'المدخل 5425 مادة الدفعة 365' in blob, '5425 must appear only in 5424 numbering note'

atomic_write(f'{ROOT}/data/full_lists_archive/batch364_full.json', new_full)
atomic_write(f'{ROOT}/data/batch364.json', new_trimmed)

# --- recomputed counts (printed for the report) ---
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
print('REBUILD364 OK')

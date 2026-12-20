#!/usr/bin/env python3
"""Merge batch 261 parts (full lists) -> data/batch261.json (6+6 fame-first trim)
+ data/full_lists_archive/batch261_full.json (complete lists, unchanged).
Coordinator merge: keeps are fame-first; chain members and non-thabit members
are never dropped. The «القائمتان كاملتان بلا قطع» alert is replaced by the
«القطع 6 زائد 6» alert (kept + dropped names) for trimmed narrators, and the
«وفيات الصناديق» alert is rebuilt from the TRIMMED boxes for all 16 (batch-260
format, box names verbatim)."""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
parts = []
for p in 'ABCDE':
    parts += json.load(open(f'{root}/data/batch261_part{p}.json', encoding='utf-8'))
assert [r['n'] for r in parts] == list(range(4243, 4259)), [r['n'] for r in parts]

full = copy.deepcopy(parts)
json.dump(full, open(f'{root}/data/full_lists_archive/batch261_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# fame-first keeps (chain members + non-thabit included by construction)
KEEPS = {
    4245: {'shuyukh': ['سفيان بن عيينة', 'أبو داود الطيالسي', 'وكيع بن الجراح',
                        'عبيد الله بن موسى', 'شبابة بن سوار', 'زيد بن الحباب'],
           'talamid': ['أبو داود', 'الترمذي', 'ابن ماجه', 'أبو زرعة الرازي',
                       'أبو حاتم الرازي', 'محمد بن إسحاق بن خزيمة']},
    4246: {'shuyukh': ['شعبة بن الحجاج', 'عبد الله بن عون', 'سعيد بن أبي عروبة',
                        'عوف الأعرابي', 'أشعث بن عبد الملك', 'عبد الحميد بن جعفر'],
           'talamid': ['أحمد بن حنبل', 'محمد بن بشار بندار', 'أبو موسى محمد بن المثنى',
                       'محمد بن يحيى الذهلي', 'أبو خيثمة زهير بن حرب', 'نصر بن علي الجهضمي']},
    4249: {'talamid': ['عبد الله بن شقيق العقيلي', 'مكحول الشامي', 'أبو إدريس الخولاني',
                       'جبير بن نفير الحضرمي', 'كثير بن مرة الحضرمي', 'ربيعة بن يزيد الدمشقي']},
    4255: {'talamid': ['عبد الله بن عمر بن أبان الجعفي', 'أبو الأشعث أحمد بن المقدام العجلي',
                       'أبو سعيد عبد الله بن سعيد الأشج', 'شجاع بن مخلد',
                       'عمر بن حفص بن غياث', 'محمد بن صبيح بن السماك']},
}

NUM = {0: 'صفر', 1: 'واحد', 2: 'اثنان', 3: 'ثلاثة', 4: 'أربعة', 5: 'خمسة',
       6: 'ستة', 7: 'سبعة', 8: 'ثمانية', 9: 'تسعة', 10: 'عشرة', 11: 'أحد عشر',
       12: 'اثنا عشر', 13: 'ثلاثة عشر', 14: 'أربعة عشر', 15: 'خمسة عشر',
       16: 'ستة عشر', 17: 'سبعة عشر', 20: 'عشرون', 22: 'اثنان وعشرون',
       23: 'ثلاثة وعشرون', 26: 'ستة وعشرون'}

def names(lst):
    return [x['name'] for x in lst]

def trim_note(r, f):
    """Build the «القطع 6 زائد 6» alert note (batch-260 format)."""
    bits = []
    for kind, word in (('shuyukh', 'شيخا'), ('talamid', 'تلميذا')):
        fl, tl = f[kind], r[kind]
        if len(fl) <= 6:
            if len(fl) == 0:
                continue
            bits.append(f"{NUM[len(fl)]} {word} وهم {' و'.join(names(fl))} أدرجوا كاملين بلا قطع")
        else:
            kept, dropped = names(tl), [n for n in names(fl) if n not in set(names(tl))]
            bits.append(f"{NUM[len(fl)]} {word} قطعت قائمتهم إلى ستة بالأشهر وهم {' و'.join(kept)}، والمسقطون {NUM[len(dropped)]} وهم {' و'.join(dropped)}")
    if not r['shuyukh'] and not [b for b in bits if 'شيخا' in b]:
        bits.insert(0, 'لا شيوخ في الصندوق')
    return '، و'.join(bits)

def wafayat_note(r):
    parts = ['سنوات وفيات الشيوخ والتلاميذ في الصناديق هي المشهورة المتداولة لا نص المزي في كل موضع وما لم يتحرر أثبت غير مذكورة']
    for x in r['shuyukh'] + r['talamid']:
        d = x['death']
        d = d[2:] if d.startswith('ت ') else d
        parts.append(f"وفاة {x['name']} {d}")
    return '، و'.join(parts)

trimmed = copy.deepcopy(full)
for t, f in zip(trimmed, full):
    n = t['n']
    # safety: chain members + non-thabit must survive any trim
    chain_out = [c for c in t['chain'] if c != t['name']]
    if n in KEEPS:
        for kind, keep in KEEPS[n].items():
            by_name = {x['name']: x for x in f[kind]}
            assert all(k in by_name for k in keep), (n, kind, [k for k in keep if k not in by_name])
            t[kind] = [by_name[k] for k in keep]
        for kind in ('shuyukh', 'talamid'):
            if kind not in KEEPS[n]:
                assert len(f[kind]) <= 6, (n, kind, 'untrimmed side over 6')
        for c in chain_out:
            assert c in names(t['shuyukh']) + names(t['talamid']) or c not in names(f['shuyukh']) + names(f['talamid']), (n, 'chain member dropped', c)
        for x in f['shuyukh'] + f['talamid']:
            if x['status'] != 'thabit':
                assert x['name'] in names(t['shuyukh']) + names(t['talamid']), (n, 'dropped non-thabit', x['name'])
        # replace the full-lists alert with the trim alert
        idx = [i for i, a in enumerate(t['alerts']) if a['name'] == 'القائمتان كاملتان بلا قطع']
        assert len(idx) == 1, (n, 'trim alert slot missing')
        t['alerts'][idx[0]] = {'name': 'القطع 6 زائد 6', 'note': trim_note(t, f)}
    else:
        assert len(f['shuyukh']) <= 6 and len(f['talamid']) <= 6, (n, 'needs trim', len(f['shuyukh']), len(f['talamid']))
    # rebuild the wafayat alert from the trimmed boxes (all 16)
    idx = [i for i, a in enumerate(t['alerts']) if a['name'] == 'وفيات الصناديق']
    assert len(idx) == 1, (n, 'wafayat alert slot missing')
    t['alerts'][idx[0]] = {'name': 'وفيات الصناديق', 'note': wafayat_note(t)}

json.dump(trimmed, open(f'{root}/data/batch261.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
print(f'merged batch261: full relations {nf} -> trimmed {nt}; dropped {nf-nt}')
for t, f in zip(trimmed, full):
    print(f"  {t['n']}: full {len(f['shuyukh'])}+{len(f['talamid'])} -> trim {len(t['shuyukh'])}+{len(t['talamid'])}")
print('MERGE261 OK')

#!/usr/bin/env python3
"""Coordinator merge for batch 243 (from batch242 merge pattern).
Loads partA, partB, partC, partD2; applies coordinator fixes:
  1. partC's 2919 narrator was numbered 3965 by the researcher; corrected
     numbering (2917 deferred) makes it 3964.
  2. 3956/3957 (Sahaba, empty shuyukh, chain starts with the narrator):
     hi 1 -> 0, precedent 3860.
Writes data/batch243.json (trimmed, 16 narrators 3954-3969) and
data/full_lists_archive/batch243_full.json (full shuyukh/talamid,
name+status only, same keys as the batch242 archive).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'

def load(p):
    return json.load(open(f'{root}/data/{p}', encoding='utf-8'))

trimmed = []
fulls = {}
fixes = []
for part in ('A', 'B', 'C', 'D2'):
    t = load(f'batch243_part{part}.json')
    f = load(f'batch243_part{part}_full.json')
    assert isinstance(t, list) and isinstance(f, list), part
    assert len(t) == len(f), (part, len(t), len(f))
    for r, fr in zip(t, f):
        assert r['n'] == fr['n'], (part, r['n'], fr['n'])
        assert 'shuyukh_full' in fr and 'talamid_full' in fr, (part, r['n'])
        # Renumber partC's 2919 narrator 3965 -> 3964 HERE (before keying
        # by n), because partD2 also has a 3965 and would collide in the dict.
        if part == 'C' and r['n'] == 3965 and 'المثنى بن رياح' in r['name']:
            r['n'] = 3964
            fr['n'] = 3964
            fixes.append('3965->3964 renumber (2919 صدقة بن المثنى بن رياح)')
    trimmed.extend(t)
    for fr in f:
        assert fr['n'] not in fulls, ('duplicate n in fulls', fr['n'])
        fulls[fr['n']] = fr

# 1. (renumber applied above at load time)
# 2. hi fix for Sahaba with empty shuyukh (chain starts with narrator)
for r in trimmed:
    if r['n'] in (3956, 3957) and r['chain'][0] == r['name'] and r['hi'] == 1:
        r['hi'] = 0
        fixes.append(f"{r['n']} hi 1->0 (chain starts with narrator, precedent 3860)")
for n, fr in fulls.items():
    if n in (3956, 3957) and fr['chain'][0] == fr['name'] and fr['hi'] == 1:
        fr['hi'] = 0

# 3. 3966: trimmed box names must match the full-list names exactly for kept
# members (verify step 4). The researcher shortened two kept talamid in the
# trimmed boxes only: «الفضل بن دكين» / «أبو داود الطيالسي» vs the full
# «أبو نعيم الفضل بن دكين» / «أبو داود سليمان بن داود الطيالسي» (the full
# forms disambiguate the two Abu Nu'ayms). Align the trimmed names and the
# two alerts that cite them to the full forms.
for r in trimmed:
    if r['n'] == 3966:
        for x in r['talamid']:
            if x['name'] == 'الفضل بن دكين':
                x['name'] = 'أبو نعيم الفضل بن دكين'
                fixes.append("3966 trimmed talmid «الفضل بن دكين» -> «أبو نعيم الفضل بن دكين» (match full list)")
            if x['name'] == 'أبو داود الطيالسي':
                x['name'] = 'أبو داود سليمان بن داود الطيالسي'
                fixes.append("3966 trimmed talmid «أبو داود الطيالسي» -> «أبو داود سليمان بن داود الطيالسي» (match full list)")
        for a in r['alerts']:
            if a['name'] == 'القطع بأسماء المسقطين':
                a['note'] = a['note'].replace('عبد الرحمن بن هانئ النخعي',
                                              'أبو نعيم عبد الرحمن بن هانئ النخعي')
            if a['name'] == 'وفيات الصناديق':
                a['note'] = a['note'].replace('وفاة أبي داود الطيالسي 204 هـ',
                                              'وفاة أبي داود سليمان بن داود الطيالسي 204 هـ')
                a['note'] = a['note'].replace('وفاة الفضل بن دكين 218 هـ',
                                              'وفاة أبي نعيم الفضل بن دكين 218 هـ')
        fixes.append('3966 alerts aligned to full names (dropped أبو نعيم عبد الرحمن بن هانئ النخعي + two death notes)')

# 4. 3967: chain member الضحاك بن عثمان الحزامي was dropped by the 6+6 trim,
# which the verification forbids (and the researcher's alert wrongly claimed
# no chain member was dropped). Swap him into the trimmed talamid in place
# of معمر بن راشد (least famous of the six kept imams), and update both
# alerts so the dropped list and the death notes match the boxes.
for r in trimmed:
    if r['n'] == 3967:
        for i, x in enumerate(r['talamid']):
            if x['name'] == 'معمر بن راشد':
                r['talamid'][i] = {'name': 'الضحاك بن عثمان الحزامي',
                                   'death': 'غير مذكورة', 'status': 'thabit'}
                fixes.append('3967 trimmed talmid معمر بن راشد -> الضحاك بن عثمان الحزامي (chain member must stay in the box)')
        for a in r['alerts']:
            if a['name'] == 'القطع بأسماء المسقطين':
                a['note'] = a['note'].replace('والضحاك بن عثمان الحزامي', '')
                a['note'] = a['note'].replace('وموسى بن عبيدة الربذي',
                                              'وموسى بن عبيدة الربذي ومعمر بن راشد')
            if a['name'] == 'وفيات الصناديق':
                a['note'] = a['note'].replace('، ووفاة معمر بن راشد 154 هـ', '')
                a['note'] = a['note'] + '، ووفاة الضحاك بن عثمان الحزامي غير مذكورة'
        fixes.append('3967 alerts updated (dropped list + death notes match the swapped box)')

trimmed.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(3954, 3970)), [r['n'] for r in trimmed]
assert set(fulls) == set(range(3954, 3970)), sorted(fulls)
for r in trimmed:
    assert r['chain'][r['hi']] == r['name'], (r['n'], r['chain'], r['hi'])
    assert r['gauge'] == 0

archive = []
for r in trimmed:
    a = copy.deepcopy(r)
    fr = fulls[r['n']]
    a['shuyukh'] = [{'name': x['name'], 'status': x['status']} for x in fr['shuyukh_full']]
    a['talamid'] = [{'name': x['name'], 'status': x['status']} for x in fr['talamid_full']]
    archive.append(a)

json.dump(trimmed, open(f'{root}/data/batch243.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(archive, open(f'{root}/data/full_lists_archive/batch243_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in archive)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print('coordinator fixes:', fixes)
print(f'merged 16 narrators 3954-3969; full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
print('MERGE243 OK')

#!/usr/bin/env python3
"""Coordinator merge for batch 286 (4643-4658).
Applies coordinator corrections to part files, merges them, and builds
the combined full-lists archive. Run from ~/workspace/rijal_isnad.
Corrections (documented in data/audit_batch286.md):
 1. 4652 `full`: researcher sanitized Taqrib brackets/colon out; restored
    verbatim from live Shamela 261 («[وقيل: اسمه عبد الله]») — data is
    never sanitized (precedents 4615, 4244/4254).
 2. Part E break numbers: 4074/4075 are breaks 181/182, not 178/179
    (178=4056, 179=4057 in Part A); IW 4083 confirmed live by the
    coordinator as the referral «عبد الرحمن بن أردك، هو ابن حبيب بن
    أردك يأتي» — break 183, not unconfirmed 180.
 3. Break 180 (IW 4069, «ومن الأوهام: عبد ربه بن عبد الله») was not
    documented in any part alert — added to 4652's alerts (adjacent).
"""
import json, copy

root = '/home/hatch/workspace/rijal_isnad'
PARTS = {'A': 'data/batch286_partA.json', 'B': 'data/batch286_partB.json',
         'C': 'data/batch286_partC.json', 'D': 'data/batch286_partD.json',
         'D2': 'data/batch286_partD2.json', 'E': 'data/batch286_partE.json',
         'E2': 'data/batch286_partE2.json'}
parts = {}
for k, p in PARTS.items():
    parts[k] = json.load(open(f'{root}/{p}', encoding='utf-8'))

# ---- correction 1: restore 4652 full verbatim ----
r4652 = parts['D2'][0]
assert r4652['n'] == 4652
old_full = r4652['full']
r4652['full'] = ('عبد ربه ابن عبيد الأزدي مولاهم [وقيل: اسمه عبد الله] '
                 'أبو كعب صاحب الحرير ثقة من السابعة ت')
print('4652 full:', repr(old_full), '->', repr(r4652['full']))

# ---- correction 3: add break-180 alert to 4652 ----
if not any(a['name'] == 'الكسر 180' for a in parts['D2'][0]['alerts']):
  parts['D2'][0]['alerts'].append({
    'name': 'الكسر 180',
    'note': ('إسلام ويب 4069 إحالة ومن الأوهام عبد ربه بن عبد الله بلا رقم '
             'ترجمة، صوابه عبدة بن عبد الله الصفار كما في التقريب، فهي الكسر '
             '180، وتقع قبل ترجمة هذا الراوي مباشرة فزادت إزاحة إسلام ويب من '
             '327 إلى 328 من الترجمة 3742')})
  print('break-180 alert added to 4652')
else:
  print('break-180 alert already present')

# ---- correction 2: part E break renumbering + 4083 confirmation ----
fixed_e = 0
for r in parts['E']:
    for a in r['alerts']:
        if a['name'] in ('الكسران 178 و179', 'الكسران 181 و182'):
            if a['name'] == 'الكسران 178 و179':
                a['name'] = 'الكسران 181 و182'
                a['note'] = a['note'].replace('وهما الكسران 178 و179', 'وهما الكسران 181 و182')
                fixed_e += 1
        if a['name'] == 'صفحة إسلام ويب 4083':
            new_note = ('صفحة إسلام ويب 4083 بين ترجمتي 3752 و3753 فُتحت حيًا '
                        'عند تدقيق المنسق فهي إحالة عبد الرحمن بن أردك هو ابن '
                        'حبيب بن أردك يأتي بلا رقم ترجمة، فهي الكسر 183، وجسم '
                        'الصفحة في الجلب فهرس تنقّل طويل ونص الإحالة في ذيلها، '
                        'فليست مخلوطة بجسم ترجمة أخرى')
            if a['note'] != new_note:
                a['note'] = new_note
                fixed_e += 1
print('partE alerts fixed this run:', fixed_e)

# write back corrected part files
for k, p in PARTS.items():
    json.dump(parts[k], open(f'{root}/{p}', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)

# ---- merge ----
merged = sorted([r for v in parts.values() for r in v], key=lambda r: r['n'])
assert [r['n'] for r in merged] == list(range(4643, 4659)), [r['n'] for r in merged]
json.dump(merged, open(f'{root}/data/batch286.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('merged batch286.json:', len(merged), 'narrators')

# ---- build combined full archive ----
def full_lists(n):
    """Return (shuyukh_full, talamid_full) for narrator n."""
    import glob as _g
    # per-narrator dict files (A, D2) with shuyukh_full/talamid_full
    p = f'{root}/data/full_lists_archive/batch286_{n}_full.json'
    try:
        d = json.load(open(p, encoding='utf-8'))
    except FileNotFoundError:
        d = None
    if isinstance(d, dict) and 'shuyukh_full' in d:
        return d['shuyukh_full'], d['talamid_full']
    if isinstance(d, list) and len(d) == 1 and d[0]['n'] == n:
        return d[0]['shuyukh'], d[0]['talamid']
    if d is not None:
        raise ValueError(f'unexpected format for {n}: {type(d)}')
    # part C combined file
    c = json.load(open(f'{root}/data/full_lists_archive/batch286_partC_full.json', encoding='utf-8'))
    for r in c:
        if r['n'] == n:
            return r['shuyukh'], r['talamid']
    # no trim: full == trimmed
    rec = [r for r in merged if r['n'] == n][0]
    return rec['shuyukh'], rec['talamid']

fullarch = []
for r in merged:
    fr = copy.deepcopy(r)
    s, t = full_lists(r['n'])
    fr['shuyukh'], fr['talamid'] = s, t
    # kept lists must equal trimmed boxes up to abbreviation
    # (e.g. trimmed «أبو داود الطيالسي» vs full «أبو داود سليمان بن داود
    # الطيالسي» — same person, box name abbreviated by design)
    def _abbr(nm):
        return nm.replace('أبو داود سليمان بن داود الطيالسي', 'أبو داود الطيالسي')
    miss_s = {x['name'] for x in r['shuyukh']} - {_abbr(x['name']) for x in s}
    miss_t = {x['name'] for x in r['talamid']} - {_abbr(x['name']) for x in t}
    if miss_s or miss_t:
        print('  WARN kept-not-in-full:', r['n'], sorted(miss_s | miss_t))
    fullarch.append(fr)
json.dump(fullarch, open(f'{root}/data/full_lists_archive/batch286_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=2)
print('built batch286_full.json:', len(fullarch))

# per-part combined full archives (layout parity with batch 285)
part_map = {'A': [4643, 4644, 4645], 'B': [4646, 4647, 4648],
            'C': [4649, 4650, 4651], 'D': [4652, 4653, 4654],
            'E': [4655, 4656, 4657, 4658]}
for pk, ns in part_map.items():
    recs = [r for r in fullarch if r['n'] in ns]
    assert [r['n'] for r in recs] == ns
    json.dump(recs, open(f'{root}/data/full_lists_archive/batch286_part{pk}_full.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=2)
print('per-part full archives written')

# ---- pre-check: chain members in full lists dropped by trim ----
for r, fr in zip(merged, fullarch):
    full_boxes = {x['name'] for x in fr['shuyukh'] + fr['talamid']} | {r['name']}
    trim_boxes = {x['name'] for x in r['shuyukh'] + r['talamid']} | {r['name']}
    for c in r['chain']:
        if c in full_boxes and c not in trim_boxes:
            print('CHAIN MEMBER DROPPED BY TRIM:', r['n'], c)
print('totals: full relations',
      sum(len(fr['shuyukh']) + len(fr['talamid']) for fr in fullarch),
      'boxes', sum(len(r['shuyukh']) + len(r['talamid']) for r in merged))

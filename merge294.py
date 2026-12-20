#!/usr/bin/env python3
"""Coordinator merge for batch 294: parts A,B,D,E,F,G,H,I (C empty)
-> data/batch294.json + data/full_lists_archive/batch294_full.json,
with central renumbering.

Walk order (16 new narrators 4771-4786):
  A: 4771->4771 (3934), 4772->4772 (3935)
  B: 4774->4773 (3937)
  D: 4777->4774 (3940), 4778->4775 (3941)
  E: 4779->4776 (3942), 4780->4777 (3943)
  F: 4781->4778 (3944), 4782->4779 (3945)
  G: 4783->4780 (3946), 4784->4781 (3947)
  H: 4785->4782 (3948), 4786->4783 (3949)
  I: 4787->4784 (3950), 4788->4785 (3951), 4790->4786 (3953)
Covered in range: 3936 <- 1432, 3938 <- 524, 3939 <- 1486, 3952 <- 412.
Extra numbered TK tarjama without Taqrib entry: 3896 (ibn Abi Attab) <- 3373.
Break 205: IW 4248 (ibn Abi Atiq referral). IW 4251 is a continuation
(appendix "wa-min al-awham") of tarjama 3898, NOT a break.
Also fixes one alert phrase in part B: the covered entry's provisional
number 4773 would collide with the final 4773 after renumbering, so the
phrase "wa-al-raqm al-mu'aqqat 4773 shaghir" is replaced by "bila raqm".
"""
import json, re, copy

root = '/home/hatch/workspace/rijal_isnad'
REMAP = {4774: 4773, 4777: 4774, 4778: 4775, 4779: 4776, 4780: 4777,
         4781: 4778, 4782: 4779, 4783: 4780, 4784: 4781, 4785: 4782,
         4786: 4783, 4787: 4784, 4788: 4785, 4790: 4786}
NUMRE = re.compile(r'\b(477[4789]|478[0-8]|4790)\b')

def remap_text(s):
    return NUMRE.sub(lambda m: str(REMAP[int(m.group(0))]), s)

def remap_obj(o):
    if isinstance(o, dict):
        return {k: remap_obj(v) for k, v in o.items()}
    if isinstance(o, list):
        return [remap_obj(v) for v in o]
    if isinstance(o, str):
        return remap_text(o)
    return o

# (coordinator): the full lists use longer name forms (kunya / fuller nasab)
# for persons who sit in the trimmed boxes in short form; the verify
# dropped-name check compares by exact name, so the full archive must use
# the SAME string as the box for shared persons (the fuller forms are
# recorded in the audit log). Carried from batch 293; extend if batch 294
# parts introduce new long/short pairs (check the merge scan output).
FULLNAME_NORM = {
    'أبو خيثمة زهير بن معاوية الجعفي': 'زهير بن معاوية',
    'أبو الأزهر أحمد بن الأزهر': 'أحمد بن الأزهر',
    'أبو مسعود أحمد بن الفرات الرازي': 'أحمد بن الفرات الرازي',
    'أبو غسان محمد بن عمرو زنيج الرازي': 'محمد بن عمرو زنيج الرازي',
    'أبو صالح عبد الله بن صالح كاتب الليث': 'عبد الله بن صالح كاتب الليث',
    'أبو بكر عبد الله بن أبي داود': 'عبد الله بن أبي داود',
    # (coordinator, batch 294): part D's full lists use kunya-prefixed long
    # forms for persons who sit in the trimmed boxes in short form (see
    # part D's note — "المطابقة بالهوية لا بالحرف على سابقة 4769"); part E
    # the same for two shuyukhs of 4776. Normalized so the full archive
    # matches the boxes for shared persons (fuller forms in the audit log):
    'أبو إسحاق إبراهيم بن أحمد بن محمد الأنصاري القاضي': 'إبراهيم بن أحمد بن محمد الأنصاري القاضي',
    'أبو أحمد عبد الله بن عدي الحافظ': 'عبد الله بن عدي الحافظ',
    'أبو محمد الحسن بن علي بن كوجك الحلبي': 'الحسن بن علي بن كوجك الحلبي',
    'أبو الحسن علي بن عمرو بن سهل الحريري': 'علي بن عمرو بن سهل الحريري',
    'أبو بكر محمد بن إبراهيم ابن المقرئ الأصبهاني': 'محمد بن إبراهيم ابن المقرئ الأصبهاني',
    'أبو بكر محمد بن إبراهيم بن علي ابن المقرئ الأصبهاني': 'محمد بن إبراهيم ابن المقرئ الأصبهاني',
    'أبو بكر محمد بن جعفر بن الحسين البغدادي': 'محمد بن جعفر بن الحسين البغدادي',
    'أبو طاهر محمد بن سليمان بن أحمد بن ذكوان': 'محمد بن سليمان بن أحمد بن ذكوان',
    'الحاكم أبو أحمد محمد بن محمد بن أحمد الحافظ': 'الحاكم أبو أحمد محمد بن محمد بن أحمد',
    'أبو الحسين محمد بن المظفر بن موسى الحافظ': 'محمد بن المظفر بن موسى الحافظ',
    'أبو الشعثاء سليم بن أسود المحاربي': 'سليم بن أسود المحاربي',
    'أبو الضحى مسلم بن صبيح': 'مسلم بن صبيح',
}

def norm_full_names(o):
    if isinstance(o, dict):
        return {k: norm_full_names(v) for k, v in o.items()}
    if isinstance(o, list):
        return [norm_full_names(v) for v in o]
    if isinstance(o, str):
        return FULLNAME_NORM.get(o, o)
    return o

def fix_alert_text(rec):
    # (coordinator): part B alert mentions provisional 4773 (the covered
    # entry's vacant temp number); after renumbering that string would
    # falsely point at the final 4773, so reword it.
    # (coordinator): the same alert cites Latin file names
    # ("batch88_partD.json", "batch89.json") — Latin letters are forbidden
    # in visible fields, so reword them in Arabic.
    for a in rec.get('alerts', []):
        if 'والرقم المؤقت 4773 شاغر في كتلة الجزء' in a.get('note', ''):
            a['note'] = a['note'].replace(
                'والرقم المؤقت 4773 شاغر في كتلة الجزء',
                'ولم يخصص له رقم في هذه الدفعة')
        if 'batch88_partD.json' in a.get('note', ''):
            a['note'] = a['note'].replace(
                'مغطى بالسجل 1432 في batch88_partD.json وbatch89.json',
                'مغطى بالسجل 1432 من الدفعة 88 الجزء د والدفعة 89')

trimmed, full = [], []
for L, src in [('A', 'batch294_partA'), ('B', 'batch294_partB'),
               ('D', 'batch294_partD'), ('E', 'batch294_partE'),
               ('F', 'batch294_partF'), ('G', 'batch294_partG'),
               ('H', 'batch294_partH'), ('I', 'batch294_partI')]:
    t = json.load(open(f'{root}/data/{src}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/full_lists_archive/{src}_full.json', encoding='utf-8'))
    assert len(t) == len(f), L
    for rt, rf in zip(t, f):
        assert rt['n'] == rf['n'], (L, rt['n'], rf['n'])
        rt2 = remap_obj(copy.deepcopy(rt))
        rf2 = norm_full_names(remap_obj(copy.deepcopy(rf)))
        fix_alert_text(rt2)
        fix_alert_text(rf2)
        rt2['n'] = REMAP.get(rt['n'], rt['n'])
        rf2['n'] = REMAP.get(rf['n'], rf['n'])
        # chain must contain the narrator's own name at hi; name unchanged
        assert rt2['chain'][rt2['hi']] == rt2['name'], (L, rt2['n'])
        # RENDER CAP (batch 293 lesson): no box may exceed 6 members
        assert len(rt2['shuyukh']) <= 6 and len(rt2['talamid']) <= 6, (L, rt2['n'])
        trimmed.append(rt2)
        full.append(rf2)

trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4771, 4787)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4771, 4787))
for r in trimmed + full:
    assert sorted(r.keys()) == sorted(json.load(open(f'{root}/data/batch293.json', encoding='utf-8'))[0].keys())
    assert r['gauge'] == 0

json.dump(trimmed, open(f'{root}/data/batch294.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch294_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 narrators 4771-4786')
for r in trimmed:
    print(r['n'], r['name'], '| shuyukh', len(r['shuyukh']), 'talamid', len(r['talamid']),
          '| chain', len(r['chain']), 'hi', r['hi'], '| rank', r['rank'], '| tabaqa', r['tabaqa'],
          '| death', r['death'], '| city', r['city'])

# scan: dropped relations + their statuses, chain members dropped, bracket/colon hits
print('\n--- dropped (full minus trimmed) ---')
for t, f in zip(trimmed, full):
    for kind in ('shuyukh', 'talamid'):
        tn = {y['name'] for y in t[kind]}
        for y in f[kind]:
            if y['name'] not in tn:
                print(t['n'], kind, y['status'], y['name'])
print('--- chain members in full lists but not trimmed boxes ---')
for t, f in zip(trimmed, full):
    fb = {y['name'] for y in f['shuyukh'] + f['talamid']} | {t['name']}
    tb = {y['name'] for y in t['shuyukh'] + t['talamid']} | {t['name']}
    for c in t['chain']:
        if c in fb and c not in tb:
            print(t['n'], 'chain member dropped:', c)
print('--- non-thabit in boxes ---')
for t in trimmed:
    for kind in ('shuyukh', 'talamid'):
        for y in t[kind]:
            if y['status'] != 'thabit':
                print(t['n'], kind, y['status'], y['name'])
print('DONE merge294')

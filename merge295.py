#!/usr/bin/env python3
"""Coordinator merge for batch 295: parts A-J -> data/batch295.json +
data/full_lists_archive/batch295_full.json, with central renumbering.

Walk order (16 new narrators 4787-4802), scanned entries 3954-3976 = 23:
  A: 4787->4787 (3954)
  B: 4788->4788 (3956), 4789->4789 (3957)
  C: 4790->4790 (3958), 4791->4791 (3959)
  D: 4792->4792 (3960), 4793->4793 (3961)
  E: 4794->4794 (3963), 4795->4795 (3966)
  F: 4796->4796 (3968), 4797->4797 (3969)
  G: 4799->4798 (3971)   [3970 deferred by name #120 -> temp 4798 vacant]
  H: 4800->4799 (3972), 4801->4800 (3974)
  I: 4802->4801 (3975)
  J: 4802->4802 (3976)   [temp collision with part I: remap is PER PART]
Covered in range: 3962 <- 1555, 3965 <- 186, 3967 <- 48, 3973 <- 263.
Deferred by name: 3955 <- #119 (no TK tarjama, «لم يذكره المزي»),
  3970 <- #120 (no independent TK tarjama; IW 4277 opens 3921 = 3971).
Skipped (out of scope, no narration): 3964 («لا أعرف له رواية»).
Breaks 206, 207, 208: IW 4267, 4268, 4269 (referral heads, no tarjama no.).
Offsets (all verified live from heads): TK = entry - 47 (3954 only),
  -48 (3956-3963), -49 (3965-3969), -50 (3971-3976); IW = TK + 353
  to TK 3913, then +356 from TK 3914 (after breaks 206-208).
  NOTE: part H's "long tarjama of Ibn Awf" explanation for the -50 shift
  is wrong; the shift is the deferred 3970 (no TK tarjama between
  3920 and 3921), confirmed live by part G (IW 4276=3920, 4277=3921).
Coordinator fix (audit): part G's note that Ibn Hajar (Tahdhib
  al-Tahdhib) rejects al-Mizzi's claim that Abd al-Rahman ibn Abi
  al-Mawali narrated from the UNCLE 3969 («روى عنه عبد الرحمن بن أبي
  الموالي ... ليس بشيء وإنما روى عن ابن أخيه» = the deferred 3970) is
  added as an alert to 4797; the name stays in al-Mizzi's full list
  (protocol: lists from al-Mizzi only) and stays dropped from the box.
"""
import json, re, copy

root = '/home/hatch/workspace/rijal_isnad'
# per-part remap: (part_letter, old_temp) -> final
REMAP = {
    ('A', 4787): 4787,
    ('B', 4788): 4788, ('B', 4789): 4789,
    ('C', 4790): 4790, ('C', 4791): 4791,
    ('D', 4792): 4792, ('D', 4793): 4793,
    ('E', 4794): 4794, ('E', 4795): 4795,
    ('F', 4796): 4796, ('F', 4797): 4797,
    ('G', 4799): 4798,
    ('H', 4800): 4799, ('H', 4801): 4800,
    ('I', 4802): 4801,
    ('J', 4802): 4802,
}

def remap_text_for(s, mapping):
    # mapping: {old:int -> new:int} for THIS part only (avoids the
    # temp-4802 collision between parts I and J)
    def sub(m):
        v = int(m.group(0))
        return str(mapping.get(v, v))
    return re.sub(r'\b\d{4}\b', sub, s)

def remap_obj(o, mapping):
    if isinstance(o, dict):
        return {k: remap_obj(v, mapping) for k, v in o.items()}
    if isinstance(o, list):
        return [remap_obj(v, mapping) for v in o]
    if isinstance(o, str):
        return remap_text_for(o, mapping)
    return o

# (coordinator): the full lists use longer name forms (kunya / fuller nasab)
# for persons who sit in the trimmed boxes in short form; the verify
# dropped-name check compares by exact name, so the full archive must use
# the SAME string as the box for shared persons (the fuller forms are
# recorded in the audit log). Carried from batch 294; extend if batch 295
# parts introduce new long/short pairs (check the merge scan output).
FULLNAME_NORM = {
    'أبو خيثمة زهير بن معاوية الجعفي': 'زهير بن معاوية',
    'أبو الأزهر أحمد بن الأزهر': 'أحمد بن الأزهر',
    'أبو مسعود أحمد بن الفرات الرازي': 'أحمد بن الفرات الرازي',
    'أبو غسان محمد بن عمرو زنيج الرازي': 'محمد بن عمرو زنيج الرازي',
    'أبو صالح عبد الله بن صالح كاتب الليث': 'عبد الله بن صالح كاتب الليث',
    'أبو بكر عبد الله بن أبي داود': 'عبد الله بن أبي داود',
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
    # (coordinator): part B alert cites Latin file names? No — checked.
    # (coordinator): part G's Ibn Hajar note on 4797's talmid
    # Abd al-Rahman ibn Abi al-Mawali: he narrated from the NEPHEW
    # (deferred entry 3970), not from the uncle 3969 — add as an alert
    # to the final 4797 record (both files); the name stays in
    # al-Mizzi's full list per protocol and stays dropped from the box.
    if rec.get('n') == 4797:
        rec.setdefault('alerts', []).append({
            'name': 'تلميذ منسوب إلى ابن الأخ لا إلى العم',
            'note': 'قال ابن حجر في تهذيب التهذيب عن قول المزي في هذه الترجمة روى عنه عبد الرحمن بن أبي الموالي إن ذلك ليس بشيء وإنما روى عن ابن أخيه وهو صاحب المدخل 3970 المؤجل بالاسم في هذه الدفعة فالتلميذ مذكور في القائمة الكاملة على قول المزي وحده ومسقط من الصندوق بالقطع ولا يثبت سماعه من العم بهذا القول'})
        # fix the part-F miscount note if present: full talamid are 20
        for a in rec.get('alerts', []):
            if 'واحد وعشرون تلميذا' in a.get('note', ''):
                a['note'] = a['note'].replace('واحد وعشرون تلميذا', 'عشرون تلميذا')

trimmed, full = [], []
for L, src in [('A', 'batch295_partA'), ('B', 'batch295_partB'),
               ('C', 'batch295_partC'), ('D', 'batch295_partD'),
               ('E', 'batch295_partE'), ('F', 'batch295_partF'),
               ('G', 'batch295_partG'), ('H', 'batch295_partH'),
               ('I', 'batch295_partI'), ('J', 'batch295_partJ')]:
    t = json.load(open(f'{root}/data/{src}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/full_lists_archive/{src}_full.json', encoding='utf-8'))
    assert len(t) == len(f), L
    mapping = {old: new for (part, old), new in REMAP.items() if part == L}
    for rt, rf in zip(t, f):
        assert rt['n'] == rf['n'], (L, rt['n'], rf['n'])
        assert (L, rt['n']) in REMAP, (L, rt['n'])
        rt2 = remap_obj(copy.deepcopy(rt), mapping)
        rf2 = norm_full_names(remap_obj(copy.deepcopy(rf), mapping))
        rt2['n'] = REMAP[(L, rt['n'])]
        rf2['n'] = REMAP[(L, rf['n'])]
        fix_alert_text(rt2)
        fix_alert_text(rf2)
        # chain must contain the narrator's own name at hi; name unchanged
        assert rt2['chain'][rt2['hi']] == rt2['name'], (L, rt2['n'])
        # RENDER CAP (batch 293 lesson): no box may exceed 6 members
        assert len(rt2['shuyukh']) <= 6 and len(rt2['talamid']) <= 6, (L, rt2['n'])
        trimmed.append(rt2)
        full.append(rf2)

trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4787, 4803)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4787, 4803))
for r in trimmed + full:
    assert sorted(r.keys()) == sorted(json.load(open(f'{root}/data/batch294.json', encoding='utf-8'))[0].keys())
    assert r['gauge'] == 0

json.dump(trimmed, open(f'{root}/data/batch295.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch295_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('merged 16 narrators 4787-4802')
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
print('DONE merge295')

#!/usr/bin/env python3
"""Batch 334 post-build trim-swap fix (parent's decision, count evidence).

5414 talamid: OUT Ibrahim ibn al-Sari, Ahmad ibn Ja'far ibn Asram,
Ahmad ibn Harun ibn Ruh; IN al-Haytham ibn Khalaf al-Dawri,
Ali ibn al-Abbas al-Bajali al-Maqani'i, Muhammad ibn Ahmad ibn Sulayman
al-Harawi (archive order preserved; Ibrahim ibn Muhammad ibn al-Harith
STAYS — 42 mentions > Ali ibn Sa'id's 26).
5415 talamid: OUT Yahya ibn al-Mughira al-Razi; IN al-Salt ibn Mas'ud
al-Jahdari. Trim alerts updated to the new dropped sets.
Usage: python3 apply_trim_swap_334.py   (only after data/batch334.json
is >= 20 min old)
"""
import json, os

root = os.path.expanduser('~/workspace/rijal_isnad')
path = os.path.join(root, 'data', 'batch334.json')
arch_path = os.path.join(root, 'data', 'full_lists_archive', 'batch334_full.json')

data = json.load(open(path))
arch = {r['n']: r for r in json.load(open(arch_path))}
by_n = {r['n']: r for r in data}

def archive_rel(n, name):
    for x in arch[n].get('talamid', []):
        if x['name'] == name:
            return dict(x)
    raise KeyError((n, name))

# --- 5414 talamid ---
r = by_n[5414]
old_box = [x['name'] for x in r['talamid']]
assert old_box == ['النسائي', 'إبراهيم بن السري', 'إبراهيم بن محمد بن الحارث',
                    'أحمد بن جعفر بن أصرم البجلي', 'أحمد بن هارون بن روح البرديجي',
                    'عبد الله بن أبي داود'], old_box
new_names = ['النسائي', 'إبراهيم بن محمد بن الحارث', 'عبد الله بن أبي داود',
             'علي بن العباس البجلي المقانعي', 'محمد بن أحمد بن سليمان الهروي',
             'الهيثم بن خلف الدوري']
keep = {x['name']: dict(x) for x in r['talamid']}
r['talamid'] = [keep[nm] if nm in keep else archive_rel(5414, nm) for nm in new_names]
assert [x['name'] for x in r['talamid']] == new_names

# --- 5415 talamid ---
r = by_n[5415]
old_box = [x['name'] for x in r['talamid']]
assert old_box == ['أحمد بن حنبل', 'جرير بن عبد الحميد', 'زياد بن أيوب الطوسي',
                    'محمد بن حميد الرازي', 'محمد بن عيسى ابن الطباع',
                    'يحيى بن المغيرة الرازي'], old_box
new_names = ['أحمد بن حنبل', 'جرير بن عبد الحميد', 'زياد بن أيوب الطوسي',
             'الصلت بن مسعود الجحدري', 'محمد بن حميد الرازي',
             'محمد بن عيسى ابن الطباع']
keep = {x['name']: dict(x) for x in r['talamid']}
r['talamid'] = [keep[nm] if nm in keep else archive_rel(5415, nm) for nm in new_names]
assert [x['name'] for x in r['talamid']] == new_names

# --- update the two trim alerts (dropped-talamid lists) ---
def update_alert(rec, new_dropped_talamid):
    for a in rec.get('alerts', []):
        if isinstance(a, dict) and a.get('name') == 'قطع القوائم بالشهرة':
            note = a['note']
            assert 'أسقط من التلاميذ بالشهرة، ' in note, note
            head, rest = note.split('أسقط من التلاميذ بالشهرة، ', 1)
            tail = rest.split('، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة', 1)
            assert len(tail) == 2, note
            a['note'] = (head + 'أسقط من التلاميذ بالشهرة، '
                         + '، '.join(new_dropped_talamid)
                         + '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة')
            return
    raise KeyError('trim alert not found for %s' % rec['n'])

update_alert(by_n[5414], ['إبراهيم بن السري', 'إبراهيم بن محمد بن علي بن بقيرة',
    'أحمد بن جعفر بن أصرم البجلي', 'أحمد بن هارون بن روح البرديجي',
    'حاجب بن أركين الفرغاني', 'أبو جابر زيد بن عبد العزيز الموصلي',
    'عبد الله بن زيدان بن بريد البجلي', 'علي بن سعيد بن عبد الله العسكري',
    'القاسم بن جعفر الشيباني', 'محمد بن زهير بن الفضل الأبلي',
    'محمد بن علوية بن الحسين الجرجاني', 'محمد بن علي بن إبراهيم الجرمزوراني'])
update_alert(by_n[5415], ['أبو موسى إسحاق بن إبراهيم الهروي',
    'الحسين بن عيسى بن ميسرة الرازي', 'سليمان بن صالح سلمويه',
    'علي بن محمد القرشي', 'أبو جعفر محمد بن بشير الكندي',
    'يحيى بن المغيرة الرازي'])

tmp = path + '.swaptmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
os.replace(tmp, path)
print('swap applied to', path)
print('5414 talamid now:', [x['name'] for x in by_n[5414]['talamid']])
print('5415 talamid now:', [x['name'] for x in by_n[5415]['talamid']])
print('DONE apply_trim_swap_334')

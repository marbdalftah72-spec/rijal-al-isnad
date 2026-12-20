import json, os, sys

P = 'data/batch335.json'
data = json.load(open(P, encoding='utf-8'))
arch = {r['n']: r for r in json.load(open('data/full_lists_archive/batch335_full.json', encoding='utf-8'))}
recs = {r['n']: r for r in data}
r = recs[5429]

OLD_BOX = ['إسحاق بن عبد الله بن أبي طلحة', 'بكير بن الأشج', 'سعيد بن أبي هلال',
           'سليمان بن بلال', 'محمد بن إسحاق بن يسار', 'يحيى بن علي بن يحيى بن خلاد']
cur = [x['name'] for x in r['talamid']]
assert cur == OLD_BOX, f'OLD BOX MISMATCH: {cur}'

# swap-ins taken wholesale from the archive (name/death/status)
swap_ins = ['عبد الله بن عون', 'محمد بن عجلان', 'محمد بن عمرو بن علقمة']
by_name = {x['name']: x for x in arch[5429]['talamid']}
for nm in swap_ins:
    assert nm in by_name, f'swap-in missing from archive: {nm}'
    assert by_name[nm].get('status') == 'thabit', f'swap-in not thabit: {nm} {by_name[nm]}'
    assert by_name[nm].get('death'), f'swap-in missing death: {nm}'

NEW_BOX = ['سليمان بن بلال', 'عبد الله بن عون', 'محمد بن إسحاق بن يسار',
           'محمد بن عجلان', 'محمد بن عمرو بن علقمة', 'يحيى بن علي بن يحيى بن خلاد']
# al-Mizzi order check: positions in the archive list must be ascending
pos = {x['name']: i for i, x in enumerate(arch[5429]['talamid'])}
assert [pos[n] for n in NEW_BOX] == sorted(pos[n] for n in NEW_BOX), 'NEW BOX not in archive order'
# chain member protected
assert 'يحيى بن علي بن يحيى بن خلاد' in NEW_BOX
assert r.get('chain')[-1] == 'يحيى بن علي بن يحيى بن خلاد'
# Ishaq stays in aqran
aq = [x.get('name') if isinstance(x, dict) else x for x in r.get('aqran', [])]
assert 'إسحاق بن عبد الله بن أبي طلحة' in aq

r['talamid'] = [dict(by_name[n]) for n in NEW_BOX]

# update the trim alert
NEW_DROPPED = ['إسحاق بن عبد الله بن أبي طلحة', 'بكير بن الأشج', 'داود بن قيس الفراء',
               'سعيد بن أبي هلال', 'شريك بن عبد الله بن أبي نمر', 'عبد الله بن جعفر المديني',
               'أبو طوالة عبد الله بن عبد الرحمن بن معمر الأنصاري', 'نعيم المجمر']
found = False
for al in r.get('alerts', []):
    if al.get('name') == 'قطع القوائم بالشهرة':
        old = al['note']
        assert 'عبد الله بن عون' in old and 'محمد بن عجلان' in old, 'trim alert does not list old dropped set'
        al['note'] = ('أسقط من التلاميذ بالشهرة، ' + '، '.join(NEW_DROPPED) +
                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة')
        found = True
assert found, 'trim alert not found'
# the aqran alert said "the last three are dropped" — after the swap all four aqran members are dropped
for al in r.get('alerts', []):
    if al.get('name') == 'أقرانه من تلاميذه':
        assert 'والثلاثة الأخيرة مسقطون بالقطع وباقون في الأقران' in al['note']
        al['note'] = al['note'].replace('والثلاثة الأخيرة مسقطون بالقطع وباقون في الأقران',
                                        'والأربعة مسقطون بالقطع وباقون في الأقران')

tmp = P + '.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
os.replace(tmp, P)
print('SWAP OK 5429')
print('new box:', [x['name'] for x in recs[5429]['talamid']])
print('new dropped:', NEW_DROPPED)

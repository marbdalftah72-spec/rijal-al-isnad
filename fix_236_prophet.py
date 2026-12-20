"""Coordinator merge fix for batch 236: remove the Prophet from the two
Companions' shuyukh boxes (precedent 1164; the Prophet belongs in the
chain strip, not the box). 3847 (rank 'مختلف في صحبته') keeps the Prophet
as a MUKHTALAF shaykh per the 3753 exception — untouched.
3843: drop 'النبي' from shuyukh; 3850: drop 'النبي محمد' from shuyukh.
The 'القائمتان كاملتان بلا قطع' alerts are corrected to the actual box
contents and document the Prophet's placement by name (so the trim
verification's dropped-name documentation still holds)."""
import json
p = 'data/batch236.json'
d = json.load(open(p, encoding='utf-8'))
for e in d:
    if e['n'] == 3843:
        assert [r['name'] for r in e['shuyukh']] == ['النبي', 'عبد الله بن مسعود']
        e['shuyukh'] = [r for r in e['shuyukh'] if r['name'] != 'النبي']
        for a in e['alerts']:
            if a.get('name') == 'القائمتان كاملتان بلا قطع':
                assert a['note'].startswith('شيخان وتلاميذ ثلاثة')
                a['note'] = 'شيخ واحد وثلاثة تلاميذ فأدرجوا كاملين بلا قطع ولا أسماء مسقطة، والنبي في شريط السلسلة لا في الصندوق'
        print('3843 fixed: shuyukh now', [r['name'] for r in e['shuyukh']])
    if e['n'] == 3850:
        assert [r['name'] for r in e['shuyukh']] == ['النبي محمد', 'عبادة بن الصامت']
        e['shuyukh'] = [r for r in e['shuyukh'] if r['name'] != 'النبي محمد']
        for a in e['alerts']:
            if a.get('name') == 'القائمتان كاملتان بلا قطع':
                assert a['note'].startswith('شيخان وخمسة تلاميذ')
                a['note'] = 'شيخ واحد وخمسة تلاميذ فأدرجوا كاملين بلا قطع ولا أسماء مسقطة، والنبي محمد في شريط السلسلة لا في الصندوق'
        print('3850 fixed: shuyukh now', [r['name'] for r in e['shuyukh']])
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('saved', p)

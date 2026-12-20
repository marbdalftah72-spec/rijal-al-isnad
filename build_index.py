#!/usr/bin/env python3
"""Index delivered batch records: name->death and mention counts (fame proxy)."""
import json, glob, os, re
from collections import Counter

deaths = {}
mentions = Counter()
names_seen = set()

for f in sorted(glob.glob(os.path.expanduser('~/workspace/rijal_isnad/data/batch*.json'))):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    recs = d['records'] if isinstance(d, dict) and 'records' in d else (d if isinstance(d, list) else [])
    for r in recs:
        if not isinstance(r, dict) or 'name' not in r:
            continue
        nm = r['name']
        names_seen.add(nm)
        if r.get('death') and r['death'] != 'غير مذكورة':
            deaths.setdefault(nm, r['death'])
        for side in ('shuyukh', 'talamid'):
            for m in r.get(side, []) or []:
                if isinstance(m, dict) and 'name' in m:
                    mentions[m['name']] += 1
                    if m.get('death') and m['death'] != 'غير مذكورة':
                        deaths.setdefault(m['name'], m['death'])

json.dump({'deaths': deaths, 'mentions': dict(mentions)},
          open(os.path.expanduser('~/workspace/rijal_isnad/iw_5275/index.json'), 'w', encoding='utf-8'),
          ensure_ascii=False)
print('names:', len(names_seen), 'deaths known:', len(deaths), 'mentioned names:', len(mentions))
for probe in ['علي بن أبي طالب', 'عمر بن الخطاب', 'محمد بن مسلم بن شهاب الزهري', 'أبو هريرة',
              'عبد الله بن عمر بن الخطاب', 'جابر بن عبد الله', 'أنس بن مالك', 'قتادة',
              'وكيع بن الجراح', 'عبد الله بن المبارك', 'شعبة بن الحجاج', 'الليث بن سعد',
              'عبد الله بن وهب', 'بقية بن الوليد', 'يحيى بن أبي كثير', 'زيد بن أسلم',
              'سعيد بن المسيب', 'نافع مولى ابن عمر', 'أبو إسحاق السبيعي', 'عاصم الأحول']:
    print(probe, '-> death:', deaths.get(probe), '| mentions:', mentions.get(probe, 0))

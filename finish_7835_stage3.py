# -*- coding: utf-8 -*-
"""Finisher stage 3 for scout range 7835-7866:
flag the IW-offset conflict (live anchors +1335/+1336 vs this file's +1315)
in the JSON, then run the full content verification."""
import json, os, re

P = 'data/scout_ahead/scout_7835-7866.json'
d = json.load(open(P))
recs = d if isinstance(d, list) else d.get('records', d)

CONFLICT = ('تنبيه: مرساة إسلام ويب في هذا المدى (زائد 1315 من ملف 7867) تتعارض مع مراس حية أحدث '
            '(تهذيب الكمال 6916 تساوي إسلام ويب 8251، و6926 تساوي 8262، و6943 تساوي 8279، أي زائد 1335 ثم 1336)، '
            'فإن صحت فأرقام إسلام ويب هنا أقل بنحو 21 صفحة ومرساة 7867 (8454) أقل بنحوها؛ '
            'فأعد رسم كل أرقام إسلام ويب حيا عند التجميع ولا تدمج الإزاحتين صامتا')
SHORT = ('تنبيه: مرساة زائد 1315 تتعارض مع مراس حية أحدث (6916 تساوي 8251 و6926 تساوي 8262 و6943 تساوي 8279، '
         'أي زائد 1335 ثم 1336)، فإن صحت فالأرقام هنا أقل بنحو 21 صفحة، فأعد الرسم حيا عند التجميع')

by = {}
for r in recs:
    if r.get('entry') is not None:
        by[r['entry']] = r

# 1) conflict alert on the first record of the range
r7835 = by[7835]
if not any(a['name'] == 'تنبيه إزاحة إسلام ويب' for a in r7835['alerts']):
    r7835['alerts'].append({'name': 'تنبيه إزاحة إسلام ويب', 'note': CONFLICT})

# 2) append the short conflict note to the numbering alerts of the new block 7859-7866
for e in range(7859, 7867):
    for a in by[e]['alerts']:
        if a['name'] == 'ترقيم تراجم المزي والتقريب' and 'تتعارض مع مراس حية' not in a['note']:
            a['note'] += '، ' + SHORT

# 3) append to the break record's note
for r in recs:
    if r.get('status') == 'break':
        if 'تتعارض مع مراس حية' not in r['alerts'][0]['note']:
            r['alerts'][0]['note'] += '، وتنبيه: إزاحة إسلام ويب زائد 1315 تتعارض مع مراس حية أحدث (زائد 1335 ثم 1336)، فأعد الرسم حيا عند التجميع'

tmp = P + '.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=1)
os.replace(tmp, P)
print('stage3 saved. total records:', len(recs))

# ---- content verification ----
entries = sorted(r['entry'] for r in recs if r.get('entry') is not None)
breaks = [r for r in recs if r.get('status') == 'break']
new = [r for r in recs if r.get('status') == 'new']
covered = [r for r in recs if r.get('status') == 'covered']
print('entries:', len(entries), 'contiguous 7835-7866:', entries == list(range(7835, 7867)))
print('new:', len(new), '| covered:', len(covered), '| breaks:', len(breaks),
      '| deferred:', len([r for r in recs if r.get('status') == 'deferred']))
print('covered list:', [(r['entry'], r.get('covered_n')) for r in covered])
print('break:', [(r.get('tk'), r.get('iw'), r.get('name')) for r in breaks])
missing_tk_iw = [r.get('entry') for r in recs if r.get('tk') is None or r.get('iw') is None]
print('records missing tk/iw:', missing_tk_iw)
zero_rel = [r['entry'] for r in new if len(r.get('shuyukh', [])) + len(r.get('talamid', [])) == 0]
print('new records with zero relations:', zero_rel)
tot_sh = sum(len(r['shuyukh']) for r in new)
tot_ta = sum(len(r['talamid']) for r in new)
st = {'thabit': 0, 'mukhtalaf': 0, 'mursal': 0}
for r in new:
    for rel in r['shuyukh'] + r['talamid']:
        st[rel['status']] = st.get(rel['status'], 0) + 1
print('new relations: SH', tot_sh, '+ TA', tot_ta, '=', tot_sh + tot_ta, st)
# tofu in full (brackets/colon) among new+covered
tofu = [r['entry'] for r in recs if r.get('status') in ('new', 'covered')
        and any(c in (r.get('full') or '') for c in '[]:')]
print('tofu in full:', tofu)
# banned chars: '=' in alerts; Latin letters in visible fields
lat = re.compile(r'[A-Za-z]')
bad = []
for r in recs:
    for f in ('name', 'full', 'rank', 'death', 'city', 'kunya', 'jarh', 'hadith'):
        v = r.get(f) or ''
        if lat.search(v):
            bad.append((r.get('entry'), f, v[:60]))
    for a in r.get('alerts', []):
        if '=' in (a.get('note') or ''):
            bad.append((r.get('entry'), 'alert=', a['name']))
        if lat.search(a.get('note') or ''):
            bad.append((r.get('entry'), 'alert-latin', a['name']))
print('banned-char hits (= in alerts / Latin in visible fields incl. alerts):', bad)
# fffd scan
raw = open(P, 'rb').read()
print('fffd bytes in file:', raw.count(b'\xef\xbf\xbd'))
# gauge check
print('gauge != 0:', [r.get('entry') for r in recs if r.get('gauge', 0) != 0 and r.get('status') in ('new', 'covered')])
# TK/IW arithmetic sanity
for r in recs:
    if r.get('entry') is not None and r.get('tk') is not None:
        assert r['entry'] - r['tk'] in (728, 729), (r['entry'], r['tk'])
        assert r['iw'] - r['tk'] == 1315, (r['entry'], r['tk'], r['iw'])
print('TK/IW arithmetic OK: entry-tk 729 (7835-7858) / 728 (7859-7866), iw-tk 1315 throughout')
print('statuses:', {s: len([r for r in recs if r.get('status') == s]) for s in ('new', 'covered', 'break', 'deferred')})

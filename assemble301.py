#!/usr/bin/env python3
"""Assemble batch 301: verify part files (already trimmed 6+6 by the
researchers) against their _full files, apply coordinator fixes, write
batch301.json (trimmed) + full archive.
"""
import json, re

root = '/home/hatch/workspace/rijal_isnad'
trimmed = []
full = []
for p in 'ABCD':
    trimmed += json.load(open(f'{root}/data/batch301_part{p}.json', encoding='utf-8'))
    full += json.load(open(f'{root}/data/batch301_part{p}_full.json', encoding='utf-8'))
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4883, 4899)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4883, 4899))

# COORDINATOR FIXES (applied in memory before the checks run, so the checks
# judge the assembled record; the part files on disk stay as written and the
# fixes are documented in the audit log):
#
# DECISION (coordinator, batch 301): IW 4411 («عبد الصمد عن الحسن» — «ومن
# الأوهام») is NOT a break. Precedent: batch-296 coordinator decision
# («الكسر صفحة إحالة محضة فقط؛ وصفحة «ومن الأوهام» تتمة ملحقة بترجمة لا
# كسر — على سابقة 4283») and batches 297/298/299 (wahm pages 4326, 4293,
# 4308, 4347, 4367 all recorded as NOT breaks). Part B numbered it break
# 224 and IW 4416 break 225; Part D numbered IW 4429 break 226. The live
# IW numbers and offsets in all parts are correct — only the labels change:
# (1) Part B «الكسر 224» (IW 4411) -> «صفحة الوهم 4411» (wahm page, not a
#     break); note reworded to say so explicitly.
# (2) Part B «الكسر 225» (IW 4416, pure referral) -> «الكسر 224».
# (3) Part D «الكسر 226» (IW 4429, pure referral) -> «الكسر 225».
# Next break after this batch: 226. Offsets (live-verified by all parts):
# IW = TK +977 through TK 3433; +978 from TK 3434 (after wahm 4411);
# +979 from TK 3438 (after break 224 / IW 4416); +980 from TK 3450
# (after break 225 / IW 4429).
for _lst in (trimmed, full):
    for t in _lst:
        for a in t['alerts']:
            if a['name'] == 'الكسر 224' and '4411' in a['note']:
                a['name'] = 'صفحة الوهم 4411'
                assert 'صفحة إسلام ويب 4411 صفحة إحالة بلا رقم ترجمة' in a['note']
                a['note'] = a['note'].replace(
                    'صفحة إسلام ويب 4411 صفحة إحالة بلا رقم ترجمة',
                    'صفحة إسلام ويب 4411 صفحة وهم بلا رقم ترجمة وهي ليست كسرًا على سابقة 4283')
                print(f"  {t['n']}: «الكسر 224» (IW 4411) renamed to «صفحة الوهم 4411» (wahm page, NOT a break)")
            elif a['name'] == 'الكسر 225' and '4416' in a['note']:
                a['name'] = 'الكسر 224'
                print(f"  {t['n']}: «الكسر 225» (IW 4416) renamed to «الكسر 224»")
            elif a['name'] == 'الكسر 226' and '4429' in a['note']:
                a['name'] = 'الكسر 225'
                print(f"  {t['n']}: «الكسر 226» (IW 4429) renamed to «الكسر 225»")

# (4) LATIN WORD IN VISIBLE ALERTS (coordinator, batch 301): two alert
# notes literally say «حقل full» (the `full` field) — Latin letters are
# forbidden in visible fields. Reword to «حقل النص الكامل».
for _lst in (trimmed, full):
    for t in _lst:
        for a in t['alerts']:
            if 'حقل full' in a['note']:
                a['note'] = a['note'].replace('حقل full', 'حقل النص الكامل')
                print(f"  {t['n']}: Latin «full» in alert [{a['name']}] reworded to «حقل النص الكامل»")

# (5) BREAK NUMBER INSIDE ALERT NOTES (coordinator, batch 301): Part D's
# notes say «قبل/بعد الكسر 226» and «4429 الكسر 226» — the IW 4429
# referral is break 225 under the coordinator decision (see fix (1)–(3)
# above). Fix the number in the notes (the «سنة 226 هـ» death year in
# 4891's deaths alert is NOT touched).
for _lst in (trimmed, full):
    for t in _lst:
        for a in t['alerts']:
            if 'الكسر 226' in a['note']:
                a['note'] = (a['note'].replace('قبل الكسر 226', 'قبل الكسر 225')
                            .replace('بعد الكسر 226', 'بعد الكسر 225')
                            .replace('4429 الكسر 226', '4429 الكسر 225'))
                print(f"  {t['n']}: «الكسر 226» in alert [{a['name']}] corrected to «الكسر 225»")

def norm_drop_name(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    return re.sub(r'\s+', ' ', x).strip()

def toks(x):
    return norm_drop_name(x).split()

def same_person(a, b):
    ta, tb = toks(a), toks(b)
    if ta == tb:
        return True
    def subseq(short, long_):
        it = iter(long_)
        return all(any(t == s for t in it) for s in short)
    return subseq(ta, tb) or subseq(tb, ta)

def find_match(name, names):
    for n in names:
        if same_person(name, n):
            return n
    return None

problems = []
chain_outside = {}
for t, f in zip(trimmed, full):
    assert set(t.keys()) == set(f.keys()), (t['n'], 'key mismatch trimmed/full')
    for kind in ('shuyukh', 'talamid'):
        assert len(t[kind]) <= 6, (t['n'], kind, 'box > 6')
        tn = [x['name'] for x in t[kind]]
        fn = [x['name'] for x in f[kind]]
        for n in tn:
            assert find_match(n, fn), (t['n'], kind, 'trimmed name matches no full name', n)
        dropped = [n for n in fn if not find_match(n, tn)]
        for x in f[kind]:
            if x['status'] != 'thabit' and x['name'] in dropped:
                problems.append((t['n'], 'dropped non-thabit', x['name'], x['status']))
        notes = ' '.join(a.get('note', '') for a in t['alerts'])
        notes_n = norm_drop_name(notes)
        for dname in dropped:
            dn = norm_drop_name(dname)
            tk = dn.split()
            ok = dn in notes_n or ' '.join(tk[:3]) in notes_n or ' '.join(tk[:2]) in notes_n
            if not ok:
                problems.append((t['n'], 'dropped name not in alerts', dname))
    full_names = [y['name'] for y in f['shuyukh'] + f['talamid']] + [t['name']]
    trim_names = [y['name'] for y in t['shuyukh'] + t['talamid']] + [t['name']]
    outside = [c for c in t['chain']
               if find_match(c, full_names) and not find_match(c, trim_names)]
    if outside:
        chain_outside[t['n']] = outside
    notinfull = [c for c in t['chain'] if not find_match(c, full_names)]
    if notinfull:
        print(f"  {t['n']}: chain members outside full lists (ancestors, documented): {notinfull}")
    assert t['chain'][t['hi']] == t['name'], (t['n'], 'hi mismatch')
    assert t['gauge'] == 0

print('PROBLEMS:', problems)
print('CHAIN MEMBERS DROPPED BY TRIM:', chain_outside)
assert not problems, problems
assert not chain_outside, chain_outside

json.dump(trimmed, open(f'{root}/data/batch301.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch301_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('wrote data/batch301.json + data/full_lists_archive/batch301_full.json')

nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
# status counts
from collections import Counter
c = Counter()
for r in full:
    for x in r['shuyukh'] + r['talamid']:
        c[x['status']] += 1
ct = Counter()
for r in trimmed:
    for x in r['shuyukh'] + r['talamid']:
        ct[x['status']] += 1
print('full statuses:', dict(c), 'trimmed statuses:', dict(ct))
# jarh / hadith / death fields for coordinator classification
for r in trimmed:
    print(f"--- {r['n']} jarh: {r['jarh'][:160]}")
    print(f"    hadith: {r['hadith'][:160]}")
    print(f"    death: {r['death']} | city: {r['city']} | kunya: {r['kunya']}")
print('ASSEMBLE301 OK')

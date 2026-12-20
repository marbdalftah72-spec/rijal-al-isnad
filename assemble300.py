#!/usr/bin/env python3
"""Assemble batch 300: verify part files (already trimmed 6+6 by the
researchers) against their _full files, fix the Part B alert error,
write batch300.json (trimmed) + full archive.
"""
import json, copy, re

root = '/home/hatch/workspace/rijal_isnad'
trimmed = []
full = []
for p in 'ABCD':
    trimmed += json.load(open(f'{root}/data/batch300_part{p}.json', encoding='utf-8'))
    full += json.load(open(f'{root}/data/batch300_part{p}_full.json', encoding='utf-8'))
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(4867, 4883)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(4867, 4883))

# COORDINATOR FIXES (applied in memory before the checks run, so the checks
# judge the assembled record; the part files on disk stay as written and the
# fixes are documented in the audit log):
# (1) Part B's break-222 alert in 4874 says the un-numbered line is
# «بعد المدخل 4066» — wrong: the line «عبد السلام بن شداد هو ابن أبي
# حازم» stands AFTER entry 4068 in the Shamela text (live Shamela 281);
# Part D's researcher confirmed this and Part C agrees.
# (2) Part D's trim alert in 4881 names the two dropped talamid WITHOUT
# their kunyas («إسحاق بن إبراهيم الوراق» / «محمد بن سليمان بن خالد العبدي
# النيسابوري») — the full archive names them «أبو يعقوب إسحاق بن إبراهيم
# الوراق» / «أبو عبد الله محمد بن سليمان بن خالد العبدي النيسابوري». The
# documentation is substantively complete, but the automated dropped-name
# check matches on full forms; restore the kunyas in the assembled note so
# the record is exact (the «اب عبد الله» that the first-3-tokens check
# would otherwise match is al-Hakim Abu Abd Allah in the death alert — a
# false positive, not this talmid).
# (3) Part D's «معقوفات التقريب» alert in 4881 quotes the bracketed word
# LITERALLY («فيه [مطر]») — but alert notes are visible fields (details
# page), so literal brackets would render as tofu boxes there too. The
# `full` field keeps the brackets (verbatim Taqrib, never sanitized); the
# alert note is reworded to describe them without quoting them.
for _lst in (trimmed, full):
    for t in _lst:
        if t['n'] == 4881:
            for a in t['alerts']:
                if a['name'] == 'معقوفات التقريب':
                    assert '[مطر]' in a['note']
                    a['note'] = a['note'].replace(
                        'فيه [مطر] بعد أبي مطرف',
                        'فيه كلمة مطر بين معقوفين بعد أبي مطرف')
                    print('  4881: bracket-quote alert reworded (literal brackets out of the visible note)')
for _lst in (trimmed, full):
    for t in _lst:
        if t['n'] == 4874:
            for a in t['alerts']:
                if a['name'] == 'الكسر 222':
                    assert 'بعد المدخل 4066' in a['note']
                    a['note'] = a['note'].replace('بعد المدخل 4066', 'بعد المدخل 4068')
        if t['n'] == 4881:
            for a in t['alerts']:
                if a['name'] == 'القائمتان وقطعهما':
                    assert 'إسحاق بن إبراهيم الوراق' in a['note']
                    assert 'محمد بن سليمان بن خالد العبدي النيسابوري' in a['note']
                    a['note'] = a['note'].replace(
                        'إسحاق بن إبراهيم الوراق',
                        'أبو يعقوب إسحاق بن إبراهيم الوراق').replace(
                        'محمد بن سليمان بن خالد العبدي النيسابوري',
                        'أبو عبد الله محمد بن سليمان بن خالد العبدي النيسابوري')
print('  4874: break-222 alert fixed (4066 -> 4068, both files)')
print('  4881: trim alert fixed (kunyas restored on the 2 dropped talamid, both files)')

def norm_drop_name(x):
    x = x.replace('أبو', 'اب').replace('أبا', 'اب').replace('أبي', 'اب')
    return re.sub(r'\s+', ' ', x).strip()

def toks(x):
    # tokens of a name, أبو/أبا/أبي normalized to اب (kunya-insensitive)
    return norm_drop_name(x).split()

def same_person(a, b):
    """Two name forms denote the same person: one's tokens are a subsequence
    of the other's (kunya dropped, middle link dropped, trailing nisba
    dropped — the box-name abbreviations the Part researchers used)."""
    ta, tb = toks(a), toks(b)
    if ta == tb:
        return True
    # subsequence test both ways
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
        # every trimmed name must match a full name (same person)
        for n in tn:
            assert find_match(n, fn), (t['n'], kind, 'trimmed name matches no full name', n)
        # dropped = full names with no trimmed match
        dropped = [n for n in fn if not find_match(n, tn)]
        for x in f[kind]:
            if x['status'] != 'thabit' and x['name'] in dropped:
                problems.append((t['n'], 'dropped non-thabit', x['name'], x['status']))
        # dropped names must be documented by name in the trim alert
        notes = ' '.join(a.get('note', '') for a in t['alerts'])
        notes_n = norm_drop_name(notes)
        for dname in dropped:
            dn = norm_drop_name(dname)
            tk = dn.split()
            ok = dn in notes_n or ' '.join(tk[:3]) in notes_n or ' '.join(tk[:2]) in notes_n
            if not ok:
                problems.append((t['n'], 'dropped name not in alerts', dname))
    # chain members in full lists must be in trimmed boxes (or exempt)
    full_names = [y['name'] for y in f['shuyukh'] + f['talamid']] + [t['name']]
    trim_names = [y['name'] for y in t['shuyukh'] + t['talamid']] + [t['name']]
    outside = [c for c in t['chain']
               if find_match(c, full_names) and not find_match(c, trim_names)]
    if outside:
        chain_outside[t['n']] = outside
    # chain members NOT in full lists at all (grandfathers etc.) — report only
    notinfull = [c for c in t['chain'] if not find_match(c, full_names)]
    if notinfull:
        print(f"  {t['n']}: chain members outside full lists (ancestors, documented): {notinfull}")
    assert t['chain'][t['hi']] == t['name'], (t['n'], 'hi mismatch')
    assert t['gauge'] == 0

print('PROBLEMS:', problems)
print('CHAIN MEMBERS DROPPED BY TRIM:', chain_outside)
assert not problems, problems

json.dump(full, open(f'{root}/data/full_lists_archive/batch300_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(trimmed, open(f'{root}/data/batch300.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
nf = sum(len(r['shuyukh']) + len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh']) + len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
for t in trimmed:
    print(t['n'], t['name'], 'sh:', len(t['shuyukh']), 'ta:', len(t['talamid']),
          'chain:', len(t['chain']), 'hi:', t['hi'], 'alerts:', len(t['alerts']))
print('ASSEMBLE300 OK')

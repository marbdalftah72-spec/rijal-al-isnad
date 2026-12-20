#!/usr/bin/env python3
"""Assemble batch 310: verify part files (already trimmed 6+6 by the
researchers) against their _full files, renumber by entry order, write
batch310.json (trimmed) + full archive. Entries 4266-4285 (20 entries:
16 new + 4 covered: 4266 <- 185, 4269 <- 172, 4277 <- 1019, 4281 <- 824;
0 deferred). Part J's second record (5047, entry 4286) is a SPARE for
batch 311 and is NOT assembled here.
TK = entry - 656 throughout. IW = TK + 996 through TK 3611, +997 from
TK 3612, +999 at TK 3620-3621, +1000 from TK 3622, +1002 from TK 3628.
Breaks: 237 = IW 4608, 238 = IW 4618, 239 = IW 4621, 241 = IW 4628,
242 = IW 4629. Next break 243. Extra TK 3620 = Ubayd Allah b. Anas
b. Malik (bukh) on IW 4619, no Taqrib entry. TK 3620 for 4276 al-Aswad
is POSITIONAL (entry - 656): its live IW 4617 header carries NO number,
and the next tarjama (Anas) also bears 3620 in its live header — see audit.
Renumber map (temp n -> final n): A 5028 stays; B 5030->5029, 5031->5030;
C 5032->5031, 5033->5032; D 5034->5033, 5035->5034; E 5036->5035,
5037->5036; F 5038->5037; G 5040->5038, 5041->5039; H 5043->5040,
5044->5041; I 5045->5042; J 5046->5043.
DROPPED-NON-THABIT RULE (batch 291/302 precedent): a dropped non-thabit
is allowed ONLY if documented by full name in the narrator's alerts.
COORDINATOR FIXES (live headers govern): (1) J-5046 break alert wrongly
called IW 4619 'break 240' — 4619 is the NUMBERED extra tarjama TK 3620
(Anas), verified live by the coordinator; the alert is rewritten to the
correct breaks 238/239/241/242. (2) F-5038 coverage alert cites temp
numbers 5038/5039 — rewritten to the final number 5037.
"""
import json, re

root = '/home/hatch/workspace/rijal_isnad'

RENUM = {5028: 5028,
         5030: 5029, 5031: 5030,
         5032: 5031, 5033: 5032,
         5034: 5033, 5035: 5034,
         5036: 5035, 5037: 5036,
         5038: 5037,
         5040: 5038, 5041: 5039,
         5043: 5040, 5044: 5041,
         5045: 5042,
         5046: 5043}

OLD_J_BREAK = ('كانت إسلام ويب تساوي الترجمة زائد 1000 حتى الترجمة 3627 ثم صارت زائد 1002 '
               'من الترجمة 3628 بسبب صفحتين بلا رقم ترجمة هما 4628 عبيد الله بن الحصين إحالة '
               'وهو الكسر 241 و4629 عبيد الله بن حفص وهم وهو الكسر 242 وقبلهما الكسر 240 صفحة '
               '4619 بلا رقم ترجمة بين الترجمتين 3620 و3621 والكسر التالي 243')
NEW_J_BREAK = ('كانت إسلام ويب تساوي الترجمة زائد 1000 حتى الترجمة 3627 ثم صارت زائد 1002 '
               'من الترجمة 3628 بسبب صفحتين بلا رقم ترجمة هما 4628 عبيد الله بن الحصين إحالة '
               'وهو الكسر 241 و4629 عبيد الله بن حفص وهم وهو الكسر 242 وقبلهما الكسر 239 صفحة '
               '4621 إحالة عبيد الله بن أبي بردة والكسر 238 صفحة 4618 إحالة عبيد الله بن الأصم '
               'والكسر التالي 243')
OLD_F_COVER = ('المدخل 4277 عبيد الله بن إياد بن لقيط السدوسي مغطى بالراوي 1019 في الدفعة 63 '
               'ورأسه الحي الترجمة 3621 على صفحة إسلام ويب 4620 فلم يأخذ رقما جديدا وأخذ هذا '
               'الراوي الرقم 5038 بدلا من 5039 المقدر في المهمة')
NEW_F_COVER = ('المدخل 4277 عبيد الله بن إياد بن لقيط السدوسي مغطى بالراوي 1019 في الدفعة 63 '
               'ورأسه الحي الترجمة 3621 على صفحة إسلام ويب 4620 فلم يأخذ رقما جديدا وأخذ هذا '
               'الراوي الرقم 5037')

def fix_alerts(rec):
    r = dict(rec)
    alerts = []
    for a in r['alerts']:
        a = dict(a)
        if a.get('note', '') == OLD_J_BREAK:
            a['note'] = NEW_J_BREAK
        if a.get('note', '') == OLD_F_COVER:
            a['note'] = NEW_F_COVER
        if r['n'] == 5028 and a.get('name') == 'صحابي صندوق الشيوخ فارغ':
            # Name the dropped shaykh by his full-list name so the dropped-name
            # check sees him documented (Sahaba precedent: the Prophet stays in
            # the full list only, never in a box).
            a['note'] = a['note'] + ' واسمه في القائمة الكاملة النبي محمد.'
        alerts.append(a)
    r['alerts'] = alerts
    return r

trimmed = []
full = []
for p in 'ABCDEFGHIJ':
    t = json.load(open(f'{root}/data/batch310_part{p}.json', encoding='utf-8'))
    f = json.load(open(f'{root}/data/batch310_part{p}_full.json', encoding='utf-8'))
    if p == 'J':
        t = [x for x in t if x['n'] == 5046]  # 5047 (entry 4286) is the batch-311 spare
        f = [x for x in f if x['n'] == 5046]
    for rec in t:
        assert rec['n'] in RENUM, rec['n']
        r = dict(rec)
        r['n'] = RENUM[rec['n']]
        trimmed.append(fix_alerts(r))
    for rec in f:
        assert rec['n'] in RENUM, rec['n']
        r = dict(rec)
        r['n'] = RENUM[rec['n']]
        full.append(fix_alerts(r))
trimmed.sort(key=lambda r: r['n'])
full.sort(key=lambda r: r['n'])
assert [r['n'] for r in trimmed] == list(range(5028, 5044)), [r['n'] for r in trimmed]
assert [r['n'] for r in full] == list(range(5028, 5044))
print('entries order:', [(r['n'], r['name']) for r in trimmed])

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
allowed_dropped_nonthabit = []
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
        notes = ' '.join(a.get('note', '') for a in t['alerts'])
        notes_n = norm_drop_name(notes)
        for x in f[kind]:
            if x['status'] != 'thabit' and x['name'] in dropped:
                dn = norm_drop_name(x['name'])
                tk = dn.split()
                ok = dn in notes_n or ' '.join(tk[:3]) in notes_n or ' '.join(tk[:2]) in notes_n
                if ok:
                    allowed_dropped_nonthabit.append((t['n'], x['name'], x['status']))
                else:
                    problems.append((t['n'], 'dropped non-thabit NOT documented in alerts',
                                     x['name'], x['status']))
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
print('ALLOWED DROPPED NON-THABIT (documented by name, batch 291/302 precedent):',
      allowed_dropped_nonthabit)
print('CHAIN MEMBERS DROPPED BY TRIM:', chain_outside)
assert not problems, problems
assert not chain_outside, chain_outside

json.dump(trimmed, open(f'{root}/data/batch310.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
json.dump(full, open(f'{root}/data/full_lists_archive/batch310_full.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('wrote data/batch310.json + data/full_lists_archive/batch310_full.json')

nf = sum(len(r['shuyukh'])+len(r['talamid']) for r in full)
nt = sum(len(r['shuyukh'])+len(r['talamid']) for r in trimmed)
na = sum(len(r['alerts']) for r in trimmed)
print(f'full relations {nf}; trimmed {nt}; dropped {nf-nt}; alerts {na}')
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
for r in trimmed:
    print(f"--- {r['n']} jarh: {r['jarh'][:160]}")
    print(f"    hadith: {r['hadith'][:160]}")
    print(f"    death: {r['death']} | city: {r['city']} | kunya: {r['kunya']}")
print('ASSEMBLE310 OK')

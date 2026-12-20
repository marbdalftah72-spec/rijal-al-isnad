# -*- coding: utf-8 -*-
"""Assemble batch 352 from the 16 research records built from scratch live
by this assembler in tmp/352/research352.py -> tmp/352/stage352.json
(entries 5170, 5172-5179, 5183-5188, 5190). No candidate file exists for
this range; every record was researched live from the Islamweb TK bodies
(tmp/352/body_*.txt, IW 5600-5635 fetched fresh this run) + the live
Shamela book/8609 pp. 356/357/358 entries (read live via browser.open,
transcribed in tmp/352/sh_356/357/358_live.txt).
Sweep 5170-5190 (21 entries): 16 new + 4 covered + 1 deferred by name +
5 new breaks. Next break 332; next name-deferral #190. Resume batch 353
from entry 5191.
LIVE-NUMBERS MAP (re-opened LIVE by this assembler this run: every IW
page 5600-5624 fetched with direct urllib + a browser User-Agent, no
reCAPTCHA, heads + TK numbers + shuyukh/talamid lists + jarh/hadith phrases
checked against the saved bodies in tmp/352/body_*.txt; Shamela book 8609
pp. 356/357/358 read live via browser.open):
TK = entry - 666 (5170-5177), then - 667 (5179, after the unnumbered
tamyiz tarjama 5178), then - 668 (5183-5190, after deferred 5180);
IW = TK + 1096 (5600-5605), + 1097 (5607-5608), + 1100 (5612),
+ 1102 (5615-5624). Shamela 356 for 5170-5176, 357 for 5177-5189,
358 for 5190.
DECISIONS (assembler, live evidence):
(a) 5170 IN SCOPE (new 5700): TK 4504 "[تمييز] عمران بن مسلم الفزاري"
is an independent numbered TK tarjama (IW 5600) — the tamyiz criterion
itself (brief + 5699 precedent). Rank "شيخ" verbatim from the Taqrib
entry (no jarh rank worded there); documented by a rank alert.
(b) 5171 COVERED <- 584 (batch36): the record is named by kunya ("أبو
رجاء العطاردي") so the exact-name sweep missed it; its `full` is
"عمران بن ملحان، ويقال ابن تيم..." and audit_batch36 says "التقريب
5171" explicitly. Lesson: coverage must match on `full` too.
(c) 5178 IN SCOPE (new 5707): his TK tarjama on IW 5610 is genuine but
UNNUMBERED ("ولهم شيخ آخر يقال له: [تمييز] عمران القصير. يروي عن أنس.
ويروي عنه جعفر بن برقان... ذكرناه للتمييز بينهما") — a real tarjama,
only unnumbered; his numbering note says so explicitly, with no TK
offset. Distinguished from عمران بن مسلم المنقري أبي بكر القصير (898).
(d) 5180 DEFERRED BY NAME #189 (عمير بن حبيب): no independent TK
tarjama; his only TK treatment is the wahm page IW 5614 ("ومن الأوهام:
عمير بن حبيب... والصواب: عمير بن قتادة... وأما عمير بن حبيب فهو جد أبي
جعفر الخطمي... وهو صحابي أيضا، وليس له عندهم رواية"), and Taqrib
itself says "ولم يخرجوا له" — b313 tamyiz precedent (5151/5162).
(e) BREAKS: five, not two — the brief knew only 327/328 (the 351 scout
stopped at 5178); live evidence adds 329 (IW 5611 عمران القطان),
330 (IW 5613 عمير بن الأسود) and 331 (IW 5614 وهم عمير بن حبيب).
Break 297/300 precedent (batch 340/341): referral and wahm pages with
no TK number each count as one break and shift the IW offset.
(f) 5186 `full` FOLLOWS THE LIVE PAGE (trailing symbols "د س ق"): the
norm dump displaces the salawat + symbols mid-entry ("استشهد صلى الله
عليه وسلم د س ق مع النبي", esym ''), but live Shamela 357 reads
"استشهد مع النبي صلى الله عليه وسلم د س ق". verify352.py carries a
LIVE_ENTRIES/LIVE_SYMBOLS exception for 5712 (batch-303 mechanism).
(g) 5190 `full` ends with the Eastern digit ٤ ("من السادسة ٤", live
Shamela 358) — renders fine, not tofu (batch-257 precedent).
(h) IW 5634 prints "5431" for TK 4531 (digit transposition on the
Islamweb page itself — sequence 4528/4529/4530/4532 proves 4531);
noted for batch 353.
(i) HI: all 16 records hi=1 (3-node chains); no hi=2 in this batch.
(j) NO NON-THABIT RELATION in this batch: all 122 full-list relations
are thabit (5183's "وقيل عن البهزي" is a possible intermediary for one
hadith, not a disputed shaykh relation — documented in an alert, same
class as 5161's unnamed-Basran variant in batch 351).
(k) JARH/HADITH (assembler's full reading): jarh ملفوظ 8 (5170، 5172،
5175، 5178، 5179، 5184، 5185، 5190) / مصوغ 4 (5173، 5174، 5177، 5187 —
"ذكره ابن حبان في كتاب الثقات" وحده) / غير مذكور صريح 4 (5176، 5183،
5186، 5188). hadith بنصه 8 (5173، 5175، 5176، 5177، 5179، 5184، 5185،
5187) / بموضوعه 3 (5183 حديث الظبي الحاقف، 5186 حديثا رفدة وعبد الحميد
بن سنان، 5188 حديث فضل الصلاة) / بلا نص 5 (5170، 5172، 5174، 5178،
5190). الوفيات عددية 3 (5172 بعد 240 هـ، 5174 ت 223 هـ، 5185 ت 104 هـ)
/ غير مذكورة 13.
(l) FAME-FIRST trims (drops computed from full_lists by EXACT name
diff): 5172 (talamid 18 -> 6), 5174 (12+13 -> 6+6), 5179 (shuyukh
7 -> 6), 5190 (8+7 -> 6+6); full 122 <- box 93, dropped 29, all
thabit, all documented by name in the central cut alerts.
(m) COVERED (re-verified by the assembler in the delivered batch files
by name + full lineage): 5171 <- 584 (batch36), 5181 <- 442 (batch28),
5182 <- 634 (batch39), 5189 <- 540 (batch34).
(n) DEFERRED BY NAME: 5180 عمير بن حبيب #189 (see (d)). Active
name-deferrals after this batch: 186 (highest 189 minus resolved #90
and #104, batch-303 rule).
(o) BREAKS: 5 new in this sweep (327-331, see (e)). Next break 332.
(p) 5199 عنبسة بن أبي رائطة (scouted for batch 353): no IW page
between 5632 (TK 4529, entry 5198) and 5633 (TK 4530, entry 5200),
and his name occurs in neither body — no TK tarjama; a deferral
candidate (#190) for batch 353 to decide live.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
STAGE = BASE + 'tmp/352/stage352.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live
    5170: (4504, 5600, 356), 5172: (4506, 5602, 356),
    5173: (4507, 5603, 356), 5174: (4508, 5604, 356),
    5175: (4509, 5605, 356), 5176: (4510, 5607, 356),
    5177: (4511, 5608, 357), 5178: (None, 5610, 357),
    5179: (4512, 5612, 357), 5183: (4515, 5617, 357),
    5184: (4516, 5618, 357), 5185: (4517, 5619, 357),
    5186: (4518, 5620, 357), 5187: (4519, 5621, 357),
    5188: (4520, 5622, 357), 5190: (4522, 5624, 358),
}
OFF = {  # (TK offset, IW offset): TK = entry - 666 (5170-5177), - 667
    # (5179, after the unnumbered tamyiz tarjama 5178), - 668 (5183-5190,
    # after deferred 5180); IW = TK + 1096 (5600-5605), + 1097 (5607-5608),
    # + 1100 (5612), + 1102 (5615-5624)
    5170: (666, 1096), 5172: (666, 1096), 5173: (666, 1096),
    5174: (666, 1096), 5175: (666, 1096), 5176: (666, 1097),
    5177: (666, 1097), 5178: (None, None), 5179: (667, 1100),
    5183: (668, 1102), 5184: (668, 1102), 5185: (668, 1102),
    5186: (668, 1102), 5187: (668, 1102), 5188: (668, 1102),
    5190: (668, 1102),
}
ORDER = [5170, 5172, 5173, 5174, 5175, 5176, 5177, 5178, 5179, 5183,
         5184, 5185, 5186, 5187, 5188, 5190]
N0 = 5700

FULL_FIX = {}  # no full correction - 5186 follows the LIVE page (see (f))
NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads
HI_FIX = {}  # no hi fix - all 16 records hi=1 (decision (i))
CHAIN_HEAD_FIX = {}
BOX_NAME_FIX = {}  # no box-name fix - lists verified against live reads
HADITH_FIX = {}  # no hadith enrichment - every بنصه field quotes its matn
KEEPS = {}  # records arrive pre-trimmed; drops computed from full_lists

ALERTS_ADD = {}  # no added alerts - all extra alerts are in the stage records
ALERT_DROP = {}  # no dropped alerts
ALERT_FIX = {}
AQRAN_ADD = {}  # no aqran in this batch - no qarin dropped by any trim

# numbering-note suffixes (adjacent covered / deferred / breaks / next batch)
NOTE_SUFFIX = {
 5170: '، وقبله المدخل 5169 مادة الدفعة 351، وبعده المدخل 5171 مغطى '
       'بالسجل 584',
 5172: '، وقبله المدخل 5171 مغطى بالسجل 584، وبعده المدخل 5173 مادة هذه '
       'الدفعة',
 5173: '، وقبله المدخل 5172 مادة هذه الدفعة، وبعده المدخل 5174 مادة هذه '
       'الدفعة',
 5174: '، وقبله المدخل 5173 مادة هذه الدفعة، وبعده المدخل 5175 مادة هذه '
       'الدفعة',
 5175: '، وقبله المدخل 5174 مادة هذه الدفعة، وبعده صفحة الإحالة 5606 '
       'عمران بن يزيد وهي الكسر 327 ثم المدخل 5176 مادة هذه الدفعة',
 5176: '، وقبله صفحة الإحالة 5606 عمران بن يزيد وهي الكسر 327، وبعده '
       'المدخل 5177 مادة هذه الدفعة',
 5177: '، وقبله المدخل 5176 مادة هذه الدفعة، وبعده صفحة الإحالة 5609 '
       'عمران القصير وهي الكسر 328 ثم المدخل 5178 مادة هذه الدفعة',
 5178: '، وقبله صفحة الإحالة 5609 عمران القصير وهي الكسر 328، وبعده '
       'صفحة الإحالة 5611 عمران القطان وهي الكسر 329 ثم المدخل 5179 '
       'مادة هذه الدفعة',
 5179: '، وقبله صفحة الإحالة 5611 عمران القطان وهي الكسر 329، وبعده '
       'صفحة الإحالة 5613 عمير بن الأسود وهي الكسر 330 ثم صفحة الوهم '
       '5614 عمير بن حبيب وهي الكسر 331 والمدخل 5180 مؤجل بالاسم لعدم '
       'وجود ترجمة مستقلة له عند المزي والمدخل 5181 مغطى بالسجل 442 '
       'والمدخل 5182 مغطى بالسجل 634',
 5183: '، وقبله المدخل 5182 مغطى بالسجل 634، وبعده المدخل 5184 مادة هذه '
       'الدفعة',
 5184: '، وقبله المدخل 5183 مادة هذه الدفعة، وبعده المدخل 5185 مادة هذه '
       'الدفعة',
 5185: '، وقبله المدخل 5184 مادة هذه الدفعة، وبعده المدخل 5186 مادة هذه '
       'الدفعة',
 5186: '، وقبله المدخل 5185 مادة هذه الدفعة، وبعده المدخل 5187 مادة هذه '
       'الدفعة',
 5187: '، وقبله المدخل 5186 مادة هذه الدفعة، وبعده المدخل 5188 مادة هذه '
       'الدفعة',
 5188: '، وقبله المدخل 5187 مادة هذه الدفعة، وبعده المدخل 5189 مغطى '
       'بالسجل 540',
 5190: '، وقبله المدخل 5189 مغطى بالسجل 540، وبعده المدخل 5191 مادة '
       'الدفعة 353',
}

KEYS = ['n', 'name', 'full', 'rank', 'tabaqa', 'birth', 'age', 'death', 'city',
        'kunya', 'places', 'gauge', 'hi', 'aqran', 'chain', 'chain_title',
        'jarh', 'hadith', 'alerts', 'shuyukh', 'talamid']

def B(name, death='غير مذكورة', status='thabit'):
    return {'name': name, 'death': death, 'status': status}

def clean(s, strip_colon=True):
    if not isinstance(s, str):
        return s
    if strip_colon:
        # brackets in OUR OWN text (alerts/jarh/hadith) are rephrased away:
        # they would render as tofu AND fail the visible-field scan (batch
        # 334 decision (c)); brackets in `full` are Taqrib-verbatim and are
        # kept (strip_colon=False path never reaches here)
        s = s.replace(':', '').replace('[', '').replace(']', '')
    s = (s.replace(' ـ ', '، ')
          .replace('\ufdfa', 'صلى الله عليه وسلم')
          .replace('+', ' زائد ').replace('=', 'يساوي')
          .replace('(', ' ').replace(')', ' '))
    return re.sub(r'\s+', ' ', s).strip()

def clean_deep(x, strip_colon=True):
    if isinstance(x, str):
        return clean(x, strip_colon)
    if isinstance(x, list):
        return [clean_deep(v, strip_colon) for v in x]
    if isinstance(x, dict):
        return {k: clean_deep(v, strip_colon) for k, v in x.items()}
    return x

def add_alert(rec, name, note):
    rec['alerts'].append({'name': name, 'note': note})

def norm_death(d):
    if isinstance(d, str):
        s = d.strip()
        if s == '':
            return 'غير مذكورة'
        if re.fullmatch(r'\d+ هـ', s):
            return 'ت ' + s
        if re.fullmatch(r'بعد \d+ هـ', s):
            return 'ت ' + s
        if re.fullmatch(r'\d+', s):
            return 'ت ' + s + ' هـ'
        if s == 'غير مذكورة في الترجمة':
            return 'غير مذكورة'
    return d

# relation prefixes stripped from box names (batch-328 convention)
REL_PREFIXES = ('ابن ابن أخيه ', 'ابن أخيه ', 'ابن أخيها ',
                'أبوه ', 'جده ', 'عمه ', 'خاله ', 'ابنه ')
def strip_rel(name):
    for p in REL_PREFIXES:
        if name.startswith(p):
            return name[len(p):]
    return name

def clean_box_list(lst):
    out = []
    for b in lst:
        nb = {'name': BOX_NAME_FIX.get(b['name'], b['name']),
              'death': norm_death(b.get('death', 'غير مذكورة')),
              'status': b.get('status', 'thabit')}
        nb['name'] = strip_rel(nb['name'])
        out.append(nb)
    return out

stage = json.load(open(STAGE, encoding='utf-8'))
stage_rec = {r['entry']: r for r in stage['records']}
stage_full = {int(k): v for k, v in stage['full_lists'].items()}
by_entry = {}
for e in ORDER:
    assert e in stage_rec, e
    by_entry[e] = ('stage', stage_rec[e])
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    src, r = by_entry[e]
    tk, iw, sh = NUM[e]
    n = N0 + i
    # `full` keeps its brackets (verbatim Taqrib); every other field is
    # cleaned as in batch 351
    rec = {}
    for k in KEYS:
        if k == 'n':
            continue
        rec[k] = clean_deep(r[k], strip_colon=(k != 'full'))
    rec['n'] = n
    rec['gauge'] = 0
    # Latin status words in alert notes -> Arabic (scan forbids Latin)
    for a in rec['alerts']:
        a['note'] = (a['note'].replace('mukhtalaf', 'مختلف فيه')
                              .replace('mursal', 'مرسلة')
                              .replace('thabit', 'ثابت'))
    # normalize bare box deaths and strip relation prefixes from box names
    for side in ('shuyukh', 'talamid'):
        for b in rec[side]:
            b['death'] = norm_death(b['death'])
            b['name'] = BOX_NAME_FIX.get(b['name'], b['name'])
            b['name'] = strip_rel(b['name'])
    # ---- assembler corrections ----
    if e in HI_FIX:
        rec['hi'] = HI_FIX[e]
    if e in CHAIN_HEAD_FIX:
        rec['chain'][0] = CHAIN_HEAD_FIX[e]
    if e in FULL_FIX:
        rec['full'] = FULL_FIX[e]
    if e in NAME_FIX:
        rec['name'] = NAME_FIX[e]
    if e in HADITH_FIX:
        rec['hadith'] = rec['hadith'] + HADITH_FIX[e]
    if e in AQRAN_ADD:
        rec['aqran'] = list(AQRAN_ADD[e])
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    for a in rec['alerts']:
        if e in ALERT_FIX and a['name'] in ALERT_FIX[e]:
            a['note'] = ALERT_FIX[e][a['name']]
    # drop scout-artifact alerts (none in this batch)
    if e in ALERT_DROP:
        rec['alerts'] = [a for a in rec['alerts']
                         if a['name'] not in ALERT_DROP[e]]
    # ---- end corrections ----
    rec['jarh'] = clean(rec['jarh'])
    rec['hadith'] = clean(rec['hadith'])
    for a in rec['alerts']:
        a['note'] = clean(a['note'])
    # chain position must carry this narrator's own name
    hi = rec['hi']
    assert 0 <= hi < len(rec['chain']), (e, hi)
    rec['chain'][hi] = rec['name']
    for f in ('birth', 'age', 'death', 'city', 'kunya'):
        if not rec[f]:
            rec[f] = 'غير مذكورة'
    if isinstance(rec['places'], str):
        rec['places'] = [rec['places']] if rec['places'] else []
    # replace the numbering note with the live-verified numbering note
    off_tk, off_iw = OFF[e]
    if tk is None:
        # decision (c): 5178 has a genuine but unnumbered TK tarjama
        note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي '
                'بلا رقم مستقل في التمييز وإسلام ويب %d والشاملة ص %d'
                % (iw, sh))
    else:
        note = ('ترقيم تراجم المزي والتقريب عند التجميع الحي، ترجمة المزي %d '
                'وإسلام ويب %d والشاملة ص %d، فالفرق مدخل التقريب ناقص الترجمة '
                '%d، وإسلام ويب يساوي الترجمة زائد %d' % (tk, iw, sh, off_tk, off_iw))
    note += NOTE_SUFFIX[e]
    note += '، وكل الصفحات فتحت حيا عند التجميع'
    new_alerts = []
    for a in rec['alerts']:
        if a['name'].startswith('ترقيم تراجم المزي والتقريب'):
            new_alerts.append({'name': 'ترقيم تراجم المزي والتقريب',
                               'note': note})
        elif a['name'] == 'مسودة كشاف':
            continue
        else:
            new_alerts.append(a)
    # unify the box-deaths note on the batch-320 wording
    for a in new_alerts:
        if a['name'] == 'وفيات الصناديق':
            a['note'] = ('سنوات وفيات الشيوخ والتلاميذ في الصناديق هي '
                         'المشهورة المتداولة لا نص المزي في كل موضع وما لم '
                         'يتحرر أثبت غير مذكورة')
    if not any(a['name'] == 'وفيات الصناديق' for a in new_alerts):
        new_alerts.append({'name': 'وفيات الصناديق',
                           'note': 'وفيات الشيوخ والتلاميذ في الصناديق من سجل الكتاب الموحد'})
    rec['alerts'] = new_alerts
    # ---- full (untrimmed) lists for the archive ----
    src_full = stage_full[e]
    full_lists = {}
    for side in ('shuyukh', 'talamid'):
        full_lists[side] = clean_box_list(src_full[side])
    full = copy.deepcopy(rec)
    full['entry'] = e
    full['shuyukh'] = full_lists['shuyukh']
    full['talamid'] = full_lists['talamid']
    archive.append(full)
    # ---- fame-first 6+6 trims (records arrive pre-trimmed - assert
    # their lists are within the full lists; the drop comes from the
    # full-vs-record diff)
    keeps = KEEPS.get(e, {})
    dropped = {}
    for side in ('shuyukh', 'talamid'):
        if side in keeps:
            keep = keeps[side]
            names = [b['name'] for b in rec[side]]
            for k in keep:
                assert k in names, (e, side, k)
            dropped[side] = [b['name'] for b in rec[side] if b['name'] not in keep]
            rec[side] = [b for b in rec[side] if b['name'] in keep]
        else:
            fn = [b['name'] for b in full_lists[side]]
            rn = [b['name'] for b in rec[side]]
            assert all(x in fn for x in rn), (e, side, 'record name outside full list')
            if fn != rn:
                dropped[side] = [x for x in fn if x not in rn]
    if dropped:
        rec['alerts'] = [a for a in rec['alerts']
                         if 'القائمتان' not in a['name']
                         and 'القائمتين' not in a['name']
                         and 'قطع' not in a['name']]
        parts = []
        if dropped.get('shuyukh'):
            parts.append('أسقط من الشيوخ بالشهرة، ' + '، '.join(dropped['shuyukh']))
        if dropped.get('talamid'):
            parts.append('أسقط من التلاميذ بالشهرة، ' + '، '.join(dropped['talamid']))
        rec['alerts'].append({'name': 'قطع القوائم بالشهرة',
                              'note': '؛ '.join(parts) +
                                      '، والقائمتان الكاملتان محفوظتان في أرشيف القوائم الكاملة'})
    records.append({k: rec[k] for k in KEYS})

with open(BASE + 'data/full_lists_archive/batch352_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch352.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=1)

tot_s = sum(len(r['shuyukh']) for r in records)
tot_t = sum(len(r['talamid']) for r in records)
full_s = sum(len(r['shuyukh']) for r in archive)
full_t = sum(len(r['talamid']) for r in archive)
print('records:', len(records), 'n:', records[0]['n'], '-', records[-1]['n'])
print('box relations total:', tot_s + tot_t, '(shuyukh', tot_s, '+ talamid', tot_t, ')')
print('full relations total:', full_s + full_t, '(shuyukh', full_s, '+ talamid', full_t, ')')
print('dropped by trim:', (full_s + full_t) - (tot_s + tot_t))
for r in records:
    print(r['n'], len(r['shuyukh']), len(r['talamid']), len(r['alerts']), r['name'])

# -*- coding: utf-8 -*-
"""Assemble batch 348 from the race-feed file cand_5088_5119.json (the first
16 new records of the slice: entries 5089, 5090, 5091, 5092, 5093, 5094,
5095, 5096, 5097, 5098, 5101, 5102, 5103, 5104, 5105, 5106; the remaining
9 new records 5107, 5108, 5111, 5113, 5114, 5115, 5116, 5117, 5118 stay
for batch 349 with the next slice). 16 new narrators (5636-5651) in entry
order; in range 5088-5106 (19 entries): 3 covered (5088 Amr ibn Awn
<- 1347 batch84, 5099 Amr ibn Qays ibn Thawr <- 792 batch49, 5100 Amr ibn
Qays al-Malai <- 900 batch56 - ALL THREE verified by the assembler directly
in their batch files: name + rank + tabaqa + death match the cand coverage
blocks AND the live TK heads) + 0 deferred by name + 5 new breaks
(316: IW 5520 Amr ibn Quhayd numbered tarjama with no Taqrib entry; 317: IW
5522 referral Ibn Umm Maktum; 318: IW 5526 referral Amr ibn Kurdi; 319: IW
5527 referral Amr ibn Kab; 320: IW 5531 wahm Amr ibn Malik); next break
321; next name-deferral 187. Resume batch 349 from entry 5107.
LIVE-NUMBERS MAP (task brief + cand file, re-opened LIVE by the assembler
this run: every IW page 5509-5532 fetched with direct urllib + a browser
User-Agent, no reCAPTCHA, heads + TK numbers + shuyukh/talamid lists +
jarh/hadith phrases checked against the saved bodies in tmp/348/iw_*.html;
Shamela book 8609 pp. 351-352 fetched live with curl after urllib failed
6 times, tmp/348/sh_*.html, and every Taqrib entry 5089-5106 read verbatim;
tmp/check348_pre.py): TK = entry - 665 for entries 5089-5098, then entry -
664 from 5099 on (break 316 consumes TK 4434), EXCEPT the swapped pair:
5104 TK 4441 (offset 663) and 5105 TK 4440 (offset 665) because al-Mizzi
presents the Hamadani al-Janbi (5105) before the Nakri (5104); IW = TK +
1086, then +1087 (break 317), then +1089 (breaks 318-319), then +1090
(break 320). Shamela 351 for entries 5088-5098, 352 for 5099-5106. The
cand file is ASSEMBLY-FINAL (all heads opened live at its assembly); the
assembler re-verified every head live anyway, per the task. The
numbering-note format is the same single format as batches 346-347 - the
assembler replaces it with the central numbering note. The cut alerts are
named like the batch-345 central cut alert - the assembler filter drops any
alert whose name contains cut-words before appending the central cut alert,
so no record carries the cut twice.
DECISIONS (assembler):
(a) NO full CORRECTION: the assembler re-checked every full against
tmp/taqrib_norm.txt with the verify341 parser (tmp/check348_pre.py step 4):
16/16 tokens and symbols match, 0 fails - and against the LIVE Shamela
pages 351-352 read this run, verbatim. The 2 fails printed by step 4
are a checker artifact: 5093s rank is the placeholder for unmentioned rank
(no rank word in Taqrib entry 5093 at all) and the checker splits multi-word
ranks before matching; the data is correct.
(b) HI DEFECT FIXED (5094): Sahabi record carries hi=0 with chain
[Prophet, name, ...]. The book convention (batch1: Abu Hurayra
hi=1, chain[0]=Prophet, chain[1]=narrator) is hi=1; with hi=0 the
assemblers chain[hi]=name assignment would OVERWRITE the Prophet with
the narrators name and lose the Prophet from the chain. HI_FIX =
{5094: 1}. Verified in tmp/check348_pre.py step 6.
(c) TWO NON-THABIT RELATIONS, BOTH PRESERVED IN THEIR BOXES: 5093s
shaykh the Prophet, mursal (his sahaba is not established - live IW 5514
and the records two alerts), in his 3-shaykh box, no trim on 5093 at all;
5105s shaykh Abu Rayhana, mukhtalaf (disputed hearing - live IW 5529),
in his 3-shaykh box, no trim on 5105 at all. DROPPED_NONTHABIT_OK stays
empty in verify348.py and no trim drops a non-thabit relation (all 155
dropped names are thabit).
(d) NUMBERING-NOTE OFFSET CORRECTIONS (5104/5105): the cand notes state
TK offset 664 for both - WRONG: live arithmetic is 5104 - 4441 = 663 and
5105 - 4440 = 665 (the al-Mizzi swap). The assembler writes the live
offsets in the central numbering note (tmp/check348_pre.py step 1 flags
both). The cand notes TK/IW/Shamela numbers themselves are all correct.
(e) EMPTY BOX DEATH: none in this batch (no empty death in any full list).
(f) BRACKET ALERTS: none - no full in this batch carries brackets
(verify348.py visible-field scan: 0 bracket pairs).
(g) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists by EXACT name diff): 5089 (10+15 -> 6+6), 5090 (7+11 ->
6+6), 5098 (talamid 10 -> 6), 5101 (40+15 -> 6+6), 5102 (talamid 10 ->
6), 5103 (11+16 -> 6+6), 5104 (talamid 15 -> 6), 5106 (51+22 -> 6+6);
155 dropped, all thabit, all documented by name in the central cut
alerts. Exact diff matters here: the loose same-person matcher falsely
merges Said ibn Zayd brother of Hammad ibn Zayd with Hammad ibn Zayd
(5104 talamid - brothers, different men); both are correctly in the cand
cut alert (9 names) and in the central cut alert
(tmp/check348_pre.py step 2).
(h) HASH-SIGN TOFU (batch 343, AGENTS.md): hash renders as a tofu box in
alerts - no deferral numbers appear in this batchs notes at all (0 new
deferrals), and the visible-field scan includes the hash sign. Numbering
notes write the Arabic word for equals instead of the sign (batch 320
tofu lesson). Latin status words in alert notes are replaced with Arabic
(visible-field scan forbids Latin).
(i) WEAK JARH/HADITH FLAGS (tmp/check348_pre.py step 5) - all are
checker artifacts (framing words) or بخ-expansions, substance confirmed
live: 5090 (Bukhari and al-Nasai) - live IW 5511 says al-Nasai narrated
from him (Bukhari from the symbol); 5095 (those words) - live IW 5516
verbatim; 5097 (al-Adab al-Mufrad) - live IW 5518 says al-Adab (expansion
of the symbol); 5101 (Bukhari cited him as witness, the Four narrated)
- live IW 5524 verbatim; 5104 (Ibn Hibban mentioned him in al-Thiqat) -
live IW 5530 verbatim; 5105 (narrated by al-Bukhari, al-Tirmidhi, al-Nasai)
- live IW 5529 says al-Tirmidhi and al-Nasai narrated it (the checker
misses them because the body writes narrated-it forms).
(j) 5093 rank/tabaqa unmentioned: Taqrib entry 5093 gives no rank and
no tabaqa (only disputed sahaba, has a hadith); the record keeps the
books standard placeholder, documented by its alert on disputed sahaba
with rank and tabaqa unmentioned.
(k) CAND TABLE NAME ERRORS (corrected by the live read, data unaffected):
the cand .md table names entry 5094 as Amr ibn Ghaziyya al-Ansari
al-Mazini and entry 5095 as Amr ibn Farrukh al-Madani - WRONG: the live
Taqrib entries on Shamela 351 read Amr ibn al-Faghwa al-Khuzai (5094)
and Amr ibn Qatada al-Yamami al-Hijazi (5095), matching the cand records
names and full fields and the live TK heads (IW 5515/5516). The records
were right; the table rows were mislabeled. Same for 5096 (al-Shami in
the table, al-Suri live and in the record) and 5097 (Qurra judge of
Jordan in the table, Abu Qurra Salama ibn Muawiya live and in the record).
"""


import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND1 = BASE + 'data/ahead_candidates/cand_5088_5119.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live this run
    5089: (4424, 5510, 351), 5090: (4425, 5511, 351),
    5091: (4426, 5512, 351), 5092: (4427, 5513, 351),
    5093: (4428, 5514, 351), 5094: (4429, 5515, 351),
    5095: (4430, 5516, 351), 5096: (4431, 5517, 351),
    5097: (4432, 5518, 351), 5098: (4433, 5519, 351),
    5101: (4437, 5524, 352), 5102: (4438, 5525, 352),
    5103: (4439, 5528, 352), 5104: (4441, 5530, 352),
    5105: (4440, 5529, 352), 5106: (4442, 5532, 352),
}
OFF = {  # (TK offset, IW offset): TK = entry - 665 (5089-5098), - 664 from 5099
    # (break 316 consumes TK 4434), except the swapped pair 5104: 663,
    # 5105: 665; IW = TK + 1086, then +1087 (317), +1089 (318-319), +1090 (320)
    5089: (665, 1086), 5090: (665, 1086), 5091: (665, 1086),
    5092: (665, 1086), 5093: (665, 1086), 5094: (665, 1086),
    5095: (665, 1086), 5096: (665, 1086), 5097: (665, 1086),
    5098: (665, 1086), 5101: (664, 1087), 5102: (664, 1087),
    5103: (664, 1089), 5104: (663, 1089), 5105: (665, 1089),
    5106: (664, 1090),
}
ORDER = [5089, 5090, 5091, 5092, 5093, 5094, 5095, 5096, 5097, 5098,
         5101, 5102, 5103, 5104, 5105, 5106]
N0 = 5636

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 pp. 351-352: none - all 16 cand `full` fields match the norm
# verbatim (tokens + symbols) and the live Shamela pages read this run,
# checked by the assembler with the verify341 parser, tmp/check348_pre.py
# step 4: 0 fails on full tokens/symbols (decision (a))
FULL_FIX = {}

NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads

# HI DEFECT (decision (b)): 5094 is a Sahabi with chain[0]='النبي محمد'
# and hi=0 in the cand record; the book convention (batch1) is hi=1 so
# chain[hi]=name puts the full name at chain[1] and keeps the Prophet head
HI_FIX = {5094: 1}
CHAIN_HEAD_FIX = {}

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

# bracket alerts (decision (f), batch 345 precedent): no `full` in this
# batch carries brackets, so no bracket alert is added
ALERTS_ADD = {}  # no bracket alerts - no `full` in this batch carries brackets

# alert-number correction (decision (d)): none - no alert in this batch
# cites a record number
ALERT_FIX = {}  # no alert-number correction - no alert cites a record number

# numbering-note suffixes (adjacent covered / next batch)
# NOTE: no deferral numbers in this batch (0 new deferrals); none written
NOTE_SUFFIX = {
 5089: '، وقبله المدخل 5088 مغطى بالسجل 1347، وبعده المدخل 5090 مادة هذه '
       'الدفعة',
 5090: '، وقبله المدخل 5089 مادة هذه الدفعة، وبعده المدخل 5091 مادة هذه '
       'الدفعة',
 5091: '، وقبله المدخل 5090 مادة هذه الدفعة، وبعده المدخل 5092 مادة هذه '
       'الدفعة',
 5092: '، وقبله المدخل 5091 مادة هذه الدفعة، وبعده المدخل 5093 مادة هذه '
       'الدفعة',
 5093: '، وقبله المدخل 5092 مادة هذه الدفعة، وبعده المدخل 5094 مادة هذه '
       'الدفعة',
 5094: '، وقبله المدخل 5093 مادة هذه الدفعة، وبعده المدخل 5095 مادة هذه '
       'الدفعة',
 5095: '، وقبله المدخل 5094 مادة هذه الدفعة، وبعده المدخل 5096 مادة هذه '
       'الدفعة',
 5096: '، وقبله المدخل 5095 مادة هذه الدفعة، وبعده المدخل 5097 مادة هذه '
       'الدفعة',
 5097: '، وقبله المدخل 5096 مادة هذه الدفعة، وبعده المدخل 5098 مادة هذه '
       'الدفعة',
 5098: '، وقبلها المدخل 5097 مادة هذه الدفعة، وبعدها صفحة الوهم إسلام ويب '
       '5520 عمرو بن قهيد الكسر 316 ثم المدخل 5099 مغطى بالسجل 792',
 5101: '، وقبلها المدخل 5100 مغطى بالسجل 900 والمدخل 5099 مغطى بالسجل 792 '
       'وصفحة الإحالة إسلام ويب 5522 عمرو بن قيس بن زائدة الكسر 317، '
       'وبعدها المدخل 5102 مادة هذه الدفعة',
 5102: '، وقبلها المدخل 5101 مادة هذه الدفعة، وبعدها صفحتا الإحالة إسلام '
       'ويب 5526 عمرو بن كردي و5527 عمرو بن كعب الكسران 318 و319 ثم '
       'المدخل 5103 مادة هذه الدفعة',
 5103: '، وقبلها صفحتا الإحالة إسلام ويب 5526 و5527، وبعدها المدخل 5104 '
       'مادة هذه الدفعة، وترتيب المزي يقدم الهمداني صاحب المدخل 5105 على '
       'النكري صاحب المدخل 5104',
 5104: '، وقبلها المدخل 5103 مادة هذه الدفعة، وبعدها المدخل 5105 مادة هذه '
       'الدفعة، وترتيب المزي يقدم الهمداني صاحب المدخل 5105 عليه فترجمته '
       '4440 قبل ترجمته 4441',
 5105: '، وقبلها المدخل 5104 مادة هذه الدفعة، وبعدها صفحة الوهم إسلام ويب '
       '5531 عمرو بن مالك الكسر 320 ثم المدخل 5106 مادة هذه الدفعة، '
       'وترتيب المزي يقدمه على النكري صاحب المدخل 5104 فترجمته 4440 قبل '
       'ترجمته 4441',
 5106: '، وقبلها صفحة الوهم إسلام ويب 5531 عمرو بن مالك الكسر 320، '
       'وبعدها المدخل 5107 مادة الدفعة 349',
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
            # (assembler, batch 347, decision (e)): an empty box death is
            # not a value - no delivered batch has one; the book's standard
            # placeholder for an unestablished box death is 'غير مذكورة'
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

cand1 = json.load(open(CAND1, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand1['records']}
cand_full = dict(cand1['full_lists'])
by_entry = {}
for e in ORDER:
    assert e in cand_rec, e
    by_entry[e] = ('cand', cand_rec[e])
missing = [e for e in ORDER if e not in by_entry]
assert not missing, missing

records, archive = [], []
for i, e in enumerate(ORDER):
    src, r = by_entry[e]
    tk, iw, sh = NUM[e]
    n = N0 + i
    # `full` keeps its colon (verbatim Taqrib); every other field is
    # cleaned as in batch 343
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
    for a in ALERTS_ADD.get(e, []):
        add_alert(rec, a['name'], a['note'])
    for a in rec['alerts']:
        if e in ALERT_FIX and a['name'] in ALERT_FIX[e]:
            a['note'] = ALERT_FIX[e][a['name']]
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
    # replace the cand numbering note with the live-verified numbering note
    off_tk, off_iw = OFF[e]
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
    full_lists = {}
    for side in ('shuyukh', 'talamid'):
        full_lists[side] = clean_box_list(cand_full[str(e)][side])
    full = copy.deepcopy(rec)
    full['entry'] = e
    full['shuyukh'] = full_lists['shuyukh']
    full['talamid'] = full_lists['talamid']
    archive.append(full)
    # ---- fame-first 6+6 trims (cand records arrive pre-trimmed - assert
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

with open(BASE + 'data/full_lists_archive/batch348_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch348.json', 'w', encoding='utf-8') as f:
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

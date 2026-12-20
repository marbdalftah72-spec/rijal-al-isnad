# -*- coding: utf-8 -*-
"""Assemble batch 347 from the race-feed file cand_5056_5087.json (the 16
remaining new records: entries 5067, 5068, 5069, 5072, 5073, 5074, 5075,
5076, 5078, 5079, 5080, 5082, 5084, 5085, 5086, 5087; entries 5056-5066
were consumed by batch 346). 16 new narrators (5620-5635) in entry order;
in range 5067-5087 (21 entries): 5 covered (5070 عمرو بن عبسة السلمي
<- 395 batch25, 5071 عمرو بن عبيد بن باب <- 834 batch52, 5077 عمرو بن
عثمان بن عفان <- 609 batch38, 5081 عمرو بن علي بن بحر الفلاس <- 127
batch8, 5083 عمرو بن أبي عمرو ميسرة <- 838 batch52 - ALL FIVE verified
by the assembler directly in their batch files: name + rank + tabaqa +
death match the cand coverage blocks AND the live Taqrib entries on
Shamela 350/351) + 0 deferred by name + 0 new breaks; next break 316;
next name-deferral #187. Resume batch 348 from entry 5088.
LIVE-NUMBERS MAP (task brief + cand file, re-opened LIVE by the assembler
this run: every IW page 5488-5508 fetched with direct urllib/curl + a
browser User-Agent, no reCAPTCHA, heads + TK numbers + shuyukh/talamid
lists + jarh/hadith phrases checked against the saved bodies in
tmp/347/iw_*.html; Shamela book 8609 pp. 349-351 fetched live the same
way and every Taqrib entry 5067-5087 read verbatim, tmp/347/sh_*.html;
tmp/check347_pre.py): TK = entry - 665 throughout; IW = TK + 1086
throughout (no new break in this range - the two referral pages 5472 and
5486 were already counted as breaks 314-315 in batch 346). Shamela 349
for entry 5067, 350 for 5068-5080, 351 for 5082-5087. The cand file is
ASSEMBLY-FINAL (verification field: all 25 pending records verified
against the live TK bodies 2026-12-05); the assembler re-verified every
head live anyway, per the task. The numbering-note format is the same
single format as batch 346 - the assembler replaces it with the central
numbering note. The cut alerts are named «القائمتان» - the assembler
filter (batch 345) drops any alert whose name contains 'قطع' or
'القائمتين' or 'القائمتان' before appending the central cut alert, so no
record carries the cut twice.
DECISIONS (assembler):
(a) NO `full` CORRECTION: the assembler re-checked every `full` against
tmp/taqrib_norm.txt with the verify341 parser (tmp/check347_pre.py step 4):
16/16 match, 0 fails - and against the LIVE Shamela pages 349-351 read
this run, verbatim including the four bracket pairs (5067 [أبو معاوية],
5072 [ثقة، من الثانية], 5082 [الصغير], 5087 [صحابي]); so FULL_FIX is
empty (seventh batch in a row with no correction - the last was batch
344's four).
(b) HI DEFECT FIXED (5086/5087): both Sahaba records carry hi=0 with
chain ['النبي محمد', <abbreviated name>, ...]. The book convention
(batch1: Abu Hurayra hi=1, chain[0]='النبي محمد', chain[1]=narrator) is
hi=1; with hi=0 the assembler's chain[hi]=name assignment would OVERWRITE
'النبي محمد' with the narrator's name and lose the Prophet from the
chain. HI_FIX = {5086: 1, 5087: 1}; chain[1] then takes the full name
(5086: 'عمرو بن عوف بن زيد المزني' -> full '... بن ملحة المزني'; 5087
already full). Verified in tmp/check347_pre.py step 6.
(c) TWO NON-THABIT RELATIONS, BOTH PRESERVED IN THEIR BOXES: 5072's
talmid عيسى بن عمر الهمداني, mursal («روى عنه ولم يدركه» - live IW 5493),
in his 4-talmid box, no trim on 5072 at all; 5086's shaykh بلال بن الحارث
المزني, mukhtalaf («إن كان محفوظا» - live IW 5507), in his 1-shaykh box,
no trim on 5086 at all. DROPPED_NONTHABIT_OK stays empty in verify347.py
and no trim drops a non-thabit relation (all 80 dropped names are thabit).
(d) ALERT NUMBER CORRECTED (5072 «زهده وشهادته»): the cand alert says
«وأبوه عتبة بن فرقد هو الراوي 513 لا هو» - WRONG: record 513 is عبد الله
بن ربيعة بن فرقد السلمي (the maternal uncle of عمرو بن عتبة, per his own
full field «خال عمرو بن عتبة بن فرقد»); عتبة بن فرقد himself is record
5168 (batch318: «عتبة بن فرقد بن يربوع السلمي»). ALERT_FIX corrects the
number to 5168. The other two cross-reference alerts check out live:
5073 «أبوه مغطى لا هو» (father عثمان بن سعيد = 1577, batch98) and 5086
«طريق حديثه» (son عبد الله بن عمرو بن عوف = 4414, batch271) and 5082
«اسمه والصغير والأكبر» (أبو الزعراء الأكبر = 4558, batch280).
(e) EMPTY BOX DEATH NORMALIZED (5072): the full list gives عيسى بن عمر
الهمداني death '' (empty string) - no delivered batch has an empty box
death; norm_death now maps '' to 'غير مذكورة' in both the trimmed record
and the archive, the book's standard placeholder for an unestablished box
death.
(f) BRACKET ALERTS ADDED (batch 345 precedent - 5593/5603 carry a
«قوسان معقوفان في نص التقريب» alert): 5067 [أبو معاوية] and 5087
[صحابي] have no cand alert documenting their brackets (5087's brackets
were only in the numbering note, which the assembler replaces), so
ALERTS_ADD adds the bracket alert for both; 5072's brackets are already
documented by his «رتبته بين معقوفين» alert and 5082's by his «اسمه
والصغير والأكبر» alert («كلمة الصغير في نصه الكامل بين معقوفين»).
(g) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists by EXACT name diff): 5067 (talamid 7->6), 5073 (24+21
->6+6), 5074 (17+29 ->6+6), 5075 (talamid 17->6), 5084 (shuyukh 7->6);
80 dropped, all thabit, all documented by name in the central cut alerts.
Exact diff matters here: the loose same-person matcher falsely merges
«أبو داود» with «أبو بكر عبد الله بن أبي داود» (5073 talamid - different
men) and «عبد خير الهمداني» with «المسيب بن عبد خير الهمداني» (5084
shuyukh - father and son); both are correctly in the cand «القائمتان»
alerts and in the central cut alerts (tmp/check347_pre.py step 2).
(h) HASH-SIGN TOFU (batch 343, AGENTS.md): `#` renders as a tofu box in
alerts - no deferral numbers appear in this batch's notes at all (0 new
deferrals), and the visible-field scan includes `#`. Numbering notes
write «يساوي» instead of `=` (batch 320 tofu lesson). Latin status words
in alert notes («mukhtalaf», «mursal», «thabit») are replaced with Arabic
(visible-field scan forbids Latin).
(i) 5067's hadith «روى له البخاري في الأدب المفرد» - the live body (IW
5488) says «روى له البخاري في "الأدب"» and the head code is (بخ س ق):
«الأدب المفرد» is the expansion of the بخ code, not a body quote; the
substance is confirmed live.
(j) 5074's death ت 217 هـ: the Taqrib says «مات سنة سبع عشرة أو تسع
عشرة» and the cand «وفاته» alert documents both (Ibn Hibban 219, Abu Ali
al-Harrani 217 بالرقة); the record takes 217 (the Raqqa statement, the
narrator is al-Raqqi) with the dispute documented in the alert.
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND1 = BASE + 'data/ahead_candidates/cand_5056_5087.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live this run
    5067: (4402, 5488, 349), 5068: (4403, 5489, 350),
    5069: (4404, 5490, 350), 5072: (4407, 5493, 350),
    5073: (4408, 5494, 350), 5074: (4409, 5495, 350),
    5075: (4410, 5496, 350), 5076: (4411, 5497, 350),
    5078: (4413, 5499, 350), 5079: (4414, 5500, 350),
    5080: (4415, 5501, 350), 5082: (4417, 5503, 351),
    5084: (4419, 5505, 351), 5085: (4420, 5506, 351),
    5086: (4421, 5507, 351), 5087: (4422, 5508, 351),
}
OFF = {  # (TK offset, IW offset): TK = entry - 665; IW = TK + 1086 throughout
    5067: (665, 1086), 5068: (665, 1086), 5069: (665, 1086),
    5072: (665, 1086), 5073: (665, 1086), 5074: (665, 1086),
    5075: (665, 1086), 5076: (665, 1086), 5078: (665, 1086),
    5079: (665, 1086), 5080: (665, 1086), 5082: (665, 1086),
    5084: (665, 1086), 5085: (665, 1086), 5086: (665, 1086),
    5087: (665, 1086),
}
ORDER = [5067, 5068, 5069, 5072, 5073, 5074, 5075, 5076,
         5078, 5079, 5080, 5082, 5084, 5085, 5086, 5087]
N0 = 5620

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 pp. 349-351: none - all 16 cand `full` fields match the norm
# verbatim (tokens + symbols) and the live Shamela pages read this run,
# checked by the assembler with the verify341 parser, tmp/check347_pre.py
# step 4: 0 fails (decision (a))
FULL_FIX = {}

NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads

# HI DEFECT (decision (b)): 5086/5087 are Sahaba with chain[0]='النبي محمد'
# and hi=0 in the cand records; the book convention (batch1) is hi=1 so
# chain[hi]=name puts the full name at chain[1] and keeps the Prophet head
HI_FIX = {5086: 1, 5087: 1}
CHAIN_HEAD_FIX = {}

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

# bracket alerts (decision (f), batch 345 precedent): 5067 and 5087 have
# bracketed `full` fields with no cand alert documenting the brackets
ALERTS_ADD = {
 5067: [{'name': 'قوسان معقوفان في نص التقريب',
         'note': 'في متن التقريب قوسان معقوفان حول كنيته أبو معاوية وهما '
                 'من نص التقريب نفسه فيبقيان في حقل النص الكامل حرفيا '
                 'ويظهران مربع توفو في رأس الصفحة عند التصيير'}],
 5087: [{'name': 'قوسان معقوفان في نص التقريب',
         'note': 'في متن التقريب قوسان معقوفان حول لفظ صحابي وهما من نص '
                 'التقريب نفسه فيبقيان في حقل النص الكامل حرفيا ويظهران '
                 'مربع توفو في رأس الصفحة عند التصيير'}],
}

# alert-number correction (decision (d)): 5072's father عتبة بن فرقد is
# record 5168, not 513 (513 is his maternal uncle عبد الله بن ربيعة بن فرقد)
ALERT_FIX = {
 5072: {'زهده وشهادته':
        'كان أحد المذكورين بالزهد والعبادة والخوف والورع واستشهد في غزوة '
        'في خلافة عثمان وأبوه عتبة بن فرقد هو الراوي 5168 لا هو'},
}

# numbering-note suffixes (adjacent covered / next batch)
# NOTE: no deferral numbers in this batch (0 new deferrals); none written
NOTE_SUFFIX = {
 5067: '، وقبله المدخل 5066 مادة الدفعة 346، وبعده المدخل 5068 مادة هذه '
       'الدفعة',
 5068: '، وقبله المدخل 5067 مادة هذه الدفعة، وبعده المدخل 5069 مادة هذه '
       'الدفعة',
 5069: '، وقبله المدخل 5068 مادة هذه الدفعة، وبعده المدخل 5070 مغطى '
       'بالسجل 395',
 5072: '، وقبلها المدخل 5071 مغطى بالسجل 834 والمدخل 5070 مغطى بالسجل '
       '395، وبعدها المدخل 5073 مادة هذه الدفعة',
 5073: '، وقبلها المدخل 5072 مادة هذه الدفعة، وبعدها المدخل 5074 مادة '
       'هذه الدفعة',
 5074: '، وقبلها المدخل 5073 مادة هذه الدفعة، وبعدها المدخل 5075 مادة '
       'هذه الدفعة',
 5075: '، وقبلها المدخل 5074 مادة هذه الدفعة، وبعدها المدخل 5076 مادة '
       'هذه الدفعة',
 5076: '، وقبلها المدخل 5075 مادة هذه الدفعة، وبعدها المدخل 5077 مغطى '
       'بالسجل 609',
 5078: '، وقبلها المدخل 5077 مغطى بالسجل 609، وبعدها المدخل 5079 مادة '
       'هذه الدفعة',
 5079: '، وقبلها المدخل 5078 مادة هذه الدفعة، وبعدها المدخل 5080 مادة '
       'هذه الدفعة',
 5080: '، وقبلها المدخل 5079 مادة هذه الدفعة، وبعدها المدخل 5081 مغطى '
       'بالسجل 127',
 5082: '، وقبلها المدخل 5081 مغطى بالسجل 127، وبعدها المدخل 5083 مغطى '
       'بالسجل 838',
 5084: '، وقبلها المدخل 5083 مغطى بالسجل 838، وبعدها المدخل 5085 مادة '
       'هذه الدفعة',
 5085: '، وقبلها المدخل 5084 مادة هذه الدفعة، وبعدها المدخل 5086 مادة '
       'هذه الدفعة',
 5086: '، وقبلها المدخل 5085 مادة هذه الدفعة، وبعدها المدخل 5087 مادة '
       'هذه الدفعة',
 5087: '، وقبلها المدخل 5086 مادة هذه الدفعة، وبعدها المدخل 5088 مادة '
       'الدفعة 348',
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

with open(BASE + 'data/full_lists_archive/batch347_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch347.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 345 from TWO race-feed files: cand_4992_5023.json (entries
5014, 5017, 5018, 5019, 5021, 5023 - the six new records left in that slice)
+ cand_5024_5055.json (entries 5027, 5029, 5030, 5033, 5035, 5037, 5038,
5039, 5040, 5044). 16 new narrators (5588-5603) = Taqrib entries 5014,
5017, 5018, 5019, 5021, 5023, 5027, 5029, 5030, 5033, 5035, 5037, 5038,
5039, 5040, 5044 in entry order; in range 5014-5044 (31 entries): 10
covered (5020 عمرو بن خالد بن فروخ <- 1337 batch83_partC, 5024 عمرو بن
دينار المكي <- 38 batch3, 5025 عمرو بن دينار البصري <- 784 batch49, 5028
عمرو بن رافع بن الفرات <- 1452 batch90, 5031 عمرو بن زائدة <- 436
batch27, 5032 عمرو بن زرارة <- 1460 batch91, 5034 عمرو بن سعيد بن العاص
<- 501 batch31, 5041 عمرو بن سلمة الهمداني <- 520 batch32, 5042 عمرو بن
سلمة الجرمي <- 519 batch32, 5043 عمرو بن أبي سلمة التنيسي <- 1291
batch80 - ALL TEN verified by the assembler directly in their batch
files: name + rank + tabaqa + death match the cand coverage blocks) + 5
deferred by name (#181 عمرو بن حماد الأزدي 5015, #182 عمرو بن حماد العبدي
5016, #183 عمرو بن خالد الأعشى 5022, #184 عمرو بن دينار أبو خلدة 5026,
#185 عمرو بن سعيد الخولاني 5036 - all [تمييز] basis confirmed live in
the cand files; 5015/5016/5022 have numbered TK tarjamas 4351/4352/4358,
5026 has 4362, 5036 has NO tarjama at all) + 4 new breaks (310 IW 5449
referral between 5032/5033, 311 IW 5450 wahm between 5032/5033, 312 IW
5452 wahm between 5033/5034, 313 IW 5455 wahm between 5035/5037 - all
pure wahm/referral pages, no TK number); next break 314; next
name-deferral #186. Resume batch 346 from entry 5045.
LIVE-NUMBERS MAP (task brief + cand files, cross-checked programmatically
by the assembler this run: every cand record's numbering alert parsed and
matched the map exactly, tmp/check345_pre.py; BOTH cand files are
ASSEMBLY-FINAL - Taqrib verified live on Shamela book 8609 pp. 346-349
and Islamweb IW 5430-5463 re-opened live by the TK finishers on
2026-12-05 via direct urllib/curl fetch with a browser User-Agent, no
reCAPTCHA; the 4 break pages and the 5 deferral heads [تمييز] read live
and matched their recorded texts verbatim): TK = entry - 664 for entries
5014-5035, - 665 for 5037-5044 (5036 has no tarjama); IW = TK + 1080 for
entries 5014-5032, + 1082 for 5033 (referral 5449 + wahm 5450), + 1083 for
5035 (wahm 5452), + 1084 for 5037-5044 (wahm 5455). Shamela 346 for
entries 5014-5019, 347 for 5021-5033, 348 for 5035-5044. NOTE: the two
slices use DIFFERENT numbering-note formats (4992 slice: «ترجمة المزي N
وإسلام ويب M والشاملة ص S ... ناقص الترجمة K ... زائد J»; 5024 slice:
«رقم ترجمته في تهذيب الكمال N ومدخله في التقريب E وصفحة إسلام ويب M
وصفحة الشاملة S ... ناقص K ... زائد J») - the pre-check parses both, and
the assembler replaces both with the central numbering note. The 5024
slice's cut alerts are named «قطع القائمتين» / «قطع قائمة الشيوخ» (not
«قطع القوائم بالشهرة» and not containing the substrings 'القائمتان' or
'القطع') - the assembler filter was therefore widened to drop any alert
whose name contains 'قطع' or 'القائمتين' before appending the central
cut alert, so the 5024-slice records do not carry the cut twice.
DECISIONS (assembler):
(a) NO `full` CORRECTION: the assembler re-checked every `full` against
tmp/taqrib_norm.txt with the verify341 parser (tmp/check345_full.py):
16/16 match, 0 fails - the finisher's 4 corrections (5039/5044/5046/5049
in the .md; only 5039 and 5044 are in this batch) are already in the
records and confirmed by the parser (5039's «بفتح أوله ... بالجيم»,
5044's «بسكون اللام ... [و] يقال له رؤية»).
(b) CAND DEFECT FIXED - hi=0 on 5017/5019: the cand records carry hi=0
with chain[0]='النبي محمد' and chain[1]=the narrator's name, so the
assembler's chain[hi]=name assignment would overwrite the Prophet with
a duplicate narrator name. HI_FIX sets hi=1 and CHAIN_HEAD_FIX
normalises the chain head to 'النبي صلى الله عليه وسلم' (4986/5569
precedent: hi=1, chain head the Prophet). Found by tmp/check345_pre.py.
(c) CAND RECORDS RE-VERIFIED, NOT MERELY TRUSTED: the assembler checked
every cand numbering alert against the brief map (tmp/check345_pre.py) -
all 16 match exactly; checked every record list is within its full_lists
and every dropped name is documented by name in the record's own cut
wording; checked chain heads/tails are in the trimmed boxes (same-person
matcher) except the Prophet (5017/5019 chain heads, in no box by the
Companions' rule) and Hafsa (5029 chain head, in the chain strip only
per his own alert). The cand files were NOT modified - copied from only.
(d) 5023's `full` carries verbatim Taqrib brackets «[أبو خزيمة]» and
5044's «[و]» (live Shamela 347/348 confirm them, as do the norm entries,
bidi-displaced «]أبو خزيمة[» / «]و[») - data correct, cannot be
sanitized; verify345.py's BRACKET_OK excepts them (5593 and 5603, full
field, trimmed + archive). 5023's own alert «قوسان معقوفان في نص
التقريب» quotes the brackets in its note - clean() strips them there.
No colons in any `full` in this batch, so COLON_OK stays empty.
(e) THREE NON-THABIT RELATIONS, ALL PRESERVED IN THEIR BOXES: 5017's
mukhtalaf talmid أبو ناجية, 5019's mukhtalaf talmid شهر بن حوشب, 5023's
mukhtalaf talmid عبد الرحمن بن سعد - each documented by name in its own
alert («أبو ناجية في تلاميذه», «رواية شهر بن حوشب عنه مختلف فيها»,
«طريق عبد الرحمن بن سعد مختلف فيه»); DROPPED_NONTHABIT_OK stays empty
in verify345.py and no trim drops a non-thabit relation (5017's single
dropped talmid أبو منصور مولى الأنصار is thabit).
(f) 5017/5019 are Companions with EMPTY shuyukh boxes (their only shaykh
is the Prophet, in the chain only - 5019's alert «صندوق شيوخه فارغ
بقاعدة الكتاب» states this); 5029's shuyukh box is ALSO empty, but he
is NOT a Companion - al-Mizzi gave him no «روى عن» list (his hadith is
his own statement/action in writing the mushaf for Hafsa, who is in the
chain strip only - his alert «لا قائمة شيوخ له عند المزي» states this).
scan_batch.py will flag CHAIN-OUTSIDE-BOX for the three chain heads -
expected, documented, not errors.
(g) 5029's رمز is «كن» alone (Kunya book) - INSIDE scope by the
coordinator's decision on the «بخ»/«كن» sub-codes (PLAN.md); his alert
«رمزه كن داخل النطاق» documents this.
(h) 5039's shuyukh are FOUR (عبد الله بن عمر، عمر بن الخطاب، أبو موسى
الأشعري، أبو هريرة) - his father أبو سفيان بن أسيد is NOT among them:
the finisher resolved the ambiguity from the live IW page («عبد الله بن
عمر بن الخطاب، وأبيه عمر بن الخطاب» - the pronoun refers to Ibn Umar),
documented in his alert «حسم لبس صدر قائمة شيوخه من الصفحة الحية».
(i) «القائمتان» alerts with colons - clean() strips them (5018's, and
the 5024 slice's cut alerts' «القائمتان عند المزي 11 من الشيوخ...»
wording is replaced by the central cut alert anyway).
(j) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists): 5014 (16+56->6+6), 5017 (talamid 7->6), 5021
(8+27->6+6), 5030 (11+27->6+6), 5033 (shuyukh 7->6), 5035 (7+7->6+6),
5044 (10+16->6+6); 127 dropped, all thabit, all documented by name in
the central cut alerts.
(k) HASH-SIGN TOFU (batch 343, AGENTS.md): `#` renders as a tofu box in
alerts - numbering-note suffixes below write deferral numbers WITHOUT
`#` («مؤجل بالاسم 181» style), and the visible-field scan includes `#`.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in alert notes («mukhtalaf», «mursal», «thabit») are
replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND1 = BASE + 'data/ahead_candidates/cand_4992_5023.json'
CAND2 = BASE + 'data/ahead_candidates/cand_5024_5055.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, brief + cand cross-check
    5014: (4350, 5430, 346), 5017: (4353, 5433, 346),
    5018: (4354, 5434, 346), 5019: (4355, 5435, 346),
    5021: (4357, 5437, 347), 5023: (4359, 5439, 347),
    5027: (4363, 5443, 347), 5029: (4365, 5445, 347),
    5030: (4366, 5446, 347), 5033: (4369, 5451, 347),
    5035: (4371, 5454, 348), 5037: (4372, 5456, 348),
    5038: (4373, 5457, 348), 5039: (4374, 5458, 348),
    5040: (4375, 5459, 348), 5044: (4379, 5463, 348),
}
OFF = {  # (TK offset, IW offset): TK = entry - 664 (5014-5035), - 665
        # (5037-5044, 5036 has no tarjama); IW steps +1080 -> +1082
        # (referral 5449 + wahm 5450) -> +1083 (wahm 5452) -> +1084 (wahm 5455)
    5014: (664, 1080), 5017: (664, 1080), 5018: (664, 1080),
    5019: (664, 1080), 5021: (664, 1080), 5023: (664, 1080),
    5027: (664, 1080), 5029: (664, 1080), 5030: (664, 1080),
    5033: (664, 1082), 5035: (664, 1083), 5037: (665, 1084),
    5038: (665, 1084), 5039: (665, 1084), 5040: (665, 1084),
    5044: (665, 1084),
}
ORDER = [5014, 5017, 5018, 5019, 5021, 5023, 5027, 5029,
         5030, 5033, 5035, 5037, 5038, 5039, 5040, 5044]
N0 = 5588

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 pp. 345-346 re-opened by the assembler this run (decision (a)):
# the cand `full` fields added tokens the live Taqrib text does not have.
FULL_FIX = {}  # no `full` correction - all 16 cand `full` fields match
# the norm verbatim (tokens + symbols), checked by the assembler with the
# verify341 parser, tmp/check345_full.py: 0 fails (decision (a))

NAME_FIX = {}  # no name fix - see decision (c) above

# cand defect fix (decision (b)): 5017/5019 carry hi=0 with the Prophet as
# chain[0] - set hi=1 and normalise the chain head to the book's form
HI_FIX = {5017: 1, 5019: 1}
CHAIN_HEAD_FIX = {5017: 'النبي صلى الله عليه وسلم', 5019: 'النبي صلى الله عليه وسلم'}

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

ALERTS_ADD = {}  # no added alerts - adjacent covered/deferred/break context
                 # goes in the numbering-note suffixes (decision (g))

ALERT_FIX = {}  # no alert falsified by the trim - chain heads/tails verified
                # against the trimmed boxes (decision (b))

# numbering-note suffixes (adjacent covered / deferred / break / next batch)
# NOTE: deferral numbers WITHOUT `#` (batch 343 hash-sign tofu lesson)
NOTE_SUFFIX = {
 5014: '، وقبله المدخل 5013 مادة الدفعة 344، وبعده المدخلان 5015 و5016 '
       'مؤجلان بالاسم 181 و182',
 5017: '، وقبله المدخلان 5015 و5016 مؤجلان بالاسم 181 و182، وبعده المدخل '
       '5020 مغطى بالسجل 1337',
 5018: '',
 5019: '',
 5021: '، وبعده المدخل 5022 مؤجل بالاسم 183',
 5023: '، وقبله المدخل 5022 مؤجل بالاسم 183، وهو آخر مداخل المرشح الأول، '
       'وبعده المدخل 5024 مغطى بالسجل 38',
 5027: '، وقبله المدخلان 5024 و5025 مغطيان بالسجلين 38 و784، وبعده المدخل '
       '5026 مؤجل بالاسم 184',
 5029: '، وقبله المدخل 5028 مغطى بالسجل 1452، وبعده المدخل 5030 مادة هذه '
       'الدفعة',
 5030: '، وقبله المدخل 5029 مادة هذه الدفعة، وبعده المدخل 5031 مغطى بالسجل '
       '436',
 5033: '، وقبلها صفحتا إحالة ووهم بلا رقم ترجمة في إسلام ويب 5449 و5450 '
       'وهما الكسران 310 و311، وبعدها صفحة وهم بلا رقم ترجمة في إسلام ويب '
       '5452 وهي الكسر 312',
 5035: '، وقبلها صفحة وهم بلا رقم ترجمة في إسلام ويب 5452 وهي الكسر 312، '
       'وبعدها المدخل 5036 مؤجل بالاسم 185 وصفحة وهم بلا رقم ترجمة في '
       'إسلام ويب 5455 وهي الكسر 313',
 5037: '، وقبلها المدخل 5036 مؤجل بالاسم 185 وصفحة وهم بلا رقم ترجمة في '
       'إسلام ويب 5455 وهي الكسر 313',
 5038: '',
 5039: '، وبعدها المدخل 5040 مادة هذه الدفعة',
 5040: '، وقبله المدخل 5039 مادة هذه الدفعة، وبعده المدخل 5041 مغطى بالسجل '
       '520',
 5044: '، وقبلها المداخل 5041 و5042 و5043 مغطاة بالسجلات 520 و519 و1291، '
       'وبعدها المدخل 5045 مادة الدفعة 346',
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
cand2 = json.load(open(CAND2, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand1['records']}
cand_rec.update({r['entry']: r for r in cand2['records']})
cand_full = dict(cand1['full_lists'])
cand_full.update(cand2['full_lists'])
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

with open(BASE + 'data/full_lists_archive/batch345_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch345.json', 'w', encoding='utf-8') as f:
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

# -*- coding: utf-8 -*-
"""Assemble batch 346 from TWO race-feed files: cand_5024_5055.json (entries
5045, 5046, 5047, 5049, 5051, 5052, 5054 - the seven new records left in that
slice) + cand_5056_5087.json (entries 5056, 5057, 5059, 5060, 5061, 5062,
5063, 5064, 5066). 16 new narrators (5604-5619) = Taqrib entries 5045,
5046, 5047, 5049, 5051, 5052, 5054, 5056, 5057, 5059, 5060, 5061, 5062,
5063, 5064, 5066 in entry order; in range 5045-5066 (22 entries): 5
covered (5048 عمرو بن شرحبيل الهمداني <- 552 batch34, 5050 عمرو بن شعيب
<- 233 batch15, 5053 عمرو بن العاص <- 290 batch19, 5055 عمرو بن عاصم
بن عبيد الله <- 1301 batch81, 5065 عمرو بن عبد الله السبيعي <- 75
batch5 - ALL FIVE verified by the assembler directly in their batch
files: name + rank + tabaqa + death match the cand coverage blocks) + 1
deferred by name (#186 عمرو بن عامر البجلي 5058 - [تمييز] basis confirmed
live by the finisher: TK head 4393 on IW 5478 marked [تمييز], whole body
a tamyiz discussion, no Six Books code - batch 313 rule) + 2 new breaks
(314 IW 5472 referral between 5052/5053, 315 IW 5486 referral between
5065/5066 - both pure referral pages, no TK number); next break 316; next
name-deferral #187. Resume batch 347 from entry 5067.
LIVE-NUMBERS MAP (task brief + cand files, cross-checked programmatically
by the assembler this run: every cand record's numbering alert parsed and
matched the map exactly, tmp/check346_pre.py; BOTH cand files are
ASSEMBLY-FINAL - Taqrib verified live on Shamela book 8609 pp. 348-349
and Islamweb IW 5464-5487 re-opened live by the TK finishers on
2026-12-05 via direct urllib/curl fetch with a browser User-Agent, no
reCAPTCHA; the 2 break pages and the deferral head [تمييز] read live and
matched their recorded texts verbatim): TK = entry - 665 throughout;
IW = TK + 1084 for entries 5045-5052, + 1085 for 5054-5064 (referral
5472), + 1086 for 5066 (referral 5486). Shamela 348 for entries 5045-5047,
349 for 5049-5066. NOTE: both slices use the SAME numbering-note format
(5024 slice: «رقم ترجمته في تهذيب الكمال N ومدخله في التقريب E وصفحة
إسلام ويب M وصفحة الشاملة S ... الترجمة تساوي المدخل ناقص K وإسلام ويب
تساوي الترجمة زائد J») - the assembler replaces it with the central
numbering note. The 5056 slice's cut alerts are named «القائمتان» (not
«قطع القوائم بالشهرة» and not containing 'القطع') - the assembler filter
(batch 345) drops any alert whose name contains 'قطع' or 'القائمتين' or
'القائمتان' before appending the central cut alert, so no record carries
the cut twice.
DECISIONS (assembler):
(a) NO `full` CORRECTION: the assembler re-checked every `full` against
tmp/taqrib_norm.txt with the verify341 parser (tmp/check346_full.py):
16/16 match, 0 fails - the finisher's 2 corrections in this batch (5046
«بتشديد الواو», 5049 «بفتح المعجمة») are already in the records and
confirmed by the parser; so FULL_FIX is empty (sixth batch in a row with
no correction - the last was batch 344's four).
(b) NO hi DEFECT: all 16 records carry hi=1 and chain[1] is the narrator's
own abbreviated name - the assembler's chain[hi]=name assignment puts the
full name in place as usual (tmp/check346_pre.py: hi section). No Prophet
chain head in this batch (5064's Prophet is in his shuyukh BOX, see (c)).
(c) ONE NON-THABIT RELATION, PRESERVED IN ITS BOX: 5064's shaykh the
Prophet, mursal («روى عن النبي صلى الله عليه وسلم مرسلا» - 4994
precedent), in his 3-shaykh box, no trim on 5064 at all; the box name is
already expanded text (no U+FDFA ligature in the cand file - verified by
the assembler). DROPPED_NONTHABIT_OK stays empty in verify346.py and no
trim drops a non-thabit relation (all 54 dropped names are thabit).
(d) 5063's JARH COMPLETED FROM THE LIVE BODY by the finisher (al-Zubayr
ibn Bakkar's quote from Muhammad ibn Sallam al-Jumahi on the three noble
houses, moved from the draft alert into jarh in full - batch 331
precedent); his alert «استكمال الجرح من الحي» documents the move. The
jarh carries TWO colons («عن بعض العلماء: ...» and «من أشرف أهل زمانه: ...»)
and that alert note one colon - all three are stripped by clean() (own-text
colon convention, batch 345 decision (i)); the quoted text itself is complete.
Counted ملفوظ on the 342 precedent (5540: a critic's quoted statement
counts as ملفوظ even when it is praise of virtue, not a tawthiq ruling) -
with the same reservation noted in the audit.
(e) 5051 is «صحابي صغير» in rank AND tabaqa (519 al-Jarmi precedent);
his `places` is empty (no homeland stated in the tarjama - 5600 precedent
in batch 345). 5062's death ت 250 هـ is from «سنة خمسين» + the tabaqa
قرينة (العاشرة) - 5059 precedent («خمس وثلاثين» <- 235).
(f) 5057's talamid trim 7->6 is an EXTRA cut by the finisher (the scout
prep had overlooked the box; the render cap is 6): dropped يحيى بن عبد الله
الجابر, chain member شعبة بن الحجاج kept - documented in its «القائمتان»
alert and in the central cut alert.
(g) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists): 5046 (talamid 24->6), 5049 (talamid 12->6), 5052
(talamid 13->6), 5057 (talamid 7->6), 5059 (7+8->6+6), 5062 (12+19->6+6);
54 dropped, all thabit, all documented by name in the central cut alerts.
(h) HASH-SIGN TOFU (batch 343, AGENTS.md): `#` renders as a tofu box in
alerts - numbering-note suffixes below write deferral numbers WITHOUT
`#` («مؤجل بالاسم 186» style), and the visible-field scan includes `#`.
Numbering notes write «يساوي» instead of `=` (batch 320 tofu lesson).
Latin status words in alert notes («mukhtalaf», «mursal», «thabit») are
replaced with Arabic (visible-field scan forbids Latin).
"""

import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND1 = BASE + 'data/ahead_candidates/cand_5024_5055.json'
CAND2 = BASE + 'data/ahead_candidates/cand_5056_5087.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, brief + cand cross-check
    5045: (4380, 5464, 348), 5046: (4381, 5465, 348),
    5047: (4382, 5466, 348), 5049: (4384, 5468, 349),
    5051: (4386, 5470, 349), 5052: (4387, 5471, 349),
    5054: (4389, 5474, 349), 5056: (4391, 5476, 349),
    5057: (4392, 5477, 349), 5059: (4394, 5479, 349),
    5060: (4395, 5480, 349), 5061: (4396, 5481, 349),
    5062: (4397, 5482, 349), 5063: (4398, 5483, 349),
    5064: (4399, 5484, 349), 5066: (4401, 5487, 349),
}
OFF = {  # (TK offset, IW offset): TK = entry - 665 throughout; IW steps
        # +1084 -> +1085 (referral 5472) -> +1086 (referral 5486)
    5045: (665, 1084), 5046: (665, 1084), 5047: (665, 1084),
    5049: (665, 1084), 5051: (665, 1084), 5052: (665, 1084),
    5054: (665, 1085), 5056: (665, 1085), 5057: (665, 1085),
    5059: (665, 1085), 5060: (665, 1085), 5061: (665, 1085),
    5062: (665, 1085), 5063: (665, 1085), 5064: (665, 1085),
    5066: (665, 1086),
}
ORDER = [5045, 5046, 5047, 5049, 5051, 5052, 5054, 5056,
         5057, 5059, 5060, 5061, 5062, 5063, 5064, 5066]
N0 = 5604

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 pp. 348-349: none - all 16 cand `full` fields match the norm
# verbatim (tokens + symbols), checked by the assembler with the verify341
# parser, tmp/check346_full.py: 0 fails (decision (a))
FULL_FIX = {}

NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads

# no hi/chain-head defect in this batch: all hi=1, chain[1] is the
# narrator's own abbreviated name (decision (b))
HI_FIX = {}
CHAIN_HEAD_FIX = {}

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

ALERTS_ADD = {}  # no added alerts - adjacent covered/deferred/break context
                 # goes in the numbering-note suffixes (decision (h))

ALERT_FIX = {}  # no alert falsified by the trim - chain heads/tails verified
                # against the trimmed boxes (decision (b))

# numbering-note suffixes (adjacent covered / deferred / break / next batch)
# NOTE: deferral numbers WITHOUT `#` (batch 343 hash-sign tofu lesson)
NOTE_SUFFIX = {
 5045: '، وقبله المدخل 5044 مادة الدفعة 345، وبعده المدخل 5046 مادة هذه '
       'الدفعة',
 5046: '، وقبله المدخل 5045 مادة هذه الدفعة، وبعده المدخل 5047 مادة هذه '
       'الدفعة',
 5047: '، وقبله المدخل 5046 مادة هذه الدفعة، وبعده المدخل 5048 مغطى '
       'بالسجل 552',
 5049: '، وقبله المدخل 5048 مغطى بالسجل 552، وبعده المدخل 5050 مغطى '
       'بالسجل 233',
 5051: '، وقبله المدخل 5050 مغطى بالسجل 233، وبعده المدخل 5052 مادة هذه '
       'الدفعة',
 5052: '، وقبله المدخل 5051 مادة هذه الدفعة، وبعدها صفحة إحالة بلا رقم '
       'ترجمة في إسلام ويب 5472 وهي الكسر 314، وبعدها المدخل 5053 مغطى '
       'بالسجل 290',
 5054: '، وقبلها صفحة إحالة بلا رقم ترجمة في إسلام ويب 5472 وهي الكسر '
       '314 والمدخل 5053 مغطى بالسجل 290، وبعدها المدخل 5055 مغطى بالسجل '
       '1301',
 5056: '، وقبلها المدخل 5055 مغطى بالسجل 1301، وبعدها المدخل 5057 مادة '
       'هذه الدفعة',
 5057: '، وقبلها المدخل 5056 مادة هذه الدفعة، وبعدها المدخل 5058 مؤجل '
       'بالاسم 186',
 5059: '، وقبلها المدخل 5058 مؤجل بالاسم 186، وبعدها المدخل 5060 مادة '
       'هذه الدفعة',
 5060: '',
 5061: '',
 5062: '',
 5063: '',
 5064: '، وبعدها المدخل 5065 مغطى بالسجل 75',
 5066: '، وقبلها المدخل 5065 مغطى بالسجل 75 وصفحة إحالة بلا رقم ترجمة في '
       'إسلام ويب 5486 وهي الكسر 315، وبعدها المدخل 5067 مادة الدفعة 347',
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

with open(BASE + 'data/full_lists_archive/batch346_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch346.json', 'w', encoding='utf-8') as f:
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

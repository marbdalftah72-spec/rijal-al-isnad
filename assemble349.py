# -*- coding: utf-8 -*-
"""Assemble batch 349 from the race-feed files cand_5088_5119.json (the
remaining 9 new records of the slice: entries 5107, 5108, 5111, 5113,
5114, 5115, 5116, 5117, 5118) + cand_5120_5151.json (the first 7 new
records of the slice: entries 5120, 5123, 5124, 5125, 5126, 5127, 5128).
16 new narrators (5652-5667) in entry order; in range 5107-5128 (22
entries): 6 covered (5109 Amr ibn Murthid <- 647 batch40, 5110 Amr ibn
Marzuq al-Bahili <- 218 batch14, 5112 Amr ibn Murra al-Jamali <- 136
batch9, 5119 Amr ibn Mansur al-Nasai <- 1661 batch103, 5121 Amr ibn
Maymun ibn Mihran <- 929 batch58, 5122 Amr ibn Maymun al-Awdi <- 560
batch35 - ALL SIX verified by the assembler directly in their batch
files: name + rank + tabaqa + death match the cand coverage blocks AND
the live TK heads AND the live Taqrib entries on Shamela 352-353) + 0
deferred by name + 4 new breaks (321: IW 5538 wahm Amr ibn al-Murqaa;
322: IW 5542 wahm Amr ibn Muslim ibn Nudhayr; 323: IW 5545 referral
Amr ibn Abi al-Miqdam; 324: IW 5546 referral Amr ibn Umm Maktum);
next break 325; next name-deferral 187. Resume batch 350 from entry 5129.
LIVE-NUMBERS MAP (task brief + cand files, re-opened LIVE by the
assembler this run: every IW page 5533-5558 fetched with direct urllib
+ a browser User-Agent, no reCAPTCHA, heads + TK numbers + shuyukh/
talamid lists + jarh/hadith phrases checked against the saved bodies
in tmp/349/iw_*.html; Shamela book 8609 pp. 352-354 fetched live with
curl after urllib failed (IncompleteRead), tmp/349/sh_*.html, and
every Taqrib entry 5107-5128 read verbatim; tmp/check349_pre.py):
TK = entry - 664 throughout (no TK-consuming break in this sweep);
IW = TK + 1090 (5107-5111), then + 1091 (5113-5114, break 321), then
+ 1092 (5115-5116, break 322), then + 1094 (5117-5128, breaks 323-324).
Shamela 352 for entries 5107-5111, 353 for 5113-5126, 354 for 5127-5128.
Both cand files are ASSEMBLY-FINAL (all heads opened live at their
assembly; cand_5120_5151 TK side re-verified live after the reCAPTCHA
wall fell); the assembler re-verified every head live anyway, per the
task. The numbering-note format is the same single format as batches
346-348 - the assembler replaces it with the central numbering note.
The cut alerts are named like the batch-345 central cut alert - the
assembler filter drops any alert whose name contains cut-words before
appending the central cut alert, so no record carries the cut twice.
DECISIONS (assembler):
(a) NO full CORRECTION: the assembler re-checked every full against
tmp/taqrib_norm.txt with the verify341 parser (tmp/check349_pre.py step 4):
16/16 tokens and symbols match, 0 fails - and against the LIVE Shamela
pages 352-354 read this run, verbatim. FULL_FIX is empty, and verify349.py
step 7 confirms it on the assembled file itself.
(b) HI DEFECT FIXED (5113): Sahabi record carries hi=0 with chain
[Prophet, name, ...]. The book convention (batch1: Abu Hurayra
hi=1, chain[0]=Prophet, chain[1]=narrator) is hi=1; with hi=0 the
assemblers chain[hi]=name assignment would OVERWRITE the Prophet with
the narrators name and lose the Prophet from the chain. HI_FIX =
{5113: 1}. Verified in tmp/check349_pre.py step 6.
(c) ONE NON-THABIT RELATION, PRESERVED IN ITS BOX: 5114s talamid
Muhammad ibn Muslim ibn Shihab al-Zuhri, mukhtalaf (his narration
from him is disputed - live IW 5541 and the records alert "سماع
مختلف فيه"), in his 5-talamid box, no trim on 5114 at all.
DROPPED_NONTHABIT_OK stays empty in verify349.py and no trim drops a
non-thabit relation (all 135 dropped names are thabit).
(d) BRACKET ALERTS (batch 345/347 precedent): 5108s `full` carries
one bracket pair "[ومائة]" (cand alert already present, kept as-is);
5124s `full` carries three bracket pairs "[المهملة]" "[من]"
"[المهملة بعدها تحتانية]" (cand record has NO bracket alert) - the
assembler adds one (ALERTS_ADD). Both are Taqrib-verbatim, kept in
`full`, documented in the audit; they render as tofu boxes in the
page header (known render defect, data correct, never sanitized).
(e) EMPTY BOX DEATH: none in this batch (no empty death in any full list).
(f) FAME-FIRST trims (cand records arrive pre-trimmed; drops computed
from full_lists by EXACT name diff): 5107 (13+20 -> 6+6), 5108 (18+24
-> 6+6), 5111 (talamid 9 -> 6), 5113 (talamid 8 -> 6), 5115 (talamid
8 -> 6), 5118 (13+9 -> 6+6), 5120 (talamid 12 -> 6), 5123 (16+11 ->
6+6), 5126 (12+18 -> 6+6), 5127 (10+30 -> 6+6); 135 dropped, all
thabit, all documented by name in the central cut alerts.
(g) WEAK JARH/HADITH FLAGS (tmp/check349_pre.py step 5) - all are
checker artifacts (framing words) or بخ-expansions, substance confirmed
live: 5107 (jarh/hadith tails "ولم يرد في ترجمته عند المزي..." and
"وهو حديثه الواحد عنده" are book framing, not body text; the substance
"ذكره ابن حبان في كتاب الثقات، وقال: ربما أخطأ" and the matn "أمرنا
رسول الله... أن نتداوى من ذات الجنب بالقسط البحري والزيت" are verbatim
in live IW 5533); 5113 ("قاله لمعاوية" framing - live IW 5540 says
"عمرو بن مرة قال لمعاوية: يا معاوية إني سمعت رسول الله..."; "وهو
حديثه الواحد عنده" framing); 5118 ("الأدب المفرد" - live IW 5548 says
"في الأدب", expansion of the symbol, same as batch 348 decision (i));
5125 (the long hadith segment - live IW 5555 has it verbatim "روى له
أبو داود في كتاب المسائل عن عباس الدوري عنه، قال: سمعت سفيان بن
عيينة، وسئل عن القرآن فقال: كلام الله وليس بمخلوق"; the weak tail is
the "ولم يرد... حديث مرفوع بنصه" framing).
(h) 5113 DEATH CONFLICT documented: Taqrib says "مات بالشام في خلافة
معاوية" (kept in the death field), al-Mizzi ends "مات بالشام في خلافة
عبد الملك" (live IW 5540) - the cand alert "خلاف في زمن الوفاة"
documents it.
(i) 5117 AQRAN: Yunus ibn Abi Ishaq is in `aqran` (al-Mizzi: "وهو من
أقرانه") AND in the talamid box (he is in "روى عنه") - the cand alert
"يونس بن أبي إسحاق قرينه" documents it; first non-empty `aqran` in
recent batches.
(j) 5125 HADITH counted "بموضوعه": the field quotes Sufyan ibn
Uyaynas words on the Quran verbatim ("كلام الله وليس بمخلوق") but
states itself "لم يرد في ترجمته عند المزي حديث مرفوع بنصه" - no marfu
matn, so it is counted by subject, not by text.
(k) CAND TABLE NAME ERRORS: in this batchs range the cand table names
match the live heads (5107-5118 all confirmed live on Shamela 352-353
and IW 5533-5548); the mislabeled rows documented in batch 348
decision 11 (5094 "عمرو بن غزية", 5095 "عمرو بن فروخ" etc.) are
outside this batch.
"""


import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
CAND1 = BASE + 'data/ahead_candidates/cand_5088_5119.json'
CAND2 = BASE + 'data/ahead_candidates/cand_5120_5151.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live this run
    5107: (4443, 5533, 352), 5108: (4444, 5534, 352),
    5111: (4447, 5537, 352), 5113: (4449, 5540, 353),
    5114: (4450, 5541, 353), 5115: (4451, 5543, 353),
    5116: (4452, 5544, 353), 5117: (4453, 5547, 353),
    5118: (4454, 5548, 353), 5120: (4456, 5550, 353),
    5123: (4459, 5553, 353), 5124: (4460, 5554, 353),
    5125: (4461, 5555, 353), 5126: (4462, 5556, 353),
    5127: (4463, 5557, 354), 5128: (4464, 5558, 354),
}
OFF = {  # (TK offset, IW offset): TK = entry - 664 throughout;
    # IW = TK + 1090 (5107-5111), + 1091 (5113-5114, break 321),
    # + 1092 (5115-5116, break 322), + 1094 (5117-5128, breaks 323-324)
    5107: (664, 1090), 5108: (664, 1090), 5111: (664, 1090),
    5113: (664, 1091), 5114: (664, 1091), 5115: (664, 1092),
    5116: (664, 1092), 5117: (664, 1094), 5118: (664, 1094),
    5120: (664, 1094), 5123: (664, 1094), 5124: (664, 1094),
    5125: (664, 1094), 5126: (664, 1094), 5127: (664, 1094),
    5128: (664, 1094),
}
ORDER = [5107, 5108, 5111, 5113, 5114, 5115, 5116, 5117, 5118,
         5120, 5123, 5124, 5125, 5126, 5127, 5128]
N0 = 5652

# `full` corrections to the norm file (tmp/taqrib_norm.txt) + live Shamela
# 8609 pp. 351-352: none - all 16 cand `full` fields match the norm
# verbatim (tokens + symbols) and the live Shamela pages read this run,
# checked by the assembler with the verify341 parser, tmp/check349_pre.py
# step 4: 0 fails on full tokens/symbols (decision (a))
FULL_FIX = {}

NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads

# HI DEFECT (decision (b)): 5113 is a Sahabi with chain[0]='النبي محمد'
# and hi=0 in the cand record; the book convention (batch1) is hi=1 so
# chain[hi]=name puts the full name at chain[1] and keeps the Prophet head
HI_FIX = {5113: 1}
CHAIN_HEAD_FIX = {}

BOX_NAME_FIX = {}  # no box-name fix - lists verified against the live reads

HADITH_FIX = {}  # no hadith enrichment - every «بنصه» field quotes its matn

KEEPS = {}  # cand records arrive pre-trimmed; drops computed from full_lists

# bracket alerts (decision (d), batch 345/347 precedent): 5108s bracket
# alert is already in the cand record; 5124s three bracket pairs have
# none, so the assembler adds one
ALERTS_ADD = {5124: [{'name': 'أقواس معقوفة في نص التقريب',
                      'note': 'في متن التقريب ثلاثة أزواج من الأقواس المعقوفة حول ألفاظ الضبط في اسمه وهي من نص التقريب نفسه فيبقيان في حقل النص الكامل حرفيا ويظهران مربعات توفو في رأس الصفحة عند التصيير'}]}

# alert-number correction (decision (d)): none - no alert in this batch
# cites a record number
ALERT_FIX = {}  # no alert-number correction - no alert cites a record number

# numbering-note suffixes (adjacent covered / next batch)
# NOTE: no deferral numbers in this batch (0 new deferrals); none written
NOTE_SUFFIX = {
 5107: '، وقبله المدخل 5106 مادة الدفعة 348، وبعده المدخل 5108 مادة هذه '
       'الدفعة',
 5108: '، وقبله المدخل 5107 مادة هذه الدفعة، وبعده المدخل 5109 مغطى '
       'بالسجل 647 والمدخل 5110 مغطى بالسجل 218',
 5111: '، وقبلها المدخلان 5109 و5110 مغطيان بالسجلين 647 و218، وبعدها '
       'صفحة الوهم إسلام ويب 5538 عمرو بن المرقع الكسر 321 ثم المدخل '
       '5112 مغطى بالسجل 136',
 5113: '، وقبلها المدخل 5112 مغطى بالسجل 136 وصفحة الوهم إسلام ويب '
       '5538 عمرو بن المرقع الكسر 321، وبعدها المدخل 5114 مادة هذه '
       'الدفعة',
 5114: '، وقبلها المدخل 5113 مادة هذه الدفعة، وبعدها صفحة الوهم إسلام '
       'ويب 5542 عمرو بن مسلم بن نذير الكسر 322 ثم المدخل 5115 مادة '
       'هذه الدفعة',
 5115: '، وقبلها صفحة الوهم إسلام ويب 5542 عمرو بن مسلم بن نذير الكسر '
       '322، وبعدها المدخل 5116 مادة هذه الدفعة',
 5116: '، وقبلها المدخل 5115 مادة هذه الدفعة، وبعدها صفحتا الإحالة '
       'إسلام ويب 5545 عمرو بن أبي المقدام و5546 عمرو بن أم مكتوم '
       'الكسران 323 و324 ثم المدخل 5117 مادة هذه الدفعة',
 5117: '، وقبلها صفحتا الإحالة إسلام ويب 5545 و5546، وبعدها المدخل '
       '5118 مادة هذه الدفعة',
 5118: '، وقبلها المدخل 5117 مادة هذه الدفعة، وبعدها المدخل 5119 مغطى '
       'بالسجل 1661 ثم المدخل 5120 مادة هذه الدفعة',
 5120: '، وقبلها المدخل 5119 مغطى بالسجل 1661، وبعدها المدخلان 5121 '
       'و5122 مغطيان بالسجلين 929 و560',
 5123: '، وقبلها المدخلان 5121 و5122 مغطيان بالسجلين 929 و560، وبعدها '
       'المدخل 5124 مادة هذه الدفعة',
 5124: '، وقبلها المدخل 5123 مادة هذه الدفعة، وبعدها المدخل 5125 مادة '
       'هذه الدفعة',
 5125: '، وقبلها المدخل 5124 مادة هذه الدفعة، وبعدها المدخل 5126 مادة '
       'هذه الدفعة',
 5126: '، وقبلها المدخل 5125 مادة هذه الدفعة، وبعدها المدخل 5127 مادة '
       'هذه الدفعة',
 5127: '، وقبلها المدخل 5126 مادة هذه الدفعة، وبعدها المدخل 5128 مادة '
       'هذه الدفعة',
 5128: '، وقبلها المدخل 5127 مادة هذه الدفعة، وبعدها المدخل 5129 مادة '
       'الدفعة 350',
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
cand2 = json.load(open(CAND2, encoding='utf-8'))
cand_rec = {r['entry']: r for r in cand1['records']}
cand_rec.update({r['entry']: r for r in cand2['records']})
cand_full = dict(cand1['full_lists']); cand_full.update(cand2['full_lists'])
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

with open(BASE + 'data/full_lists_archive/batch349_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch349.json', 'w', encoding='utf-8') as f:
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

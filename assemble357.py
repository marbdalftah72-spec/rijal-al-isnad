# -*- coding: utf-8 -*-
"""Assemble batch 357 REBUILD from the 16 research records in
tmp/357/research357.py -> tmp/357/stage357.json (entries 5272, 5273, 5274,
5275, 5278, 5281, 5282, 5283, 5284, 5287, 5288, 5289, 5290, 5292, 5293,
5294) - adopted from the assembly-final feedstock
data/ahead_candidates/cand_5243_5274.json (5272, 5273, 5274) and
data/ahead_candidates/cand_5275_5306.json (5275-5294) after this assembler
independently re-verified every head/body LIVE (IW 5707 re-read from the
356 run's saved fetch; IW 5708-5730 + Shamela 363/364 from the first 357
assembly; all 16 `full` fields match the live entries حرفا - NO full
correction).
REBUILD (coordinator, 2026-12-06 ~02:00 EET): entry 5260 was written new
in batch 356 (5768) instead of deferred, so entry 5272 joins this batch
as its first new (5780) and entry 5295 leaves for batch 358. Deferrals
renumbered: 5276 #195 -> #194, 5279 #196 -> #195. Next name-deferral #196;
active name-deferrals 193 (highest #195 minus resolved #90 and #104,
batch-303 rule).
Sweep 5272-5294 (24 entries): 16 new + 2 covered (5277 عياض بن عبد الله بن
سعد بن أبي سرح <- 658 batch41, 5280 عياض بن عمرو الأشعري <- 553 batch34)
+ 2 deferred by name (#194: 5276 عياض بن أبي زهير الفهري, #195: 5279 عياض
بن عبد الله الكوفي) + 3 new breaks (#335: TK 4609 / IW 5713 عياض بن عروة,
#336: TK 4611 / IW 5715 عياض بن غطيف, #337: IW 5718 صفحة وهم «عياض» بلا
رقم). Next break 338; next name-deferral #196; active name-deferrals 193.
Resume batch 358 from entry 5295.
LIVE-NUMBERS MAP (re-opened LIVE: IW 5707 re-read from tmp/356/body_5707.txt
+ iw_5707.html; every IW page 5708-5731 fetched with direct urllib + a
browser User-Agent in the first 357 assembly, no reCAPTCHA, heads + TK
numbers + lists + jarh/hadith phrases checked against the saved bodies in
tmp/357/body_*.txt; Shamela book 8609 pp. 363/364 read live, transcribed in
tmp/357/sh_363/364_live.txt):
TK = entry - 669 (5272->4603 ... 5275->4606), then - 670 (5277->4607 ...
5280->4610), then - 669 again (5281->4612 ... 5294->4625); IW = TK + 1104
(5707...5717) then + 1105 (5719...5730) after the wahm page 5718. Shamela
363 for 5272-5282, 364 for 5283-5294. The two numbered break pages read
live: IW 5713 «4609 - (س): عياض بن عروة، ويقال: عروة بن عياض» and IW 5715
«4611 - (س): عياض بن غطيف بن الحارث» - numbered TK tarjamas with no
Taqrib entry (only unnumbered referral lines on Shamela 363); the wahm
page IW 5718 read live: «ومن الأوهام: عياض ... وهو تخليط فاحش إنما هو أبو
عياض» - no TK number, a break on the batch-333 definition. IW 5731
(TK 4626, entry 5295) is batch-358 material now.
DECISIONS (assembler, live evidence):
(a) COVERED (re-verified by the first 357 assembler in the delivered batch
files by name + full + rank + tabaqa + death, and against the live TK head
+ live Taqrib entry): 5277 عياض بن عبد الله بن سعد بن أبي سرح <- 658
(batch41: «عياض بن عبد الله» full «عياض بن عبد الله بن سعد بن أبي سرح
القرشي العامري المكي» ثقة الطبقة الثالثة مات على رأس المائة؛ IW 5711 head
«4607 - (ع): عياض بن عبد الله بن سعد بن أبي سرح»؛ Taqrib 5277 «ثقة من
الثالثة مات على رأس المائة ع»)؛ 5280 عياض بن عمرو الأشعري <- 553 (batch34:
«عياض بن عمرو الأشعري» full «عياض بن عمرو الأشعري الكوفي» صحابي له حديث
الطبقة الثانية؛ IW 5714 head «4610 - (م ق): عياض بن عمرو الأشعري.
مختلف في صحبته، سكن الكوفة»؛ Taqrib 5280 «صحابي له حديث ... م ق»).
(b) THREE NEW BREAKS: #335 TK 4609 / IW 5713, #336 TK 4611 / IW 5715,
#337 IW 5718 (wahm page, no TK number). Next break 338.
(c) TWO NAME-DEFERRALS (both re-read live by the first 357 assembler from
the live sequence + live Taqrib entries - NOT copied from the feedstock),
RENUMBERED by the coordinator for this rebuild: #194: 5276 (no independent
numbered TK tarjama - its name occurs only as an alternative name inside
TK 4612's head, IW 5716 read live: «وقيل: عياض بن أبي زهير الأنصاري (س)»
- and its live Taqrib entry has no Six Books symbol and ends «والراجح
عندي قوله تمييز»); #195: 5279 (no TK tarjama at all - the live TK sequence
4606, 4607, 4608, break 4609, 4610, break 4611, 4612, 4613 leaves no room
for it - and its live Taqrib entry is «مقبول من السابعة تمييز» with no
symbol).
(d) HI FIX (feedstock error corrected, foreshadowed in assemble356.py
decision (f)): 5274 عياض بن حمار arrived with hi=0, but the
delivered-book companion convention (5716, 5640, 5641, 5655, 5709, 5712,
5714, 5773, 5775) is hi=1 with chain [النبي محمد, narrator, talmid] -
hi=0 would have made the assembler overwrite «النبي محمد» with the
narrator's name and lose the Prophet from the chain. Fixed here: 5274
hi=1. (5272 arrives with hi=1 already.)
(e) Brackets in `full` are verbatim Taqrib (live Shamela 364): 5795
«[ساكنة]» in «عيسى ابن سليم الحمصي الرستني بفتح الراء والمثناة بينهما
مهملة [ساكنة] وآخره نون» - bracket alert on it; the Eastern digit ٤ in
5782's `full` («بخ م ٤») and 5785's `full` («... عنه ٤») renders fine
(precedent batch 257). No `full` correction. 5294's name carries «العنسي»
from the live TK head (IW 5730: «عيسى بن سليم العنسي») though the Taqrib
entry lacks it - documented in its «العنسي» alert. 5293's TK head symbol
is (سي) while its Taqrib entry says «س» - the record follows Taqrib, as
verify checks.
(f) 5274 companion: empty shuyukh box, النبي محمد in the chain strip
only (precedent 5641/5655 - scan flags CHAIN-OUTSIDE-BOX for the Prophet
head, documented); its mukhtalaf talmid أبو التياح الضبعي («والصحيح أن
بينهما مطرف بن عبد الله») stays in the box, and the dropped talmid
عقبة بن صهبان is thabit.
(g) 5289's shaykh علي بن طلق الحنفي is mukhtalaf («على خلاف فيه» in the
live body) and stays in the box; the dropped shaykh ريان بن صبرة and
talmid زيد بن عياض are thabit.
(h) 5288's talmid «حميد بن زياد المدني» is the live «أبو صخر حميد بن
زياد المدني» (kunya dropped in the record form - same person, the
same-person matcher in verify357.py covers it); 5293's shaykh «عبد الله
بن أبي عبد الله أبو عون الشامي» is the live «أبي عون الشامي واسمه عبد
الله بن أبي عبد الله» (reversed form, same person).
(i) 5272 (carried from the first 356 build, re-verified live here from
tmp/356): rank «ثقة» and death ت 226 هـ confirmed from the live Taqrib
entry 5272 on Shamela 363 and the live IW 5707 body («مات سنة ست وعشرين
ومائتين»); jarh ملفوظ (أبو حاتم: هو من الثقات؛ أبو داود: صدوق؛ ابن حبان
في الثقات); hadith بلا نص (روى له البخاري وأبو داود والنسائي في اليوم
والليلة، ولم يرد حديث بنصه); «ابن أبي قماش» is a spelling-only difference
(full list: «محمد بن عيسى بن السكن الواسطي ابن أبي قماش»; live body:
«المعروف بابن أبي قماش») - the name is dropped by the trim either way,
documented in the audit. Its live TK head symbol is (خ د سي) while
Taqrib says «خ د س» - the record follows Taqrib, as with 5293.
(j) JARH/HADITH (assembler's full reading): jarh ملفوظ 9 (5272، 5278،
5283، 5284، 5287، 5288، 5290، 5292، 5294) / مصوغ 5 (5275، 5281، 5282،
5289، 5293 - «ذكره ابن حبان في كتاب الثقات» وحده) / غير مذكور صريح 2
(5273، 5274). hadith بنصه 10 (5274، 5275، 5281، 5282، 5283، 5287، 5288،
5290، 5292، 5294) / بموضوعه 3 (5273 - ذكر ليلة الجن، 5289 - حديثه مكتوب
في ترجمة علي بن طلق، 5293 - سؤال المعافاة) / بلا نص 3 (5272، 5278،
5284). الوفيات عددية 3 (5272 ت 226 هـ، 5284 ت 228 هـ، 5290 ت 157 هـ) /
عبارة 2 (5274 إلى حدود 50 هـ، 5283 مات بعد سنة عشر ومائة) / غير مذكورة 11.
(k) FAME-FIRST trims (drops computed from full_lists by EXACT name
diff; trims KEPT from the first assembly after the recompute on the
delivered base 1-356 - see research357.py): 5272 (shuyukh 9 -> 6 - 3,
talamid 19 -> 6 - 13)، 5274 (talamid 7 -> 6 - 1)، 5283 (shuyukh 13 -> 6
- 7)، 5284 (shuyukh 19 -> 6 - 13, talamid 28 -> 6 - 22)، 5289 (shuyukh 7
-> 6 - 1, talamid 7 -> 6 - 1)، 5290 (talamid 10 -> 6 - 4)، 5292 (talamid
12 -> 6 - 6)؛ full 206 <- box 135, dropped 71, all thabit and all
documented by name in the central cut alerts.
(l) No `full` correction: all 16 match the norm dump (tokens +
symbols); the brackets in 5795's `full` are verbatim Taqrib, so
BRACKET_OK carries them in verify357.py (validate_batch.py does not
forbid brackets; no colon in any `full` this batch, so no FORBIDDEN_OK
addition is needed).
(m) COORDINATOR'S RULING ON IW 5733 (for batch 358, recorded here): the
unnumbered TK page IW 5733 (عيسى بن سيلان المكي نزيل مصر مولى مزينة,
between TK 4628 and 4629) takes break #338 IF confirmed live at 358
assembly that it has no number (precedent: break #280, a wahm page with
no number between two numbered tarjamas); if it shows a number live, it
is a «ترجمة زائدة» (offset only, not a break - precedent TK 4103, batch
333) and the next break stays 338. Entry 5299 in the 358 range takes
name-deferral #196 if the finisher's live ruling is confirmed at 358
assembly (re-check live there - not this batch's work).
"""


import json, copy, io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE = '/home/hatch/workspace/rijal_isnad/'
STAGE = BASE + 'tmp/357/stage357.json'

NUM = {  # entry: (TK, IW, Shamela page) -- live map, re-verified live
    5272: (4603, 5707, 363), 5273: (4604, 5708, 363),
    5274: (4605, 5709, 363), 5275: (4606, 5710, 363),
    5278: (4608, 5712, 363), 5281: (4612, 5716, 363),
    5282: (4613, 5717, 363), 5283: (4614, 5719, 364),
    5284: (4615, 5720, 364), 5287: (4618, 5723, 364),
    5288: (4619, 5724, 364), 5289: (4620, 5725, 364),
    5290: (4621, 5726, 364), 5292: (4623, 5728, 364),
    5293: (4624, 5729, 364), 5294: (4625, 5730, 364),
}
OFF = {  # (TK offset, IW offset): TK = entry - 669 (5272-5275), then
    # - 670 (5277-5280, after the no-TK deferral 5276), then - 669 again
    # (5281-5294, after the two numbered breaks 4609/4611); IW = TK + 1104
    # (5272-5282) then + 1105 (5283-5294, after the wahm page 5718)
    5272: (669, 1104), 5273: (669, 1104), 5274: (669, 1104),
    5275: (669, 1104), 5278: (670, 1104), 5281: (669, 1104),
    5282: (669, 1104), 5283: (669, 1105), 5284: (669, 1105),
    5287: (669, 1105), 5288: (669, 1105), 5289: (669, 1105),
    5290: (669, 1105), 5292: (669, 1105), 5293: (669, 1105),
    5294: (669, 1105),
}
ORDER = [5272, 5273, 5274, 5275, 5278, 5281, 5282, 5283, 5284,
         5287, 5288, 5289, 5290, 5292, 5293, 5294]
N0 = 5780

FULL_FIX = {}  # no full correction - all 16 match the norm dump (see (l))
NAME_FIX = {}  # no name fix - all 16 names match the live Taqrib heads
HI_FIX = {5274: 1}  # feedstock hi=0 corrected to the delivered-book companion convention (decision (d))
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
 5272: '، وقبله المدخل 5271 مادة الدفعة 356، وبعده المدخل 5273 مادة هذه الدفعة',
 5273: '، وقبله المدخل 5272 مادة هذه الدفعة، وبعده المدخل 5274 مادة هذه الدفعة',
 5274: '، وقبله المدخل 5273 مادة هذه الدفعة، وبعده المدخل 5275 مادة هذه الدفعة',
 5275: '، وقبله المدخل 5274 مادة هذه الدفعة، وبعده المدخل 5276 مؤجل بالاسم 194 ثم المدخل 5277 مغطى بالسجل 658 ثم المدخل 5278 مادة هذه الدفعة',
 5278: '، وقبله المدخل 5277 مغطى بالسجل 658 بعد المدخل 5276 المؤجل بالاسم 194، وبعده المدخل 5279 مؤجل بالاسم 195 ثم المدخل 5280 مغطى بالسجل 553 ثم الكسران 335 و336 الترجمتان 4609 و4611 على إسلام ويب 5713 و5715 ثم المدخل 5281 مادة هذه الدفعة',
 5281: '، وقبله الكسران 335 و336 الترجمتان 4609 و4611 على إسلام ويب 5713 و5715 بعد المدخل 5280 المغطى بالسجل 553، وبعده المدخل 5282 مادة هذه الدفعة',
 5282: '، وقبله المدخل 5281 مادة هذه الدفعة، وبعده الكسر 337 صفحة الوهم على إسلام ويب 5718 ثم المدخل 5283 مادة هذه الدفعة',
 5283: '، وقبله الكسر 337 صفحة الوهم على إسلام ويب 5718 بعد المدخل 5282، وبعده المدخل 5284 مادة هذه الدفعة',
 5284: '، وقبله المدخل 5283 مادة هذه الدفعة، وبعده المدخل 5285 مغطى بالسجل 1597 ثم المدخل 5286 مغطى بالسجل 1603 ثم المدخل 5287 مادة هذه الدفعة',
 5287: '، وقبله المدخل 5286 مغطى بالسجل 1603 بعد المدخل 5285 المغطى بالسجل 1597، وبعده المدخل 5288 مادة هذه الدفعة',
 5288: '، وقبله المدخل 5287 مادة هذه الدفعة، وبعده المدخل 5289 مادة هذه الدفعة',
 5289: '، وقبله المدخل 5288 مادة هذه الدفعة، وبعده المدخل 5290 مادة هذه الدفعة',
 5290: '، وقبله المدخل 5289 مادة هذه الدفعة، وبعده المدخل 5291 مغطى بالسجل 1484 ثم المدخل 5292 مادة هذه الدفعة',
 5292: '، وقبله المدخل 5291 مغطى بالسجل 1484، وبعده المدخل 5293 مادة هذه الدفعة',
 5293: '، وقبله المدخل 5292 مادة هذه الدفعة، وبعده المدخل 5294 مادة هذه الدفعة',
 5294: '، وقبله المدخل 5293 مادة هذه الدفعة، وبعده المدخل 5295 مادة الدفعة 358',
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
    # cleaned as in batch 352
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
        # (no unnumbered-tarjamah record in this batch)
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

with open(BASE + 'data/full_lists_archive/batch357_full.json', 'w', encoding='utf-8') as f:
    json.dump(archive, f, ensure_ascii=False, indent=1)
with open(BASE + 'data/batch357.json', 'w', encoding='utf-8') as f:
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
